# hipaa-phi-handling

**Issue:** Implementing technical safeguards for Protected Health Information (PHI) in a SaaS application under HIPAA Security Rule (45 CFR §164.312)
**Date:** 2026-08-11
**Status:** documented

## Status correction

Corrected on 2026-12-26 against 45 CFR Parts 160 and 164 (including the Security Rule at Subpart C, the Privacy Rule at Subpart E and the Breach Notification Rule at Subpart D), HHS OCR guidance, and the FTC Health Breach Notification Rule (16 CFR Part 318, as amended effective 29 July 2024).

Earlier revisions said any SaaS handling health data is a business associate, quoted a fixed "$1.9M per category per year" penalty, described PHI as 18 identifiers combined with health data, listed automatic logoff and AES-256 encryption as required technical safeguards, required TLS 1.2+ and MFA as if the Security Rule named them, asserted tamper-evident logs retained for at least six years without separating log retention from the six-year documentation rule, and described a 60-day business-associate notice as a Breach Notification Rule deadline without citing 45 CFR 164.410. Corrected positions:

- **Business associate status depends on function and relationship**: a business associate is a person or entity that creates, receives, maintains or transmits PHI on behalf of a covered entity or organized health care arrangement, subject to the exclusions in 45 CFR 160.103 (for example, a mere conduit or a financial institution processing payments). A SaaS product is not automatically a business associate merely because it stores health information; it is one when it performs those functions for a covered entity and does not fit an exclusion. A consumer health app outside HIPAA may fall under the FTC Health Breach Notification Rule, the FTC Act and state law.
- **Penalties are tiered and adjusted annually**: 45 CFR 160.404 sets civil money penalty tiers based on culpability with statutory annual caps per identical provision, and the amounts are adjusted under the Federal Civil Penalties Inflation Adjustment Act and published in 45 CFR Part 102. Do not hardcode a 2024 figure or say penalties are automatic per category.
- **PHI is broader than an identifier checklist**: protected health information is individually identifiable health information transmitted or maintained in any form or medium by a covered entity or business associate (45 CFR 160.103). The 18 identifier categories in 164.514(b)(2)(i)(A)–(R) define the safe-harbor de-identification route, not the outer boundary of PHI. De-identification requires either expert determination with documented methods and results (164.514(b)(1)) or removal of the full safe-harbor list with no actual knowledge that remaining information can identify an individual (164.514(b)(2)) and controls on re-identification codes (164.514(c)).
- **Technical safeguards and "addressable"**: 164.312 contains the five standards: Access Control, Audit Controls, Integrity, Person or Entity Authentication and Transmission Security. Unique User Identification and Emergency Access Procedure are required implementation specifications; Automatic Logoff and Encryption/Decryption are addressable. Addressable does not mean optional: assess whether the specification is reasonable and appropriate, implement it if so, or document why not and implement an equivalent alternative if reasonable and appropriate (164.306(d)(3)).
- **No named AES-256, TLS 1.2 or MFA mandate in the current rule**: 164.312(a)(2)(iv) requires an encryption/decryption mechanism as an addressable specification, and 164.312(e)(2)(ii) addresses transmission encryption; 164.312(d) requires procedures to verify the person or entity seeking access is the one claimed. The current rule does not specify algorithm suites, TLS versions, a 15-minute timeout or MFA by name. HHS guidance on rendering PHI unusable, unreadable or indecipherable is relevant to the breach "unsecured PHI" definition, and strong encryption, TLS 1.2+ and MFA are sensible risk-based controls to document, not quotations from the regulation.
- **Logging and retention**: 164.312(b) requires hardware, software and/or procedural mechanisms that record and examine activity in information systems that contain or use ePHI; it does not prescribe specific event lists, periodic review intervals or a log retention term. 164.316(b)(2)(i) requires retaining documentation required by Subpart C for six years from creation or the date last in effect, whichever is later; that is not automatically a six-year floor for every application log line. Logs containing PHI are themselves PHI and need access, integrity and retention controls.
- **BAA reporting is separate from HHS/individual notice**: a business associate must notify the covered entity of a breach of unsecured PHI without unreasonable delay and no later than 60 calendar days after discovery (164.410), and the covered entity handles individual, media and HHS notifications under 164.404–164.408. The BAA must contain the contract terms required by 164.504(e) and 164.314(a).
- **January 2025 Security Rule reform status**: the Security Rule overhaul published at 90 FR 898 (6 January 2025) remained a proposal as of 26 December 2026; the current Required/Addressable Security Rule text remains in force. The 19 November 2026 final rule at 91 FR 74848 modifies the HIPAA Privacy Rule (effective 19 January 2027, compliance 19 July 2027), not Subpart C.
- **Code and evidence**: replaced the snippet-level assertions with a D1 schema for PHI records, access logging and de-identification reviews; role-specific explicit-column queries rather than `SELECT *`; minimal log events that avoid patient identifiers; TypeScript validation for de-identification reviews; Verification SQL, relative Related links and official sources.

## Symptom / Use-case

A SaaS team is implementing a patient-facing workflow on Cloudflare Workers and D1. It stores clinical notes and billing summaries, has a support dashboard and an analytics pipeline, and sends error logs to a third-party service. A questionnaire asks: "Are you a business associate? Do you encrypt at rest with AES-256? Do you keep logs six years? Is MFA required?" The team needs engineering controls that match the actual Security Rule text, a way to document addressable decisions, and logging that does not copy PHI into every service.

The platform needs a PHI data inventory, role-based explicit field projection (minimum necessary), minimal access logging, a de-identification review record and a BAA register that ties vendors to scope.

## Context

Key requirements in force on 26 December 2026:

- **45 CFR 160.103**: definitions of covered entity, business associate, PHI and individually identifiable health information.
- **45 CFR 164.306(a), (d)**: general security requirements and the Required/Addressable assessment process.
- **45 CFR 164.312**: technical safeguards (access control, audit controls, integrity, person/entity authentication, transmission security).
- **45 CFR 164.514**: de-identification by expert determination or safe harbor, re-identification code controls, and the minimum-necessary standard in 164.514(d) for uses, disclosures and workforce access policies.
- **45 CFR 164.304 and 164.402**: definitions of ePHI and unsecured PHI; the breach rule's encryption/destruction guidance is separate from the Security Rule's addressable encryption specification.
- **45 CFR 164.308(b), 164.314(a), 164.504(e)**: BAA requirements, including reporting security incidents and breaches and subcontractor flow-down.
- **45 CFR 164.316(b)**: written policies and documentation availability, updates and the six-year retention rule for required documentation.
- **Current rulemaking**: the January 2025 Security Rule proposal (90 FR 898) is not final; the November 2026 final Privacy Rule at 91 FR 74848 has a later compliance date.
- **Non-HIPAA health data**: the FTC Health Breach Notification Rule covers certain non-HIPAA vendors of personal health records, PHR related entities and third-party service providers; the FTC Act and state law may also apply.

## 1. Schema — PHI Records, Access Log, De-identification Reviews and Vendor Register

```sql
-- migrations/0001_phi_handling.sql
PRAGMA foreign_keys = ON;

CREATE TABLE IF NOT EXISTS phi_records (
  id              TEXT PRIMARY KEY,
  patient_ref     TEXT NOT NULL CHECK (length(trim(patient_ref)) > 0),
  clinical_notes  TEXT,
  billing_summary TEXT,
  updated_at      INTEGER NOT NULL DEFAULT (unixepoch()),
  CHECK (clinical_notes IS NOT NULL OR billing_summary IS NOT NULL)
);

CREATE TABLE IF NOT EXISTS phi_access_log (
  id             TEXT PRIMARY KEY,
  actor_ref      TEXT NOT NULL CHECK (length(trim(actor_ref)) > 0),
  role_code      TEXT NOT NULL CHECK (role_code IN ('clinician', 'billing', 'auditor', 'support')),
  record_id      TEXT NOT NULL,
  action         TEXT NOT NULL CHECK (action IN ('read', 'create', 'update', 'delete', 'export')),
  purpose        TEXT NOT NULL CHECK (length(trim(purpose)) > 0),
  allowed        INTEGER NOT NULL CHECK (allowed IN (0, 1)),
  correlation_id TEXT NOT NULL CHECK (length(trim(correlation_id)) > 0),
  occurred_at    INTEGER NOT NULL DEFAULT (unixepoch())
);
CREATE INDEX IF NOT EXISTS idx_phi_access_log_record
  ON phi_access_log(record_id, occurred_at DESC);
CREATE INDEX IF NOT EXISTS idx_phi_access_log_actor
  ON phi_access_log(actor_ref, occurred_at DESC);

CREATE TABLE IF NOT EXISTS deidentification_reviews (
  id                             TEXT PRIMARY KEY,
  dataset_ref                    TEXT NOT NULL CHECK (length(trim(dataset_ref)) > 0),
  method                         TEXT NOT NULL CHECK (method IN ('expert_determination', 'safe_harbor')),
  expert_ref                     TEXT,
  safe_harbor_all_removed        INTEGER NOT NULL CHECK (safe_harbor_all_removed IN (0, 1)),
  actual_knowledge_absence_check INTEGER NOT NULL CHECK (actual_knowledge_absence_check IN (0, 1)),
  methods_and_results_summary    TEXT NOT NULL CHECK (length(trim(methods_and_results_summary)) > 0),
  reviewed_at                    INTEGER NOT NULL CHECK (reviewed_at > 0),
  next_review_at                 INTEGER NOT NULL CHECK (next_review_at > reviewed_at),
  created_at                     INTEGER NOT NULL DEFAULT (unixepoch()),
  CHECK (method != 'expert_determination' OR length(trim(COALESCE(expert_ref, ''))) > 0),
  CHECK (method != 'safe_harbor' OR (safe_harbor_all_removed = 1 AND actual_knowledge_absence_check = 1))
);
CREATE INDEX IF NOT EXISTS idx_deidentification_reviews_next
  ON deidentification_reviews(next_review_at);

CREATE TABLE IF NOT EXISTS baa_records (
  id               TEXT PRIMARY KEY,
  counterparty_ref TEXT NOT NULL CHECK (length(trim(counterparty_ref)) > 0),
  relationship     TEXT NOT NULL CHECK (relationship IN ('business_associate', 'subcontractor')),
  agreement_ref    TEXT NOT NULL UNIQUE CHECK (length(trim(agreement_ref)) > 0),
  scope_summary    TEXT NOT NULL CHECK (length(trim(scope_summary)) > 0),
  reports_breaches INTEGER NOT NULL CHECK (reports_breaches = 1),
  status           TEXT NOT NULL CHECK (status IN ('draft', 'active', 'expired', 'terminated')),
  effective_at     INTEGER NOT NULL CHECK (effective_at > 0),
  created_at       INTEGER NOT NULL DEFAULT (unixepoch())
);
CREATE INDEX IF NOT EXISTS idx_baa_records_status
  ON baa_records(status, effective_at);
```

The `phi_access_log` records actor, role, record reference, action, purpose and correlation ID, not the patient's name, diagnosis or free-text clinical content. Application logs can be more broadly read than the PHI store; keeping them minimal prevents a secondary PHI repository.

## 2. TypeScript — Role Projection, Access Logging and De-identification Review

```typescript
// src/phi/handling.ts
export interface Env {
  DB: D1Database;
}

export type PhiRole = 'clinician' | 'billing' | 'auditor' | 'support';

const ROLE_QUERIES: Record<PhiRole, string> = {
  clinician:
    'SELECT id, patient_ref, clinical_notes, billing_summary, updated_at FROM phi_records WHERE id = ?',
  billing:
    'SELECT id, patient_ref, billing_summary, updated_at FROM phi_records WHERE id = ?',
  auditor:
    'SELECT id, updated_at FROM phi_records WHERE id = ?',
  support:
    'SELECT id, updated_at FROM phi_records WHERE id = ?',
};

const ROLE_ACTIONS: Record<PhiRole, ReadonlySet<string>> = {
  clinician: new Set(['read', 'create', 'update']),
  billing: new Set(['read']),
  auditor: new Set(['read']),
  support: new Set(['read']),
};

export interface PhiLogEvent {
  actorRef: string;
  roleCode: PhiRole;
  recordId: string;
  action: 'read' | 'create' | 'update' | 'delete' | 'export';
  purpose: string;
  correlationId: string;
}

export async function logPhiAccess(
  env: Env,
  event: PhiLogEvent,
  allowed: boolean,
): Promise<void> {
  if (!event.purpose.trim() || !event.correlationId.trim() || !event.actorRef.trim()) {
    throw new Error('actor, purpose and correlationId are required');
  }
  // Only fixed references and short codes are logged; never attach clinical
  // notes, patient names, diagnoses or request bodies to the log row.
  await env.DB.prepare(
    `INSERT INTO phi_access_log
       (id, actor_ref, role_code, record_id, action, purpose, allowed, correlation_id, occurred_at)
     VALUES (?, ?, ?, ?, ?, ?, ?, ?, unixepoch())`,
  )
    .bind(
      crypto.randomUUID(),
      event.actorRef.trim().slice(0, 200),
      event.roleCode,
      event.recordId,
      event.action,
      event.purpose.trim().slice(0, 200),
      allowed ? 1 : 0,
      event.correlationId.trim().slice(0, 120),
    )
    .run();
}

export async function getPhiRecordForRole(
  env: Env,
  actorRef: string,
  roleCode: PhiRole,
  recordId: string,
  purpose: string,
  correlationId: string,
): Promise<Record<string, unknown> | null> {
  const allowed = ROLE_ACTIONS[roleCode].has('read');
  if (!allowed) {
    await logPhiAccess(
      env,
      { actorRef, roleCode, recordId, action: 'read', purpose, correlationId },
      false,
    );
    throw new Error('role is not authorized to read PHI');
  }
  const row = await env.DB.prepare(ROLE_QUERIES[roleCode])
    .bind(recordId)
    .first<Record<string, unknown>>();
  await logPhiAccess(
    env,
    { actorRef, roleCode, recordId, action: 'read', purpose, correlationId },
    true,
  );
  return row;
}

export async function recordDeidentificationReview(
  env: Env,
  input: {
    datasetRef: string;
    method: 'expert_determination' | 'safe_harbor';
    expertRef: string | null;
    safeHarborAllRemoved: boolean;
    actualKnowledgeAbsenceCheck: boolean;
    methodsAndResultsSummary: string;
    reviewedAt: number;
    nextReviewAt: number;
  },
): Promise<string> {
  if (!input.datasetRef.trim()) {
    throw new Error('datasetRef is required');
  }
  if (!input.methodsAndResultsSummary.trim()) {
    throw new Error('methods and results summary is required');
  }
  if (input.method === 'expert_determination') {
    if (!input.expertRef || !input.expertRef.trim()) {
      throw new Error('expert name or qualification reference is required');
    }
  }
  if (input.method === 'safe_harbor') {
    if (!input.safeHarborAllRemoved || !input.actualKnowledgeAbsenceCheck) {
      throw new Error('safe harbor requires all identifiers removed and no actual knowledge');
    }
  }
  if (!Number.isInteger(input.reviewedAt) || input.reviewedAt <= 0) {
    throw new Error('reviewedAt must be a Unix timestamp');
  }
  if (!Number.isInteger(input.nextReviewAt) || input.nextReviewAt <= input.reviewedAt) {
    throw new Error('nextReviewAt must be after reviewedAt');
  }
  const id = crypto.randomUUID();
  await env.DB.prepare(
    `INSERT INTO deidentification_reviews
       (id, dataset_ref, method, expert_ref, safe_harbor_all_removed,
        actual_knowledge_absence_check, methods_and_results_summary,
        reviewed_at, next_review_at, created_at)
     VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, unixepoch())`,
  )
    .bind(
      id,
      input.datasetRef.trim(),
      input.method,
      input.expertRef ? input.expertRef.trim() : null,
      input.safeHarborAllRemoved ? 1 : 0,
      input.actualKnowledgeAbsenceCheck ? 1 : 0,
      input.methodsAndResultsSummary.trim(),
      input.reviewedAt,
      input.nextReviewAt,
    )
    .run();
  return id;
}
```

`ROLE_QUERIES` avoids `SELECT *`, so a billing role cannot receive clinical notes and an auditor receives only the record identifier and timestamp. If a billing or support workflow genuinely needs another field, add an explicit query and document the minimum-necessary rationale; do not broaden every role to the clinician projection. Log the denied read as `allowed = 0` and return a generic authorization error rather than leaking whether a record exists.

## 3. Verification

```sql
-- 1. PHI records with at least one clinical or billing field; check for
--    records missing both payload fields (constraint should prevent them).
SELECT COUNT(*) AS phi_records,
       SUM(CASE WHEN clinical_notes IS NULL AND billing_summary IS NULL THEN 1 ELSE 0 END) AS empty_records
  FROM phi_records;

-- 2. Denied PHI access attempts in the last 30 days.
SELECT actor_ref, role_code, record_id, action,
       datetime(occurred_at, 'unixepoch') AS occurred_utc, purpose
  FROM phi_access_log
 WHERE allowed = 0
   AND occurred_at >= unixepoch('now') - 2592000
 ORDER BY occurred_at DESC
 LIMIT 100;

-- 3. Access volume by role and action over the last 30 days.
SELECT role_code, action, COUNT(*) AS events
  FROM phi_access_log
 WHERE occurred_at >= unixepoch('now') - 2592000
 GROUP BY role_code, action
 ORDER BY role_code, action;

-- 4. De-identification reviews due or overdue for periodic review.
SELECT dataset_ref, method, expert_ref,
       datetime(reviewed_at, 'unixepoch') AS reviewed_utc,
       datetime(next_review_at, 'unixepoch') AS next_review_utc
  FROM deidentification_reviews
 WHERE next_review_at <= unixepoch('now')
 ORDER BY next_review_at ASC;

-- 5. Safe-harbor reviews missing a required affirmative check.
SELECT dataset_ref, safe_harbor_all_removed, actual_knowledge_absence_check
  FROM deidentification_reviews
 WHERE method = 'safe_harbor'
   AND (safe_harbor_all_removed != 1 OR actual_knowledge_absence_check != 1);

-- 6. Active BAAs and their scope, used to verify third-party PHI flows.
SELECT counterparty_ref, relationship, agreement_ref, scope_summary,
       datetime(effective_at, 'unixepoch') AS effective_utc
  FROM baa_records
 WHERE status = 'active'
 ORDER BY counterparty_ref;
```

## Anti-patterns

- **Logging full request payloads or clinical text** — application logs, error trackers and analytics often have wider access than the PHI database. Log references and codes, never patient names, diagnoses, notes or email bodies.
- **Using `SELECT *` for PHI** — a billing or support role can accidentally receive clinical notes. Use explicit role-specific column lists and document any added field.
- **Sending PHI to a third-party analytics, crash-reporting or email vendor without a BAA** — either obtain a signed BAA that covers the service and configure it for PHI, or de-identify/redact before the data leaves the PHI boundary.
- **Treating safe-harbor de-identification as "remove names and emails"** — 164.514(b)(2) lists all 18 identifier categories, including geographic subdivisions, date elements, URLs, IP addresses, biometrics and photographs, plus an actual-knowledge check.
- **Calling pseudonymized data de-identified** — replacing a name with a stable key while keeping re-identification capability is generally pseudonymization, not HIPAA de-identification; keep it protected as PHI.
- **Saying the rule requires AES-256, TLS 1.2 or MFA by name** — those are strong risk-based controls, but the current rule requires the standards and the addressable assessment; document the chosen controls and the risk analysis.
- **Skipping the addressable assessment and silently omitting encryption or logoff** — 164.306(d)(3) requires assessing the specification and, if not implemented, documenting why and considering an equivalent alternative.
- **Storing real PHI in development, test or analytics sandboxes** — use synthetic or de-identified data; if real PHI is unavoidable, extend the same access, logging, BAA and retention controls to the environment.
- **Putting PHI in URLs or verification emails** — query strings and URLs leak into browser history, proxy logs and referrer headers; use opaque record IDs and authenticated retrieval.
- **Setting one flat six-year retention for all logs without checking 164.316(b)(2)** — distinguish documentation required by Subpart C from operational logs and ePHI records; set a documented retention schedule with legal hold support.

## Gotchas

- **Business associate reporting deadline**: the BAA must require reporting of security incidents and breaches (164.504(e)(2)(ii)(C); 164.314(a)), and the business associate's breach notice to the covered entity is due without unreasonable delay and no later than 60 calendar days after discovery (164.410). The covered entity, not the business associate, generally sends individual/media/HHS notices unless the BAA delegates that task.
- **Conduit exception is narrow**: transmitting data without storing or otherwise using it may fall outside business associate status, but a cloud database, backup or queue that stores ePHI is normally a business associate. Review each Cloudflare or third-party service in the data path and sign a BAA where required.
- **Breach risk assessment is four factors**: 164.402(2) looks at the nature and extent of PHI (including identifiers and re-identification risk), the unauthorized recipient, whether PHI was actually acquired or viewed, and the extent of mitigation. Encryption and destruction can render PHI "unsecured" exempt when done consistent with HHS guidance, but that is not a general "encrypted equals no breach" rule.
- **"Addressable" documentation is an audit artifact**: keep the written assessment, the decision, the risk-analysis reference and any equivalent alternative. A later reviewer should be able to see why an addressable specification was or was not implemented.
- **Minimum necessary applies to workforce access too**: 164.514(d)(2) requires identifying who needs access and limiting access to the categories needed; field-level projections and role policies turn that principle into code.
- **The 2026 Privacy Rule final rule is not the Security Rule**: 91 FR 74848 (19 November 2026) is effective 19 January 2027 with compliance due 19 July 2027; the Security Rule proposal at 90 FR 898 (6 January 2025) remained proposed as of 26 December 2026. Do not confuse the two rulemakings or treat the proposal as binding.
- **Cloudflare D1 is not a dedicated PHI vault**: use separate D1 bindings, encryption, least-privilege access, audit logging and retention; do not assume D1's backups or storage layer substitute for the Security Rule obligations of the covered entity or business associate.
- **Consumer health apps**: the FTC Health Breach Notification Rule covers certain non-HIPAA personal health record vendors, PHR related entities and third-party service providers; the FTC's 2024 amendments became effective 29 July 2024 and emphasize coverage of many health apps. If a product is not a HIPAA covered entity or business associate, evaluate the FTC rule and state law separately.

## Related

- [HIPAA Compliance](hipaa-compliance.md)
- [HIPAA Technical Safeguards](hipaa-technical-safeguards.md)
- [HIPAA Administrative Safeguards](hipaa-administrative-safeguards.md)
- [HIPAA Audit Controls](hipaa-audit-controls.md)
- [HIPAA Breach Notification Workflow on Cloudflare Workers](hipaa-breach-notification-workers.md)
- [HIPAA PHI Access Logging with Workers + D1](workers-hipaa-phi-access-logging-d1.md)
- [HIPAA-Compliant Audit Logging in Cloudflare Workers with D1](workers-hipaa-audit-log-d1.md)
- [Data Classification Policy](data-classification-policy.md)

## Sources

- 45 CFR Part 164 Subpart C, Security Standards: https://www.ecfr.gov/current/title-45/subtitle-A/subchapter-C/part-164/subpart-C
- 45 CFR Part 164 Subpart E, Privacy Rule: https://www.ecfr.gov/current/title-45/subtitle-A/subchapter-C/part-164/subpart-E
- 45 CFR Part 164 Subpart D, Breach Notification: https://www.ecfr.gov/current/title-45/subtitle-A/subchapter-C/part-164/subpart-D
- HHS HIPAA Security Rule: https://www.hhs.gov/hipaa/for-professionals/security/index.html
- HHS HIPAA Privacy Rule: https://www.hhs.gov/hipaa/for-professionals/privacy/index.html
- HHS HIPAA Breach Notification Rule: https://www.hhs.gov/hipaa/for-professionals/breach-notification/index.html
- HHS HIPAA Security Rule guidance: https://www.hhs.gov/hipaa/for-professionals/security/guidance/index.html
- FTC Health Breach Notification Rule: https://www.ftc.gov/legal-library/browse/rules/health-breach-notification-rule
- FTC Health Privacy Guidance: https://www.ftc.gov/business-guidance/privacy-security/health-privacy
- Federal Register, HIPAA Privacy Rule final rule (91 FR 74848, 19 November 2026): https://www.govinfo.gov/content/pkg/FR-2026-11-19/html/2026-23429.htm
- Federal Register, proposed HIPAA Security Rule update (90 FR 898, 6 January 2025): https://www.federalregister.gov/documents/2025/01/06/2024-30983/hipaa-security-rule-to-strengthen-the-cybersecurity-of-electronic-protected-health-information
- Cloudflare D1 documentation: https://developers.cloudflare.com/d1/
