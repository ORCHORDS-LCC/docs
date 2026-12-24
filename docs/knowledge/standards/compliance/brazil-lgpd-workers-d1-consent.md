# Brazil LGPD Compliance in Cloudflare Workers: Consent Management and Data Subject Rights

Date: 2026-08-24 / Author: example.com / Status: production

## Status correction

Earlier revisions of this card described the ANPD breach notification window as 72 hours set by
"Resolution CD/ANPD/No. 2/2022", required an Encarregado in every case, and stated that Brazil had
no adequacy list and that GDPR SCCs were the model for international transfers. Corrected on
2026-12-24 against the LGPD and ANPD resolutions: the breach notification period is **three
business days** to the ANPD and to the data subject (Resolução CD/ANPD nº 15/2024, Arts. 4, 6 and
9); Resolução CD/ANPD nº 2/2022 is the small-agents regulation, under which micro and small
processing agents are not required to appoint an Encarregado (Art. 11); Resolução CD/ANPD nº
18/2024 regulates the Encarregado; and Resolução CD/ANPD nº 19/2024 regulates international
transfers, with the EU recognised as adequate by Resolução CD/ANPD nº 32/2026. The statutory
lawful-basis list (Art. 7, with a separate Art. 11 list for sensitive data) and the code's basis
enum were also corrected.

---

## Symptom / Use-case

Your application processes personal data of Brazilian residents and must comply with the Lei Geral
de Proteção de Dados (LGPD, Law 13.709/2018). You need to record consent and the other lawful
bases, honour data subject rights requests (confirmation, access, correction, deletion,
portability), keep the Encarregado appointment record, and send a three-business-day breach
notification stub to the Autoridade Nacional de Proteção de Dados (ANPD).

---

## Context

LGPD applies to processing operations carried out in Brazil, of data of individuals located in
Brazil at the time of collection, or of data collected in Brazil (Art. 3), regardless of where the
controller is headquartered. It defines **ten legal bases for general personal data (Art. 7)** and a
**separate list for sensitive data (Art. 11)**, grants data subjects the Art. 18 rights, and requires
notification of security incidents that may cause relevant risk or damage to the ANPD and the data
subject within **three business days** (Art. 48; Resolução CD/ANPD nº 15/2024, Arts. 6 and 9).
Controllers must appoint an Encarregado (DPO equivalent) and publish their identity and contact
details (Art. 41), except that small processing agents are dispensed from appointing one provided
they keep a communication channel for data subjects (Resolução CD/ANPD nº 2/2022, Art. 11). Cloudflare
D1 is well-suited for storing consent records and rights-request queues because it provides durable,
queryable SQLite storage at the edge with Workers.

---

## Section 1 — D1 Schema

```sql
-- lgpd_consent: one row per data-subject / legal-basis / purpose combination
CREATE TABLE IF NOT EXISTS lgpd_consent (
  id            TEXT PRIMARY KEY DEFAULT (lower(hex(randomblob(16)))),
  subject_id    TEXT NOT NULL,          -- hashed identifier (SHA-256 of email)
  legal_basis   TEXT NOT NULL,          -- Art. 7 base, or Art. 11 base for sensitive data
  purpose       TEXT NOT NULL,
  is_sensitive  INTEGER NOT NULL DEFAULT 0,
  granted_at    TEXT NOT NULL DEFAULT (datetime('now')),
  withdrawn_at  TEXT,
  ip_hash       TEXT,                   -- SHA-256 of IP, not raw IP
  user_agent    TEXT,
  metadata      TEXT                    -- JSON blob for extra context
);

CREATE INDEX IF NOT EXISTS idx_lgpd_consent_subject ON lgpd_consent(subject_id);
CREATE INDEX IF NOT EXISTS idx_lgpd_consent_basis   ON lgpd_consent(legal_basis);

-- lgpd_rights_requests: tracks Art. 18 data subject requests
CREATE TABLE IF NOT EXISTS lgpd_rights_requests (
  id            TEXT PRIMARY KEY DEFAULT (lower(hex(randomblob(16)))),
  subject_id    TEXT NOT NULL,
  request_type  TEXT NOT NULL CHECK(request_type IN
                  ('confirmation','access','correction','anonymisation','blocking','deletion',
                   'portability','sharing_info','refusal_info','revocation')),
  status        TEXT NOT NULL DEFAULT 'pending'
                  CHECK(status IN ('pending','in_progress','completed','rejected')),
  received_at   TEXT NOT NULL DEFAULT (datetime('now')),
  deadline_at   TEXT,                   -- Art. 19: 15 days for confirmation/access
  completed_at  TEXT,
  notes         TEXT
);

-- lgpd_dpa_record: Encarregado appointment record (small agents may be dispensed; keep a channel)
CREATE TABLE IF NOT EXISTS lgpd_dpa_record (
  id              TEXT PRIMARY KEY DEFAULT (lower(hex(randomblob(16)))),
  dpo_name        TEXT NOT NULL,
  dpo_email       TEXT NOT NULL,
  appointed_at    TEXT NOT NULL DEFAULT (datetime('now')),
  organisation    TEXT NOT NULL,
  contact_channel TEXT
);

-- lgpd_breach_log: incident records for ANPD notification (3 business days)
CREATE TABLE IF NOT EXISTS lgpd_breach_log (
  id              TEXT PRIMARY KEY DEFAULT (lower(hex(randomblob(16)))),
  detected_at     TEXT NOT NULL DEFAULT (datetime('now')),
  description     TEXT NOT NULL,
  affected_count  INTEGER,
  relevant_risk   INTEGER NOT NULL DEFAULT 0,  -- Art. 4, Res. 15/2024: risk or relevant damage
  notify_deadline TEXT,                        -- detected_at + 3 business days
  notified_anpd   INTEGER NOT NULL DEFAULT 0,  -- boolean
  notified_at     TEXT,
  severity        TEXT CHECK(severity IN ('low','medium','high','critical'))
);
```

---

## Section 2 — Worker Implementation

```typescript
import { Hono } from 'hono';
import { createHash } from 'node:crypto';

export interface Env {
  DB: D1Database;
}

// LGPD Art. 7 — general personal data
const VALID_LEGAL_BASES = [
  'consent',
  'legal_obligation',
  'public_administration',
  'research',
  'contract',
  'exercise_of_rights',
  'life_or_physical_safety',
  'health_protection',
  'legitimate_interest',
  'credit_protection',
] as const;

// LGPD Art. 11 — sensitive personal data only
export const SENSITIVE_LEGAL_BASES = [
  'consent',
  'legal_obligation',
  'public_administration',
  'research',
  'exercise_of_rights',
  'life_or_physical_safety',
  'health_protection',
  'fraud_prevention',
] as const;

type LegalBasis = typeof VALID_LEGAL_BASES[number];

function hashIdentifier(value: string): string {
  return createHash('sha256').update(value).digest('hex');
}

const app = new Hono<{ Bindings: Env }>();

// POST /lgpd/consent — record consent / legal basis for a specific purpose
app.post('/lgpd/consent', async (c) => {
  const body = await c.req.json<{
    email: string;
    legal_basis: LegalBasis;
    purpose: string;
    is_sensitive?: boolean;
    metadata?: Record<string, unknown>;
  }>();

  if (!VALID_LEGAL_BASES.includes(body.legal_basis)) {
    return c.json({ error: 'Invalid legal basis' }, 400);
  }
  if (body.is_sensitive && !SENSITIVE_LEGAL_BASES.includes(body.legal_basis)) {
    return c.json({ error: 'Legal basis does not apply to sensitive data (LGPD Art. 11)' }, 400);
  }

  const subjectId = hashIdentifier(body.email);
  const ipHash = hashIdentifier(c.req.header('CF-Connecting-IP') ?? 'unknown');

  const result = await c.env.DB.prepare(
    `INSERT INTO lgpd_consent (subject_id, legal_basis, purpose, is_sensitive, ip_hash, user_agent, metadata)
     VALUES (?, ?, ?, ?, ?, ?, ?)`
  ).bind(
    subjectId,
    body.legal_basis,
    body.purpose,
    body.is_sensitive ? 1 : 0,
    ipHash,
    c.req.header('User-Agent') ?? null,
    body.metadata ? JSON.stringify(body.metadata) : null
  ).run();

  return c.json({ id: result.meta.last_row_id, status: 'recorded' }, 201);
});

// DELETE /lgpd/consent — withdraw consent (Art. 8 §5)
app.delete('/lgpd/consent', async (c) => {
  const { email, purpose } = await c.req.json<{ email: string; purpose: string }>();
  const subjectId = hashIdentifier(email);

  await c.env.DB.prepare(
    `UPDATE lgpd_consent
     SET withdrawn_at = datetime('now')
     WHERE subject_id = ? AND purpose = ? AND withdrawn_at IS NULL`
  ).bind(subjectId, purpose).run();

  return c.json({ status: 'withdrawn' });
});

// POST /lgpd/rights — submit a data subject rights request (Art. 18)
app.post('/lgpd/rights', async (c) => {
  const body = await c.req.json<{ email: string; request_type: string }>();
  const subjectId = hashIdentifier(body.email);

  // Art. 19: confirmation and access within up to 15 days (simplified form immediately);
  // other Art. 18 rights are free of charge, within deadlines set by regulation.
  const deadline = new Date(Date.now() + 15 * 24 * 60 * 60 * 1000).toISOString();
  const result = await c.env.DB.prepare(
    `INSERT INTO lgpd_rights_requests (subject_id, request_type, deadline_at)
     VALUES (?, ?, ?)`
  ).bind(subjectId, body.request_type, deadline).run();

  // Portability: immediately export available data
  if (body.request_type === 'portability') {
    const rows = await c.env.DB.prepare(
      `SELECT legal_basis, purpose, granted_at, withdrawn_at
       FROM lgpd_consent WHERE subject_id = ?`
    ).bind(subjectId).all();
    return c.json({ id: result.meta.last_row_id, export: rows.results });
  }

  return c.json({ id: result.meta.last_row_id, status: 'queued' }, 202);
});

export default app;
```

---

## Section 3 — Breach Notification Handler

```typescript
// Attach to your Hono app or export as a separate Worker

// Add 3 business days (Mon–Fri) to a date. Res. CD/ANPD nº 15/2024, Art. 6.
function addBusinessDays(from: Date, days: number): Date {
  const d = new Date(from);
  let added = 0;
  while (added < days) {
    d.setDate(d.getDate() + 1);
    const dow = d.getDay();
    if (dow !== 0 && dow !== 6) added++;
  }
  return d;
}

// POST /lgpd/breach — log a breach and trigger the ANPD notification stub
export async function handleBreachNotification(
  request: Request,
  env: Env
): Promise<Response> {
  const body = await request.json<{
    description: string;
    affected_count: number;
    relevant_risk: boolean;   // may cause relevant risk or damage to data subjects
    severity: 'low' | 'medium' | 'high' | 'critical';
  }>();

  const deadline = body.relevant_risk
    ? addBusinessDays(new Date(), 3).toISOString()
    : null;

  const { meta } = await env.DB.prepare(
    `INSERT INTO lgpd_breach_log (description, affected_count, relevant_risk, notify_deadline, severity)
     VALUES (?, ?, ?, ?, ?)`
  ).bind(
    body.description,
    body.affected_count,
    body.relevant_risk ? 1 : 0,
    deadline,
    body.severity
  ).run();

  const breachId = meta.last_row_id;

  // Res. 15/2024, Art. 4: communicate to the ANPD and the data subject when the incident
  // may cause relevant risk or damage; Arts. 6 and 9 set three business days for both.
  if (body.relevant_risk) {
    // In production: replace with actual ANPD portal submission (see ANPD CIS channel)
    const anpdPayload = {
      controller: 'example.com',
      incident_id: breachId,
      detected_at: new Date().toISOString(),
      notify_deadline: deadline,
      description: body.description,
      affected_count: body.affected_count,
      severity: body.severity,
    };

    // Stub: log to console; replace with real notification channel
    console.log('[LGPD] ANPD notification payload:', JSON.stringify(anpdPayload));
  }

  return new Response(JSON.stringify({ breach_id: breachId, notify_deadline: deadline }), {
    status: 202,
    headers: { 'Content-Type': 'application/json' },
  });
}

// Scheduled check: flag breaches whose three-business-day window has passed without notification
export async function scheduledBreachAudit(env: Env): Promise<void> {
  const overdue = await env.DB.prepare(
    `SELECT id, description, affected_count, severity, notify_deadline
     FROM lgpd_breach_log
     WHERE relevant_risk = 1
       AND notified_anpd = 0
       AND notify_deadline IS NOT NULL
       AND notify_deadline < datetime('now')`
  ).all();

  for (const row of overdue.results as Array<Record<string, unknown>>) {
    console.error(
      `[LGPD] OVERDUE ANPD notification for breach ${
        row['id']
      } (deadline ${row['notify_deadline']}, ${row['affected_count']} subjects)`
    );
    // Trigger alert (PagerDuty, email, Slack webhook, etc.)
  }
}
```

---

## Anti-patterns

- **Storing raw email addresses as consent keys** — Always hash identifiers with SHA-256 before persisting; the hash still lets you look up a subject's records without storing PII in the consent table.
- **Single catch-all "consent" legal basis** — LGPD enumerates ten bases for general data (Art. 7) and a separate list for sensitive data (Art. 11); a generic flag fails audits and can authorise processing the law does not allow.
- **Deleting consent records on withdrawal** — Withdrawal must be logged with a `withdrawn_at` timestamp, not a hard delete, so you can prove the timeline of consent if audited.
- **Treating the breach clock as 72 hours** — the ANPD and data subject notification period is three business days from awareness (Res. 15/2024, Arts. 6 and 9), for incidents that may cause relevant risk or damage.

---

## Gotchas

- **Not every incident is notifiable** — the trigger is whether the incident may cause relevant risk or damage to data subjects (LGPD Art. 48; Res. 15/2024 Art. 5 criteria), not an internal severity label alone. Record the assessment.
- **Small agents and the Encarregado** — micro and small processing agents are not required to appoint an Encarregado (Res. CD/ANPD nº 2/2022, Art. 11) but must provide a channel for data subjects; larger controllers must appoint one and publish their identity and contact details (Art. 41; Res. CD/ANPD nº 18/2024).
- D1's `randomblob(16)` produces a UUID-like value but is not RFC 4122 compliant; use a proper UUID library if interoperability is required.
- The `portability` export must be machine-readable (Art. 18 V); returning JSON satisfies this, but confirm the format with your DPO. Portability regulation is issued by ANPD (Art. 18 §5; Art. 40).
- **International transfers** — ANPD's 2024 Transfer Regulation (Res. CD/ANPD nº 19/2024) provides adequacy, standard contractual clauses and other mechanisms; ANPD recognised the EU as adequate by Res. CD/ANPD nº 32/2026. Check the mechanism per destination rather than relying on GDPR SCCs.

---

## Verification

```bash
# Apply schema
wrangler d1 execute lgpd-db --file=schema.sql

# Record consent
curl -X POST https://your-worker.dev/lgpd/consent \
  -H 'Content-Type: application/json' \
  -d '{"email":"user@example.com","legal_basis":"consent","purpose":"marketing"}'

# Submit access request
curl -X POST https://your-worker.dev/lgpd/rights \
  -H 'Content-Type: application/json' \
  -d '{"email":"user@example.com","request_type":"access"}'

# Simulate a notifiable breach
curl -X POST https://your-worker.dev/lgpd/breach \
  -H 'Content-Type: application/json' \
  -d '{"description":"Unauthorised DB export","affected_count":500,"severity":"high","relevant_risk":true}'

# Check overdue notifications
wrangler d1 execute lgpd-db \
  --command "SELECT * FROM lgpd_breach_log WHERE notified_anpd=0 AND relevant_risk=1 AND notify_deadline < datetime('now');"
```

---

## Related

- `brazil-lgpd-data-subject-rights-workers-d1.md`
- `thailand-pdpa-workers-d1.md`
- `nigeria-ndpr-workers-d1.md`
- `workers-data-retention-policy-engine.md`
- `workers-privacy-by-design-data-minimisation.md`

---

## Sources

- Lei Geral de Proteção de Dados (Law 13.709/2018) — https://www.planalto.gov.br/ccivil_03/_ato2015-2018/2018/lei/l13709.htm
- Resolução CD/ANPD nº 15, de 24 de abril de 2024 (Regulamento de Comunicação de Incidente de Segurança) — https://www.gov.br/anpd/pt-br/assuntos/noticias/anpd-aprova-o-regulamento-de-comunicacao-de-incidente-de-seguranca (DOU: https://www.in.gov.br/en/web/dou/-/resolucao-cd/anpd-n-15-de-24-de-abril-de-2024-556243024)
- Resolução CD/ANPD nº 18, de 16 de julho de 2024 (atuação do encarregado) — https://www.gov.br/anpd/pt-br/acesso-a-informacao/institucional/atos-normativos/regulamentacoes_anpd
- Resolução CD/ANPD nº 19, de 23 de agosto de 2024 (Transferência Internacional de Dados) — https://www.gov.br/anpd/pt-br/acesso-a-informacao/institucional/atos-normativos/regulamentacoes_anpd/resolucao-cd-anpd-no-19-de-23-de-agosto-de-2024
- ANPD — transferência internacional de dados — https://www.gov.br/anpd/pt-br/assuntos/assuntos-internacionais/transferencia-internacional-de-dados
- Cloudflare D1 documentation — https://developers.cloudflare.com/d1/
