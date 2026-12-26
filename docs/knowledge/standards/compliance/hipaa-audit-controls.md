# hipaa-audit-controls

**Issue:** Implementing HIPAA Security Rule audit control requirements (45 CFR 164.312(b))
**Date:** 2026-08-11
**Status:** documented

## Status correction

Corrected on 2026-12-26 against 45 CFR Parts 160 and 164, in particular 45 CFR 160.103, 164.306, 164.308(a)(1)(ii)(D), 164.312(b) and 164.316, HHS OCR guidance, NIST SP 800-66 Rev. 2 and the current rulemaking status as of 26 December 2026.

Earlier revisions presented a fixed list of "required audit events", a six-year log retention floor, weekly and monthly review cadences, and write-once/tamper-evident storage as if each were quoted from the Security Rule, and listed specific commercial products. Corrected positions:

- **164.312(b) is a standard without separately lettered specifications**: it requires hardware, software and/or procedural mechanisms that record and examine activity in information systems that contain or use ePHI. The regulation does not enumerate a statutory event list, does not set a fixed review interval and does not set a fixed retention period for every log line.
- **NIST SP 800-66 Rev. 2 is practical guidance, not binding rule text**: the final guide (14 February 2024) lists implementation considerations and example event categories such as logins, ePHI access, administrative activity and network events. Those examples help design an audit programme but do not create separate legal mandates.
- **The six-year retention requirement is about documentation**: 164.316(b)(2)(i) requires retaining documentation required by Subpart C for six years from the date of creation or the date last in effect, whichever is later. That is not a blanket statutory rule that every application log must be kept six years; audit records still need a documented retention schedule that covers required documentation, ePHI, legal holds, investigation needs and state law.
- **Logs containing identifiers can be PHI**: 45 CFR 160.103 defines protected health information as individually identifiable health information transmitted or maintained in any form or medium. An audit record that links a patient identifier to an action is ePHI and needs the same confidentiality, integrity and access controls as the underlying record. Design audit rows to minimize patient identifiers and avoid storing clinical content.
- **Tamper-evident or write-once storage is good practice, not quoted rule text**: 164.312(c)(1) requires policies and procedures protecting ePHI from improper alteration or destruction, and 164.312(b) requires mechanisms to record and examine activity. Append-only tables, hash chaining and separate storage accounts support those outcomes, but the rule does not use the phrases "write-once" or "Object Lock". D1 is mutable; R2 bucket locks are retention rules that can be changed, not immutable WORM storage. Do not describe either service as inherently tamper-proof.
- **Review and alerting are operational choices**: 164.308(a)(1)(ii)(D) requires regular review of information system activity such as audit logs, access reports and incident tracking, and 164.312(b)'s "examine" language points the same way. A threshold such as more than three failed logins, off-hours alerts, weekly privileged-access review and monthly anomaly review are reasonable local choices to document in policy; they are not regulatory numbers.
- **Infrastructure names are examples, not mandates**: CloudTrail, Splunk, Elasticsearch and similar products are not named by the rule. A D1 audit-event table, Cloudflare Workers logging and optional export to a separate destination are implementation options that should follow the risk analysis.
- **Current rulemaking**: the January 2025 proposed Security Rule (90 FR 898, RIN 0945-AA22) remained a proposal as of 26 December 2026 and did not change 164.312(b). The November 2026 final rule (91 FR 74848) amended the HIPAA Privacy Rule (effective 19 January 2027, compliance 19 July 2027), not the Security Rule.
- **Code and evidence**: replaced the prose event checklist with a D1 schema for audit events, alert rules, triggered alerts and review cycles; TypeScript helpers for event capture, alert evaluation and review recording; Verification SQL, relative Related links and official sources.

## Symptom / Use-case

An engineering team is asked how it satisfies HIPAA audit controls. Its runbook says "log all required events for six years, alert after three failed logins and review weekly", but the application only writes a request log with user identifiers and has no recorded review. The compliance lead cannot show which events were examined, what was found, whether alerts were triaged or how log retention was decided.

The team needs an audit-event store that records actor, action, outcome, resource reference and correlation ID without copying clinical content; configurable alert rules whose triggers are recorded; and review-cycle records with reviewer, period, scope, findings and follow-up reference.

## Context

Key requirements in force on 26 December 2026:

- **45 CFR 164.312(b)**: Audit Controls — implement hardware, software and/or procedural mechanisms that record and examine activity in information systems that contain or use ePHI.
- **45 CFR 164.308(a)(1)(ii)(D)**: required information system activity review — regularly review records of information system activity such as audit logs, access reports and incident tracking reports.
- **45 CFR 164.308(a)(1)(ii)(A)-(B)**: required risk analysis and risk management; audit scope, retention and alert thresholds belong in that risk-based programme.
- **45 CFR 164.312(c)(1)**: Integrity — policies and procedures protecting ePHI from improper alteration or destruction.
- **45 CFR 164.316(b)(2)(i)**: retain documentation required by Subpart C for six years from creation or last in effect; **164.316(b)(1)(ii)** covers records of actions, activities or assessments.
- **45 CFR 160.103**: PHI definition; audit logs that identify patients are ePHI.
- **NIST SP 800-66 Rev. 2 (14 February 2024)**: non-binding implementation guide for the Security Rule.
- **Current rulemaking**: Security Rule proposal 90 FR 898 (6 January 2025) not final as of 26 December 2026; Privacy Rule final rule 91 FR 74848 (19 November 2026) effective 19 January 2027/compliance 19 July 2027.

## 1. Schema — Audit Events, Alert Rules, Alerts and Review Cycles

```sql
-- migrations/0001_hipaa_audit_controls.sql
PRAGMA foreign_keys = ON;

CREATE TABLE IF NOT EXISTS audit_events (
  id             TEXT PRIMARY KEY,
  occurred_at    INTEGER NOT NULL CHECK (occurred_at > 0),
  recorded_at    INTEGER NOT NULL DEFAULT (unixepoch()),
  actor_ref      TEXT NOT NULL CHECK (length(trim(actor_ref)) > 0),
  actor_type     TEXT NOT NULL CHECK (actor_type IN ('workforce', 'service', 'patient', 'external')),
  action         TEXT NOT NULL CHECK (action IN (
                   'login',
                   'logout',
                   'phi_read',
                   'phi_create',
                   'phi_update',
                   'phi_delete',
                   'phi_export',
                   'admin_action',
                   'config_change',
                   'access_denied'
                 )),
  outcome        TEXT NOT NULL CHECK (outcome IN ('success', 'failure', 'denied')),
  resource_ref   TEXT NOT NULL CHECK (length(trim(resource_ref)) > 0),
  source_ref     TEXT,
  correlation_id TEXT NOT NULL CHECK (length(trim(correlation_id)) > 0),
  contains_phi   INTEGER NOT NULL DEFAULT 1 CHECK (contains_phi IN (0, 1)),
  CHECK (contains_phi = 0 OR resource_ref != '')
);
CREATE INDEX IF NOT EXISTS idx_audit_events_occurred
  ON audit_events(occurred_at DESC);
CREATE INDEX IF NOT EXISTS idx_audit_events_actor
  ON audit_events(actor_ref, occurred_at DESC);
CREATE INDEX IF NOT EXISTS idx_audit_events_action
  ON audit_events(action, outcome, occurred_at DESC);

CREATE TABLE IF NOT EXISTS audit_alert_rules (
  id              TEXT PRIMARY KEY,
  rule_code       TEXT NOT NULL UNIQUE CHECK (length(trim(rule_code)) > 0),
  description     TEXT NOT NULL CHECK (length(trim(description)) > 0),
  condition_kind  TEXT NOT NULL CHECK (condition_kind IN (
                    'failed_logins',
                    'bulk_export',
                    'privileged_access',
                    'access_denied_spike'
                  )),
  threshold_count INTEGER NOT NULL CHECK (threshold_count > 0),
  window_seconds  INTEGER NOT NULL CHECK (window_seconds > 0),
  severity        TEXT NOT NULL CHECK (severity IN ('low', 'medium', 'high')),
  enabled         INTEGER NOT NULL DEFAULT 1 CHECK (enabled IN (0, 1)),
  owner_ref       TEXT NOT NULL CHECK (length(trim(owner_ref)) > 0),
  reviewed_at     INTEGER NOT NULL CHECK (reviewed_at > 0),
  next_review_at  INTEGER NOT NULL CHECK (next_review_at > reviewed_at),
  created_at      INTEGER NOT NULL DEFAULT (unixepoch())
);
CREATE INDEX IF NOT EXISTS idx_audit_alert_rules_review
  ON audit_alert_rules(next_review_at);

CREATE TABLE IF NOT EXISTS audit_alert_events (
  id              TEXT PRIMARY KEY,
  rule_id         TEXT NOT NULL REFERENCES audit_alert_rules(id),
  triggered_at    INTEGER NOT NULL CHECK (triggered_at > 0),
  window_start    INTEGER NOT NULL,
  window_end      INTEGER NOT NULL,
  match_count     INTEGER NOT NULL CHECK (match_count > 0),
  status          TEXT NOT NULL DEFAULT 'open' CHECK (status IN (
                    'open',
                    'acknowledged',
                    'closed_false_positive',
                    'closed_confirmed'
                  )),
  acknowledged_by TEXT,
  closed_at       INTEGER,
  triage_note     TEXT,
  CHECK (window_end > window_start),
  CHECK (status IN ('open', 'acknowledged')
         OR (closed_at IS NOT NULL AND length(trim(COALESCE(triage_note, ''))) > 0)),
  CHECK (status NOT IN ('acknowledged', 'closed_false_positive', 'closed_confirmed')
         OR length(trim(COALESCE(acknowledged_by, ''))) > 0)
);
CREATE INDEX IF NOT EXISTS idx_audit_alert_events_status
  ON audit_alert_events(status, triggered_at DESC);

CREATE TABLE IF NOT EXISTS audit_review_cycles (
  id                TEXT PRIMARY KEY,
  period_start      INTEGER NOT NULL CHECK (period_start > 0),
  period_end        INTEGER NOT NULL CHECK (period_end > period_start),
  reviewer_ref      TEXT NOT NULL CHECK (length(trim(reviewer_ref)) > 0),
  scope_summary     TEXT NOT NULL CHECK (length(trim(scope_summary)) > 0),
  events_reviewed   INTEGER NOT NULL CHECK (events_reviewed >= 0),
  alerts_opened     INTEGER NOT NULL CHECK (alerts_opened >= 0),
  findings_summary  TEXT NOT NULL CHECK (length(trim(findings_summary)) > 0),
  follow_up_required INTEGER NOT NULL DEFAULT 0 CHECK (follow_up_required IN (0, 1)),
  follow_up_ref     TEXT,
  reviewed_at       INTEGER NOT NULL CHECK (reviewed_at > 0),
  created_at        INTEGER NOT NULL DEFAULT (unixepoch()),
  CHECK (follow_up_required = 0 OR length(trim(COALESCE(follow_up_ref, ''))) > 0)
);
CREATE INDEX IF NOT EXISTS idx_audit_review_cycles_period
  ON audit_review_cycles(period_end DESC);
```

The `audit_events` row stores references and an outcome, not the patient's name, diagnosis or free-text clinical content; `contains_phi = 1` is the default because actor and resource references usually make the event ePHI. The check constraints encode local data-quality rules, not HIPAA thresholds. D1 enforces foreign keys by default, and `audit_alert_events.rule_id` points at a rule that should not be deleted while alerts exist.

## 2. TypeScript — Capture, Alert Evaluation and Review Recording

```ts
export type AuditAction =
  | 'login'
  | 'logout'
  | 'phi_read'
  | 'phi_create'
  | 'phi_update'
  | 'phi_delete'
  | 'phi_export'
  | 'admin_action'
  | 'config_change'
  | 'access_denied';

export type AuditOutcome = 'success' | 'failure' | 'denied';

export interface AuditEventInput {
  occurredAt?: number;
  actorRef: string;
  actorType: 'workforce' | 'service' | 'patient' | 'external';
  action: AuditAction;
  outcome: AuditOutcome;
  resourceRef: string;
  sourceRef?: string | null;
  correlationId: string;
  containsPhi?: boolean;
}

export async function appendAuditEvent(
  db: D1Database,
  input: AuditEventInput,
): Promise<string> {
  const actorRef = input.actorRef.trim();
  const resourceRef = input.resourceRef.trim();
  const correlationId = input.correlationId.trim();
  if (!actorRef || !resourceRef || !correlationId) {
    throw new Error('actorRef, resourceRef and correlationId are required');
  }
  const id = crypto.randomUUID();
  const occurredAt = input.occurredAt ?? Math.floor(Date.now() / 1000);
  await db
    .prepare(
      `INSERT INTO audit_events
         (id, occurred_at, actor_ref, actor_type, action, outcome,
          resource_ref, source_ref, correlation_id, contains_phi)
       VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)`,
    )
    .bind(
      id,
      occurredAt,
      actorRef,
      input.actorType,
      input.action,
      input.outcome,
      resourceRef,
      input.sourceRef ?? null,
      correlationId,
      input.containsPhi === false ? 0 : 1,
    )
    .run();
  return id;
}

export type AlertConditionKind =
  | 'failed_logins'
  | 'bulk_export'
  | 'privileged_access'
  | 'access_denied_spike';

export interface AlertRuleRow {
  id: string;
  condition_kind: AlertConditionKind;
  threshold_count: number;
  window_seconds: number;
  enabled: number;
}

function conditionSql(kind: AlertConditionKind): string {
  switch (kind) {
    case 'failed_logins':
      return "action = 'login' AND outcome = 'failure'";
    case 'bulk_export':
      return "action = 'phi_export' AND outcome = 'success'";
    case 'privileged_access':
      return "actor_type = 'workforce' AND action = 'admin_action'";
    case 'access_denied_spike':
      return "outcome = 'denied'";
  }
}

export async function evaluateAlertRule(
  db: D1Database,
  rule: AlertRuleRow,
  nowSeconds: number,
): Promise<string | null> {
  if (rule.enabled !== 1) return null;
  const windowStart = nowSeconds - rule.window_seconds;
  const where = conditionSql(rule.condition_kind);
  const row = await db
    .prepare(
      `SELECT COUNT(*) AS total
         FROM audit_events
        WHERE occurred_at >= ? AND occurred_at <= ? AND ${where}`,
    )
    .bind(windowStart, nowSeconds)
    .first<{ total: number }>();
  const total = row?.total ?? 0;
  if (total < rule.threshold_count) return null;
  const alertId = crypto.randomUUID();
  await db
    .prepare(
      `INSERT INTO audit_alert_events
         (id, rule_id, triggered_at, window_start, window_end, match_count, status)
       VALUES (?, ?, ?, ?, ?, ?, 'open')`,
    )
    .bind(alertId, rule.id, nowSeconds, windowStart, nowSeconds, total)
    .run();
  return alertId;
}

export interface AuditReviewInput {
  periodStart: number;
  periodEnd: number;
  reviewerRef: string;
  scopeSummary: string;
  eventsReviewed: number;
  alertsOpened: number;
  findingsSummary: string;
  followUpRequired: boolean;
  followUpRef?: string | null;
}

export async function recordReviewCycle(
  db: D1Database,
  input: AuditReviewInput,
): Promise<string> {
  if (input.periodEnd <= input.periodStart) {
    throw new Error('periodEnd must be later than periodStart');
  }
  const reviewerRef = input.reviewerRef.trim();
  const scopeSummary = input.scopeSummary.trim();
  const findingsSummary = input.findingsSummary.trim();
  const followUpRef = input.followUpRef?.trim() || null;
  if (!reviewerRef || !scopeSummary || !findingsSummary) {
    throw new Error('reviewerRef, scopeSummary and findingsSummary are required');
  }
  if (input.followUpRequired && !followUpRef) {
    throw new Error('followUpRef is required when followUpRequired is true');
  }
  const id = crypto.randomUUID();
  await db
    .prepare(
      `INSERT INTO audit_review_cycles
         (id, period_start, period_end, reviewer_ref, scope_summary,
          events_reviewed, alerts_opened, findings_summary,
          follow_up_required, follow_up_ref, reviewed_at)
       VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)`,
    )
    .bind(
      id,
      input.periodStart,
      input.periodEnd,
      reviewerRef,
      scopeSummary,
      input.eventsReviewed,
      input.alertsOpened,
      findingsSummary,
      input.followUpRequired ? 1 : 0,
      followUpRef,
      Math.floor(Date.now() / 1000),
    )
    .run();
  return id;
}
```

`appendAuditEvent` uses a parameterized insert and stores a generated identifier; it cannot make D1 rows immutable, so retention and separation controls belong in the architecture around the database. `evaluateAlertRule` counts events in the rule's own time window and records a triggered alert once per evaluation; schedule repeated evaluations at an interval appropriate to the rule and avoid duplicate alerts with a uniqueness rule if the schedule can overlap. `recordReviewCycle` refuses a follow-up flag without a reference so the review log shows where the issue was tracked.

## 3. Verification

```sql
-- 1. Audit event volume by action and outcome in the last 30 days.
SELECT action, outcome, COUNT(*) AS events,
       datetime(MIN(occurred_at), 'unixepoch') AS first_utc,
       datetime(MAX(occurred_at), 'unixepoch') AS last_utc
  FROM audit_events
 WHERE occurred_at >= unixepoch('now') - 2592000
 GROUP BY action, outcome
 ORDER BY events DESC;

-- 2. Denied access events in the last 7 days.
SELECT datetime(occurred_at, 'unixepoch') AS occurred_utc,
       actor_ref, actor_type, action, resource_ref, correlation_id
  FROM audit_events
 WHERE outcome = 'denied'
   AND occurred_at >= unixepoch('now') - 604800
 ORDER BY occurred_at DESC
 LIMIT 100;

-- 3. Administrative and configuration changes in the last 30 days.
SELECT datetime(occurred_at, 'unixepoch') AS occurred_utc,
       actor_ref, action, outcome, resource_ref, source_ref
  FROM audit_events
 WHERE action IN ('admin_action', 'config_change')
   AND occurred_at >= unixepoch('now') - 2592000
 ORDER BY occurred_at DESC
 LIMIT 100;

-- 4. Alert rules due for reassessment.
SELECT rule_code, condition_kind, threshold_count, window_seconds,
       severity, owner_ref,
       datetime(reviewed_at, 'unixepoch') AS reviewed_utc,
       datetime(next_review_at, 'unixepoch') AS next_review_utc
  FROM audit_alert_rules
 WHERE next_review_at <= unixepoch('now')
 ORDER BY next_review_at ASC;

-- 5. Open or acknowledged alerts that have not been closed.
SELECT alerts.id AS alert_id, rules.rule_code, rules.severity,
       datetime(alerts.triggered_at, 'unixepoch') AS triggered_utc,
       alerts.match_count, alerts.status, alerts.acknowledged_by
  FROM audit_alert_events AS alerts
  JOIN audit_alert_rules AS rules ON rules.id = alerts.rule_id
 WHERE alerts.status IN ('open', 'acknowledged')
 ORDER BY alerts.triggered_at ASC;

-- 6. Events recorded after the latest completed review period.
SELECT COUNT(*) AS events_since_review
  FROM audit_events
 WHERE occurred_at > (SELECT COALESCE(MAX(period_end), 0) FROM audit_review_cycles);
```

Verification queries are operational reports: they show whether events are arriving, whether denials or administrative actions need examination, whether alert rules and reviews are overdue against the entity's own schedule, and how many events accumulated since the last recorded review period. They do not define a regulatory retention period or review frequency.

## Anti-patterns

- **Copying the example event list into policy as "HIPAA-required events"** — 164.312(b) requires mechanisms that record and examine activity; NIST SP 800-66 and vendor checklists offer design examples, not statutory categories.
- **Treating six years as a blanket log-retention mandate** — 164.316(b)(2)(i) governs Subpart C documentation. Decide log retention through the risk analysis, legal holds and state law, and document the schedule.
- **Logging clinical content or full patient identifiers in free-text fields** — audit events need actor, action, resource reference and outcome; copying note text or full demographics turns every log into a broader PHI exposure.
- **Logging without review** — recording activity satisfies only part of 164.312(b)'s record-and-examine language; 164.308(a)(1)(ii)(D) requires regular review of information system activity. Store reviewer, period, scope, findings and follow-up.
- **Alert thresholds treated as legal numbers** — "more than three failed logins", off-hours alerts and weekly or monthly cycles are local policy choices; document why they fit the risk analysis and adjust them as threats change.
- **Calling D1 mandatory logs or R2 bucket locks "WORM"** — D1 rows are mutable and R2 bucket locks are retention rules that can be removed. Use append-only patterns, hash chaining, separate log accounts or exports where stronger evidence is needed, and describe their limits accurately.
- **Ignoring identifiers in audit rows** — a log entry that links a patient to a resource or action can be ePHI and needs access controls, encryption and retention treatment consistent with 45 CFR 160.103 and the risk analysis.
- **Assuming the 2025 Security Rule proposal is in force** — 90 FR 898 remained a proposal as of 26 December 2026; the November 2026 final rule addressed the Privacy Rule, not 164.312(b).

## Gotchas

- **"Record and examine" are two obligations in one standard**: event capture alone does not show examination. Pair append-style logging with a review record and alerts that lead to triage notes.
- **Log the decision as well as the attempt**: failed logins, denied PHI access and rejected break-glass attempts are often more useful to an investigation than successful reads, so record `outcome` on every event.
- **Resource references should be pseudonymous where possible**: a stable opaque `resource_ref` limits PHI spread in logs while still allowing an investigator to map the record through an access-controlled system.
- **Alert evaluation is not a cryptographic audit trail**: a rule that counts rows can miss events deleted by a privileged user. If the risk analysis calls for tamper evidence, add hash chaining or export to a separate controlled destination and verify the chain in a scheduled job.
- **Time windows need a consistent clock**: `occurred_at` is stored as Unix seconds; events emitted by clients with skewed clocks should be timestamped at the trusted boundary and labelled with the source, or alert counts will drift.
- **Review records need follow-up evidence**: when findings require remediation, store the ticket or risk-management reference in `follow_up_ref` so a later auditor can trace closure.
- **Retention deletion must be deliberate**: deleting audit rows by age should follow the documented schedule and legal hold check; an ad hoc `DELETE FROM audit_events` destroys the evidence the review programme depends on.
- **The November 2026 Privacy Rule final rule is separate**: 91 FR 74848 takes effect 19 January 2027 with compliance due 19 July 2027 and amends Privacy Rule provisions; it does not rewrite the 164.312(b) audit-controls standard.

## Related

- [HIPAA Compliance](hipaa-compliance.md)
- [HIPAA PHI Handling](hipaa-phi-handling.md)
- [HIPAA Administrative Safeguards](hipaa-administrative-safeguards.md)
- [HIPAA Physical Safeguards](hipaa-physical-safeguards.md)
- [HIPAA Technical Safeguards](hipaa-technical-safeguards.md)
- [HIPAA Breach Notification for Workers](hipaa-breach-notification-workers.md)
- [HIPAA Immutable PHI Access Log — D1 + Workers](hipaa-immutable-access-log-d1-workers.md)
- [HIPAA-Compliant Audit Logging in Cloudflare Workers with D1](workers-hipaa-audit-log-d1.md)
- [HIPAA PHI Access Logging with Workers + D1](workers-hipaa-phi-access-logging-d1.md)
- [Immutable Audit Log with Cloudflare R2](workers-audit-log-immutable-r2.md)
- [Mandatory Audit Log](audit-log-mandatory.md)

## Sources

- 45 CFR Part 160, general administrative requirements: https://www.ecfr.gov/current/title-45/subtitle-A/subchapter-C/part-160
- 45 CFR Part 164 Subpart C, Security Standards: https://www.ecfr.gov/current/title-45/subtitle-A/subchapter-C/part-164/subpart-C
- 45 CFR Part 164, Security and Privacy: https://www.ecfr.gov/current/title-45/subtitle-A/subchapter-C/part-164
- HHS HIPAA Security Rule: https://www.hhs.gov/hipaa/for-professionals/security/index.html
- HHS HIPAA Security Rule guidance: https://www.hhs.gov/hipaa/for-professionals/security/guidance/index.html
- NIST SP 800-66 Rev. 2, Implementing the HIPAA Security Rule: https://csrc.nist.gov/pubs/sp/800/66/r2/final
- NIST SP 800-66 Rev. 2 PDF: https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-66r2.pdf
- Federal Register, proposed HIPAA Security Rule update (90 FR 898, 6 January 2025): https://www.federalregister.gov/documents/2025/01/06/2024-30983/hipaa-security-rule-to-strengthen-the-cybersecurity-of-electronic-protected-health-information
- Federal Register, HIPAA Privacy Rule final rule (91 FR 74848, 19 November 2026): https://www.govinfo.gov/content/pkg/FR-2026-11-19/html/2026-23429.htm
- Cloudflare D1 documentation: https://developers.cloudflare.com/d1/
