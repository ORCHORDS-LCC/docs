# hipaa-administrative-safeguards

**Issue:** Implementing HIPAA Security Rule administrative safeguards (45 CFR 164.308)
**Date:** 2026-08-11
**Status:** documented

## Status correction

Corrected on 2026-12-26 against 45 CFR Parts 160 and 164, in particular 45 CFR 164.306 and 164.308, plus 164.314 and 164.504(e), HHS OCR guidance, and the current rulemaking status as of 26 December 2026.

Earlier revisions called the administrative safeguards "9 required standards", described an "annual" risk analysis and "annual" training with 30-day new-hire and policy-change deadlines, required termination access revocation "within 24 hours", said risk analysis must be updated annually, required documentation of all non-breach incidents, and paraphrased the standards without the Required/Addressable distinction. Corrected positions:

- **Nine standards, not nine identical "required" rules**: 45 CFR 164.308(a) contains eight standards: Security Management Process, Assigned Security Responsibility, Workforce Security, Information Access Management, Security Awareness and Training, Security Incident Procedures, Contingency Plan and Evaluation; 164.308(b) adds Business Associate Contracts and Other Arrangements. Standards are required, but many implementation specifications are marked Addressable (164.306(d)); addressable does not mean optional.
- **Risk analysis has no "annual" deadline**: 164.308(a)(1)(ii)(A) requires an accurate and thorough assessment of potential risks and vulnerabilities to the confidentiality, integrity and availability of ePHI. Risk management (B), sanction policy (C) and information system activity review (D) are required. The rule sets no annual frequency; 164.308(a)(8) requires a periodic technical and non-technical evaluation, initially and in response to environmental or operational changes. A documented risk-based cadence (for example, annual review as an organizational policy) is good governance, but it is not a regulatory quotation.
- **Assigned security responsibility**: 164.308(a)(2) requires identifying the security official responsible for developing and implementing the policies and procedures required by Subpart C. The rule does not prescribe the title "Security Officer" or a particular reporting line; document the named role, scope and contact.
- **Workforce security and termination**: 164.308(a)(3) requires policies to ensure appropriate access and prevent those without access from obtaining it. Authorization/supervision, workforce clearance and termination procedures are addressable implementation specifications. The rule does not specify a 24-hour revocation deadline; set and document a risk-based revocation time (for example, same business day for high-risk access) and verify completion.
- **Information access management**: 164.308(a)(4) requires policies for authorizing ePHI access consistent with the Privacy Rule's applicable requirements. Clearinghouse isolation is a required specification where a clearinghouse is part of a larger organization; access authorization and access establishment/modification are addressable. Align role design with the minimum-necessary requirements in 164.514(d) and the privacy disclosures rules.
- **Security awareness and training**: 164.308(a)(5) requires a training program for all workforce members, including management. Security reminders, protection from malicious software, log-in monitoring and password management are addressable specifications. The rule sets no annual, 30-day new-hire or 30-day policy-change deadlines; document the risk-based cadence and completion records. Training and sanction policies are administrative controls, not technical guarantees.
- **Security incident procedures**: 164.308(a)(6) requires policies to address security incidents and a required response-and-reporting specification: identify and respond to suspected or known incidents, mitigate harmful effects to the extent practicable, and document incidents and their outcomes. The rule does not require documenting every non-incident event, but recording suspected and confirmed incidents is the defensible practice. Breach notification duties are separate under Subpart D.
- **Contingency plan**: 164.308(a)(7) requires a data backup plan, disaster recovery plan and emergency mode operation plan (required specifications). Testing and revision procedures and applications/data criticality analysis are addressable. The rule does not set a fixed test frequency or a 72-hour restoration deadline in the current rule; the January 2025 proposed Security Rule included a 72-hour restoration proposal, but it is not final as of 26 December 2026. Set risk-based backup and test schedules and retain evidence.
- **Evaluation**: 164.308(a)(8) requires a periodic technical and non-technical evaluation of how security policies and procedures meet Subpart C, initially and after environmental or operational changes. It does not say "annual"; schedule evaluations after material changes (new cloud service, new data flow, incident, acquisition) and at a documented periodic interval.
- **Business associate contracts**: 164.308(b)(1) requires satisfactory assurances before a covered entity permits a business associate to create, receive, maintain or transmit ePHI on its behalf; 164.308(b)(2) requires a business associate to obtain equivalent assurances from subcontractors; 164.308(b)(3) requires a written contract or other arrangement meeting 164.314(a). A covered entity is not required to obtain assurances directly from a subcontractor, but the contracting party must flow the obligations down. Content includes Security Rule compliance, incident and breach reporting, subcontractor flow-down, and the §164.504(e) privacy terms.
- **Current rulemaking**: the January 2025 Security Rule proposal (90 FR 898) remained proposed as of 26 December 2026; the November 2026 final rule at 91 FR 74848 amended the Privacy Rule and is effective 19 January 2027 with compliance due 19 July 2027. Design to the current rule and track the proposal separately.
- **Code and evidence**: replaced prose checklists with a D1 schema for security appointments, risk analyses, workforce access grants, security incidents and contingency tests; TypeScript validation and revocation helpers; Verification SQL, relative Related links and official sources.

## Symptom / Use-case

A platform team receives a security questionnaire that asks for its "HIPAA administrative safeguards". The response spreadsheet says: "annual risk assessment, annual training, security officer, BAA, incident response plan, 24-hour termination". Nobody can produce a dated risk analysis, training records, an access-revocation confirmation, a tested backup restore or a written contingency plan. The team needs a register that shows who owns the security program, when risk analyses and evaluations happened, who has ePHI access and when it was revoked, what incidents occurred, and when contingency plans were tested.

The platform needs a schema-backed administrative safeguard register with server-side validation, explicit access revocation timestamps, and a review calendar that is risk-based rather than copied from invented statutory deadlines.

## Context

Key requirements in force on 26 December 2026:

- **45 CFR 164.306(a), (d)** — general requirements and the Required/Addressable assessment framework; 164.316(a), (b) — policies and procedures, written documentation, availability, updates and six-year retention for required documentation.
- **45 CFR 164.308(a)(1)** — Security Management Process: required risk analysis, risk management, sanction policy and information system activity review.
- **45 CFR 164.308(a)(2)** — Assigned Security Responsibility.
- **45 CFR 164.308(a)(3), (a)(4)** — Workforce Security and Information Access Management, including clearinghouse isolation and access authorization/revocation specifications.
- **45 CFR 164.308(a)(5)** — Security Awareness and Training.
- **45 CFR 164.308(a)(6)** — Security Incident Procedures, including response and reporting.
- **45 CFR 164.308(a)(7), (a)(8)** — Contingency Plan and Evaluation.
- **45 CFR 164.308(b)** — Business Associate Contracts and Other Arrangements; 164.314(a) and 164.504(e) — contract content and organizational requirements.
- **45 CFR 164.402, 164.404, 164.410** — breach definition, discovery, individual notice and business-associate reporting.
- **45 CFR 164.514(d)** — minimum necessary for workforce access and disclosures.
- **Current reform status** — Security Rule proposal 90 FR 898 (6 January 2025) not final as of 26 December 2026; Privacy Rule final rule 91 FR 74848 (19 November 2026) effective 19 January 2027/compliance 19 July 2027.

## 1. Schema — Appointments, Risk Analyses, Access Grants, Incidents and Contingency Tests

```sql
-- migrations/0001_hipaa_administrative.sql
PRAGMA foreign_keys = ON;

CREATE TABLE IF NOT EXISTS security_appointments (
  id            TEXT PRIMARY KEY,
  official_ref  TEXT NOT NULL CHECK (length(trim(official_ref)) > 0),
  scope_summary TEXT NOT NULL CHECK (length(trim(scope_summary)) > 0),
  appointed_at  INTEGER NOT NULL CHECK (appointed_at > 0),
  ended_at      INTEGER,
  active        INTEGER NOT NULL DEFAULT 1 CHECK (active IN (0, 1)),
  created_at    INTEGER NOT NULL DEFAULT (unixepoch()),
  CHECK (ended_at IS NULL OR ended_at > appointed_at),
  CHECK ((active = 1 AND ended_at IS NULL) OR (active = 0 AND ended_at IS NOT NULL))
);
CREATE UNIQUE INDEX IF NOT EXISTS idx_security_appointments_active
  ON security_appointments(active) WHERE active = 1;

CREATE TABLE IF NOT EXISTS risk_analyses (
  id                  TEXT PRIMARY KEY,
  scope_description   TEXT NOT NULL CHECK (length(trim(scope_description)) > 0),
  performed_at        INTEGER NOT NULL CHECK (performed_at > 0),
  methodology         TEXT NOT NULL CHECK (length(trim(methodology)) > 0),
  findings_summary    TEXT NOT NULL CHECK (length(trim(findings_summary)) > 0),
  reviewed_by         TEXT NOT NULL CHECK (length(trim(reviewed_by)) > 0),
  next_review_at      INTEGER NOT NULL CHECK (next_review_at > performed_at),
  created_at          INTEGER NOT NULL DEFAULT (unixepoch())
);
CREATE INDEX IF NOT EXISTS idx_risk_analyses_next_review
  ON risk_analyses(next_review_at);

CREATE TABLE IF NOT EXISTS risk_management_actions (
  id              TEXT PRIMARY KEY,
  analysis_id     TEXT NOT NULL REFERENCES risk_analyses(id),
  finding_summary TEXT NOT NULL CHECK (length(trim(finding_summary)) > 0),
  action_plan     TEXT NOT NULL CHECK (length(trim(action_plan)) > 0),
  status          TEXT NOT NULL CHECK (status IN ('open', 'in_progress', 'completed')),
  due_at          INTEGER NOT NULL CHECK (due_at > 0),
  completed_at    INTEGER,
  CHECK (status != 'completed' OR completed_at IS NOT NULL)
);
CREATE INDEX IF NOT EXISTS idx_risk_management_actions_status
  ON risk_management_actions(status, due_at);

CREATE TABLE IF NOT EXISTS workforce_access_grants (
  id             TEXT PRIMARY KEY,
  worker_ref     TEXT NOT NULL CHECK (length(trim(worker_ref)) > 0),
  role_code      TEXT NOT NULL CHECK (length(trim(role_code)) > 0),
  ephi_scope     TEXT NOT NULL CHECK (length(trim(ephi_scope)) > 0),
  granted_at     INTEGER NOT NULL CHECK (granted_at > 0),
  expires_at     INTEGER,
  revoked_at     INTEGER,
  revoked_reason TEXT,
  created_at     INTEGER NOT NULL DEFAULT (unixepoch()),
  CHECK (expires_at IS NULL OR expires_at > granted_at),
  CHECK (revoked_at IS NULL OR revoked_at >= granted_at),
  CHECK ((revoked_at IS NULL AND revoked_reason IS NULL)
      OR (revoked_at IS NOT NULL AND length(trim(COALESCE(revoked_reason, ''))) > 0))
);
CREATE INDEX IF NOT EXISTS idx_workforce_access_worker
  ON workforce_access_grants(worker_ref, revoked_at);

CREATE TABLE IF NOT EXISTS security_incidents (
  id                 TEXT PRIMARY KEY,
  incident_ref       TEXT NOT NULL UNIQUE CHECK (length(trim(incident_ref)) > 0),
  discovered_at      INTEGER NOT NULL CHECK (discovered_at > 0),
  description        TEXT NOT NULL CHECK (length(trim(description)) > 0),
  contained_at       INTEGER,
  mitigation_summary TEXT,
  outcome_summary    TEXT NOT NULL CHECK (length(trim(outcome_summary)) > 0),
  reportable_breach  INTEGER NOT NULL DEFAULT 0 CHECK (reportable_breach IN (0, 1)),
  recorded_by        TEXT NOT NULL CHECK (length(trim(recorded_by)) > 0),
  created_at         INTEGER NOT NULL DEFAULT (unixepoch()),
  CHECK (contained_at IS NULL OR contained_at >= discovered_at)
);
CREATE INDEX IF NOT EXISTS idx_security_incidents_status
  ON security_incidents(discovered_at DESC);

CREATE TABLE IF NOT EXISTS contingency_tests (
  id            TEXT PRIMARY KEY,
  plan_type     TEXT NOT NULL CHECK (plan_type IN ('backup_restore', 'disaster_recovery', 'emergency_mode', 'evaluation')),
  tested_at     INTEGER NOT NULL CHECK (tested_at > 0),
  result        TEXT NOT NULL CHECK (result IN ('passed', 'failed', 'partial')),
  findings      TEXT NOT NULL CHECK (length(trim(findings)) > 0),
  reviewed_by   TEXT NOT NULL CHECK (length(trim(reviewed_by)) > 0),
  next_test_at  INTEGER NOT NULL CHECK (next_test_at > tested_at),
  created_at    INTEGER NOT NULL DEFAULT (unixepoch())
);
CREATE INDEX IF NOT EXISTS idx_contingency_tests_next
  ON contingency_tests(next_test_at);
```

The partial unique index on `security_appointments(active) WHERE active = 1` keeps one current security official while preserving history. Risk analyses link to remediation actions so an open finding is visible instead of buried in a narrative document.

## 2. TypeScript — Appointments, Risk Analysis, Access and Incidents

```typescript
// src/hipaa/administrative.ts
export interface Env {
  DB: D1Database;
}

function requireText(value: string, field: string, maxLength = 500): string {
  const trimmed = value.trim();
  if (!trimmed || trimmed.length > maxLength) {
    throw new Error(`${field} must be between 1 and ${maxLength} characters`);
  }
  return trimmed;
}

export async function recordRiskAnalysis(
  env: Env,
  input: {
    scopeDescription: string;
    performedAt: number;
    methodology: string;
    findings: Array<{ finding: string; plan: string; dueAt: number }>;
    reviewedBy: string;
    nextReviewAt: number;
  },
  now = Math.floor(Date.now() / 1000),
): Promise<{ analysisId: string; actionIds: string[] }> {
  if (!Number.isInteger(input.performedAt) || input.performedAt <= 0 || input.performedAt > now) {
    throw new Error('performedAt must be a valid past Unix timestamp');
  }
  if (!Number.isInteger(input.nextReviewAt) || input.nextReviewAt <= input.performedAt) {
    throw new Error('nextReviewAt must be after performedAt');
  }
  if (input.findings.length === 0) {
    throw new Error('at least one risk finding and action is required');
  }
  const analysisId = crypto.randomUUID();
  const actionIds: string[] = [];
  const statements: D1PreparedStatement[] = [
    env.DB.prepare(
      `INSERT INTO risk_analyses
         (id, scope_description, performed_at, methodology, findings_summary,
          reviewed_by, next_review_at, created_at)
       VALUES (?, ?, ?, ?, ?, ?, ?, ?)`,
    ).bind(
      analysisId,
      requireText(input.scopeDescription, 'scopeDescription', 1000),
      input.performedAt,
      requireText(input.methodology, 'methodology', 1000),
      input.findings.map((item) => item.finding.trim()).join('; ').slice(0, 4000),
      requireText(input.reviewedBy, 'reviewedBy'),
      input.nextReviewAt,
      now,
    ),
  ];
  for (const item of input.findings) {
    if (!Number.isInteger(item.dueAt) || item.dueAt <= input.performedAt) {
      throw new Error('each remediation dueAt must be after performedAt');
    }
    const actionId = crypto.randomUUID();
    actionIds.push(actionId);
    statements.push(
      env.DB.prepare(
        `INSERT INTO risk_management_actions
           (id, analysis_id, finding_summary, action_plan, status, due_at)
         VALUES (?, ?, ?, ?, 'open', ?)`,
      ).bind(
        actionId,
        analysisId,
        requireText(item.finding, 'finding', 1000),
        requireText(item.plan, 'action plan', 1000),
        item.dueAt,
      ),
    );
  }
  await env.DB.batch(statements);
  return { analysisId, actionIds };
}

export async function grantWorkforceAccess(
  env: Env,
  input: {
    workerRef: string;
    roleCode: string;
    ephiScope: string;
    grantedAt: number;
    expiresAt: number | null;
  },
): Promise<string> {
  if (!Number.isInteger(input.grantedAt) || input.grantedAt <= 0) {
    throw new Error('grantedAt must be a Unix timestamp');
  }
  if (input.expiresAt !== null && (!Number.isInteger(input.expiresAt) || input.expiresAt <= input.grantedAt)) {
    throw new Error('expiresAt must be after grantedAt');
  }
  const id = crypto.randomUUID();
  await env.DB.prepare(
    `INSERT INTO workforce_access_grants
       (id, worker_ref, role_code, ephi_scope, granted_at, expires_at, created_at)
     VALUES (?, ?, ?, ?, ?, ?, ?)`,
  )
    .bind(
      id,
      requireText(input.workerRef, 'workerRef'),
      requireText(input.roleCode, 'roleCode', 100),
      requireText(input.ephiScope, 'ephiScope', 1000),
      input.grantedAt,
      input.expiresAt,
      input.grantedAt,
    )
    .run();
  return id;
}

export async function revokeWorkforceAccess(
  env: Env,
  grantId: string,
  reason: string,
  now = Math.floor(Date.now() / 1000),
): Promise<boolean> {
  const result = await env.DB.prepare(
    `UPDATE workforce_access_grants
        SET revoked_at = ?, revoked_reason = ?
      WHERE id = ? AND revoked_at IS NULL`,
  )
    .bind(now, requireText(reason, 'reason'), grantId)
    .run();
  return result.meta.changes === 1;
}

export async function recordSecurityIncident(
  env: Env,
  input: {
    incidentRef: string;
    discoveredAt: number;
    description: string;
    containedAt: number | null;
    mitigationSummary: string | null;
    outcomeSummary: string;
    reportableBreach: boolean;
    recordedBy: string;
  },
): Promise<string> {
  if (!Number.isInteger(input.discoveredAt) || input.discoveredAt <= 0) {
    throw new Error('discoveredAt must be a Unix timestamp');
  }
  if (input.containedAt !== null && input.containedAt < input.discoveredAt) {
    throw new Error('containedAt cannot precede discoveredAt');
  }
  const id = crypto.randomUUID();
  await env.DB.prepare(
    `INSERT INTO security_incidents
       (id, incident_ref, discovered_at, description, contained_at,
        mitigation_summary, outcome_summary, reportable_breach, recorded_by)
     VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)`,
  )
    .bind(
      id,
      requireText(input.incidentRef, 'incidentRef'),
      input.discoveredAt,
      requireText(input.description, 'description', 2000),
      input.containedAt,
      input.mitigationSummary ? input.mitigationSummary.trim().slice(0, 2000) : null,
      requireText(input.outcomeSummary, 'outcomeSummary', 2000),
      input.reportableBreach ? 1 : 0,
      requireText(input.recordedBy, 'recordedBy'),
    )
    .run();
  return id;
}
```

A security official is recorded separately with `security_appointments`; the code refuses to create a risk analysis with no remediation action and records each action in the same D1 transaction as the analysis. Risk-analysis frequency is an organizational decision recorded in the analysis register, not an invented "annual" API rule; still, review overdue rows in Verification and the periodic evaluation in `contingency_tests` with `plan_type = 'evaluation'`.

## 3. Verification

```sql
-- 1. Current security official and appointment history.
SELECT official_ref, scope_summary,
       datetime(appointed_at, 'unixepoch') AS appointed_utc,
       active, datetime(ended_at, 'unixepoch') AS ended_utc
  FROM security_appointments
 ORDER BY active DESC, appointed_at DESC;

-- 2. Risk analyses due for review and incomplete remediation actions.
SELECT a.id, a.reviewed_by,
       datetime(a.performed_at, 'unixepoch') AS performed_utc,
       datetime(a.next_review_at, 'unixepoch') AS next_review_utc,
       SUM(CASE WHEN m.status != 'completed' THEN 1 ELSE 0 END) AS open_actions
  FROM risk_analyses a
  LEFT JOIN risk_management_actions m ON m.analysis_id = a.id
 GROUP BY a.id
 ORDER BY a.next_review_at ASC;

-- 3. Overdue risk-management actions.
SELECT a.id AS analysis_id, m.finding_summary, m.status,
       datetime(m.due_at, 'unixepoch') AS due_utc
  FROM risk_management_actions m
  JOIN risk_analyses a ON a.id = m.analysis_id
 WHERE m.status != 'completed'
   AND m.due_at <= unixepoch('now')
 ORDER BY m.due_at ASC;

-- 4. Active ePHI access grants and expired grants not yet revoked.
SELECT worker_ref, role_code, ephi_scope,
       datetime(granted_at, 'unixepoch') AS granted_utc,
       datetime(expires_at, 'unixepoch') AS expires_utc
  FROM workforce_access_grants
 WHERE revoked_at IS NULL
   AND expires_at IS NOT NULL
   AND expires_at <= unixepoch('now')
 ORDER BY expires_at ASC;

-- 5. Security incidents and breach-notification flag.
SELECT incident_ref, reportable_breach, recorded_by,
       datetime(discovered_at, 'unixepoch') AS discovered_utc,
       datetime(contained_at, 'unixepoch') AS contained_utc,
       outcome_summary
  FROM security_incidents
 ORDER BY discovered_at DESC
 LIMIT 50;

-- 6. Contingency and evaluation tests overdue for the next cycle.
SELECT plan_type, result, reviewed_by,
       datetime(tested_at, 'unixepoch') AS tested_utc,
       datetime(next_test_at, 'unixepoch') AS next_test_utc
  FROM contingency_tests
 WHERE next_test_at <= unixepoch('now')
 ORDER BY next_test_at ASC;
```

## Anti-patterns

- **Writing "annual risk assessment" without a dated analysis and remediation actions** — the rule requires an accurate, thorough risk analysis and risk management; the evidence is the analysis, findings, owners, due dates and completion, not a calendar claim.
- **Treating addressable implementation specifications as optional** — assess each specification, implement it where reasonable and appropriate, or document why not and implement an equivalent alternative where reasonable (164.306(d)(3)).
- **Leaving access active after termination** — revocation is an addressable termination procedure; execute it promptly, record the time and reason, and review for stale or expired grants.
- **Recording training completion without content, date or verification** — document who completed what and when; training cadence is risk-based, not a fixed 30-day or annual statutory quote.
- **Having a security official in name only** — record the named official, scope and appointment date; ensure the person has authority and resources to implement the program.
- **Ignoring suspected incidents until a breach is confirmed** — 164.308(a)(6) covers suspected or known security incidents: identify, respond, mitigate and document the incident and outcome; separate breach notification analysis runs in parallel.
- **A contingency plan that has never been tested** — backup, disaster recovery and emergency mode plans are required; testing/revision and criticality analysis are addressable but are strong evidence of readiness.
- **Skipping evaluation after major changes** — a new cloud service, database, vendor, acquisition or incident should trigger a technical and non-technical evaluation under 164.308(a)(8).
- **Relying on a subcontractor assurance obtained only by the covered entity** — the business associate must itself obtain satisfactory assurances from its subcontractors that create, receive, maintain or transmit ePHI (164.308(b)(2)).
- **Quoting the 2025 Security Rule proposal as current law** — the 72-hour restoration, mandatory MFA and removal of the addressable category were proposals in 90 FR 898; the final rule was not published as of 26 December 2026.

## Gotchas

- **"Periodic" is not automatically "annual"**: 164.308(a)(8) requires a periodic technical and non-technical evaluation, initially and after environmental or operational changes. A documented annual cadence is defensible, but an event-driven trigger is also required; store both the cadence and change-triggered reviews.
- **The security official can be a role, not a specific title**: the rule requires identifying the security official responsible for development and implementation; document the person or role and how contact is maintained.
- **Workforce includes more than employees**: interns, contractors, volunteers and other persons under the entity's authority can be workforce members; access grants and training should cover them.
- **Business associate clauses have two sources**: the Security Rule's 164.308(b)/164.314(a) security terms and the Privacy Rule's 164.504(e) use/disclosure, reporting, access, amendment, accounting, Secretary-access and return/destruction terms both matter, and subcontractor flow-down applies.
- **Six-year documentation retention**: 164.316(b)(2)(i) requires retaining documentation required by Subpart C for six years from creation or the date last in effect, whichever is later; availability and update requirements in (b)(2)(ii)-(iii) also apply. Do not confuse this with a universal six-year retention for every raw log event.
- **Breach reporting is separate from incident documentation**: an incident may be contained without being a breach; a breach may require individual, media and HHS notice under Subpart D. Marking `reportable_breach` does not replace the breach risk assessment and notification workflow.
- **Proposed Security Rule changes**: 90 FR 898 (6 January 2025) proposed eliminating most addressable designations, requiring encryption and MFA, adding asset inventory/network segmentation and 72-hour restoration; it remained a proposal as of 26 December 2026. Track the Federal Register and Unified Agenda (RIN 0945-AA22) rather than assuming finalization.
- **Privacy Rule final rule timing**: the final rule at 91 FR 74848 (19 November 2026) is effective 19 January 2027 with compliance due 19 July 2027; it is a Privacy Rule update, not the Security Rule overhaul, and does not change 164.308.
- **Cloudflare shared responsibility**: administrative safeguards remain yours; a vendor BAA, encryption, backups and access controls cover platform layers only to the extent the contract and actual configuration say so. D1 rows remain mutable by credentials with database access.

## Related

- [HIPAA Compliance](hipaa-compliance.md)
- [HIPAA PHI Handling](hipaa-phi-handling.md)
- [HIPAA Physical Safeguards](hipaa-physical-safeguards.md)
- [HIPAA Technical Safeguards](hipaa-technical-safeguards.md)
- [HIPAA Audit Controls](hipaa-audit-controls.md)
- [HIPAA Breach Notification Workflow on Cloudflare Workers](hipaa-breach-notification-workers.md)
- [HIPAA PHI Access Logging with Workers + D1](workers-hipaa-phi-access-logging-d1.md)
- [Audit Log Mandatory](audit-log-mandatory.md)

## Sources

- 45 CFR Part 164 Subpart C, Security Standards: https://www.ecfr.gov/current/title-45/subtitle-A/subchapter-C/part-164/subpart-C
- 45 CFR Part 164 Subpart E, Privacy Rule: https://www.ecfr.gov/current/title-45/subtitle-A/subchapter-C/part-164/subpart-E
- HHS HIPAA Security Rule: https://www.hhs.gov/hipaa/for-professionals/security/index.html
- HHS HIPAA Security Rule guidance: https://www.hhs.gov/hipaa/for-professionals/security/guidance/index.html
- HHS HIPAA Privacy Rule: https://www.hhs.gov/hipaa/for-professionals/privacy/index.html
- Federal Register, HIPAA Privacy Rule final rule (91 FR 74848, 19 November 2026): https://www.govinfo.gov/content/pkg/FR-2026-11-19/html/2026-23429.htm
- Federal Register, proposed HIPAA Security Rule update (90 FR 898, 6 January 2025): https://www.federalregister.gov/documents/2025/01/06/2024-30983/hipaa-security-rule-to-strengthen-the-cybersecurity-of-electronic-protected-health-information
- Cloudflare D1 documentation: https://developers.cloudflare.com/d1/
