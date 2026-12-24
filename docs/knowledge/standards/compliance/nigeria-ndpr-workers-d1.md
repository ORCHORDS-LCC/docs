# Nigeria NDPA 2023 / GAID 2025 Compliance in Cloudflare Workers: DPIA Records, Lawful-Basis Middleware, NDPC Breach Notification, and Annual Audit Cron

Date: 2026-08-24 / Author: example.com / Status: production

## Status correction

Earlier revisions of this card were written against the Nigeria Data Protection Regulation 2019
(NDPR) and named NITDA as the regulator, described consent as the default basis for all
collection, cited a 2,000-data-subject DPCO/audit threshold, and treated the NDPR as the operative
text over the Nigeria Data Protection Act 2023. Corrected on 2026-12-24: the Nigeria Data
Protection Act 2023 (NDPA, Act No. 37 of 2023, in force 12 June 2023) established the **Nigeria Data
Protection Commission (NDPC)** as the regulator (NDPA Part II, s.4); the NDPC's General Application
and Implementation Directive 2025 (GAID, issued 20 March 2025) provides that the Commission ceases
to apply the NDPR 2019 as a legal instrument (GAID Art. 1(3)). Consent is one of the six lawful
bases in NDPA s.25(1), not a universal precondition. The breach clock remains **72 hours** but runs
to the NDPC (NDPA s.40(2)), and the annual audit return obligation for data controllers and
processors of major importance is framed by the GAID (registration, compliance audit and, for the
upper tiers, filing Compliance Audit Returns by 31 March each year). The endpoints, table names and
sources were updated from the NDPR/NITDA wording to the NDPA/GAID/NDPC framework.

---

## Symptom / Use-case

You operate a digital service that processes personal data of Nigerian residents and must comply with
the Nigeria Data Protection Act 2023 (NDPA) and the NDPC's General Application and Implementation
Directive 2025 (GAID). You need to store Data Privacy Impact Assessment (DPIA) records in D1, enforce
a lawful-basis gate before collection in Workers, send a 72-hour breach notification to the NDPC,
and generate annual compliance audit data via a scheduled Cron.

---

## Context

The NDPA 2023 (Act No. 37 of 2023) established the **Nigeria Data Protection Commission (NDPC)**
(Part II, s.4) and applies to the processing of personal data of data subjects in Nigeria, including
by controllers and processors not established in Nigeria where they target or process data of
Nigerian data subjects. Instruments issued before the Act by NITDA (or the former Nigeria Data
Protection Bureau) continue in effect as if made by the Commission until repealed or replaced
(NDPA s.64(2)(f)); the GAID then states that, upon its issuance, the Commission ceases to apply the
NDPR 2019 as a legal instrument (GAID Art. 1(3)).

- **Lawful bases (NDPA s.25(1))**: consent; performance of a contract or pre-contractual steps;
  compliance with a legal obligation; protection of a vital interest; performance of a task in the
  public interest or exercise of official authority; or legitimate interests that do not override
  the data subject's fundamental rights, are not incompatible with the other bases and match the
  data subject's reasonable expectations (s.25(2)). The controller must inform the data subject of
  the specific lawful basis before collection (s.27(1)(b)).
- **Consent (NDPA s.26)**: the controller bears the burden of proving consent; silence or inactivity
  is not consent; pre-selected confirmations are not valid; the data subject must be told of the
  right to withdraw.
- **DPIAs (NDPA s.28)**: a data controller must carry out a data privacy impact assessment before
  processing where the processing may likely result in high risk to the rights and freedoms of a
  data subject by virtue of its nature, scope, context and purposes (s.28(1)); where the assessment
  still indicates high risk, the controller must consult the NDPC before processing (s.28(2)).
- **Data Protection Officer (NDPA s.32; GAID Arts. 11–14)**: a data controller of major importance
  must designate a DPO with expert knowledge; the DPO may be an employee or engaged by a service
  contract (s.32(2)). The GAID requires the DPO to be empowered with access to processing
  activities, resources and independence, and to submit an internal semi-annual data protection
  report to management (GAID Arts. 11–13).
- **Controllers and processors of major importance (NDPA ss.44–45; GAID Arts. 8–10)**: they must
  register with the NDPC within six months of the commencement of the Act or on becoming one, and
  notify significant changes within 60 days (s.44). The GAID classifies them into three tiers —
  Ordinary-High Level (OHL), Extra-High Level (EHL) and Ultra-High Level (UHL) — with thresholds set
  in the GAID Schedule 7 guidance notice. A controller or processor must conduct a compliance audit
  within 15 months of commencement of business and annually thereafter; UHL and EHL entities file
  **Compliance Audit Returns (CAR)** with the NDPC not later than **31 March** each year (GAID
  Art. 7(b)–(c), Art. 10; NDPC FAQs).
- **Breach notification (NDPA s.40)**: a data controller must notify the **NDPC within 72 hours** of
  becoming aware of a personal data breach likely to result in a risk to the rights and freedoms of
  individuals (s.40(2)); where the breach is likely to result in a high risk, it must communicate it
  to the data subject immediately in plain language (s.40(3)); breaches must be logged (s.40(8)).
- **Cross-border transfers (NDPA ss.41–43)**: permitted where the recipient is subject to a law,
  binding corporate rules, contractual clauses, code of conduct or certification mechanism
  affording an adequate level of protection (s.41(1)(a)), or one of the s.43 conditions applies;
  the basis and adequacy must be recorded (s.41(2)).
- **Penalties (NDPA ss.47, 49)**: the NDPC may order remedies, compensation, accounting for profits
  or a penalty of up to the greater of N10 000 000 and 2% of annual gross revenue in the preceding
  financial year for a controller or processor of major importance, and up to the greater of
  N2 000 000 and 2% of annual gross revenue for others (s.47(4)–(5)); failure to comply with an
  order is an offence carrying a fine or up to one year's imprisonment, or both (s.49).

---

## Section 1 — D1 Schema

```sql
-- ndpa_lawful_basis: recorded lawful basis per data subject and purpose
CREATE TABLE IF NOT EXISTS ndpa_lawful_basis (
  id              TEXT PRIMARY KEY DEFAULT (lower(hex(randomblob(16)))),
  subject_hash    TEXT NOT NULL,
  purpose         TEXT NOT NULL,
  lawful_basis    TEXT NOT NULL CHECK(lawful_basis IN
                    ('consent','contract','legal_obligation','vital_interest',
                     'public_interest','legitimate_interest')),
  data_categories TEXT NOT NULL,     -- JSON array: ['name','email','phone']
  granted_at      TEXT NOT NULL DEFAULT (datetime('now')),
  withdrawn_at    TEXT,
  ip_hash         TEXT,
  evidence_ref    TEXT               -- URL or ref to stored consent/assessment proof
);

CREATE INDEX IF NOT EXISTS idx_ndpa_lawful_basis_subject ON ndpa_lawful_basis(subject_hash);

-- ndpa_dpia: Data Privacy Impact Assessment records (NDPA s.28)
CREATE TABLE IF NOT EXISTS ndpa_dpia (
  id                TEXT PRIMARY KEY DEFAULT (lower(hex(randomblob(16)))),
  processing_name   TEXT NOT NULL,
  description       TEXT NOT NULL,
  risk_level        TEXT NOT NULL CHECK(risk_level IN ('low','medium','high')),
  mitigations       TEXT,            -- JSON array of mitigation measures
  dpo_approved_by   TEXT,
  approved_at       TEXT,
  review_due_at     TEXT,
  created_at        TEXT NOT NULL DEFAULT (datetime('now'))
);

-- ndpa_processing_activities: records of processing and annual audit source of truth
CREATE TABLE IF NOT EXISTS ndpa_processing_activities (
  id                TEXT PRIMARY KEY DEFAULT (lower(hex(randomblob(16)))),
  activity_name     TEXT NOT NULL,
  purpose           TEXT NOT NULL,
  lawful_basis      TEXT NOT NULL,
  data_categories   TEXT NOT NULL,   -- JSON array
  recipients        TEXT,            -- JSON array of recipient categories
  retention_period  TEXT,
  cross_border      INTEGER NOT NULL DEFAULT 0,
  transfer_mechanism TEXT,           -- NDPA s.41(1)(a) mechanism or s.43 condition
  recorded_at       TEXT NOT NULL DEFAULT (datetime('now'))
);

-- ndpa_breach_log: breach records for NDPC notification (72 hours, NDPA s.40(2))
CREATE TABLE IF NOT EXISTS ndpa_breach_log (
  id              TEXT PRIMARY KEY DEFAULT (lower(hex(randomblob(16)))),
  detected_at     TEXT NOT NULL DEFAULT (datetime('now')),
  description     TEXT NOT NULL,
  affected_count  INTEGER NOT NULL DEFAULT 0,
  risk_likely     INTEGER NOT NULL DEFAULT 0,  -- likely to result in a risk to rights/freedoms
  notified_ndpc   INTEGER NOT NULL DEFAULT 0,
  notified_at     TEXT,
  dpco_ref        TEXT
);

-- ndpa_annual_audit_log: output of each Cron audit run
CREATE TABLE IF NOT EXISTS ndpa_annual_audit_log (
  id              TEXT PRIMARY KEY DEFAULT (lower(hex(randomblob(16)))),
  audit_year      INTEGER NOT NULL,
  generated_at    TEXT NOT NULL DEFAULT (datetime('now')),
  total_consents  INTEGER,
  total_dpia      INTEGER,
  total_breaches  INTEGER,
  report_json     TEXT               -- full JSON report blob
);
```

---

## Section 2 — Worker Lawful-Basis Middleware

```typescript
import { Hono, MiddlewareHandler } from 'hono';
import { createHash } from 'node:crypto';

export interface Env {
  DB: D1Database;
}

function sha256(value: string): string {
  return createHash('sha256').update(value).digest('hex');
}

// Paths that must have a recorded lawful basis before data is collected
const LAWFUL_BASIS_REQUIRED_PATHS = [
  '/api/profile',
  '/api/newsletter',
  '/api/survey',
];

/**
 * ndpaLawfulBasisGate: blocks requests from subjects for whom no lawful basis
 * under NDPA s.25(1) has been recorded for the endpoint's stated purpose.
 * Consent is one basis among six — do not assume every subject must consent.
 */
export const ndpaLawfulBasisGate: MiddlewareHandler<{ Bindings: Env }> = async (
  c,
  next
) => {
  const path = new URL(c.req.url).pathname;
  const requiresBasis = LAWFUL_BASIS_REQUIRED_PATHS.some((p) =>
    path.startsWith(p)
  );

  if (!requiresBasis) return next();

  const identifier =
    c.req.header('X-Subject-ID') ??
    c.req.header('CF-Connecting-IP') ??
    'anonymous';

  const subjectHash = sha256(identifier);

  const record = await c.env.DB.prepare(
    `SELECT id FROM ndpa_lawful_basis
     WHERE subject_hash = ?
       AND purpose = ?
       AND withdrawn_at IS NULL
     LIMIT 1`
  ).bind(subjectHash, path).first();

  if (!record) {
    return c.json(
      {
        error: 'Lawful basis required',
        message:
          'NDPA s.25(1): personal data may not be processed without a lawful basis. ' +
          'Record consent or another s.25(1) basis at /ndpa/consent before accessing this endpoint.',
      },
      403
    );
  }

  return next();
};

const app = new Hono<{ Bindings: Env }>();
app.use('*', ndpaLawfulBasisGate);

// POST /ndpa/consent — record a lawful basis before data collection
app.post('/ndpa/consent', async (c) => {
  const body = await c.req.json<{
    identifier: string;
    purpose: string;
    lawful_basis: string;
    data_categories: string[];
    evidence_ref?: string;
  }>();

  const subjectHash = sha256(body.identifier);
  const ipHash = sha256(c.req.header('CF-Connecting-IP') ?? 'unknown');

  await c.env.DB.prepare(
    `INSERT INTO ndpa_lawful_basis
       (subject_hash, purpose, lawful_basis, data_categories, ip_hash, evidence_ref)
     VALUES (?, ?, ?, ?, ?, ?)`
  ).bind(
    subjectHash,
    body.purpose,
    body.lawful_basis,
    JSON.stringify(body.data_categories),
    ipHash,
    body.evidence_ref ?? null
  ).run();

  return c.json({ status: 'lawful_basis_recorded' }, 201);
});

// POST /ndpa/dpia — record a Data Privacy Impact Assessment
app.post('/ndpa/dpia', async (c) => {
  const body = await c.req.json<{
    processing_name: string;
    description: string;
    risk_level: 'low' | 'medium' | 'high';
    mitigations: string[];
    dpo_approved_by: string;
  }>();

  const reviewDue = new Date();
  reviewDue.setFullYear(reviewDue.getFullYear() + 1);

  await c.env.DB.prepare(
    `INSERT INTO ndpa_dpia
       (processing_name, description, risk_level, mitigations, dpo_approved_by,
        approved_at, review_due_at)
     VALUES (?, ?, ?, ?, ?, datetime('now'), ?)`
  ).bind(
    body.processing_name,
    body.description,
    body.risk_level,
    JSON.stringify(body.mitigations),
    body.dpo_approved_by,
    reviewDue.toISOString()
  ).run();

  return c.json({ status: 'dpia_recorded' }, 201);
});

export default app;
```

---

## Section 3 — NDPC Breach Notification and Annual Audit Cron

```typescript
import type { Env } from './types';

// POST /ndpa/breach — log a breach and trigger the NDPC notification stub
export async function handleNdpaBreach(
  request: Request,
  env: Env
): Promise<Response> {
  const body = await request.json<{
    description: string;
    affected_count: number;
    risk_likely: boolean;   // likely to result in a risk to rights and freedoms (NDPA s.40(2))
    dpco_ref: string;
  }>();

  const { meta } = await env.DB.prepare(
    `INSERT INTO ndpa_breach_log (description, affected_count, risk_likely, dpco_ref)
     VALUES (?, ?, ?, ?)`
  ).bind(
    body.description,
    body.affected_count,
    body.risk_likely ? 1 : 0,
    body.dpco_ref
  ).run();

  const breachId = meta.last_row_id;

  // NDPC notification stub (72 hours from awareness, NDPA s.40(2));
  // replace with an operator workflow that files through the NDPC channel.
  if (body.risk_likely) {
    const ndpcPayload = {
      organisation: 'example.com',
      dpco_ref: body.dpco_ref,
      breach_id: breachId,
      detected_at: new Date().toISOString(),
      affected_count: body.affected_count,
      description: body.description,
      contact_email: 'dpo@example.com',
    };

    console.log('[NDPA] NDPC notification payload:', JSON.stringify(ndpcPayload));

    await env.DB.prepare(
      `UPDATE ndpa_breach_log
       SET notified_ndpc = 1, notified_at = datetime('now')
       WHERE id = ?`
    ).bind(breachId).run();
  }

  return new Response(
    JSON.stringify({ breach_id: breachId, notified_ndpc: body.risk_likely }),
    { status: 202, headers: { 'Content-Type': 'application/json' } }
  );
}

// Scheduled Cron: annual audit report (run on 1 Jan each year)
export async function scheduledNdpaAnnualAudit(
  event: ScheduledEvent,
  env: Env
): Promise<void> {
  const year = new Date(event.scheduledTime).getUTCFullYear() - 1; // audit previous year
  const start = `${year}-01-01`;
  const end = `${year}-12-31`;

  const [consents, dpias, breaches, activities] = await Promise.all([
    env.DB.prepare(
      `SELECT COUNT(*) as count FROM ndpa_lawful_basis
       WHERE granted_at BETWEEN ? AND ?`
    ).bind(start, end).first<{ count: number }>(),
    env.DB.prepare(
      `SELECT COUNT(*) as count FROM ndpa_dpia
       WHERE created_at BETWEEN ? AND ?`
    ).bind(start, end).first<{ count: number }>(),
    env.DB.prepare(
      `SELECT COUNT(*) as count FROM ndpa_breach_log
       WHERE detected_at BETWEEN ? AND ?`
    ).bind(start, end).first<{ count: number }>(),
    env.DB.prepare(
      `SELECT activity_name, purpose, lawful_basis, data_categories, cross_border, transfer_mechanism
       FROM ndpa_processing_activities
       WHERE recorded_at BETWEEN ? AND ?`
    ).bind(start, end).all(),
  ]);

  const report = {
    audit_year: year,
    generated_at: new Date().toISOString(),
    total_consents: consents?.count ?? 0,
    total_dpia: dpias?.count ?? 0,
    total_breaches: breaches?.count ?? 0,
    processing_activities: activities.results,
  };

  await env.DB.prepare(
    `INSERT INTO ndpa_annual_audit_log
       (audit_year, total_consents, total_dpia, total_breaches, report_json)
     VALUES (?, ?, ?, ?, ?)`
  ).bind(
    year,
    report.total_consents,
    report.total_dpia,
    report.total_breaches,
    JSON.stringify(report)
  ).run();

  console.log(`[NDPA] Annual audit for ${year} completed:`, JSON.stringify(report));
}

// wrangler.toml excerpt:
// [[d1_databases]]
// binding = "DB"
// database_name = "ndpa-db"
// database_id = "<your-d1-id>"
//
// [triggers]
// crons = ["0 0 1 1 *"]  # 00:00 UTC on 1 January
```

---

## Anti-patterns

- **Running the lawful-basis gate only on POST requests** — Data collection can happen via GET query parameters (analytics, search logs); apply the gate to all methods that log or persist subject data.
- **Assuming consent is the only lawful basis** — NDPA s.25(1) provides six bases; forcing consent where a contract, legal obligation or legitimate interest applies is both unnecessary and, where consent is bundled with a service, may be invalid (s.26(2)).
- **Recording DPIAs only at project start** — DPIAs must be reviewed when processing changes; store `review_due_at` and alert when it passes.
- **Treating NDPC notification as optional for small breaches** — NDPA s.40(2) sets no minimum affected-subject threshold; notify when the breach is likely to result in a risk to rights and freedoms.
- **Storing the full audit report only in memory** — Use `ndpa_annual_audit_log` to persist the report so it survives Worker restarts and can feed the Compliance Audit Return.

---

## Gotchas

- **The NDPR 2019 is no longer applied** — the NDPC's GAID 2025 states that, upon its issuance, the Commission ceases to apply the NDPR 2019 as a legal instrument (GAID Art. 1(3)); cite the NDPA 2023 and the GAID, not NDPR article numbers.
- The NDPC does not publish a public breach notification API; the stub must trigger an operator workflow (email, ticketing system) that results in a submission through the NDPC channel.
- Data controllers and processors of major importance must register (NDPA s.44) and, under the GAID, conduct a compliance audit within 15 months of commencement of business and then annually; UHL and EHL entities file Compliance Audit Returns with the NDPC not later than 31 March each year (GAID Art. 7(c), Art. 10). A licensed data protection compliance organisation (DPCO) can be engaged to conduct the audit; store its reference in your records.
- The GAID tier thresholds (OHL / EHL / UHL) are set in the GAID Schedule 7 guidance notice; check the current notice before classifying the organisation.
- `datetime('now')` in D1 returns UTC; when generating human-readable reports for Nigerian stakeholders, convert to WAT (UTC+1).

---

## Verification

```bash
# Apply schema
wrangler d1 execute ndpa-db --file=schema.sql

# Record a lawful basis
curl -X POST https://your-worker.dev/ndpa/consent \
  -H 'Content-Type: application/json' \
  -d '{"identifier":"user@example.com","purpose":"/api/newsletter",\
       "lawful_basis":"consent","data_categories":["email","name"]}'

# Attempt access without a recorded basis (should return 403)
curl https://your-worker.dev/api/newsletter

# Record a DPIA
curl -X POST https://your-worker.dev/ndpa/dpia \
  -H 'Content-Type: application/json' \
  -d '{"processing_name":"Email marketing","description":"Newsletter sends",\
       "risk_level":"medium","mitigations":["Encryption at rest"],\
       "dpo_approved_by":"Jane DPO"}'

# Log a breach
curl -X POST https://your-worker.dev/ndpa/breach \
  -H 'Content-Type: application/json' \
  -d '{"description":"Customer list exported","affected_count":1500,\
       "risk_likely":true,"dpco_ref":"DPCO-NG-0042"}'

# Trigger annual audit manually
wrangler d1 execute ndpa-db \
  --command "SELECT * FROM ndpa_annual_audit_log ORDER BY generated_at DESC LIMIT 1;"
```

---

## Related

- `brazil-lgpd-workers-d1-consent.md`
- `thailand-pdpa-workers-d1.md`
- `workers-data-retention-policy-engine.md`
- `workers-privacy-by-design-data-minimisation.md`

---

## Sources

- Nigeria Data Protection Act 2023 (Act No. 37 of 2023, Official Gazette No. 119 of 1 July 2023) — gazette copy: https://ncc.gov.ng/media/1084/view
- Nigeria Data Protection Commission — https://ndpc.gov.ng/
- NDPC, General Application and Implementation Directive 2025 (GAID, NDPC/NDP ACT-GAID/01/2025) — https://www.ndpc.gov.ng/wp-content/uploads/2025/03/NDP-ACT-GAID-2025-MARCH-20TH.pdf
- NDPC FAQs (annual compliance audit returns due 31 March) — https://ndpc.gov.ng/faqs/
- Cloudflare Workers Cron Triggers — https://developers.cloudflare.com/workers/configuration/cron-triggers/
