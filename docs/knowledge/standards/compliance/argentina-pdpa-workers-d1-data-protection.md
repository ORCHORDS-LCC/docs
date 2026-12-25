# Argentina PDPA (Law 25,326) — Cloudflare Workers & D1 Data Protection

Date: 2026-08-24 / Author: example.com / Status: production

## Status correction

Earlier revisions of this card stated that controllers have **30 calendar days** to answer all
habeas data requests, that Art. 12 permits transfers on "vital interest, legal claim, public
interest" bases, that Israel and New Zealand were adequate while Japan and South Korea were
also listed, and that sensitive data covers "racial origin, political opinions, religious
beliefs, union membership, health/sex life". Corrected on 2026-12-25 against Law 25,326, its
Decree 1558/2001 and AAIP texts:

- **Deadlines:** access must be answered within **10 calendar days** of formal intimation
  (Art. 14(2)) and is free at intervals of not less than **six months** unless legitimate
  interest is shown (Art. 14(3)). Rectification, update and suppression must be carried out
  within **5 business days** of the claim (Art. 16(2)), with notification to assignees within
  5 business days of the operation (Art. 16(4)). There is no general 30-day period and no
  general objection right; Art. 27(3) lets a data subject request removal or blocking of their
  name from advertising data banks at any time, without a fixed deadline.
- **International transfers (Art. 12):** transfers to countries or international organisations
  without adequate protection are prohibited; statutory exceptions are (a) international
  judicial cooperation, (b) medical data exchange for treatment or epidemiological research,
  (c) banking or stock-exchange transfers, (d) international treaties, and (e) intelligence
  cooperation against organised crime, terrorism and drug trafficking (Art. 12(2)). Decree
  1558/2001 Art. 12 adds explicit consent and public-register exceptions, and provides that
  adequate protection may derive from law, self-regulation or contractual clauses. AAIP model
  clauses are set out in Disposición 60-E/2016 (as amended by Resolution 34/2019), Resolution
  198/2023 (RIPD clauses) and Resolution 188/2026 (Convention 108 clauses); other clauses must
  be submitted to AAIP for approval within 30 calendar days of signature.
- **AAIP adequate-country list:** EU and EEA member states, United Kingdom, Switzerland,
  Guernsey, Jersey, Isle of Man, Faroe Islands, Andorra, New Zealand, Uruguay, Canada (private
  sector only) and Israel (automated processing only). Japan and South Korea are not listed.
- **Sensitive data (Arts. 2 and 7):** racial or ethnic origin, political opinions, religious,
  philosophical or moral convictions, union membership, health, and sexual life. Sensitive
  data may be collected only where reasons of general interest are authorised by law or for
  non-identifiable statistical or scientific purposes (Art. 7(2)); forming files that reveal
  sensitive data is prohibited except for the narrow Art. 7(3) exceptions. Criminal-record
  data is restricted to competent public authorities (Art. 7(4)). Biometric and genetic data
  are not enumerated as sensitive.
- **Registration (Art. 21):** public files and private files "destined to provide reports"
  must be registered; Decree 1558/2001 Art. 1 defines the latter as files that exceed
  exclusively personal use or whose purpose is cession or transfer of personal data. The
  registry is the RNBD, administered by the DNPDP within AAIP (AAIP is the enforcement
  authority).
- **Reform status:** as of December 2026 no reform has been enacted; the 2023 draft lost
  parliamentary status and new bills (including 1751-D-2026 and 3397-D-2026) remain in
  committee without an opinion.

## Symptom / Use-case

Your Workers application processes personal data of Argentine residents and must comply with
Law 25,326 (Personal Data Protection Act / PDPA, locally Ley de Protección de Datos
Personales). You need to register qualifying databases with AAIP (Agencia de Acceso a la
Información Pública), implement habeas data rights (access, rectification, update, suppression,
confidentiality) with the statutory clocks tracked in D1 — 10 calendar days for access and 5
business days for rectification/update/suppression — enforce onward transfer restrictions, and
apply the law's security measures requirement across your Workers stack.

## Context

Argentina's Law 25,326 has been in force since 2000 and is covered by the European Commission's
adequacy decision (2003/490/EC, revalidated in January 2024). AAIP is the supervisory and
enforcement authority; the National Personal Data Protection Directorate (DNPDP) within AAIP
administers the National Personal Data Database Registry (RNBD). Under Art. 21 and Decree
1558/2001 Art. 1, public files and private files destined to provide reports — including
private files that exceed exclusively personal use or are meant for cession or transfer —
must be registered, and a controller may not hold data of a nature different from what was
declared (Art. 21(3)). Cloud databases such as D1 are not exempt where the file falls within
Art. 21.

Habeas data is a constitutional right (Art. 43 of the Constitution), and Law 25,326 gives
individuals enforceable rights to access (Art. 14), and to rectification, update, suppression
or confidentiality (Art. 16). The controller must answer access requests within 10 calendar
days of formal intimation (Art. 14(2)) and rectify, update or suppress within 5 business days
(Art. 16(2)). Law 25,326 distinguishes sensitive data — racial or ethnic origin, political
opinions, religious, philosophical or moral convictions, union membership, health and sexual
life — which may be processed only under Art. 7(2) grounds, not on consent alone.

## D1 Schema: requests and data_inventory

```typescript
// migrations/0001_argentina_pdpa.sql
export const PDPA_SCHEMA = `
CREATE TABLE IF NOT EXISTS pdpa_requests (
  id          TEXT PRIMARY KEY DEFAULT (lower(hex(randomblob(16)))),
  subject_id  TEXT NOT NULL,
  type        TEXT NOT NULL CHECK(type IN
                ('access','rectification','deletion','confidentiality','advertising_optout')),
  status      TEXT NOT NULL DEFAULT 'pending' CHECK(status IN ('pending','in_review','completed','denied')),
  received_at TEXT NOT NULL DEFAULT (datetime('now')),
  deadline_at TEXT,             -- access: +10 calendar days; rectification/deletion/confidentiality: +5 business days; advertising_optout: NULL (no statutory period)
  resolved_at TEXT,
  denial_reason TEXT
);

CREATE INDEX IF NOT EXISTS idx_pdpa_requests_deadline ON pdpa_requests(deadline_at, status);

CREATE TABLE IF NOT EXISTS aaip_database_registry (
  id               TEXT PRIMARY KEY DEFAULT (lower(hex(randomblob(16)))),
  database_name    TEXT NOT NULL UNIQUE,
  aaip_reg_number  TEXT,           -- Registration number from the RNBD
  registered_at    TEXT,
  purpose          TEXT NOT NULL,
  sensitivity      TEXT NOT NULL CHECK(sensitivity IN ('ordinary','sensitive')),
  owner_name       TEXT NOT NULL,
  owner_cuit       TEXT NOT NULL,
  created_at       TEXT NOT NULL DEFAULT (datetime('now'))
);

CREATE TABLE IF NOT EXISTS transfer_log (
  id              TEXT PRIMARY KEY DEFAULT (lower(hex(randomblob(16)))),
  destination_country TEXT NOT NULL,
  legal_basis     TEXT NOT NULL CHECK(legal_basis IN ('adequacy','explicit_consent','contractual_clauses','art12_exception')),
  data_categories TEXT NOT NULL,
  transferred_at  TEXT NOT NULL DEFAULT (datetime('now')),
  volume_estimate INTEGER
);
`;
```

## Workers API: Habeas Data Rights Endpoint

```typescript
// src/pdpa-habeas.ts
import { Env } from './types';

const ACCESS_DEADLINE_CALENDAR_DAYS = 10; // Art. 14(2)
const CORRECTION_DEADLINE_BUSINESS_DAYS = 5; // Art. 16(2)

function addBusinessDays(from: Date, days: number): Date {
  const result = new Date(from);
  let added = 0;
  while (added < days) {
    result.setDate(result.getDate() + 1);
    const dow = result.getDay();
    if (dow !== 0 && dow !== 6) added++;
  }
  return result;
}

function deadlineFor(type: string, receivedAt: Date): Date | null {
  if (type === 'access') {
    const d = new Date(receivedAt);
    d.setDate(d.getDate() + ACCESS_DEADLINE_CALENDAR_DAYS);
    return d;
  }
  if (['rectification', 'deletion', 'confidentiality'].includes(type)) {
    // Art. 16(2) sets 5 business days for rectification, suppression and update;
    // confidentiality is handled on the same Art. 16 track.
    return addBusinessDays(receivedAt, CORRECTION_DEADLINE_BUSINESS_DAYS);
  }
  return null; // Art. 27(3) advertising opt-out: no statutory deadline
}

export async function handleHabeasData(request: Request, env: Env): Promise<Response> {
  const url = new URL(request.url);

  if (request.method === 'POST' && url.pathname === '/habeas-data/request') {
    return createRequest(request, env);
  }
  if (request.method === 'GET' && url.pathname.startsWith('/habeas-data/request/')) {
    const id = url.pathname.split('/').pop()!;
    return getRequest(id, env);
  }
  if (request.method === 'PATCH' && url.pathname.startsWith('/habeas-data/request/')) {
    const id = url.pathname.split('/').pop()!;
    return updateRequest(id, request, env);
  }
  return new Response('Not found', { status: 404 });
}

async function createRequest(request: Request, env: Env): Promise<Response> {
  const body = await request.json<{
    subject_id: string;
    type: 'access' | 'rectification' | 'deletion' | 'confidentiality' | 'advertising_optout';
  }>();

  const receivedAt = new Date();
  const deadline = deadlineFor(body.type, receivedAt);

  const result = await env.DB.prepare(
    `INSERT INTO pdpa_requests (subject_id, type, deadline_at) VALUES (?, ?, ?) RETURNING id`
  )
    .bind(body.subject_id, body.type, deadline ? deadline.toISOString() : null)
    .first<{ id: string }>();

  // Alert internal team
  await fetch(env.DPO_WEBHOOK_URL, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({
      request_id: result?.id,
      type: body.type,
      deadline: deadline ? deadline.toISOString() : null,
    }),
  });

  return new Response(
    JSON.stringify({ id: result?.id, deadline: deadline ? deadline.toISOString() : null }),
    { status: 201, headers: { 'Content-Type': 'application/json' } }
  );
}

async function getRequest(id: string, env: Env): Promise<Response> {
  const row = await env.DB.prepare(
    `SELECT id, subject_id, type, status, received_at, deadline_at, resolved_at FROM pdpa_requests WHERE id = ?`
  )
    .bind(id)
    .first();
  if (!row) return new Response('Not found', { status: 404 });
  return new Response(JSON.stringify(row), { headers: { 'Content-Type': 'application/json' } });
}

async function updateRequest(
  id: string,
  request: Request,
  env: Env
): Promise<Response> {
  const body = await request.json<{ status: string; denial_reason?: string }>();
  await env.DB.prepare(
    `UPDATE pdpa_requests SET status = ?, resolved_at = datetime('now'), denial_reason = ? WHERE id = ?`
  )
    .bind(body.status, body.denial_reason ?? null, id)
    .run();
  return new Response(JSON.stringify({ updated: true }), { headers: { 'Content-Type': 'application/json' } });
}
```

## Cron Worker: Statutory Deadline Alerts

```typescript
// src/pdpa-cron.ts
// wrangler.toml: [triggers] crons = ["0 9 * * *"]

export async function handleScheduled(env: Env): Promise<void> {
  // Alert for requests approaching their statutory deadline (10 calendar days / 5 business days)
  const alertWindow = new Date();
  alertWindow.setDate(alertWindow.getDate() + 3); // alert 3 days before deadline

  const approaching = await env.DB.prepare(
    `SELECT id, subject_id, type, deadline_at
     FROM pdpa_requests
     WHERE status IN ('pending', 'in_review')
     AND deadline_at IS NOT NULL
     AND deadline_at <= ?
     ORDER BY deadline_at ASC`
  )
    .bind(alertWindow.toISOString())
    .all();

  if (approaching.results.length > 0) {
    await fetch(env.DPO_WEBHOOK_URL, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({
        alert: 'PDPA_DEADLINE_APPROACHING',
        count: approaching.results.length,
        requests: approaching.results,
      }),
    });
  }

  // Separately flag overdue requests
  const overdue = await env.DB.prepare(
    `SELECT id, subject_id, type, deadline_at FROM pdpa_requests
     WHERE status IN ('pending','in_review')
     AND deadline_at IS NOT NULL
     AND deadline_at < datetime('now')`
  )
    .all();

  if (overdue.results.length > 0) {
    await fetch(env.ESCALATION_WEBHOOK_URL, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ alert: 'PDPA_OVERDUE', overdue: overdue.results }),
    });
  }
}
```

## Security Measures Requirement: Workers Stack Mapping

Law 25,326 Art. 9 requires technical and organisational measures necessary to guarantee the
security and confidentiality of personal data and to prevent alteration, loss, unauthorised
consultation or processing, and prohibits storing personal data in files without appropriate
integrity and security conditions. Map these to your Workers stack:

| PDPA Requirement | Workers Implementation |
|---|---|
| HTTPS-only transmission | Workers enforce TLS; disable HTTP via `workers.dev` HTTPS redirect |
| Access controls | KV allowlist for internal API keys; `X-Internal-Key` header validation |
| Audit logging | Write access events to D1 `audit_log` table with timestamp and actor |
| Encryption at rest | D1 encryption-at-rest is enabled by default on Cloudflare infrastructure |
| Pseudonymisation | Hash PII fields (email, IP) before storage using `crypto.subtle.digest` |
| Data minimisation | Store only fields required for declared purpose in `aaip_database_registry` |

## Onward Transfer to Third Countries

Argentina's AAIP adequate-country list (Disposición DNPDP 60/2016 and Resolution AAIP 34/2019)
currently covers EU and EEA member states, the United Kingdom, Switzerland, Guernsey, Jersey,
the Isle of Man, the Faroe Islands, Canada (private sector only), Andorra, New Zealand,
Uruguay, and Israel (automated processing only). For transfers to non-adequate countries:

- Obtain the data subject's explicit consent to the transfer (Decree 1558/2001 Art. 12), or
- Use AAIP model clauses (Disposición 60-E/2016, Resolution 198/2023 or Resolution 188/2026),
  or submit other clauses to AAIP for approval within 30 calendar days of signature, or
- Invoke an Art. 12(2) exception (international judicial cooperation; medical data exchange
  for treatment or epidemiological research; banking or stock-exchange transfers; treaty;
  intelligence cooperation against organised crime, terrorism or drug trafficking), or the
  public-register exception in Decree Art. 12.
- Formulating adequate protection through self-regulation or contractual clauses is recognised
  by Decree 1558/2001 Art. 12; BCRs follow AAIP Resolution 159/2018 guidelines.

Record all outbound transfers in `transfer_log` with the legal basis.

## Anti-patterns

- **Creating a database of sensitive data without legal authorisation** — Law 25,326 Art. 7
  prohibits forming files that directly or indirectly reveal sensitive data, except the
  narrow Art. 7(2)-(3) grounds (general interest authorised by law; non-identifiable
  statistics or science; registers of church, religious, political or union organisations);
  violations expose the controller to AAIP fines.
- **Failing to register D1 databases with AAIP** — Cloud databases are not exempt where the
  file is public or a private file destined to provide reports (Art. 21; Decree 1558/2001
  Art. 1); many controllers incorrectly assume cloud SaaS is exempt.
- **Treating the statutory clocks as soft guidelines** — access is due within 10 calendar days
  (Art. 14(2)) and rectification, suppression or update within 5 business days (Art. 16(2));
  implement the Cron Worker alerts from day one.

## Gotchas

- Update the RNBD registration whenever the purpose, structure or ownership changes
  materially; the controller may not hold data of a nature different from what was declared
  (Art. 21(3)).
- Argentina's adequacy under EU law (Commission Decision 2003/490/EC, revalidated January
  2024) governs transfers FROM the EU TO Argentina; it does not govern transfers in the other
  direction.
- The "confidentiality" habeas data right (Art. 16) allows subjects to request that their
  data be treated as confidential; this is distinct from suppression and must be tracked
  separately.
- As of December 2026 no reform has been enacted: the 2023 draft lost parliamentary status,
  and bills 1948-D-2025, 0644-S-2025, 0835-D-2026, 1751-D-2026, 2046-D-2026 and 3397-D-2026
  remain in committee without an opinion.

## Verification

```bash
# Check AAIP registration status
wrangler d1 execute example project-db --command \
  "SELECT database_name, aaip_reg_number, registered_at FROM aaip_database_registry;"

# Alert on approaching deadlines
wrangler d1 execute example project-db --command \
  "SELECT id, type, deadline_at FROM pdpa_requests WHERE status IN ('pending','in_review') AND deadline_at IS NOT NULL AND deadline_at <= datetime('now','+3 days');"

# Audit transfer log for non-adequate destinations
wrangler d1 execute example project-db --command \
  "SELECT destination_country, legal_basis, transferred_at FROM transfer_log WHERE legal_basis != 'adequacy' ORDER BY transferred_at DESC LIMIT 20;"

# Verify HTTPS enforcement in wrangler.toml (no plain HTTP routes)
grep -E 'http[^s]' wrangler.toml || echo 'No plain HTTP routes found — OK'
```

## Related

- `philippines-dpa-2012-workers-d1-data-subject-rights.md`
- `turkey-kvkk-workers-d1-personal-data-processing.md`
- `saudi-arabia-pdpl-workers-d1-consent-management.md`

## Sources

- Law 25,326 Full Text — https://servicios.infoleg.gob.ar/infolegInternet/anexos/60000-64999/64790/texact.htm
- Decree 1558/2001 (updated text) — https://www.argentina.gob.ar/normativa/nacional/decreto-1558-2001-70368/actualizacion
- AAIP Database Registration (RNBD procedures) — https://www.argentina.gob.ar/aaip/datospersonales/tramites
- AAIP International Transfers — https://www.argentina.gob.ar/transferencias-internacionales
- AAIP Official Site — https://www.argentina.gob.ar/aaip
- Disposición DNPDP 60/2016 (as amended by Resolution AAIP 34/2019) — https://servicios.infoleg.gob.ar/infolegInternet/anexos/265000-269999/267922/texact.htm
- Resolution AAIP 34/2019 — https://www.argentina.gob.ar/normativa/nacional/norma-320275/texto
- Resolution AAIP 198/2023 (RIPD model clauses) — https://servicios.infoleg.gob.ar/infolegInternet/anexos/390000-394999/391538/norma.htm
- Resolution AAIP 188/2026 (Convention 108 model clauses) — https://www.argentina.gob.ar/normativa/nacional/norma-432523/texto
- EU Adequacy Decision for Argentina (2003/490/EC) — https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:32003D0490
- AAIP Data Subject Rights — https://www.argentina.gob.ar/aaip/datospersonales/derechos
