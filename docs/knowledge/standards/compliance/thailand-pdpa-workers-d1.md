# Thailand PDPA Compliance in Cloudflare Workers: Consent Withdrawal, Cross-Border Transfers, and PDPC Breach Notification

Date: 2026-08-24 / Author: example.com / Status: production

---

## Status correction

Earlier revisions of this card stated that consent withdrawal must be actioned within 30 days,
that cross-border transfers are checked against a published PDPC whitelist, that breaches
affecting 100 or more data subjects are presumed high-risk and notified via a "PDPC Form DB1"
or "e-Saraban portal API", and that PDPC guidance can override general PDPA requirements.
Corrected on 2026-12-25 against the Personal Data Protection Act B.E. 2562 (2019) and PDPC
notifications:

- **Consent withdrawal (s.19 ¶5):** consent may be withdrawn at any time, and withdrawal must
  be as easy as giving consent. There is no 30-day statutory withdrawal deadline. The
  30-day period applies to access requests (s.30 ¶4) and to notice when data are collected
  from other sources (s.25); other rights follow the PDPA and Committee rules.
- **Cross-border transfers (ss.28–29):** transfers are permitted where the destination ensures
  adequate protection under Committee rules, or under a s.28 exception (legal compliance;
  consent after being informed of inadequate standards; contract; contract for the data
  subject's benefit; vital interests; substantial public interest). No adequacy whitelist had
  been published as of 2026. s.29 provides binding corporate rules reviewed and certified by
  the Office, or appropriate safeguards under Committee rules enabling enforceable rights and
  effective remedies (standard contractual clauses may follow the ASEAN Model Contractual
  Clauses or EU GDPR SCCs with required clauses, certification, or binding governmental
  instruments). The 2023 cross-border Notifications took effect on 24 March 2024; the BCR
  certification regulation was published on 17 February 2026.
- **Breach notification (s.37(4)):** the controller must notify the Office without delay and,
  where feasible, within 72 hours unless the breach is unlikely to result in a risk to the
  rights and freedoms of data subjects, and must notify data subjects without delay where the
  breach is likely to result in a high risk. The 2022 PDPC breach-notification Notification
  (published 15 December 2022, effective immediately) adopts a risk-based assessment, does not
  mandate a form, and allows notification within 15 days with a stated reason where immediate
  notice is unavoidable. Since 16 January 2025 the Office accepts notification by email to
  `saraban@pdpc.or.th` with the subject `[Personal Data Breach Notification] ...` followed by
  the controller's name. There is no official "Form DB1", no public e-Saraban API, and no
  automatic 100-subject high-risk presumption (the 100,000-data-subject threshold is the DPO
  large-scale criterion in the s.41(2) Notification B.E. 2566, effective 13 December 2023).
- **Sensitive data (s.26):** racial or ethnic origin, political opinions, cult, religious or
  philosophical beliefs, sexual behavior, criminal records, health data, disability, trade
  union information, genetic data, biometric data, and any data determined by the Committee
  as affecting the data subject similarly. Processing requires explicit consent unless a
  s.26 exception applies.
- **Lawful bases (s.24):** include historical archives, public-interest research or statistics
  with appropriate safeguards (s.24(1)), as well as vital interests, contract, public interest
  or official authority, legitimate interests, and legal obligation.

---

## Symptom / Use-case

You process personal data of individuals located in Thailand and must comply with the Personal Data Protection Act B.E. 2562 (PDPA). You need to record consents, allow withdrawal at any time, check the legal route for cross-border transfers, and notify the Personal Data Protection Committee (PDPC) Office of qualifying breaches and affected data subjects where required.

---

## Context

Thailand's PDPA (full enforcement since June 2022) mirrors GDPR's architecture: a lawful-basis requirement, data subject rights, cross-border transfer restrictions, and breach notification. Consent may be withdrawn at any time and as easily as it was given (s.19 ¶5); the 30-day period applies to access requests (s.30 ¶4), not withdrawal. Cross-border transfers require adequate protection under Committee rules or a s.28 exception; s.29 allows certified BCRs or appropriate safeguards, and no adequacy whitelist has been published as of 2026. Breach notification to the Office is due without delay and where feasible within 72 hours when a breach is likely to risk data subjects' rights and freedoms, with high-risk breaches notified to data subjects without delay (s.37(4)). Cloudflare KV is used to hold the adequacy list once the PDPC publishes one, so it can be updated without a Worker redeploy.

---

## Section 1 — D1 Schema

```sql
-- pdpa_consents: consent records per data subject and purpose
CREATE TABLE IF NOT EXISTS pdpa_consents (
  id              TEXT PRIMARY KEY DEFAULT (lower(hex(randomblob(16)))),
  subject_hash    TEXT NOT NULL,           -- SHA-256 of identifier
  purpose         TEXT NOT NULL,
  lawful_basis    TEXT NOT NULL DEFAULT 'consent'
                    CHECK(lawful_basis IN
                      ('consent','contract','vital_interest','public_task',
                       'legitimate_interest','legal_obligation','research_statistics')),
  granted_at      TEXT NOT NULL DEFAULT (datetime('now')),
  withdrawn_at    TEXT,                    -- withdrawal takes effect at once (s.19 para 5)
  ip_hash         TEXT,
  channel         TEXT                     -- 'web','app','paper','api'
);

CREATE INDEX IF NOT EXISTS idx_pdpa_consents_subject ON pdpa_consents(subject_hash);

-- pdpa_requests: data subject rights requests
-- Statutory deadline where fixed: access = received_at + 30 days (s.30 para 4).
-- Other rights follow the PDPA and Committee rules; do not apply a blanket 30 days.
CREATE TABLE IF NOT EXISTS pdpa_requests (
  id              TEXT PRIMARY KEY DEFAULT (lower(hex(randomblob(16)))),
  subject_hash    TEXT NOT NULL,
  request_type    TEXT NOT NULL CHECK(request_type IN
                    ('access','rectification','erasure','portability',
                     'restriction','objection','withdrawal')),
  status          TEXT NOT NULL DEFAULT 'pending'
                    CHECK(status IN ('pending','processing','completed','rejected')),
  received_at     TEXT NOT NULL DEFAULT (datetime('now')),
  deadline_at     TEXT,                    -- nullable; set only where a statutory deadline applies
  completed_at    TEXT,
  rejection_reason TEXT
);

CREATE INDEX IF NOT EXISTS idx_pdpa_requests_deadline ON pdpa_requests(deadline_at);

-- pdpa_breach_log: incident records for PDPC and data-subject notification
CREATE TABLE IF NOT EXISTS pdpa_breach_log (
  id              TEXT PRIMARY KEY DEFAULT (lower(hex(randomblob(16)))),
  detected_at     TEXT NOT NULL DEFAULT (datetime('now')),
  description     TEXT NOT NULL,
  affected_count  INTEGER NOT NULL DEFAULT 0,
  risk_to_rights  INTEGER NOT NULL DEFAULT 0,  -- s.37(4): notify Office (72 h where feasible)
  high_risk       INTEGER NOT NULL DEFAULT 0,  -- notify data subjects without delay
  notified_pdpc   INTEGER NOT NULL DEFAULT 0,
  notified_at     TEXT,
  notified_subjects INTEGER NOT NULL DEFAULT 0,
  notified_subjects_at TEXT,
  controller      TEXT NOT NULL DEFAULT 'example.com'
);
```

---

## Section 2 — Worker Implementation

```typescript
import { Hono } from 'hono';
import { createHash } from 'node:crypto';

export interface Env {
  DB: D1Database;
  PDPA_KV: KVNamespace;  // holds the PDPC adequacy list once published; empty until then
}

const app = new Hono<{ Bindings: Env }>();

function sha256(value: string): string {
  return createHash('sha256').update(value).digest('hex');
}

// POST /pdpa/consent — record a new consent
app.post('/pdpa/consent', async (c) => {
  const body = await c.req.json<{
    identifier: string;  // email or user ID — will be hashed
    purpose: string;
    lawful_basis?: string;
    channel?: string;
  }>();

  const subjectHash = sha256(body.identifier);
  const ipHash = sha256(c.req.header('CF-Connecting-IP') ?? 'unknown');

  await c.env.DB.prepare(
    `INSERT INTO pdpa_consents
       (subject_hash, purpose, lawful_basis, ip_hash, channel)
     VALUES (?, ?, ?, ?, ?)`
  ).bind(
    subjectHash,
    body.purpose,
    body.lawful_basis ?? 'consent',
    ipHash,
    body.channel ?? 'web'
  ).run();

  return c.json({ status: 'recorded' }, 201);
});

// POST /pdpa/consent/withdraw — consent may be withdrawn at any time (s.19 para 5);
// withdrawal takes effect immediately and must be as easy as giving consent.
app.post('/pdpa/consent/withdraw', async (c) => {
  const body = await c.req.json<{ identifier: string; purpose: string }>();
  const subjectHash = sha256(body.identifier);

  const { meta } = await c.env.DB.prepare(
    `INSERT INTO pdpa_requests (subject_hash, request_type, status, completed_at)
     VALUES (?, 'withdrawal', 'completed', datetime('now'))`
  ).bind(subjectHash).run();

  await c.env.DB.prepare(
    `UPDATE pdpa_consents
     SET withdrawn_at = datetime('now')
     WHERE subject_hash = ? AND purpose = ? AND withdrawn_at IS NULL`
  ).bind(subjectHash, body.purpose).run();

  return c.json({ request_id: meta.last_row_id, status: 'withdrawn' }, 200);
});

// GET /pdpa/transfer-check?country=XX — cross-border basis check (ss.28-29)
app.get('/pdpa/transfer-check', async (c) => {
  const country = (c.req.query('country') ?? '').toUpperCase();
  if (!country) return c.json({ error: 'country required' }, 400);

  // No PDPC adequacy whitelist had been published as of 2026. KV exists so the list can be
  // added without redeploy once the PDPC publishes one; do not seed invented countries.
  const whitelistRaw = await c.env.PDPA_KV.get('pdpa:adequacy_list');
  const whitelist: string[] = whitelistRaw ? JSON.parse(whitelistRaw) : [];

  const adequate = whitelist.includes(country);
  return c.json({
    country,
    adequate_protection: adequate,
    routes: adequate
      ? ['s.28 adequate protection']
      : [
          's.28 exception (legal compliance; consent after notice of inadequate standards; contract; contract for subject benefit; vital interests; substantial public interest)',
          's.29 certified BCRs',
          's.29 appropriate safeguards (e.g. ASEAN MCC or EU GDPR SCCs with required clauses, certification, binding governmental instruments)',
        ],
    reason: adequate
      ? 'Country listed under the PDPC adequacy rules'
      : 'No adequacy listing — transfer requires a s.28 exception or s.29 safeguard',
  });
});

export default app;
```

---

## Section 3 — PDPC Breach Notification Handler

```typescript
// POST /pdpa/breach — log a breach and flag required notifications (s.37(4))
export async function handlePdpaBreachNotification(
  request: Request,
  env: Env
): Promise<Response> {
  const body = await request.json<{
    description: string;
    affected_count: number;
    risk_to_rights?: boolean;  // notify the Office
    high_risk?: boolean;       // notify affected data subjects
  }>();

  // Risk is assessed on the facts; affected_count alone creates no statutory presumption.
  const riskToRights = body.risk_to_rights === true;
  const highRisk = body.high_risk === true;

  const { meta } = await env.DB.prepare(
    `INSERT INTO pdpa_breach_log (description, affected_count, risk_to_rights, high_risk)
     VALUES (?, ?, ?, ?)`
  ).bind(body.description, body.affected_count, riskToRights ? 1 : 0, highRisk ? 1 : 0).run();

  const breachId = meta.last_row_id;

  if (riskToRights) {
    // s.37(4): notify the Office without delay and, where feasible, within 72 hours.
    // No mandated form or public API exists. Since 16 January 2025 the Office accepts
    // email to saraban@pdpc.or.th with a subject starting
    // "[Personal Data Breach Notification]" plus the controller name.
    // Where immediate notice is unavoidable, the Office Notification allows notification
    // within 15 days with the reason stated.
    const officeEmail = {
      to: 'saraban@pdpc.or.th',
      subject: '[Personal Data Breach Notification] example.com',
      body: {
        controller_name: 'example.com',
        dpo_contact: 'dpo@example.com',
        incident_date: new Date().toISOString(),
        incident_description: body.description,
        estimated_affected: body.affected_count,
        breach_id: breachId,
      },
    };

    // Operator hand-off: send this email (and keep proof of sending), then mark notified_pdpc.
    console.log('[PDPA] PDPC notification email queued:', JSON.stringify(officeEmail));
  }

  if (highRisk) {
    // Notify affected data subjects without delay; do not wait for the Office process.
    console.log(`[PDPA] High-risk breach ${breachId}: notify affected data subjects without delay`);
  }

  return new Response(
    JSON.stringify({
      breach_id: breachId,
      office_notification_required: riskToRights,
      data_subject_notification_required: highRisk,
      status: 'logged',
    }),
    { status: 202, headers: { 'Content-Type': 'application/json' } }
  );
}

// Scheduled Cron: alert on overdue requests and un-notified breaches
export async function scheduledPdpaAudit(env: Env): Promise<void> {
  const overdue = await env.DB.prepare(
    `SELECT id, subject_hash, request_type, received_at
     FROM pdpa_requests
     WHERE status = 'pending'
       AND deadline_at IS NOT NULL
       AND deadline_at < datetime('now')`
  ).all();

  for (const row of overdue.results as Array<Record<string, unknown>>) {
    console.error(
      `[PDPA] Overdue request ${row['id']} (type: ${row['request_type']}, ` +
      `received: ${row['received_at']})`
    );
  }

  // Flag breaches where the Office should have been notified within 72 h where feasible
  const unnotified = await env.DB.prepare(
    `SELECT id FROM pdpa_breach_log
     WHERE risk_to_rights = 1
       AND notified_pdpc = 0
       AND datetime(detected_at, '+72 hours') < datetime('now')`
  ).all();

  for (const row of unnotified.results as Array<Record<string, unknown>>) {
    console.error(`[PDPA] Breach ${row['id']} exceeds 72-hour PDPC notification window`);
  }
}
```

---

## Anti-patterns

- **Hardcoding or inventing a country whitelist** — no PDPC adequacy whitelist had been
  published as of 2026. Keep the KV list empty until the PDPC publishes one, and record for
  each transfer the s.28 exception or s.29 safeguard relied on.
- **Conflating PDPA withdrawal with GDPR right to erasure** — withdrawal of consent only stops
  future processing; it does not automatically trigger data deletion unless no other lawful
  basis applies.
- **Treating withdrawal as a request that can wait 30 days** — withdrawal takes effect at once
  and must be as easy as giving consent (s.19 ¶5). The 30-day period is the access deadline
  (s.30 ¶4), not a withdrawal window.
- **Inferring high risk solely from affected_count** — there is no 100-subject statutory
  presumption; assess the likelihood and severity of risk to data subjects. (The 100,000
  figure is the DPO large-scale threshold under the s.41(2) Notification B.E. 2566.)
- **Relying on a "Form DB1" or e-Saraban API** — neither exists. Use the email channel
  `saraban@pdpc.or.th` with the required subject format, and retain proof of sending.

---

## Gotchas

- **Cross-border routes**: no adequacy list as of 2026; the 25 December 2023 cross-border
  Notifications took effect on 24 March 2024. Standard contractual clauses may follow the
  ASEAN Model Contractual Clauses or EU GDPR SCCs with the required clauses; BCRs require
  Office certification (regulation published 17 February 2026).
- **PDPA exemptions (s.4)** cover household/personal matters, state security/public safety,
  mass media/arts/literature, Parliament, court legal proceedings and credit bureaus; under
  s.3 a sectoral law governs its own subject matter and the PDPA applies additionally in
  specified matters.
- **Breach notification details**: notify the Office without delay and where feasible within
  72 hours where the breach is likely to risk rights and freedoms; where immediate notice is
  unavoidable, notify within 15 days with the reason. High-risk breaches require notice to
  data subjects without delay. Email channel effective 16 January 2025; no public REST API.
- **Withdrawal is immediate**; access requests have a 30-day response period (s.30 ¶4),
  extendable by the Committee.
- D1 `datetime('now')` computes in UTC; ensure your front-end displays deadlines in Thailand Standard Time (UTC+7).

---

## Verification

```bash
# Apply schema
wrangler d1 execute pdpa-db --file=schema.sql

# Seed the adequacy list as empty (no PDPC adequacy whitelist published as of 2026)
wrangler kv key put --namespace-id=<KV_ID> 'pdpa:adequacy_list' '[]'

# Record consent
curl -X POST https://your-worker.dev/pdpa/consent \
  -H 'Content-Type: application/json' \
  -d '{"identifier":"user@example.com","purpose":"analytics","channel":"web"}'

# Withdraw consent (takes effect immediately)
curl -X POST https://your-worker.dev/pdpa/consent/withdraw \
  -H 'Content-Type: application/json' \
  -d '{"identifier":"user@example.com","purpose":"analytics"}'

# Check cross-border route to Japan (no adequacy listing; shows s.28/29 routes)
curl 'https://your-worker.dev/pdpa/transfer-check?country=JP'

# Log a breach likely to risk rights and high risk
curl -X POST https://your-worker.dev/pdpa/breach \
  -H 'Content-Type: application/json' \
  -d '{"description":"DB credentials exposed","affected_count":250,"risk_to_rights":true,"high_risk":true}'

# Verify breach log
wrangler d1 execute pdpa-db --command "SELECT * FROM pdpa_breach_log;"
```

---

## Related

- `brazil-lgpd-workers-d1-consent.md`
- `nigeria-ndpr-workers-d1.md`
- `workers-data-retention-policy-engine.md`
- `workers-privacy-by-design-data-minimisation.md`

---

## Sources

- Personal Data Protection Act B.E. 2562 (2019), English text (MDES): https://www.mdes.go.th/uploads/tinymce/source/%E0%B8%AA%E0%B8%84%E0%B8%AA/Personal%20Data%20Protection%20Act%202019.pdf
- MDES law page: https://www.mdes.go.th/law/detail/3577-Personal-Data-Protection-Act-B-E--2562--2019-
- Royal Gazette (Thai): https://www.ratchakitcha.soc.go.th/DATA/PDF/2562/A/069/T_0052.PDF
- PDPC — laws and regulations: https://www.pdpc.or.th/en/laws-regulations/
- PDPC — notifications: https://www.pdpc.or.th/en/category/notifications-of-the-pdpc/
- Tilleke & Gibbins — Thailand PDPC notification on data breaches: https://www.tilleke.com/insights/thailand-pdpc-notification-on-data-breaches/
- Rajah & Tann — BCR certification rules under Thailand's PDPA: https://www.rajahtannasia.com/viewpoints/regulatory-alert-new-rules-on-the-examination-and-certification-of-binding-corporate-rules-for-multinational-corporate-groups-under-thailands-personal-data-protection-act/
- Cloudflare KV documentation: https://developers.cloudflare.com/kv/
