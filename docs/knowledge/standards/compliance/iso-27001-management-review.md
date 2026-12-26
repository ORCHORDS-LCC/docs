# iso-27001-management-review

**Issue:** Conducting ISO 27001 Clause 9.3 management reviews of the ISMS
**Date:** 2026-08-11
**Status:** documented

## Status correction

Corrected on 2026-12-26 against ISO/IEC 27001:2022 Clauses 7.1, 7.5.3, 9.3.1, 9.3.2, 9.3.3, 10.1 and 10.2, and the ISO/IEC 27002:2022, ISO/IEC 27006-1:2024 and ISO/IEC 17021-1:2015 publications.

Earlier revisions stated that Clause 9.3 requires a management review at planned intervals with a minimum of annually, that a management review without CEO, COO or Board attendance is a minor nonconformity, that "resources needed" is a required Clause 9.3.3 output, that CISO signature is part of a minutes format, and that certification auditors will read minutes verbatim. The agenda also omitted Clause 9.3.2 c) and the four trend topics inside Clause 9.3.2 d). Corrected positions:

- **Clause 9.3.1 frequency**: top management shall review the organization's information security management system at planned intervals to ensure its continuing suitability, adequacy and effectiveness. The clause sets no minimum annual frequency and no recommended semi-annual cadence; the organization defines planned intervals in its ISMS processes and records the rationale.
- **Clause 9.3.2 inputs**: the management review shall include consideration of (a) the status of actions from previous management reviews; (b) changes in external and internal issues that are relevant to the ISMS; (c) changes in needs and expectations of interested parties that are relevant to the ISMS; (d) feedback on information security performance, including trends in (1) nonconformities and corrective actions, (2) monitoring and measurement results, (3) audit results and (4) fulfilment of information security objectives; (e) feedback from interested parties; (f) results of risk assessment and status of the risk treatment plan; and (g) opportunities for continual improvement.
- **Clause 9.3.3 results**: the results of the management review shall include decisions related to continual improvement opportunities and any needs for changes to the ISMS. Documented information shall be available as evidence of the results of management reviews. Resources needed is not a lettered output of 9.3.3; Clause 7.1 requires the organization to determine and provide resources, and resource decisions can be recorded within the decisions or change entries. The standard does not require a signature on minutes.
- **Top management participation**: Clause 9.3.1 assigns the review to top management. ISO/IEC 27001:2022 Clause 3 refers definitions to ISO/IEC 27000, where top management is the person or group directing and controlling the organization at the highest level. The standard does not list CEO, COO or Board as the only acceptable titles, and it does not define a minor nonconformity category. Record attendees, their role and their authority so the review demonstrates top management participation; the certification body assesses conformity and classifies findings under its accredited process.
- **Action tracking**: status of actions from previous reviews is an explicit 9.3.2 a) input. Owners, due dates, status and closure are local governance fields that make that input auditable; the standard does not require a specific tool or deadline.
- **Documented information**: attendance, inputs, decisions and evidence attachments are evidence of the review and fall under Clause 7.5.3 for control, protection, retention and disposition. They need not be verbatim transcripts, but they must show the review considered the required inputs and reached the required decisions.
- **Code and evidence**: replaced the prose agenda with `management_reviews`, `management_review_attendees`, `management_review_inputs`, `management_review_decisions` and `management_review_evidence`, helpers for scheduling, recording inputs and decisions, and closing a review only when the Clause 9.3.2 inputs, top management attendance and Clause 9.3.3 decisions are recorded, plus six Verification SQL queries.

## Symptom / Use-case

An organization's management review minutes are a single page of generic statements. The previous review had no recorded actions, the agenda did not include interested-party changes or performance trends, the actions agreed at the last review have no owners or due dates, and the document is signed by the CISO while the CEO attended only the first meeting. A certification readiness review asks how the review satisfies Clause 9.3.2 inputs and 9.3.3 results. You need:

- A review record linked to attendees, inputs, decisions and evidence.
- An enforced checklist for every Clause 9.3.2 a) to g) input, including the four trend categories.
- A top management attendance field that is separate from role title.
- Decision records for continual improvement opportunities and ISMS changes with owners and tracking.
- Verification queries for missing inputs, missing top management attendance, closed reviews with no decisions, overdue decisions, changes without a target and yearly review counts.

## Context

ISO/IEC 27001:2022 Clause 9.3 has three subclauses. Clause 9.3.1 states the top management review duty at planned intervals for continuing suitability, adequacy and effectiveness. Clause 9.3.2 lists the inputs in nine lettered items with four named trend categories inside item d). Clause 9.3.3 requires decisions on continual improvement opportunities and any needs for changes to the ISMS and requires documented information as evidence of the results.

The review is part of the performance evaluation process alongside Clause 9.1 monitoring, measurement, analysis and evaluation and Clause 9.2 internal audit. Audit results (9.3.2 d) 3)) come from the internal audit programme; nonconformities and corrective actions (9.3.2 d) 1)) come from Clause 10.2; monitoring results (9.3.2 d) 2)) come from 9.1; fulfilment of information security objectives (9.3.2 d) 4)) comes from Clause 6.2. Clause 9.3.2 f) uses the risk assessment results and the status of the risk treatment plan from Clauses 6.1.2 and 6.1.3, and Clause 9.3.2 g) draws on continual improvement opportunities under Clause 10.1.

The implementation models the 11 topics as 11 named input types so that the database can test completeness rather than relying on free-text headings. The mapping to Clause 9.3.2 is:

| Clause | Input type |
|---|---|
| 9.3.2 a) | `previous_actions` |
| 9.3.2 b) | `context_changes` |
| 9.3.2 c) | `interested_party_changes` |
| 9.3.2 d) 1) | `nc_corrective_action_trends` |
| 9.3.2 d) 2) | `monitoring_trends` |
| 9.3.2 d) 3) | `audit_results` |
| 9.3.2 d) 4) | `objective_fulfilment` |
| 9.3.2 e) | `interested_party_feedback` |
| 9.3.2 f) | `risk_assessment_results` and `treatment_plan_status` |
| 9.3.2 g) | `improvement_opportunities` |

The schema uses Unix-second timestamps, text review and decision identifiers generated with `crypto.randomUUID()`, and `CHECK` constraints for status values and input types. D1 rejects transaction-control statements through bindings; single-row inserts are used for each record, and any future multi-row close transition should use one `batch()` call for atomicity.

## 1. Schema — Reviews, Attendees, Inputs, Decisions and Evidence

```sql
-- migrations/0001_management_review.sql
CREATE TABLE IF NOT EXISTS management_reviews (
  review_id TEXT PRIMARY KEY,
  planned_for INTEGER NOT NULL,
  held_at INTEGER,
  status TEXT NOT NULL CHECK (status IN ('planned', 'held', 'closed')),
  chair_actor TEXT,
  chair_role TEXT,
  recorded_by TEXT NOT NULL CHECK (length(trim(recorded_by)) > 0),
  scope_note TEXT NOT NULL CHECK (length(trim(scope_note)) > 0),
  CHECK (
    status = 'planned'
    OR (
      held_at IS NOT NULL
      AND chair_actor IS NOT NULL
      AND length(trim(chair_actor)) > 0
      AND chair_role IS NOT NULL
      AND length(trim(chair_role)) > 0
    )
  )
);

CREATE TABLE IF NOT EXISTS management_review_attendees (
  attendee_row_id INTEGER PRIMARY KEY AUTOINCREMENT,
  review_id TEXT NOT NULL REFERENCES management_reviews(review_id),
  actor_id TEXT NOT NULL CHECK (length(trim(actor_id)) > 0),
  role_title TEXT NOT NULL CHECK (length(trim(role_title)) > 0),
  is_top_management INTEGER NOT NULL CHECK (is_top_management IN (0, 1)),
  attended INTEGER NOT NULL CHECK (attended IN (0, 1)),
  authority_scope TEXT NOT NULL CHECK (length(trim(authority_scope)) > 0),
  UNIQUE (review_id, actor_id)
);

CREATE INDEX IF NOT EXISTS idx_review_attendees_review
  ON management_review_attendees (review_id, attended, is_top_management);

CREATE TABLE IF NOT EXISTS management_review_inputs (
  input_id INTEGER PRIMARY KEY AUTOINCREMENT,
  review_id TEXT NOT NULL REFERENCES management_reviews(review_id),
  input_type TEXT NOT NULL CHECK (
    input_type IN (
      'previous_actions',
      'context_changes',
      'interested_party_changes',
      'nc_corrective_action_trends',
      'monitoring_trends',
      'audit_results',
      'objective_fulfilment',
      'interested_party_feedback',
      'risk_assessment_results',
      'treatment_plan_status',
      'improvement_opportunities'
    )
  ),
  summary TEXT NOT NULL CHECK (length(trim(summary)) > 0),
  source_ref TEXT,
  presented_by TEXT NOT NULL CHECK (length(trim(presented_by)) > 0),
  presented_at INTEGER NOT NULL
);

CREATE INDEX IF NOT EXISTS idx_review_inputs_review
  ON management_review_inputs (review_id, input_type);

CREATE TABLE IF NOT EXISTS management_review_decisions (
  decision_id TEXT PRIMARY KEY,
  review_id TEXT NOT NULL REFERENCES management_reviews(review_id),
  decision_type TEXT NOT NULL CHECK (
    decision_type IN ('continual_improvement', 'isms_change')
  ),
  change_target TEXT CHECK (
    change_target IS NULL
    OR change_target IN ('scope', 'policy', 'objectives', 'process', 'other')
  ),
  description TEXT NOT NULL CHECK (length(trim(description)) > 0),
  owner TEXT NOT NULL CHECK (length(trim(owner)) > 0),
  due_at INTEGER,
  status TEXT NOT NULL CHECK (status IN ('open', 'in_progress', 'done', 'cancelled')),
  created_at INTEGER NOT NULL,
  closed_at INTEGER
);

CREATE INDEX IF NOT EXISTS idx_review_decisions_review
  ON management_review_decisions (review_id, status);

CREATE TABLE IF NOT EXISTS management_review_evidence (
  evidence_id INTEGER PRIMARY KEY AUTOINCREMENT,
  review_id TEXT NOT NULL REFERENCES management_reviews(review_id),
  title TEXT NOT NULL CHECK (length(trim(title)) > 0),
  object_ref TEXT NOT NULL CHECK (length(trim(object_ref)) > 0),
  sha256 TEXT NOT NULL CHECK (length(sha256) = 64),
  recorded_at INTEGER NOT NULL,
  recorded_by TEXT NOT NULL CHECK (length(trim(recorded_by)) > 0)
);
```

## 2. TypeScript — Schedule, Attendees, Inputs, Decisions and Close Validation

```ts
// src/isms/management-review.ts
export {};
interface ReviewEnv {
  DB: D1Database;
}

type InputType =
  | 'previous_actions'
  | 'context_changes'
  | 'interested_party_changes'
  | 'nc_corrective_action_trends'
  | 'monitoring_trends'
  | 'audit_results'
  | 'objective_fulfilment'
  | 'interested_party_feedback'
  | 'risk_assessment_results'
  | 'treatment_plan_status'
  | 'improvement_opportunities';

type DecisionType = 'continual_improvement' | 'isms_change';
type ChangeTarget = 'scope' | 'policy' | 'objectives' | 'process' | 'other' | null;
type DecisionStatus = 'open' | 'in_progress' | 'done' | 'cancelled';

const REQUIRED_INPUT_TYPES: readonly InputType[] = [
  'previous_actions',
  'context_changes',
  'interested_party_changes',
  'nc_corrective_action_trends',
  'monitoring_trends',
  'audit_results',
  'objective_fulfilment',
  'interested_party_feedback',
  'risk_assessment_results',
  'treatment_plan_status',
  'improvement_opportunities',
];

const INPUT_TYPES: readonly InputType[] = REQUIRED_INPUT_TYPES;
const DECISION_TYPES: readonly DecisionType[] = ['continual_improvement', 'isms_change'];
const CHANGE_TARGETS: readonly ChangeTarget[] = ['scope', 'policy', 'objectives', 'process', 'other', null];

function hasText(value: string | null): boolean {
  return typeof value === 'string' && value.trim().length > 0;
}

function isInputType(value: string): value is InputType {
  return (INPUT_TYPES as readonly string[]).includes(value);
}

function isDecisionType(value: string): value is DecisionType {
  return (DECISION_TYPES as readonly string[]).includes(value);
}

function isChangeTarget(value: string | null): value is ChangeTarget {
  return value === null || (CHANGE_TARGETS as readonly (string | null)[]).includes(value);
}

interface ReviewCreateInput {
  plannedFor: number;
  scopeNote: string;
}

interface AttendeeInput {
  reviewId: string;
  actorId: string;
  roleTitle: string;
  isTopManagement: boolean;
  attended: boolean;
  authorityScope: string;
}

interface ReviewInputRecord {
  reviewId: string;
  inputType: InputType;
  summary: string;
  sourceRef: string | null;
  presentedBy: string;
  presentedAt: number;
}

interface DecisionInput {
  reviewId: string;
  decisionType: DecisionType;
  changeTarget: ChangeTarget;
  description: string;
  owner: string;
  dueAt: number | null;
  status: DecisionStatus;
}

interface ReviewCloseResult {
  reviewId: string;
  inputTypes: number;
  decisions: number;
}

async function createManagementReview(
  env: ReviewEnv,
  actor: string,
  input: ReviewCreateInput,
): Promise<{ reviewId: string }> {
  if (!hasText(actor)) throw new Error('An authenticated recorder is required.');
  if (!hasText(input.scopeNote)) throw new Error('A review scope note is required.');
  if (!Number.isInteger(input.plannedFor) || input.plannedFor <= 0) {
    throw new Error('A planned review time is required.');
  }
  const reviewId = crypto.randomUUID();
  await env.DB.prepare(
    `INSERT INTO management_reviews
       (review_id, planned_for, held_at, status, chair_actor, chair_role,
        recorded_by, scope_note)
     VALUES (?1, ?2, NULL, 'planned', NULL, NULL, ?3, ?4)`,
  ).bind(reviewId, input.plannedFor, actor.trim(), input.scopeNote.trim()).run();
  return { reviewId };
}

async function markReviewHeld(
  env: ReviewEnv,
  actor: string,
  reviewId: string,
  chairRole: string,
  heldAt: number = Math.floor(Date.now() / 1000),
): Promise<void> {
  if (!hasText(actor)) throw new Error('An authenticated chair is required.');
  if (!hasText(chairRole)) throw new Error('The chair role is required.');
  const result = await env.DB.prepare(
    `UPDATE management_reviews
     SET status = 'held', held_at = ?2, chair_actor = ?3, chair_role = ?4
     WHERE review_id = ?1 AND status = 'planned'
     RETURNING review_id`,
  ).bind(reviewId, heldAt, actor.trim(), chairRole.trim()).first<{ review_id: string }>();
  if (!result) throw new Error('Planned review not found.');
}

async function addReviewAttendee(
  env: ReviewEnv,
  input: AttendeeInput,
): Promise<void> {
  if (!hasText(input.actorId) || !hasText(input.roleTitle) || !hasText(input.authorityScope)) {
    throw new Error('Attendee identity, role and authority scope are required.');
  }
  const review = await env.DB.prepare(
    `SELECT status FROM management_reviews WHERE review_id = ?1`,
  ).bind(input.reviewId).first<{ status: string }>();
  if (!review) throw new Error('Review not found.');
  if (review.status === 'closed') throw new Error('Closed review cannot be edited.');
  await env.DB.prepare(
    `INSERT INTO management_review_attendees
       (review_id, actor_id, role_title, is_top_management, attended, authority_scope)
     VALUES (?1, ?2, ?3, ?4, ?5, ?6)
     ON CONFLICT(review_id, actor_id) DO UPDATE SET
       role_title = excluded.role_title,
       is_top_management = excluded.is_top_management,
       attended = excluded.attended,
       authority_scope = excluded.authority_scope`,
  ).bind(
    input.reviewId,
    input.actorId.trim(),
    input.roleTitle.trim(),
    input.isTopManagement ? 1 : 0,
    input.attended ? 1 : 0,
    input.authorityScope.trim(),
  ).run();
}

async function recordReviewInput(
  env: ReviewEnv,
  input: ReviewInputRecord,
): Promise<void> {
  if (!isInputType(input.inputType)) throw new Error('Unknown Clause 9.3.2 input type.');
  if (!hasText(input.summary)) throw new Error('Input summary is required.');
  if (!hasText(input.presentedBy)) throw new Error('Presenter is required.');
  if (!Number.isInteger(input.presentedAt) || input.presentedAt <= 0) {
    throw new Error('Presentation time is required.');
  }
  const review = await env.DB.prepare(
    `SELECT status FROM management_reviews WHERE review_id = ?1`,
  ).bind(input.reviewId).first<{ status: string }>();
  if (!review) throw new Error('Review not found.');
  if (review.status === 'closed') throw new Error('Closed review cannot be edited.');
  await env.DB.prepare(
    `INSERT INTO management_review_inputs
       (review_id, input_type, summary, source_ref, presented_by, presented_at)
     VALUES (?1, ?2, ?3, ?4, ?5, ?6)`,
  ).bind(
    input.reviewId,
    input.inputType,
    input.summary.trim(),
    hasText(input.sourceRef) ? input.sourceRef!.trim() : null,
    input.presentedBy.trim(),
    input.presentedAt,
  ).run();
}

async function addReviewDecision(
  env: ReviewEnv,
  input: DecisionInput,
  now: number = Math.floor(Date.now() / 1000),
): Promise<{ decisionId: string }> {
  if (!isDecisionType(input.decisionType)) {
    throw new Error('Clause 9.3.3 decision type is required.');
  }
  if (!isChangeTarget(input.changeTarget)) {
    throw new Error('Change target is not recognized.');
  }
  if (!hasText(input.description) || !hasText(input.owner)) {
    throw new Error('Decision description and owner are required.');
  }
  const statuses: readonly DecisionStatus[] = ['open', 'in_progress', 'done', 'cancelled'];
  if (!statuses.includes(input.status)) throw new Error('Decision status is not recognized.');
  const review = await env.DB.prepare(
    `SELECT status FROM management_reviews WHERE review_id = ?1`,
  ).bind(input.reviewId).first<{ status: string }>();
  if (!review) throw new Error('Review not found.');
  if (review.status === 'closed') throw new Error('Closed review cannot be edited.');
  const decisionId = crypto.randomUUID();
  await env.DB.prepare(
    `INSERT INTO management_review_decisions
       (decision_id, review_id, decision_type, change_target, description,
        owner, due_at, status, created_at, closed_at)
     VALUES (?1, ?2, ?3, ?4, ?5, ?6, ?7, ?8, ?9, ?10)`,
  ).bind(
    decisionId,
    input.reviewId,
    input.decisionType,
    input.changeTarget,
    input.description.trim(),
    input.owner.trim(),
    input.dueAt,
    input.status,
    now,
    input.status === 'done' || input.status === 'cancelled' ? now : null,
  ).run();
  return { decisionId };
}

async function closeManagementReview(
  env: ReviewEnv,
  actor: string,
  reviewId: string,
  now: number = Math.floor(Date.now() / 1000),
): Promise<ReviewCloseResult> {
  if (!hasText(actor)) throw new Error('An authenticated recorder is required.');
  const review = await env.DB.prepare(
    `SELECT status, held_at FROM management_reviews WHERE review_id = ?1`,
  ).bind(reviewId).first<{ status: string; held_at: number | null }>();
  if (!review) throw new Error('Review not found.');
  if (review.status !== 'held') throw new Error('Only a held review can be closed.');
  const present = await env.DB.prepare(
    `SELECT DISTINCT input_type FROM management_review_inputs WHERE review_id = ?1`,
  ).bind(reviewId).all<{ input_type: string }>();
  const presentTypes = new Set(present.results.map((row) => row.input_type));
  const missing = REQUIRED_INPUT_TYPES.filter((type) => !presentTypes.has(type));
  if (missing.length > 0) {
    throw new Error(`Missing Clause 9.3.2 inputs: ${missing.join(', ')}`);
  }
  const top = await env.DB.prepare(
    `SELECT COUNT(*) AS present_top
     FROM management_review_attendees
     WHERE review_id = ?1 AND is_top_management = 1 AND attended = 1`,
  ).bind(reviewId).first<{ present_top: number }>();
  if (!top || top.present_top === 0) {
    throw new Error('Clause 9.3.1 review requires attending top management.');
  }
  const decisions = await env.DB.prepare(
    `SELECT COUNT(*) AS decision_count
     FROM management_review_decisions
     WHERE review_id = ?1`,
  ).bind(reviewId).first<{ decision_count: number }>();
  if (!decisions || decisions.decision_count === 0) {
    throw new Error('Clause 9.3.3 requires recorded decisions.');
  }
  const updated = await env.DB.prepare(
    `UPDATE management_reviews
     SET status = 'closed'
     WHERE review_id = ?1 AND status = 'held'
     RETURNING review_id`,
  ).bind(reviewId).first<{ review_id: string }>();
  if (!updated) throw new Error('Review close failed.');
  return {
    reviewId,
    inputTypes: presentTypes.size,
    decisions: decisions.decision_count,
  };
}

export {
  REQUIRED_INPUT_TYPES,
  addReviewAttendee,
  addReviewDecision,
  closeManagementReview,
  createManagementReview,
  markReviewHeld,
  recordReviewInput,
};
export type {
  AttendeeInput,
  ChangeTarget,
  DecisionInput,
  DecisionStatus,
  DecisionType,
  InputType,
  ReviewCloseResult,
  ReviewCreateInput,
  ReviewEnv,
  ReviewInputRecord,
};
```

## 3. Verification

```sql
WITH required(input_type) AS (
  VALUES
    ('previous_actions'),
    ('context_changes'),
    ('interested_party_changes'),
    ('nc_corrective_action_trends'),
    ('monitoring_trends'),
    ('audit_results'),
    ('objective_fulfilment'),
    ('interested_party_feedback'),
    ('risk_assessment_results'),
    ('treatment_plan_status'),
    ('improvement_opportunities')
)
SELECT r.review_id, r.status, req.input_type
FROM management_reviews r
CROSS JOIN required req
WHERE r.status IN ('held', 'closed')
  AND NOT EXISTS (
    SELECT 1 FROM management_review_inputs i
    WHERE i.review_id = r.review_id AND i.input_type = req.input_type
  )
ORDER BY r.review_id, req.input_type;
```

```sql
SELECT r.review_id, r.held_at, r.chair_actor, r.chair_role
FROM management_reviews r
WHERE r.status IN ('held', 'closed')
  AND NOT EXISTS (
    SELECT 1 FROM management_review_attendees a
    WHERE a.review_id = r.review_id
      AND a.is_top_management = 1
      AND a.attended = 1
  )
ORDER BY r.held_at ASC;
```

```sql
SELECT r.review_id, r.held_at, r.chair_actor
FROM management_reviews r
WHERE r.status = 'closed'
  AND NOT EXISTS (
    SELECT 1 FROM management_review_decisions d
    WHERE d.review_id = r.review_id
  )
ORDER BY r.held_at ASC;
```

```sql
SELECT d.decision_id, d.review_id, d.decision_type, d.description,
       d.owner, d.due_at, d.status
FROM management_review_decisions d
WHERE d.status IN ('open', 'in_progress')
  AND d.due_at IS NOT NULL
  AND d.due_at < unixepoch()
ORDER BY d.due_at ASC
LIMIT 100;
```

```sql
SELECT decision_id, review_id, description, owner
FROM management_review_decisions
WHERE decision_type = 'isms_change'
  AND (change_target IS NULL OR length(trim(change_target)) = 0)
ORDER BY created_at ASC
LIMIT 100;
```

```sql
SELECT strftime('%Y', r.held_at, 'unixepoch') AS review_year,
       COUNT(DISTINCT r.review_id) AS review_count,
       COUNT(DISTINCT d.decision_id) AS decision_count,
       COUNT(DISTINCT CASE WHEN d.status IN ('open', 'in_progress') THEN d.decision_id END) AS open_decisions,
       COUNT(DISTINCT e.evidence_id) AS evidence_count
FROM management_reviews r
LEFT JOIN management_review_decisions d ON d.review_id = r.review_id
LEFT JOIN management_review_evidence e ON e.review_id = r.review_id
WHERE r.status IN ('held', 'closed')
GROUP BY review_year
ORDER BY review_year DESC;
```

## Anti-patterns

- Scheduling management review once a year because "Clause 9.3 says minimum annually". Clause 9.3.1 says planned intervals; define the interval in policy and consider changes, risk results and audit findings when planning.
- Holding a review with no top management attendee and relying on a delegate. Clause 9.3.1 assigns the review to top management; record attended top management and their authority scope.
- Treating the review as an information briefing with no decisions. Clause 9.3.3 requires results to include decisions related to continual improvement opportunities and any needs for changes to the ISMS.
- Omitting Clause 9.3.2 c) interested-party changes or any of the four trends under 9.3.2 d). Build the input checklist into the record and require each item before closing the review.
- Recording decisions in a separate action tracker without links to the review and without owners or due dates. Status of actions from previous reviews is an explicit input under 9.3.2 a).
- Filling minutes with generic statements that do not identify the inputs considered, the evidence presented, the decisions and the responsible owners. Clause 9.3.3 requires documented information as evidence of the results.

## Gotchas

- `is_top_management` is a recorded assertion by the attendee recorder, not an automatic property of a job title. The schema requires `role_title` and `authority_scope` alongside the flag; review the attendee list against the organization's governance structure during audit preparation.
- The schema allows multiple input rows for the same input type, such as two monitoring trend exhibits. Verification checks that at least one row exists for every required type; it does not require exactly one.
- `REQUIRED_INPUT_TYPES` combines Clause 9.3.2 f) into two types, `risk_assessment_results` and `treatment_plan_status`. Both are required by the helper even though the clause lists them in one sentence; recording both avoids losing the treatment plan status.
- A review can be created as planned and marked held when the meeting starts. Inputs and decisions can be recorded while the review is planned or held, but the close helper refuses to close until all 11 input types, an attending top management attendee and at least one decision exist.
- Decisions of type `isms_change` should set `change_target`. The schema permits null for legacy or imported rows; the verification query flags them for completion, and the standard requires the decision itself, not necessarily a taxonomy value.
- `management_review_evidence.sha256` requires a 64-character lowercase hex digest from the application. The schema checks length only; compute the digest from the stored object and record it at the same time to avoid mismatches.
- D1 limits apply per query: 100 bound parameters, 100 KB SQL text and 30 seconds. The close helper uses single-row statements with at most four parameters and reads the required input types in one query that returns at most 11 distinct values.

## Related

- [ISO 27001 internal audit process](iso-27001-internal-audit-process.md)
- [ISO 27001 risk assessment methodology](iso-27001-risk-assessment-methodology.md)
- [ISO 27001 ISMS scope definition](iso-27001-isms-scope-definition.md)
- [ISO 27001 Annex A controls](iso-27001-annex-a-controls.md)
- [ISO 27001 compliance](iso-27001-compliance.md)
- [ISO 27001 continuous monitoring automation with Workers and D1](iso-27001-continuous-monitoring-automation-workers-d1.md)
- [SOC 2 Type II audit preparation](soc2-type-ii-audit-preparation.md)
- [Workers ISO 27001 access log with D1](workers-iso-27001-access-log-d1.md)

## Sources

- ISO/IEC 27001:2022: https://www.iso.org/standard/27001
- ISO/IEC 27002:2022: https://www.iso.org/standard/27002
- ISO/IEC 27006-1:2024: https://www.iso.org/standard/82908.html
- ISO/IEC 17021-1:2015: https://www.iso.org/standard/61651.html
- ISO/IEC 27005:2022: https://www.iso.org/standard/80585.html
- ISO 31000:2018: https://www.iso.org/standard/65694.html
- Cloudflare D1 limits: https://developers.cloudflare.com/d1/platform/limits/
- Cloudflare D1 SQL statements: https://developers.cloudflare.com/d1/sql-api/sql-statements/
