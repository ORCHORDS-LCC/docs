# Ecuador Organic Law on Personal Data Protection (LOPDP) — Cloudflare Workers + D1 Compliance

Date: 2026-08-23 / Author: example.com / Status: production

---

## Status correction

Corrected on 2026-12-25 against the Ley Orgánica de Protección de Datos Personales (R.O. Suplemento 459, 26 May 2021), as amended by the law published in R.O. 290-5S of 22 May 2026, the Reglamento General (Decreto Ejecutivo 904, R.O. Tercer Suplemento 435, 13 November 2023) and SPDP guidance.

Earlier revisions said the LOPDP had been enforceable only since May 2023, cited Art. 17 for legal bases, Art. 20 for consent, Arts. 53–72 for rights, Art. 43 for the DPO, Art. 41 for the DPIA, Art. 44 for breach notification with 15 business days, Art. 49 for transfers with a provisional adequacy set, quoted 2% and 4% turnover fines for serious and very serious violations, cited Art. 71 for automated decisions, and cited Decreto Ejecutivo 8 of 2022 as the Reglamento. Corrected positions:

- The LOPDP was published on **26 May 2021** and entered into force from publication; the transitional rules gave a two-year adaptation period ending 26 May 2023. The Reglamento is **Decreto Ejecutivo 904** (R.O. Tercer Suplemento 435, 13 November 2023), and Art. 43 was reformed by the law published in R.O. 290-5S of 22 May 2026.
- **Legal bases (Art. 7)**: consent (1); compliance with a legal obligation (2); judicial order (3); public-interest mission or public powers (4); pre-contract or contract (5); vital interests (6); data in public-access databases (7); legitimate interest of the controller or a third party that does not override the data subject's fundamental rights (8). **Consent (Art. 8)** must be free, specific, informed and unequivocal; sensitive data (Art. 26) requires explicit consent.
- **Rights (Arts. 12–22)**: access (Art. 13), rectification and update (Art. 14), elimination (Art. 15), opposition (Art. 16), portability (Art. 17), suspension (Art. 19), not to be subject to solely automated decisions (Art. 20), and children's rights (Art. 21). **Art. 62** sets the response windows: **15 days** for access, rectification, elimination and opposition; **10 days** for portability, suspension, withdrawal of consent and automated decisions. There was no "SPDP guidance" 15-business-day window.
- **DPO (Arts. 48–50)**: mandatory for the public sector, for processing that requires permanent and systematic control by volume, nature, scope or purpose, for large-scale special categories of data, and in the other cases defined by the Authority. **Art. 51** requires the controller to report and keep updated its processing information in the National Registry; there is no DPO registration with SPDP.
- **DPIA (Art. 42)**: Art. 41 is the security-measures rule. The DPIA is mandatory for systematic and exhaustive automated profiling with legal-effects decisions (a), large-scale special-category or criminal-data processing (b), systematic large-scale public-area monitoring (c), or when the Authority requires it. The `10,000`-user threshold and "new technology" trigger were invented.
- **Breach notification (Art. 43, reformed 22 May 2026)**: notify the Authority, the telecom regulator (ARCOTEL) and the CSIRT as soon as possible and **no later than 5 days** after becoming aware, unless unlikely to pose a risk; late notice must state reasons; the processor must notify the controller within **2 days**. **Art. 46**: notify the data subject **within 3 days** of knowing of the risk when the breach poses a risk to fundamental rights and freedoms, with the listed exceptions and public communication where individual notice is disproportionate. There is no Art. 44 15-business-day rule.
- **Cross-border transfers (Arts. 55–61)**: Art. 56 allows transfers to countries or organisations with an adequate level under the Reglamento's criteria; Art. 59 requires Authority authorisation for transfers not covered by the preceding articles; Art. 60 lists exceptional cases (including explicit consent after being informed of the risks). No provisional adequacy list exists, and the hardcoded set is removed.
- **Fines (Arts. 71–72)**: leves **0.1%–0.7%** of turnover for private entities and public enterprises (1–10 SBU for public servants); graves **0.7%–1%** of turnover (10–20 SBU for public servants). There are no 2% or 4% tiers.
- **Automated decisions** are Art. 20, not Art. 71. The `example project` placeholders are replaced with `Example`, `example-db` and `c.env.DB`.

---

## Symptom / Use-case

Example serves users in Ecuador. The Ley Orgánica de Protección de Datos Personales (LOPDP), published 26 May 2021, entered into force from publication with a two-year adaptation period ending 26 May 2023; its Reglamento General (Decreto Ejecutivo 904, 13 November 2023) and the 22 May 2026 reform to Art. 43 complete the framework. The supervisory authority is the Superintendencia de Protección de Datos Personales (SPDP). Fines are **0.1%–0.7%** of turnover for leves and **0.7%–1%** for graves, with SBU ranges for public servants.

---

## Context

Key LOPDP pillars for an anonymous social platform:

- **Legal bases** (Art. 7): consent, legal obligation, judicial order, public-interest mission or public powers, contract or pre-contract, vital interests, public-access databases, and legitimate interest not overriding fundamental rights.
- **Consent** (Art. 8): free, specific, informed and unequivocal; revocable.
- **Sensitive data** (Art. 26): health, genetic and biometric data, ethnic or racial origin, political opinions, religious or philosophical beliefs, union membership, sexual life or orientation, and judicial background — prohibited unless an exception applies, including explicit consent.
- **Data subject rights** (Arts. 12–22): access (13), rectification and update (14), elimination (15), opposition (16), portability (17), suspension (19), automated decisions (20), children's rights (21). Response windows under Art. 62: 15 days for access, rectification, elimination and opposition; 10 days for portability, suspension, withdrawal of consent and automated decisions.
- **DPO** (Arts. 48–50): mandatory for the public sector, permanent and systematic control, large-scale special categories, and other Authority-defined cases.
- **National Registry** (Art. 51): the controller reports and keeps updated its processing information to the Authority.
- **DPIA** (Art. 42): required before systematic and exhaustive automated profiling with legal-effects decisions, large-scale special-category or criminal-data processing, systematic large-scale public-area monitoring, or when the Authority requires it.
- **Breach notification** (Art. 43): notify the Authority, ARCOTEL and the CSIRT no later than **5 days** after becoming aware (processor to controller within **2 days**); notify affected data subjects within **3 days** where the breach poses a risk to fundamental rights and freedoms (Art. 46).
- **Cross-border transfers** (Arts. 55–61): adequacy under the Reglamento (Art. 56), adequate guarantees, Authority authorisation (Art. 59), or an Art. 60 exception.

---

## 1 — Lawful Basis Ledger (D1 Schema)

```typescript
// schema/ec-lawful-basis.sql
// Run via: wrangler d1 execute example-db --file=schema/ec-lawful-basis.sql

CREATE TABLE IF NOT EXISTS ec_processing_records (
  id           TEXT PRIMARY KEY,
  account_id   TEXT NOT NULL,
  purpose      TEXT NOT NULL,
  legal_basis  TEXT NOT NULL CHECK (legal_basis IN (
    'consent','legal_obligation','judicial_order','public_mission',
    'contract','vital_interests','public_database','legitimate_interest'
  )),
  consent_ts   INTEGER,
  withdrawn_ts INTEGER,
  created_at   INTEGER NOT NULL DEFAULT (unixepoch())
);

CREATE INDEX IF NOT EXISTS idx_ec_pr_account ON ec_processing_records(account_id);

CREATE TABLE IF NOT EXISTS ec_consent_evidence (
  record_id   TEXT PRIMARY KEY,
  text_hash   TEXT NOT NULL,
  ip_country  TEXT,
  is_sensitive INTEGER NOT NULL DEFAULT 0
);

CREATE TABLE IF NOT EXISTS ec_dsr_requests (
  id           TEXT PRIMARY KEY,
  account_id   TEXT NOT NULL,
  right_type   TEXT NOT NULL,
  requested_at INTEGER NOT NULL DEFAULT (unixepoch()),
  -- Art. 62: 15 days access/rectification/elimination/opposition; 10 days portability/suspension/withdrawal/automated decisions
  deadline_at  INTEGER NOT NULL,
  status       TEXT NOT NULL DEFAULT 'pending',
  completed_at INTEGER
);

CREATE TABLE IF NOT EXISTS ec_breach_log (
  incident_id      TEXT PRIMARY KEY,
  detected_at      INTEGER NOT NULL,
  notify_deadline  INTEGER NOT NULL,  -- Art. 43: 5 days
  subject_deadline INTEGER,           -- Art. 46: 3 days when risk exists
  risk_level       TEXT NOT NULL,
  status           TEXT NOT NULL DEFAULT 'queued',
  reported_at      INTEGER,
  authority_ref    TEXT,
  late_reason      TEXT,
  subject_notified_at INTEGER
);

CREATE TABLE IF NOT EXISTS ec_dpia_log (
  id            INTEGER PRIMARY KEY AUTOINCREMENT,
  activity_name TEXT NOT NULL,
  dpia_required INTEGER NOT NULL,
  rationale     TEXT NOT NULL,
  assessed_at   INTEGER NOT NULL
);

CREATE TABLE IF NOT EXISTS ec_transfer_log (
  id          INTEGER PRIMARY KEY AUTOINCREMENT,
  account_id  TEXT NOT NULL,
  destination TEXT NOT NULL,
  basis       TEXT NOT NULL,
  evidence    TEXT NOT NULL,
  ts          INTEGER NOT NULL
);
```

```typescript
// src/ec/lawful-basis.ts
import type { D1Database } from '@cloudflare/workers-types';

// Art. 62: rights are answered in calendar days ("días").
const EC_RESPONSE_DAYS: Record<string, number> = {
  ec_access: 15,              // Art. 13
  ec_rectification: 15,       // Art. 14
  ec_deletion: 15,            // Art. 15
  ec_opposition: 15,          // Art. 16
  ec_portability: 10,         // Art. 17
  ec_suspension: 10,          // Art. 19
  ec_revocation: 10,          // consent withdrawal
  ec_automated_decision: 10,  // Art. 20
};

export async function createDSRRequest(
  db: D1Database,
  accountId: string,
  rightType: string,
): Promise<string> {
  const id = crypto.randomUUID();
  const now = Math.floor(Date.now() / 1000);
  const days = EC_RESPONSE_DAYS[rightType] ?? 15;
  await db.prepare(
    `INSERT INTO ec_dsr_requests (id, account_id, right_type, requested_at, deadline_at)
     VALUES (?, ?, ?, ?, ?)`,
  ).bind(id, accountId, rightType, now, now + days * 86_400).run();
  return id;
}
```

---

## 2 — Consent Collection (Arts. 8 and 26)

```typescript
// src/ec/consent.ts
// LOPDP Art. 8: consent must be free, specific, informed, unequivocal and revocable.
// Sensitive data (Art. 26) additionally requires EXPLICIT consent.

export interface LOPDPConsentPayload {
  accountId: string;
  purpose: string;
  isSensitive: boolean;
  consentText: string;    // Exact text shown to the user
  ipCountry: string;
}

export async function captureConsent(
  db: D1Database,
  payload: LOPDPConsentPayload,
): Promise<void> {
  if (payload.isSensitive && !payload.consentText.includes('EXPLICIT')) {
    // Guard: sensitive consent flows must include explicit affirmation wording
    throw new Error('LOPDP Art. 26: sensitive data requires explicit consent notice text.');
  }

  const id = crypto.randomUUID();
  const textHash = await sha256(payload.consentText);
  await db.prepare(
    `INSERT INTO ec_processing_records
     (id, account_id, purpose, legal_basis, consent_ts)
     VALUES (?, ?, ?, 'consent', ?)`,
  ).bind(id, payload.accountId, payload.purpose, Math.floor(Date.now() / 1000)).run();

  await db.prepare(
    `INSERT INTO ec_consent_evidence (record_id, text_hash, ip_country, is_sensitive)
     VALUES (?, ?, ?, ?)`,
  ).bind(id, textHash, payload.ipCountry, payload.isSensitive ? 1 : 0).run();
}

async function sha256(input: string): Promise<string> {
  const buf = await crypto.subtle.digest('SHA-256', new TextEncoder().encode(input));
  return Array.from(new Uint8Array(buf)).map((b) => b.toString(16).padStart(2, '0')).join('');
}
```

---

## 3 — Data Subject Rights Router (Arts. 12–22)

```typescript
// src/ec/dsr-router.ts
import { Hono } from 'hono';
import type { Env } from '../types';

const ecDsr = new Hono<{ Bindings: Env }>();

// Art. 13 — Right of Access
ecDsr.get('/ec/dsr/access', async (c) => {
  const accountId = c.req.header('X-Account-Id') ?? '';
  const requestId = await createDSRRequest(c.env.DB, accountId, 'ec_access');

  const [profile, posts, records] = await Promise.all([
    c.env.DB.prepare(`SELECT pseudonym, email_hash, created_at FROM accounts WHERE id = ?`)
      .bind(accountId).first(),
    c.env.DB.prepare(`SELECT post_id, body_hash, created_at FROM posts WHERE account_id = ?`)
      .bind(accountId).all(),
    c.env.DB.prepare(
      `SELECT purpose, legal_basis, consent_ts FROM ec_processing_records WHERE account_id = ?`,
    ).bind(accountId).all(),
  ]);

  await c.env.DB.prepare(
    `UPDATE ec_dsr_requests SET status='completed', completed_at=? WHERE id=?`,
  ).bind(Math.floor(Date.now() / 1000), requestId).run();

  return c.json({ profile, posts: posts.results, processing: records.results });
});

// Art. 15 — Right to Deletion (Elimination)
ecDsr.delete('/ec/dsr/delete', async (c) => {
  const accountId = c.req.header('X-Account-Id') ?? '';
  const requestId = await createDSRRequest(c.env.DB, accountId, 'ec_deletion');

  const hold = await c.env.DB.prepare(
    `SELECT id FROM legal_holds WHERE account_id = ? LIMIT 1`,
  ).bind(accountId).first();

  if (hold) {
    await c.env.DB.prepare(
      `UPDATE ec_dsr_requests SET status='refused', completed_at=? WHERE id=?`,
    ).bind(Math.floor(Date.now() / 1000), requestId).run();
    return c.json({ deleted: false, reason: 'legal_hold_active' }, 409);
  }

  await c.env.DB.batch([
    c.env.DB.prepare(`DELETE FROM posts WHERE account_id=?`).bind(accountId),
    c.env.DB.prepare(`DELETE FROM ec_processing_records WHERE account_id=?`).bind(accountId),
    c.env.DB.prepare(`DELETE FROM accounts WHERE id=?`).bind(accountId),
    c.env.DB.prepare(
      `UPDATE ec_dsr_requests SET status='completed', completed_at=? WHERE id=?`,
    ).bind(Math.floor(Date.now() / 1000), requestId),
  ]);
  return c.json({ deleted: true });
});

// Art. 17 — Right to Portability (10 days under Art. 62)
ecDsr.get('/ec/dsr/portability', async (c) => {
  const accountId = c.req.header('X-Account-Id') ?? '';
  const requestId = await createDSRRequest(c.env.DB, accountId, 'ec_portability');

  const [profile, posts] = await Promise.all([
    c.env.DB.prepare(`SELECT pseudonym, email_hash, created_at FROM accounts WHERE id=?`)
      .bind(accountId).first(),
    c.env.DB.prepare(`SELECT * FROM posts WHERE account_id=?`).bind(accountId).all(),
  ]);

  await c.env.DB.prepare(
    `UPDATE ec_dsr_requests SET status='completed', completed_at=? WHERE id=?`,
  ).bind(Math.floor(Date.now() / 1000), requestId).run();

  return c.json({
    format: 'JSON',
    law: 'Ecuador LOPDP Art. 17',
    profile,
    posts: posts.results,
  });
});

export default ecDsr;
```

---

## 4 — Breach Notification (Art. 43 — 5 Days; Art. 46 — 3 Days)

Art. 43 (as reformed on 22 May 2026) requires the controller to notify the Autoridad de Protección de Datos Personales, ARCOTEL and the corresponding CSIRT as soon as possible and no later than **5 days** after becoming aware, unless the breach is unlikely to pose a risk to rights and freedoms. The processor must notify the controller as soon as possible and within **2 days**. Art. 46 requires notifying the data subject within **3 days** of knowing of the risk where the breach risks fundamental rights and freedoms.

```typescript
// src/ec/breach-notify.ts

export interface LOPDPBreachEvent {
  incident_id: string;
  detected_at: number;          // Unix epoch
  data_categories: string[];
  estimated_affected_ec: number; // Ecuador users
  description: string;
  risk_level: 'low' | 'medium' | 'high';
}

const DAY_S = 86_400;
const AUTHORITY_WINDOW_S = 5 * DAY_S; // Art. 43 (reformed 22 May 2026)
const SUBJECT_WINDOW_S = 3 * DAY_S;   // Art. 46, where the breach poses a risk

export async function handleBreach(
  env: { DB: D1Database; BREACH_QUEUE: Queue<LOPDPBreachEvent> },
  event: LOPDPBreachEvent,
): Promise<void> {
  const notifyDeadline = event.detected_at + AUTHORITY_WINDOW_S;
  const subjectDeadline =
    event.risk_level === 'low' ? null : event.detected_at + SUBJECT_WINDOW_S;

  await env.DB.prepare(
    `INSERT INTO ec_breach_log
     (incident_id, detected_at, notify_deadline, subject_deadline, risk_level, status)
     VALUES (?, ?, ?, ?, ?, 'queued')`,
  ).bind(
    event.incident_id,
    event.detected_at,
    notifyDeadline,
    subjectDeadline,
    event.risk_level,
  ).run();

  // Art. 43: authority notice unless the breach is unlikely to pose a risk.
  // Art. 46: subject notice when the breach risks fundamental rights and freedoms.
  if (event.risk_level !== 'low') {
    await env.BREACH_QUEUE.send(event);
  }
}

export function buildSPDPNotificationPayload(event: LOPDPBreachEvent): Record<string, unknown> {
  return {
    controller: 'Example Platform',
    law_article: 'Ecuador LOPDP Art. 43',
    incident_id: event.incident_id,
    detected_at: new Date(event.detected_at * 1000).toISOString(),
    categories: event.data_categories,
    affected_ec_users: event.estimated_affected_ec,
    description: event.description,
    risk_level: event.risk_level,
    dpo_contact: 'dpo@example.com',
    spdp_portal: 'https://www.spdp.gob.ec/',
  };
}

export async function recordAuthoritySubmission(
  env: { DB: D1Database; BREACH_KV: KVNamespace },
  incidentId: string,
  reference: string,
  lateReason?: string,
): Promise<void> {
  // Art. 43: if the notice is not made within 5 days, it must state the reasons for the delay.
  await env.DB.prepare(
    `UPDATE ec_breach_log
        SET reported_at = ?, authority_ref = ?, late_reason = ?, status = 'reported'
      WHERE incident_id = ?`,
  ).bind(Date.now(), reference, lateReason ?? null, incidentId).run();

  await env.BREACH_KV.put(`ec_breach:${incidentId}`, reference, { expirationTtl: 30 * DAY_S });
}

export async function recordSubjectNotification(
  env: { DB: D1Database },
  incidentId: string,
): Promise<void> {
  await env.DB.prepare(
    `UPDATE ec_breach_log SET subject_notified_at = ? WHERE incident_id = ?`,
  ).bind(Date.now(), incidentId).run();
}
```

---

## 5 — DPIA Trigger Assessment (Art. 42)

```typescript
// src/ec/dpia.ts
// LOPDP Art. 42: the DPIA is required when processing is likely to result in a high risk,
// or when the Authority requires it, and is mandatory in these cases:
// (a) systematic and exhaustive evaluation of personal aspects based on automated
//     processing or profiling, with decisions producing legal effects;
// (b) large-scale processing of special categories of data or criminal-offence data;
// (c) systematic large-scale monitoring of a publicly accessible area.
// The DPIA must be completed before processing begins.

export interface ProcessingActivity {
  name: string;
  systematicAutomatedProfiling: boolean;
  producesLegalEffects: boolean;
  largeScaleSpecialCategoriesOrCriminalData: boolean;
  systematicLargeScalePublicMonitoring: boolean;
  likelyHighRisk: boolean;
  authorityRequired: boolean;
}

export function dpiaRequired(activity: ProcessingActivity): boolean {
  if (activity.authorityRequired) return true;
  if (activity.likelyHighRisk) return true;
  if (activity.systematicAutomatedProfiling && activity.producesLegalEffects) return true;
  if (activity.largeScaleSpecialCategoriesOrCriminalData) return true;
  if (activity.systematicLargeScalePublicMonitoring) return true;
  return false;
}

export async function logDPIADecision(
  db: D1Database,
  activity: ProcessingActivity,
  required: boolean,
  rationale: string,
): Promise<void> {
  await db.prepare(
    `INSERT INTO ec_dpia_log (activity_name, dpia_required, rationale, assessed_at)
     VALUES (?, ?, ?, ?)`,
  ).bind(activity.name, required ? 1 : 0, rationale, Math.floor(Date.now() / 1000)).run();
}
```

---

## 6 — Cross-Border Transfer Guard (Arts. 55–61)

There is no published adequacy list or SPDP-approved SCC template to hardcode. Transfers require a documented basis: an adequacy decision under Art. 56 (per the Reglamento's criteria), adequate guarantees, Authority authorisation under Art. 59, or one of the Art. 60 exceptional cases (including explicit consent after informing the data subject of the risks).

```typescript
// src/ec/transfer-guard.ts
export type LOPDPTransferBasis =
  | 'adequacy'               // Art. 56
  | 'adequate_guarantees'    // contractual or other guarantees under the Reglamento
  | 'authority_authorization' // Art. 59
  | 'explicit_consent'       // Art. 60 exception, after informing of risks
  | 'contract'
  | 'public_interest'
  | 'judicial_cooperation'
  | 'banking_stock'
  | 'legal_claim'
  | 'vital_interests';

export function assertTransferLawful(
  destinationIso: string,
  basis: LOPDPTransferBasis | null,
  evidence: string | null,
): void {
  if (!basis || !evidence?.trim()) {
    throw new Error(
      `LOPDP Arts. 56, 59-60: transfer to ${destinationIso} requires a documented ` +
      `adequacy decision, adequate guarantees, Authority authorisation or an Art. 60 exception.`,
    );
  }
}

export async function logTransfer(
  db: D1Database,
  accountId: string,
  destination: string,
  basis: LOPDPTransferBasis,
  evidence: string,
): Promise<void> {
  assertTransferLawful(destination, basis, evidence);
  await db.prepare(
    `INSERT INTO ec_transfer_log (account_id, destination, basis, evidence, ts) VALUES (?, ?, ?, ?, ?)`,
  ).bind(accountId, destination, basis, evidence, Math.floor(Date.now() / 1000)).run();
}
```

---

## Anti-patterns

- **Assuming GDPR SCCs automatically satisfy LOPDP Arts. 55–61**: no SPDP-approved SCC template or adequacy list was verified. Document the basis (adequacy per Reglamento, adequate guarantees, Art. 59 authorisation, or Art. 60 exception).
- **Skipping the DPIA for Example's moderation ML pipeline**: if the pipeline is a systematic and exhaustive automated evaluation producing legal-effect decisions, Art. 42(a) triggers a DPIA before processing begins.
- **Using 15 business days for breach notification**: Art. 43 gives **5 days** to the Authority, ARCOTEL and the CSIRT (and **2 days** for a processor to notify the controller); Art. 46 gives **3 days** to the data subject where the breach poses a risk.
- **Treating the DPO as required only at large scale, or registering the DPO with SPDP**: Arts. 48–50 list the mandatory cases, and Art. 51 is the controller's National Registry reporting duty.
- **Applying a single "15 business days" DSR window from SPDP guidance**: Art. 62 sets 15 days for access, rectification, elimination and opposition, and 10 days for portability, suspension, withdrawal of consent and automated decisions.

---

## Gotchas

- **SPDP is new and evolving**: the Superintendencia de Protección de Datos Personales was established by the LOPDP but guidance and resolutions are still being issued. Monitor <https://www.spdp.gob.ec/>.
- **Automated decisions (Art. 20)**: the right not to be subject to a decision based solely or partly on automated processing or profiling that produces legal effects or affects fundamental rights; exceptions include contract, law or judicial order with safeguards, explicit consent, and where there is no grave impact or verifiable risk.
- **Legitimate interest (Art. 7(8)) is a valid basis** but must not override the data subject's fundamental rights; Art. 9 governs the assessment and documentation.
- **Pseudonymous data is still personal data** unless it cannot be re-identified by the controller or a third party — the standard Example caveat applies.
- **The National Registry (Art. 51)** covers processing identification, controller and processor contacts, purposes, data nature, recipients, security measures and retention periods; it is not a DPO registry.

---

## Verification

```bash
# DSR pipeline health
wrangler d1 execute example-db \
  --command "SELECT right_type, status, COUNT(*) FROM ec_dsr_requests GROUP BY right_type, status;"

# Overdue requests
wrangler d1 execute example-db \
  --command "SELECT id, right_type, deadline_at FROM ec_dsr_requests WHERE status='pending' AND deadline_at < unixepoch();"

# Breach notification log
wrangler d1 execute example-db \
  --command "SELECT incident_id, risk_level, status, notify_deadline, subject_deadline FROM ec_breach_log ORDER BY detected_at DESC LIMIT 10;"

# DPIA log
wrangler d1 execute example-db \
  --command "SELECT activity_name, dpia_required FROM ec_dpia_log ORDER BY assessed_at DESC;"
```

---

## Related

- [Chile Data Protection Bill Workers D1](chile-data-protection-bill-workers-d1.md) — Adjacent LATAM GDPR-modelled law
- [Brazil LGPD Data Subject Rights Workers D1](brazil-lgpd-data-subject-rights-workers-d1.md) — DSR pipeline patterns reusable for the LOPDP
- [Argentina PDP Law Workers D1 Compliance](argentina-pdp-law-workers-d1-compliance.md) — Argentina LPDP (regional context)
- [GDPR Right to Erasure D1 R2 Pipeline](gdpr-right-to-erasure-d1-r2-pipeline.md) — Erasure pipeline compatible with LOPDP Art. 15
- [AI DPIA Data Protection Impact Assessment](ai-dpia-data-protection-impact-assessment.md) — DPIA methodology reusable for Art. 42

---

## Sources

- Ecuador LOPDP (SPDP consolidated text): https://www.spdp.gob.ec/docs/normativa/lopdp/lopdp/
- Ecuador LOPDP (gob.ec PDF, R.O. Suplemento 459, 26 May 2021): https://www.gob.ec/sites/default/files/regulations/2025-01/01%20Ley%20Org%C3%A1nica%20de%20Protecci%C3%B3n%20de%20Datos%20Personales.pdf
- Superintendencia de Protección de Datos Personales (SPDP): https://www.spdp.gob.ec/
- Cloudflare D1 documentation: https://developers.cloudflare.com/d1/
- Cloudflare Queues documentation: https://developers.cloudflare.com/queues/
