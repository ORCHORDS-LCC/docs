# hipaa-compliance

**Issue:** HIPAA — PHI, BAA, security rule
**Date:** 2026-08-09
**Status:** documented

## Status correction

Corrected on 2026-12-26 against the Health Insurance Portability and Accountability Act of 1996 and its implementing regulations at 45 CFR Parts 160 and 164 (Security Rule Subpart C, Breach Notification Rule Subpart D and Privacy Rule Subpart E), HHS OCR guidance, and the FTC Health Breach Notification Rule (16 CFR Part 318, as amended effective 29 July 2024).

Earlier revisions treated HIPAA as applying to any health app that stores user health data, led with a fixed "$1.5M" OCR fine, listed a partial set of identifiers as the definition of PHI, presented a bracketed BAA template with no contract terms, stated that technical safeguards require AES-256 and TLS 1.2+ as if the regulation named those algorithms, called the risk assessment and training "annual" requirements, and described breach notice as "immediately" for media and "60 days" for HHS without the statutory thresholds. Corrected positions:

- **HIPAA scope is entity-based, not topic-based**: HIPAA applies to covered entities (health plans, health care clearinghouses and health care providers that transmit health information electronically in connection with covered transactions) and to business associates and their subcontractors that create, receive, maintain or transmit protected health information (PHI) on their behalf (45 CFR 160.103; 164.302). A consumer health app that is not acting for a covered entity is not automatically a covered entity or business associate; the FTC Health Breach Notification Rule and state law can apply instead. Determine role and scope before assuming HIPAA duties.
- **PHI and de-identification**: PHI is individually identifiable health information created, received, maintained or transmitted by a covered entity or business associate in any form or medium (45 CFR 160.103). The identifiers in 45 CFR 164.514(b)(2) are the safe-harbor removal list for de-identification, not a definition of PHI; health information is identifiable when it identifies the individual or there is a reasonable basis to believe it can be used to identify the individual. De-identification requires expert determination under 164.514(b)(1) or removal of all safe-harbor identifiers plus no actual knowledge under 164.514(b)(2), with re-identification-code controls under 164.514(c).
- **Business associate agreements**: a written contract or other arrangement is required before a covered entity permits a business associate to create, receive, maintain or transmit ePHI on its behalf, and a business associate must obtain equivalent assurances from subcontractors (45 CFR 164.308(b), 164.314(a), 164.504(e)). The contract must establish permitted uses and disclosures, require appropriate safeguards and Security Rule compliance, require reporting of security incidents and breaches (164.410), flow down obligations to subcontractors, provide individual access/amendment/accounting cooperation where applicable, make records available to the Secretary, and provide for return or destruction at termination where feasible. A document with bracketed names is not a compliant BAA.
- **Security Rule structure**: the Security Rule (45 CFR 164.302–164.318) requires covered entities and business associates to ensure confidentiality, integrity and availability of ePHI, protect against reasonably anticipated threats, protect against non-permitted uses and disclosures, and ensure workforce compliance (164.306(a)). Its implementation specifications are "Required" or "Addressable". Addressable is not optional: the entity must assess whether the specification is reasonable and appropriate, implement it if so, or document why it is not and implement an equivalent alternative measure if reasonable and appropriate (164.306(d)(3)).
- **Technical safeguards are outcome-based**: Access Control (164.312(a)), Audit Controls (164.312(b)), Integrity (164.312(c)), Person or Entity Authentication (164.312(d)) and Transmission Security (164.312(e)) are the five standards. Unique user identification and emergency access are required; automatic logoff and encryption/decryption are addressable; audit controls require mechanisms that record and examine activity; integrity and transmission specifications include addressable mechanisms. The current Security Rule does not name AES-256, TLS 1.2, MFA or a 15-minute timeout; those are risk-based choices or HHS guidance, not regulatory quotations. The January 2025 proposed Security Rule overhaul (90 FR 898) remained a proposal as of 26 December 2026; the current rule is still in force.
- **Administrative and physical safeguards**: the administrative standards in 164.308 cover the security management process (including required risk analysis, risk management, sanctions and activity review), assigned security responsibility, workforce security, information access management, security awareness and training, security incident procedures, contingency plan, evaluation and business associate contracts. Physical safeguards in 164.310 cover facility access controls, workstation use, workstation security and device/media controls. The rule does not set fixed "annual" training, "30-day" new-hire training or "24-hour" termination deadlines; frequency and procedures are risk-based and documented (see the sibling administrative, physical, technical and audit cards).
- **Breach notification thresholds**: a breach is presumed unless a documented risk assessment shows a low probability that PHI was compromised (164.402); breaches of unsecured PHI require individual notice without unreasonable delay and no later than 60 calendar days after discovery (164.404), media notice for more than 500 residents of a State or jurisdiction within the same 60-day limit (164.406), HHS notice contemporaneously with individual notice for 500 or more individuals and an annual log within 60 days after the calendar year end for fewer than 500 (164.408), and business-associate notice to the covered entity without unreasonable delay and no later than 60 calendar days after discovery (164.410). Discovery is the first day the breach was known or would have been known with reasonable diligence (164.404(a)(2)). Law enforcement delay may apply under 164.412.
- **Penalties are tiered and inflation-adjusted**: 45 CFR 160.404 sets civil money penalty tiers by culpability (no knowledge, reasonable cause, willful neglect corrected or not corrected) with annual caps per identical provision; the amounts are adjusted annually under the Federal Civil Penalties Inflation Adjustment Act and published in 45 CFR Part 102. There is no automatic "$1.5M per breach" fine; enforcement outcomes vary by violation, evidence and settlement. Criminal referrals are separate under HIPAA's criminal provisions.
- **Code and evidence**: replaced the bracketed BAA template, the misleading all-health-apps premise and the hardcoded penalty figure with a D1 register for BAAs, risk analyses, workforce training and breach notifications, TypeScript validation and deadline arithmetic, Verification SQL, relative Related links and official sources.

## Symptom / Use-case

A team builds a health-adjacent product on Cloudflare Workers and D1 and asks whether it needs a BAA, a risk analysis, a security officer, training records, an audit log and a breach playbook. One document says every health app is covered; another says a BAA is a one-page template; a third says encryption must be AES-256 and a breach is reportable to HHS "within 60 days" or "immediately" depending on who wrote it. The team needs to determine whether it is a covered entity or business associate, what safeguards apply, which vendor agreements are required, and what the breach-notification clocks actually are.

The platform needs an entity/role determination, a schema-backed BAA and safeguard register, a risk-based control plan with documented addressable-specification decisions, and breach-tracking deadlines that distinguish individual, media and HHS notifications.

## Context

Key requirements in force on 26 December 2026:

- **45 CFR 160.103 and 164.302**: definitions of covered entity, business associate, PHI and ePHI; Security Rule applies to covered entities and business associates with respect to ePHI.
- **45 CFR 164.306(a), (d)**: confidentiality, integrity and availability; required versus addressable implementation specifications; addressable specifications require an assessment and, where not implemented, documented rationale and an equivalent alternative if reasonable and appropriate.
- **45 CFR 164.308, 164.310, 164.312, 164.314, 164.316**: administrative, physical and technical safeguards, organizational requirements, and policies/documentation (including the six-year retention requirement in 164.316(b)(2)(i) for documentation required by Subpart C).
- **45 CFR 164.402, 164.404, 164.406, 164.408, 164.410, 164.412, 164.414**: breach definition, discovery rule, individual/media/Secretary/business-associate notices, law enforcement delay and burden of proof.
- **45 CFR 160.404 and Part 102**: civil money penalty tiers and annual inflation adjustments.
- **Current status of reform**: the November 19, 2026 final rule (91 FR 74848) modifies the HIPAA Privacy Rule and is effective January 19, 2027 with a July 19, 2027 compliance date; it is not a Security Rule overhaul. The January 6, 2025 Security Rule proposal (90 FR 898) remains proposed as of 26 December 2026.
- **Non-HIPAA health apps**: the FTC Health Breach Notification Rule (16 CFR Part 318) applies to certain vendors of personal health records, PHR related entities and third-party service providers that are not covered by HIPAA; do not use HIPAA forms to substitute for that rule or state breach law.

## 1. Schema — BAA, Risk Analysis, Training and Breach Register

```sql
-- migrations/0001_hipaa_governance.sql
PRAGMA foreign_keys = ON;

CREATE TABLE IF NOT EXISTS baa_records (
  id                TEXT PRIMARY KEY,
  counterparty_ref  TEXT NOT NULL CHECK (length(trim(counterparty_ref)) > 0),
  relationship      TEXT NOT NULL CHECK (relationship IN ('business_associate', 'subcontractor')),
  agreement_ref     TEXT NOT NULL UNIQUE CHECK (length(trim(agreement_ref)) > 0),
  scope_summary     TEXT NOT NULL CHECK (length(trim(scope_summary)) > 0),
  effective_at      INTEGER NOT NULL CHECK (effective_at > 0),
  expires_at        INTEGER,
  return_or_destroy TEXT NOT NULL CHECK (return_or_destroy IN ('return', 'destroy', 'not_applicable')),
  status            TEXT NOT NULL CHECK (status IN ('draft', 'active', 'expired', 'terminated')),
  last_reviewed_at  INTEGER,
  created_at        INTEGER NOT NULL DEFAULT (unixepoch()),
  CHECK (expires_at IS NULL OR expires_at > effective_at)
);
CREATE INDEX IF NOT EXISTS idx_baa_records_status
  ON baa_records(status, expires_at);

CREATE TABLE IF NOT EXISTS risk_analyses (
  id                 TEXT PRIMARY KEY,
  scope_description  TEXT NOT NULL CHECK (length(trim(scope_description)) > 0),
  performed_at       INTEGER NOT NULL CHECK (performed_at > 0),
  methodology        TEXT NOT NULL CHECK (length(trim(methodology)) > 0),
  findings_summary   TEXT NOT NULL CHECK (length(trim(findings_summary)) > 0),
  remediation_status TEXT NOT NULL CHECK (remediation_status IN ('open', 'in_progress', 'completed')),
  reviewed_by        TEXT NOT NULL CHECK (length(trim(reviewed_by)) > 0),
  next_review_at     INTEGER NOT NULL CHECK (next_review_at > performed_at),
  created_at         INTEGER NOT NULL DEFAULT (unixepoch())
);
CREATE INDEX IF NOT EXISTS idx_risk_analyses_review
  ON risk_analyses(next_review_at);

CREATE TABLE IF NOT EXISTS workforce_training (
  id               TEXT PRIMARY KEY,
  worker_ref       TEXT NOT NULL CHECK (length(trim(worker_ref)) > 0),
  training_topic   TEXT NOT NULL CHECK (length(trim(training_topic)) > 0),
  completed_at     INTEGER NOT NULL CHECK (completed_at > 0),
  verified_by      TEXT NOT NULL CHECK (length(trim(verified_by)) > 0),
  created_at       INTEGER NOT NULL DEFAULT (unixepoch()),
  UNIQUE (worker_ref, training_topic, completed_at)
);

CREATE TABLE IF NOT EXISTS breach_register (
  id                        TEXT PRIMARY KEY,
  incident_ref              TEXT NOT NULL UNIQUE CHECK (length(trim(incident_ref)) > 0),
  discovered_at             INTEGER NOT NULL CHECK (discovered_at > 0),
  individuals_affected      INTEGER NOT NULL CHECK (individuals_affected >= 0),
  max_state_residents       INTEGER NOT NULL CHECK (max_state_residents >= 0),
  states_affected           TEXT,
  supports_risk_assessment  INTEGER NOT NULL CHECK (supports_risk_assessment IN (0, 1)),
  risk_assessment_summary   TEXT NOT NULL CHECK (length(trim(risk_assessment_summary)) > 0),
  individual_notice_due_at  INTEGER NOT NULL,
  hhs_notice_due_at         INTEGER NOT NULL,
  media_notice_due_at       INTEGER,
  individual_notified_at    INTEGER,
  hhs_notified_at           INTEGER,
  media_notified_at         INTEGER,
  status                    TEXT NOT NULL DEFAULT 'investigating'
                            CHECK (status IN ('investigating', 'notifying', 'closed')),
  created_at                INTEGER NOT NULL DEFAULT (unixepoch()),
  CHECK (individuals_affected >= max_state_residents),
  CHECK (media_notice_due_at IS NULL OR max_state_residents > 500),
  CHECK (status != 'closed' OR individual_notified_at IS NOT NULL)
);
CREATE INDEX IF NOT EXISTS idx_breach_register_due
  ON breach_register(status, individual_notice_due_at);
```

`breach_register` keeps the incident reference, counts, risk-assessment outcome and notification timestamps, not the affected individuals' identifiers. Detailed breach notification implementations belong in `hipaa-breach-notification-workers.md`; this card registers the governance record.

## 2. TypeScript — BAA, Risk Analysis and Breach Deadlines

```typescript
// src/hipaa/governance.ts
export interface Env {
  DB: D1Database;
}

const NOTICE_DAYS = 60;
const DAY_SECONDS = 86_400;

export interface BaaInput {
  counterpartyRef: string;
  relationship: 'business_associate' | 'subcontractor';
  agreementRef: string;
  scopeSummary: string;
  effectiveAt: number;
  expiresAt: number | null;
  returnOrDestroy: 'return' | 'destroy' | 'not_applicable';
}

function requireText(value: string, field: string): string {
  const trimmed = value.trim();
  if (!trimmed) throw new Error(`${field} is required`);
  return trimmed;
}

export async function saveBaaRecord(
  env: Env,
  input: BaaInput,
  status: 'draft' | 'active' | 'expired' | 'terminated',
  now = Math.floor(Date.now() / 1000),
): Promise<string> {
  const counterpartyRef = requireText(input.counterpartyRef, 'counterpartyRef');
  const agreementRef = requireText(input.agreementRef, 'agreementRef');
  const scopeSummary = requireText(input.scopeSummary, 'scopeSummary');
  if (!Number.isInteger(input.effectiveAt) || input.effectiveAt <= 0) {
    throw new Error('effectiveAt must be a Unix timestamp');
  }
  if (input.expiresAt !== null && (!Number.isInteger(input.expiresAt) || input.expiresAt <= input.effectiveAt)) {
    throw new Error('expiresAt must be after effectiveAt');
  }
  if (status === 'active' && input.effectiveAt > now) {
    throw new Error('a future BAA cannot be marked active');
  }
  const id = crypto.randomUUID();
  await env.DB.prepare(
    `INSERT INTO baa_records
       (id, counterparty_ref, relationship, agreement_ref, scope_summary,
        effective_at, expires_at, return_or_destroy, status, created_at)
     VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)`,
  )
    .bind(
      id,
      counterpartyRef,
      input.relationship,
      agreementRef,
      scopeSummary,
      input.effectiveAt,
      input.expiresAt,
      input.returnOrDestroy,
      status,
      now,
    )
    .run();
  return id;
}

export async function recordRiskAnalysis(
  env: Env,
  input: {
    scopeDescription: string;
    performedAt: number;
    methodology: string;
    findingsSummary: string;
    remediationStatus: 'open' | 'in_progress' | 'completed';
    reviewedBy: string;
    nextReviewAt: number;
  },
): Promise<string> {
  if (!Number.isInteger(input.performedAt) || input.performedAt <= 0) {
    throw new Error('performedAt must be a Unix timestamp');
  }
  if (!Number.isInteger(input.nextReviewAt) || input.nextReviewAt <= input.performedAt) {
    throw new Error('nextReviewAt must be after performedAt');
  }
  const id = crypto.randomUUID();
  await env.DB.prepare(
    `INSERT INTO risk_analyses
       (id, scope_description, performed_at, methodology, findings_summary,
        remediation_status, reviewed_by, next_review_at)
     VALUES (?, ?, ?, ?, ?, ?, ?, ?)`,
  )
    .bind(
      id,
      requireText(input.scopeDescription, 'scopeDescription'),
      input.performedAt,
      requireText(input.methodology, 'methodology'),
      requireText(input.findingsSummary, 'findingsSummary'),
      input.remediationStatus,
      requireText(input.reviewedBy, 'reviewedBy'),
      input.nextReviewAt,
    )
    .run();
  return id;
}

export function hhsNoticeDeadline(
  discoveredAt: number,
  individualsAffected: number,
): number {
  if (individualsAffected >= 500) {
    return discoveredAt + NOTICE_DAYS * DAY_SECONDS;
  }
  // Fewer than 500: log during the calendar year and submit no later than
  // 60 days after the end of that calendar year.
  const year = new Date(discoveredAt * 1000).getUTCFullYear();
  const nextYearStart = Math.floor(Date.UTC(year + 1, 0, 1) / 1000);
  return nextYearStart + NOTICE_DAYS * DAY_SECONDS - 1;
}

export async function registerBreach(
  env: Env,
  input: {
    incidentRef: string;
    discoveredAt: number;
    individualsAffected: number;
    maxStateResidents: number;
    statesAffected: string | null;
    supportsRiskAssessment: boolean;
    riskAssessmentSummary: string;
  },
): Promise<{ id: string; individualDueAt: number; hhsDueAt: number; mediaDueAt: number | null }> {
  if (!Number.isInteger(input.discoveredAt) || input.discoveredAt <= 0) {
    throw new Error('discoveredAt must be a Unix timestamp');
  }
  if (!Number.isInteger(input.individualsAffected) || input.individualsAffected < 0) {
    throw new Error('individualsAffected must be a non-negative integer');
  }
  if (!Number.isInteger(input.maxStateResidents) || input.maxStateResidents < 0) {
    throw new Error('maxStateResidents must be a non-negative integer');
  }
  if (input.individualsAffected < input.maxStateResidents) {
    throw new Error('maxStateResidents cannot exceed individualsAffected');
  }
  const individualDueAt = input.discoveredAt + NOTICE_DAYS * DAY_SECONDS;
  const hhsDueAt = hhsNoticeDeadline(input.discoveredAt, input.individualsAffected);
  const mediaDueAt = input.maxStateResidents > 500 ? individualDueAt : null;
  const id = crypto.randomUUID();
  await env.DB.prepare(
    `INSERT INTO breach_register
       (id, incident_ref, discovered_at, individuals_affected, max_state_residents,
        states_affected, supports_risk_assessment, risk_assessment_summary,
        individual_notice_due_at, hhs_notice_due_at, media_notice_due_at)
     VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)`,
  )
    .bind(
      id,
      requireText(input.incidentRef, 'incidentRef'),
      input.discoveredAt,
      input.individualsAffected,
      input.maxStateResidents,
      input.statesAffected,
      input.supportsRiskAssessment ? 1 : 0,
      requireText(input.riskAssessmentSummary, 'riskAssessmentSummary'),
      individualDueAt,
      hhsDueAt,
      mediaDueAt,
    )
    .run();
  return { id, individualDueAt, hhsDueAt, mediaDueAt };
}
```

The 60-day deadline is computed from discovery under 164.404(a)(2), not from the end of an internal investigation. The register stores a summary of the four-factor breach risk assessment (164.402(2)) rather than relying on a blanket "low risk" label. If law enforcement asks for delay under 164.412, document the request and the permitted delay rather than silently extending the deadline.

## 3. Verification

```sql
-- 1. Active BAAs with upcoming expiry or no review timestamp.
SELECT counterparty_ref, relationship, agreement_ref, status,
       datetime(effective_at, 'unixepoch') AS effective_utc,
       datetime(expires_at, 'unixepoch') AS expires_utc,
       datetime(last_reviewed_at, 'unixepoch') AS reviewed_utc
  FROM baa_records
 WHERE status = 'active'
   AND (expires_at IS NULL OR expires_at <= unixepoch('now') + 2592000)
 ORDER BY expires_at ASC;

-- 2. Draft BAAs that must not be treated as active.
SELECT counterparty_ref, relationship, agreement_ref,
       datetime(created_at, 'unixepoch') AS created_utc
  FROM baa_records
 WHERE status = 'draft'
 ORDER BY created_at ASC;

-- 3. Risk analyses whose review date is due or overdue.
SELECT id, reviewed_by,
       datetime(performed_at, 'unixepoch') AS performed_utc,
       datetime(next_review_at, 'unixepoch') AS next_review_utc,
       remediation_status
  FROM risk_analyses
 WHERE next_review_at <= unixepoch('now')
 ORDER BY next_review_at ASC;

-- 4. Workforce training records per worker.
SELECT worker_ref, COUNT(*) AS completions,
       datetime(MAX(completed_at), 'unixepoch') AS latest_utc
  FROM workforce_training
 GROUP BY worker_ref
 ORDER BY worker_ref;

-- 5. Open breach notifications and the individual/media/HHS deadlines.
SELECT incident_ref, status, individuals_affected, max_state_residents,
       datetime(discovered_at, 'unixepoch') AS discovered_utc,
       datetime(individual_notice_due_at, 'unixepoch') AS individual_due_utc,
       datetime(hhs_notice_due_at, 'unixepoch') AS hhs_due_utc,
       datetime(media_notice_due_at, 'unixepoch') AS media_due_utc
  FROM breach_register
 WHERE status != 'closed'
 ORDER BY individual_notice_due_at ASC;

-- 6. Breach notifications still missing after a deadline.
SELECT incident_ref, individuals_affected,
       datetime(individual_notice_due_at, 'unixepoch') AS individual_due_utc,
       datetime(individual_notified_at, 'unixepoch') AS individual_sent_utc,
       datetime(hhs_notified_at, 'unixepoch') AS hhs_sent_utc,
       datetime(media_notified_at, 'unixepoch') AS media_sent_utc
  FROM breach_register
 WHERE status != 'closed'
   AND (individual_notified_at IS NULL AND individual_notice_due_at <= unixepoch('now')
        OR hhs_notified_at IS NULL AND hhs_notice_due_at <= unixepoch('now')
        OR media_notified_at IS NULL AND media_notice_due_at IS NOT NULL
           AND media_notice_due_at <= unixepoch('now'));
```

## Anti-patterns

- **Assuming every health app is a HIPAA covered entity** — determine whether the product acts for a covered entity or business associate; otherwise assess the FTC Health Breach Notification Rule, FTC Act and state health-privacy laws.
- **Using a template BAA with blank names** — the contract must contain the required use/disclosure, safeguard, reporting, subcontractor, access, accounting, Secretary-access and termination terms under 164.504(e) and 164.314(a).
- **Treating "addressable" as optional** — perform and document the 164.306(d)(3) assessment, implement the specification where reasonable, or document why not and implement an equivalent alternative where reasonable.
- **Ignoring subcontractor flow-down** — a business associate must obtain equivalent written assurances from subcontractors that create, receive, maintain or transmit ePHI (164.308(b)(2), 164.314(a)(2)(iii)).
- **Calling every identifier list "PHI"** — the 164.514(b)(2) safe-harbor list is for de-identification; PHI also exists outside that list when the information can identify an individual.
- **Assuming a fixed "$1.5M" penalty or quoting a stale inflation-adjusted maximum** — check 45 CFR 160.404 and the current Part 102 adjustment; penalties depend on culpability, number of violations and enforcement posture.
- **Notifying only HHS and forgetting individuals, media or the covered entity** — 164.404, 164.406, 164.408 and 164.410 have separate recipients and thresholds; business associates notify the covered entity, not the individuals directly unless the BAA requires it.
- **Saying encryption is mandatory because "the Security Rule requires AES-256"** — encryption at rest and in transit is addressable under the current rule; use encryption aligned with HHS guidance and document the decision, while tracking the still-proposed 2025 Security Rule update.
- **Recording breach details with unnecessary patient identifiers** — the register needs counts, risk rationale and notification evidence; keep affected-person data in the restricted breach case file.
- **Letting training or risk reviews drift without a schedule** — the rule requires a risk analysis, evaluation and a training program, but does not prescribe an "annual" calendar; set and document risk-based review dates and review them.

## Gotchas

- **HIPAA and the FTC Health Breach Notification Rule do not generally overlap**: the FTC rule covers certain non-HIPAA vendors of personal health records and related entities, while HIPAA covers covered entities and business associates. If a vendor acts solely as a HIPAA business associate, the FTC rule does not apply; if it operates a consumer health app outside HIPAA, the FTC rule may.
- **Business associate vs conduit**: a vendor that merely transmits PHI as a conduit (for example, an internet service provider or postal service) may fall outside the business associate definition, but a cloud storage provider that stores ePHI typically acts as a business associate and needs a BAA. Evaluate function, not the vendor label.
- **Discovery starts the clock**: a breach is treated as discovered on the first day it is known or would have been known with reasonable diligence to any workforce member or agent (164.404(a)(2)). Do not reset the date when an investigation starts.
- **The risk assessment is not a get-out-of-notification form**: 164.402(2) presumes a breach unless the entity demonstrates a low probability of compromise based on the nature and extent of PHI, the unauthorized recipient, whether the PHI was actually acquired or viewed, and the extent of mitigation. Document the analysis contemporaneously.
- **The 2026 HIPAA final rule was the Privacy Rule, not the Security Rule**: 91 FR 74848 (19 November 2026) is effective 19 January 2027 with a 19 July 2027 compliance date and touches privacy provisions such as 164.514, 164.520, 164.524 and 164.526. The Security Rule update proposed at 90 FR 898 (6 January 2025) had not been finalized as of 26 December 2026; do not cite the proposal as current law.
- **Six-year documentation retention**: 164.316(b)(2)(i) requires retaining documentation required by Subpart C for six years from creation or the date last in effect, whichever is later. That is not a universal rule that every log line must be kept six years; align audit-log and evidence retention with that requirement plus state law, litigation holds and risk.
- **Cloudflare and D1 responsibilities**: Cloudflare's shared-responsibility and BAA terms cover the platform layer; the covered entity or business associate still owns access control, configuration, application logging, encryption choices, backups, incident response and the accuracy of its risk analysis. D1 tables are mutable; use access controls, audit logging and appropriate retention.
- **The consumer-app trap**: an app that stores a user's own health data with no covered-entity relationship may still be subject to the FTC Act, the FTC Health Breach Notification Rule and state privacy/breach statutes. HIPAA compliance alone is not a universal health-privacy program.

## Related

- [HIPAA PHI Handling](hipaa-phi-handling.md)
- [HIPAA Administrative Safeguards](hipaa-administrative-safeguards.md)
- [HIPAA Physical Safeguards](hipaa-physical-safeguards.md)
- [HIPAA Technical Safeguards](hipaa-technical-safeguards.md)
- [HIPAA Audit Controls](hipaa-audit-controls.md)
- [HIPAA Breach Notification Workflow on Cloudflare Workers](hipaa-breach-notification-workers.md)
- [HIPAA Immutable PHI Access Log — D1 + Workers](hipaa-immutable-access-log-d1-workers.md)
- [HIPAA-Compliant Audit Logging in Cloudflare Workers with D1](workers-hipaa-audit-log-d1.md)
- [HIPAA PHI Access Logging with Workers + D1](workers-hipaa-phi-access-logging-d1.md)
- [Audit Log Mandatory](audit-log-mandatory.md)
- [Data Classification Policy](data-classification-policy.md)

## Sources

- 45 CFR Part 160, general administrative requirements: https://www.ecfr.gov/current/title-45/subtitle-A/subchapter-C/part-160
- 45 CFR Part 164, Security and Privacy: https://www.ecfr.gov/current/title-45/subtitle-A/subchapter-C/part-164
- 45 CFR Part 164 Subpart C, Security Standards: https://www.ecfr.gov/current/title-45/subtitle-A/subchapter-C/part-164/subpart-C
- 45 CFR Part 164 Subpart D, Breach Notification: https://www.ecfr.gov/current/title-45/subtitle-A/subchapter-C/part-164/subpart-D
- HHS HIPAA Security Rule: https://www.hhs.gov/hipaa/for-professionals/security/index.html
- HHS HIPAA Privacy Rule: https://www.hhs.gov/hipaa/for-professionals/privacy/index.html
- HHS HIPAA Breach Notification Rule: https://www.hhs.gov/hipaa/for-professionals/breach-notification/index.html
- HHS HIPAA Covered Entities and Business Associates: https://www.hhs.gov/hipaa/for-professionals/covered-entities/index.html
- HHS HIPAA Security Rule guidance: https://www.hhs.gov/hipaa/for-professionals/security/guidance/index.html
- FTC Health Breach Notification Rule: https://www.ftc.gov/legal-library/browse/rules/health-breach-notification-rule
- FTC Health Breach Notification Rule: The Basics for Business: https://www.ftc.gov/business-guidance/resources/health-breach-notification-rule-basics-business
- Federal Register, HIPAA Privacy Rule final rule (91 FR 74848, 19 November 2026): https://www.govinfo.gov/content/pkg/FR-2026-11-19/html/2026-23429.htm
- Federal Register, proposed HIPAA Security Rule update (90 FR 898, 6 January 2025): https://www.federalregister.gov/documents/2025/01/06/2024-30983/hipaa-security-rule-to-strengthen-the-cybersecurity-of-electronic-protected-health-information
