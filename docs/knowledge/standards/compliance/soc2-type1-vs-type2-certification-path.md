# soc2-type1-vs-type2-certification-path

**Issue:** A SaaS company hits enterprise deal friction and is told by procurement "we need your SOC 2 report." The team then has to decide between SOC 2 Type I and Type II, whether to do Type I at all, which trust services criteria to include, how long the observation window must be, and how to cover the gap between the end of the audit period and report issuance (the bridge-letter problem). Choosing wrong is expensive in both directions: skipping straight to Type II with immature controls burns a 6-12 month observation window on exceptions and qualified opinions, while stopping at Type I gets discounted by sophisticated buyers who read "point-in-time" as "untested in operation."

**Date:** 2026-08-15
**Repo:** example-org/example-repo
**Author:** ORCHORDS
**Status:** published

## Status correction

Corrected on 2026-12-26 against the AICPA 2017 Trust Services Criteria with revised points of focus (2022), the AICPA SOC 2 guidance pages and Cloudflare D1 documentation.

Earlier revisions described SOC 2 as something an entity "certifies", fixed readiness at 4-10 weeks, the Type 2 window at roughly 3 months minimum with 6-12 months common, fieldwork at 4-8 weeks, and the first-year path at 2-6 week readiness plus 1-3 months remediation, stated that Security is mandatory, that "most B2B SaaS does Security plus Availability", that nearly every serious buyer asks for Type II and that buyers auto-reject Type I, numbered report sections and stated where qualified opinions appear, asserted that auditors often countersign bridge letters and that bridge letters should be a standing quarterly operation, declared that criteria scope is sticky and adding a criterion restarts evidence collection, claimed auditor capacity is seasonal around January 1 and April 1 starts, and described quarterly access reviews as the single most-sampled control. The AICPA TSC states none of those fixed durations, report section numbers, buyer behaviours, countersignature practices, seasonality claims or sampling frequencies. A SOC 2 report is an examination report issued by an independent CPA firm; Type 1 reports on the suitability of design as of a date, while Type 2 addresses design and operating effectiveness throughout a specified period and includes an opinion on operating effectiveness plus a detailed description of the auditor's tests and results. The period, criteria scope, fieldwork timing and any bridge letter are engagement and contractual matters, not TSC rules. The card now replaces the timeline and buyer assertions with a path-plan schema for Type 1 and Type 2 plans, category scope, decisions, milestones, bridge letters and report issuances, with scope and issuance triggers, TypeScript helpers and six Verification SQL queries.

- **Not a certification path:** SOC 2 is an examination report; Type 1 and Type 2 are two engagement types, not certification levels. The Type 2 report adds an opinion on operating effectiveness and the auditor's tests and results to the same subject matter covered by Type 1.
- **Period decided in the engagement:** the TSC does not fix the Type 2 period at 3, 6 or 12 months. The schema models a Type 1 as-of date as `covers_from = covers_to` and requires `covers_to > covers_from` for a Type 2 period. Customer or procurement requests for a particular period are contractual, not criteria.
- **Scope decided in the engagement:** TSC .11, .14 and .15 describe category selection; the practitioner may report on any category individually or in combination, security is addressed in most engagements, and the uncommon case without security still requires the common criteria plus the category criteria and relevant common-criteria aspects. The schema records selected categories and rationale; it does not hardcode Security as mandatory.
- **Bridge letters are local/contractual:** a bridge letter is management's statement about material changes after the report period; its need, form, period and whether the auditor is involved are agreed with user entities and the auditor. The schema records bridge letters with covered window, issuance date, issuer and material-change flag, and allows one current issued letter per plan.
- **Code and evidence:** replaced the timeline, buyer claims and evidence list with `soc2_path_plans`, `soc2_path_scope`, `soc2_path_decisions`, `soc2_path_milestones`, `bridge_letters` and `report_issuances`, TypeScript helpers and six Verification SQL queries.

## Symptom / Use-case

A B2B company receives a security questionnaire asking whether it has a SOC 2 report. Procurement asks for "SOC 2 Type II or Type I", the team is unsure whether to start with Type 1, what period to choose, which trust services categories to include, how to handle the gap between the period end and report issuance, or what a procurement request for an annual period really means. They need a path-selection register that:

- Records candidate Type 1 and Type 2 plans with their as-of date or period bounds, status and selected trust services categories.
- Tracks decisions, owners and milestones without assuming fixed durations or auditor seasonality.
- Records bridge letters covering the time after a period end and the issued report that closes the plan.
- Prevents a report issuance from mismatching the plan's type or coverage and prevents a bridge letter from starting before the plan period ends.
- Provides verification queries for plan date semantics, category selection, incomplete milestones, bridge coverage gaps, report issuance consistency and plans with missing decisions or scope.

## Context

AICPA TSC paragraph .16 describes the subject matter a practitioner may report on. A Type 2 SOC 2 engagement reports on the suitability of design and operating effectiveness of controls included in management's description of a service organization's system relevant to one or more trust services criteria over security, availability, processing integrity, confidentiality or privacy throughout a specified period. It includes an opinion on the operating effectiveness of controls and a detailed description of the tests of controls performed by the service auditor and the results. A Type 1 SOC 2 engagement addresses the same subject matter, but the report does not contain an opinion on operating effectiveness or a detailed description of tests and results; it addresses design as of a date. Both are examination reports issued by an independent CPA firm, not certifications.

The AICPA TSC does not define the length of a Type 2 period, the length of a readiness phase, a minimum observation window or a fieldwork duration. Those are agreed between the service organization and the CPA firm and disclosed in the report. Engagements commonly cover annual periods and procurement teams sometimes ask for a specific window or a report covering a particular date, but the TSC text does not impose those choices. A Type 1 report can give user entities a report on design at a point in time; user entities and their auditors then decide whether that report meets their needs, so buyer reactions vary by procurement process and contract.

Trust services category selection follows TSC paragraphs .11, .14 and .15. The practitioner may report on any category individually or in combination; for each category addressed, all criteria for that category are usually addressed, though in limited circumstances a particular criterion may not be relevant and can be explained as not applicable. Security is addressed in most trust services engagements and, when included, the common criteria (CC1.1-CC9.2, 33 criteria) apply. When additional categories are included, a complete set consists of the common criteria plus the category-specific criteria: A1.1-A1.3 for availability, PI1.1-PI1.5 for processing integrity, C1.1-C1.2 for confidentiality and 18 privacy criteria P1.1-P8.1. When security is not addressed, TSC .15 still requires the common criteria, the category criteria and the common-criteria aspects relevant to the category. There is no TSC rule that every engagement must include availability or exclude privacy.

A SOC 2 report ordinarily includes management's assertion and system description, the service auditor's opinion, and for Type 2 the description of tests and results. Report organization, section numbering, use of complementary user entity controls (CUECs) and any complementary subservice organization controls follow the AICPA SOC 2 guide and engagement. A bridge letter is a management assertion commonly used by user entities to cover the time between the report period end and report issuance or between reports; it is not part of the SOC 2 report and its form, whether an auditor is involved, and how often it is refreshed are contractual or local, not TSC requirements. Use of a qualified or modified opinion or reported exceptions depends on the engagement facts and the auditor's judgment; an entity should discuss findings with the auditor rather than assume how a buyer will react.

Evidence strategy follows the selected criteria and the controls described in the system description. Access reviews, change tickets, onboarding and offboarding records, monitoring outputs, incident records and vendor reviews are common areas an auditor may test, but the sampling approach, cadence, sample size and specific evidence requests are determined by the auditor's risk assessment and the engagement. The schema in this card tracks the path decision: plan type and period, selected categories with rationale, decision history, milestones, bridge letters and the final report issuance. Local status names and milestone titles are generic planning fields; they do not assert TSC durations or market outcomes.

## 1. Schema — Path Plans, Scope, Decisions, Milestones, Bridge Letters and Report Issuances

```sql
-- migrations/0015_soc2_path_selection.sql
CREATE TABLE IF NOT EXISTS soc2_path_plans (
  id          TEXT PRIMARY KEY,
  report_type TEXT NOT NULL CHECK (report_type IN ('TYPE_1','TYPE_2')),
  covers_from INTEGER NOT NULL,
  covers_to   INTEGER NOT NULL,
  status      TEXT NOT NULL CHECK (
    status IN ('DRAFT','APPROVED','ACTIVE','COMPLETED','ABANDONED')
  ),
  created_at  INTEGER NOT NULL,
  CHECK (
    (report_type = 'TYPE_1' AND covers_from = covers_to)
    OR (report_type = 'TYPE_2' AND covers_to > covers_from)
  )
);

CREATE TABLE IF NOT EXISTS soc2_path_scope (
  plan_id   TEXT NOT NULL REFERENCES soc2_path_plans(id),
  category  TEXT NOT NULL CHECK (
    category IN ('SECURITY','AVAILABILITY','PROCESSING_INTEGRITY','CONFIDENTIALITY','PRIVACY')
  ),
  rationale TEXT NOT NULL CHECK (length(trim(rationale)) > 0),
  added_at  INTEGER NOT NULL,
  PRIMARY KEY (plan_id, category)
);

CREATE TABLE IF NOT EXISTS soc2_path_decisions (
  id         TEXT PRIMARY KEY,
  plan_id    TEXT NOT NULL REFERENCES soc2_path_plans(id),
  decided_at INTEGER NOT NULL,
  decided_by TEXT NOT NULL CHECK (length(trim(decided_by)) > 0),
  outcome    TEXT NOT NULL CHECK (outcome IN ('ADOPT','REVISE','REJECT')),
  notes      TEXT NOT NULL CHECK (length(trim(notes)) > 0),
  UNIQUE (plan_id, decided_at)
);

CREATE TABLE IF NOT EXISTS soc2_path_milestones (
  id            TEXT PRIMARY KEY,
  plan_id       TEXT NOT NULL REFERENCES soc2_path_plans(id),
  milestone_key TEXT NOT NULL CHECK (length(trim(milestone_key)) > 0),
  title         TEXT NOT NULL CHECK (length(trim(title)) > 0),
  due_on        INTEGER,
  status        TEXT NOT NULL CHECK (status IN ('PENDING','DONE','SKIPPED')),
  completed_at  INTEGER,
  UNIQUE (plan_id, milestone_key),
  CHECK (
    (status = 'DONE' AND completed_at IS NOT NULL)
    OR (status IN ('PENDING','SKIPPED') AND completed_at IS NULL)
  )
);

CREATE TABLE IF NOT EXISTS bridge_letters (
  id               TEXT PRIMARY KEY,
  plan_id          TEXT NOT NULL REFERENCES soc2_path_plans(id),
  covers_from      INTEGER NOT NULL,
  covers_to        INTEGER NOT NULL,
  issued_at        INTEGER NOT NULL,
  issued_by        TEXT NOT NULL CHECK (length(trim(issued_by)) > 0),
  material_changes INTEGER NOT NULL CHECK (material_changes IN (0,1)),
  details          TEXT NOT NULL CHECK (length(trim(details)) > 0),
  status           TEXT NOT NULL CHECK (status IN ('DRAFT','ISSUED','SUPERSEDED')),
  CHECK (covers_to > covers_from),
  CHECK (issued_at >= covers_from AND issued_at <= covers_to)
);

CREATE TABLE IF NOT EXISTS report_issuances (
  id                TEXT PRIMARY KEY,
  plan_id           TEXT NOT NULL REFERENCES soc2_path_plans(id),
  report_type       TEXT NOT NULL CHECK (report_type IN ('TYPE_1','TYPE_2')),
  report_cover_from INTEGER NOT NULL,
  report_cover_to   INTEGER NOT NULL,
  issued_at         INTEGER NOT NULL,
  report_reference  TEXT NOT NULL CHECK (length(trim(report_reference)) > 0),
  UNIQUE (plan_id, issued_at),
  CHECK (
    (report_type = 'TYPE_1' AND report_cover_from = report_cover_to)
    OR (report_type = 'TYPE_2' AND report_cover_to > report_cover_from)
  )
);

CREATE TRIGGER IF NOT EXISTS trg_soc2_path_decisions_no_update
BEFORE UPDATE ON soc2_path_decisions
BEGIN
  SELECT RAISE(ABORT, 'soc2_path_decisions is append-only');
END;

CREATE TRIGGER IF NOT EXISTS trg_soc2_path_decisions_no_delete
BEFORE DELETE ON soc2_path_decisions
BEGIN
  SELECT RAISE(ABORT, 'soc2_path_decisions is append-only');
END;

CREATE TRIGGER IF NOT EXISTS trg_bridge_letter_after_period
BEFORE INSERT ON bridge_letters
BEGIN
  SELECT CASE
    WHEN NOT EXISTS (
      SELECT 1
      FROM soc2_path_plans p
      WHERE p.id = NEW.plan_id
        AND p.status IN ('ACTIVE','COMPLETED')
        AND p.covers_to <= NEW.covers_from
        AND p.covers_to <= NEW.issued_at
    )
    THEN RAISE(ABORT, 'bridge letter must cover after an active or completed plan period')
  END;
END;

CREATE UNIQUE INDEX IF NOT EXISTS idx_bridge_letter_current
  ON bridge_letters(plan_id)
  WHERE status = 'ISSUED';

CREATE TRIGGER IF NOT EXISTS trg_report_issuance_matches_plan
BEFORE INSERT ON report_issuances
BEGIN
  SELECT CASE
    WHEN NOT EXISTS (
      SELECT 1
      FROM soc2_path_plans p
      WHERE p.id = NEW.plan_id
        AND p.status IN ('APPROVED','ACTIVE')
        AND p.report_type = NEW.report_type
        AND p.covers_from = NEW.report_cover_from
        AND p.covers_to = NEW.report_cover_to
        AND p.covers_to <= NEW.issued_at
        AND NOT EXISTS (
          SELECT 1 FROM report_issuances r WHERE r.plan_id = p.id
        )
    )
    THEN RAISE(ABORT, 'report issuance must match an approved plan type and coverage and be issued once on/after period end')
  END;
END;

CREATE INDEX IF NOT EXISTS idx_soc2_path_scope_plan
  ON soc2_path_scope(plan_id, category);
CREATE INDEX IF NOT EXISTS idx_soc2_path_milestones_plan
  ON soc2_path_milestones(plan_id, status, due_on);
CREATE INDEX IF NOT EXISTS idx_bridge_letter_plan
  ON bridge_letters(plan_id, status, covers_from);
```

A Type 1 plan stores the as-of date in both `covers_from` and `covers_to`; a Type 2 plan requires `covers_to > covers_from`. Decisions are append-only. Bridge letters can only be attached to an active or completed plan, must start on or after the plan period end, must be issued within their covered window, and only one `ISSUED` letter per plan is allowed; the helper supersedes the previous issued letter in the same batch. Report issuances must match the plan's report type and coverage, are issued on or after the period end, and only one report can be recorded per plan; the helper marks the plan `COMPLETED` in the same batch.

## 2. TypeScript — Plan, Scope, Decision, Milestone, Bridge Letter and Report Helpers

```typescript
export {};

type ReportType = 'TYPE_1' | 'TYPE_2';
type Category =
  | 'SECURITY'
  | 'AVAILABILITY'
  | 'PROCESSING_INTEGRITY'
  | 'CONFIDENTIALITY'
  | 'PRIVACY';
type DecisionOutcome = 'ADOPT' | 'REVISE' | 'REJECT';
type MilestoneStatus = 'PENDING' | 'DONE' | 'SKIPPED';

interface DbResult<T> {
  results: T[];
  success: boolean;
  meta: { changes: number };
}

interface PreparedStatement {
  bind(...values: unknown[]): PreparedStatement;
  first<T = Record<string, unknown>>(): Promise<T | null>;
  all<T = Record<string, unknown>>(): Promise<{ results: T[] }>;
  run<T = Record<string, unknown>>(): Promise<DbResult<T>>;
}

interface Database {
  prepare(sql: string): PreparedStatement;
  batch<T = Record<string, unknown>>(statements: PreparedStatement[]): Promise<DbResult<T>[]>;
}

interface Env {
  DB: Database;
}

function requireText(value: string, field: string): string {
  const trimmed = value.trim();
  if (trimmed.length === 0) {
    throw new Error(`${field} is required`);
  }
  return trimmed;
}

function epochSeconds(): number {
  return Math.floor(Date.now() / 1000);
}

export async function createPathPlan(
  env: Env,
  input: {
    reportType: ReportType;
    coversFrom: number;
    coversTo: number;
    createdAt?: number;
  },
): Promise<string> {
  if (input.reportType === 'TYPE_1' && input.coversFrom !== input.coversTo) {
    throw new Error('Type 1 plan requires coversFrom equal to coversTo (as-of date)');
  }
  if (input.reportType === 'TYPE_2' && input.coversTo <= input.coversFrom) {
    throw new Error('Type 2 plan requires coversTo later than coversFrom');
  }
  const id = crypto.randomUUID();
  await env.DB.prepare(
    `INSERT INTO soc2_path_plans
       (id, report_type, covers_from, covers_to, status, created_at)
     VALUES (?, ?, ?, ?, 'DRAFT', ?)`,
  ).bind(
    id,
    input.reportType,
    input.coversFrom,
    input.coversTo,
    input.createdAt ?? epochSeconds(),
  ).run();
  return id;
}

export async function addPathScope(
  env: Env,
  input: { planId: string; category: Category; rationale: string; addedAt?: number },
): Promise<void> {
  await env.DB.prepare(
    `INSERT INTO soc2_path_scope (plan_id, category, rationale, added_at)
     VALUES (?, ?, ?, ?)`,
  ).bind(
    input.planId,
    input.category,
    requireText(input.rationale, 'rationale'),
    input.addedAt ?? epochSeconds(),
  ).run();
}

export async function recordPathDecision(
  env: Env,
  input: {
    planId: string;
    decidedBy: string;
    outcome: DecisionOutcome;
    notes: string;
    decidedAt?: number;
  },
): Promise<string> {
  const id = crypto.randomUUID();
  await env.DB.prepare(
    `INSERT INTO soc2_path_decisions (id, plan_id, decided_at, decided_by, outcome, notes)
     VALUES (?, ?, ?, ?, ?, ?)`,
  ).bind(
    id,
    input.planId,
    input.decidedAt ?? epochSeconds(),
    requireText(input.decidedBy, 'decidedBy'),
    input.outcome,
    requireText(input.notes, 'notes'),
  ).run();
  return id;
}

export async function setPathPlanStatus(
  env: Env,
  input: { planId: string; from: 'DRAFT' | 'APPROVED' | 'ACTIVE'; to: 'APPROVED' | 'ACTIVE' | 'ABANDONED' },
): Promise<void> {
  const allowed: Record<string, readonly string[]> = {
    DRAFT: ['APPROVED', 'ABANDONED'],
    APPROVED: ['ACTIVE', 'ABANDONED'],
    ACTIVE: ['ABANDONED'],
  };
  if (!allowed[input.from]?.includes(input.to)) {
    throw new Error(`transition ${input.from} to ${input.to} is not allowed`);
  }
  const result = await env.DB.prepare(
    `UPDATE soc2_path_plans SET status = ? WHERE id = ? AND status = ? RETURNING id`,
  ).bind(input.to, input.planId, input.from).run<{ id: string }>();
  if (result.meta.changes !== 1) {
    throw new Error('path plan not found or status did not match');
  }
}

export async function addPathMilestone(
  env: Env,
  input: {
    planId: string;
    milestoneKey: string;
    title: string;
    dueOn?: number | null;
  },
): Promise<string> {
  const id = crypto.randomUUID();
  await env.DB.prepare(
    `INSERT INTO soc2_path_milestones
       (id, plan_id, milestone_key, title, due_on, status)
     VALUES (?, ?, ?, ?, ?, 'PENDING')`,
  ).bind(
    id,
    input.planId,
    requireText(input.milestoneKey, 'milestoneKey'),
    requireText(input.title, 'title'),
    input.dueOn ?? null,
  ).run();
  return id;
}

export async function completePathMilestone(
  env: Env,
  input: { milestoneId: string; status?: MilestoneStatus; completedAt?: number },
): Promise<void> {
  const status: MilestoneStatus = input.status === 'SKIPPED' ? 'SKIPPED' : 'DONE';
  const completedAt = status === 'DONE' ? input.completedAt ?? epochSeconds() : null;
  const result = await env.DB.prepare(
    `UPDATE soc2_path_milestones
     SET status = ?, completed_at = ?
     WHERE id = ? AND status = 'PENDING'
     RETURNING id`,
  ).bind(status, completedAt, input.milestoneId).run<{ id: string }>();
  if (result.meta.changes !== 1) {
    throw new Error('milestone not found or not PENDING');
  }
}

export async function issueBridgeLetter(
  env: Env,
  input: {
    planId: string;
    coversFrom: number;
    coversTo: number;
    issuedBy: string;
    materialChanges: boolean;
    details: string;
    issuedAt?: number;
  },
): Promise<string> {
  if (input.coversTo <= input.coversFrom) {
    throw new Error('coversTo must be later than coversFrom');
  }
  const issuedAt = input.issuedAt ?? epochSeconds();
  if (issuedAt < input.coversFrom || issuedAt > input.coversTo) {
    throw new Error('issuedAt must fall inside the bridge letter coverage window');
  }
  const plan = await env.DB.prepare(
    `SELECT id, covers_to, status FROM soc2_path_plans WHERE id = ?`,
  ).bind(input.planId).first<{ id: string; covers_to: number; status: string }>();
  if (!plan || (plan.status !== 'ACTIVE' && plan.status !== 'COMPLETED')) {
    throw new Error('bridge letter requires an active or completed plan');
  }
  if (input.coversFrom < plan.covers_to || issuedAt < plan.covers_to) {
    throw new Error('bridge letter must start and be issued on/after the plan period end');
  }
  const id = crypto.randomUUID();
  await env.DB.batch([
    env.DB.prepare(
      `UPDATE bridge_letters SET status = 'SUPERSEDED'
       WHERE plan_id = ? AND status = 'ISSUED'`,
    ).bind(plan.id),
    env.DB.prepare(
      `INSERT INTO bridge_letters
         (id, plan_id, covers_from, covers_to, issued_at, issued_by,
          material_changes, details, status)
       VALUES (?, ?, ?, ?, ?, ?, ?, ?, 'ISSUED')`,
    ).bind(
      id,
      plan.id,
      input.coversFrom,
      input.coversTo,
      issuedAt,
      requireText(input.issuedBy, 'issuedBy'),
      input.materialChanges ? 1 : 0,
      requireText(input.details, 'details'),
    ),
  ]);
  return id;
}

export async function recordReportIssuance(
  env: Env,
  input: { planId: string; reportReference: string; issuedAt?: number },
): Promise<string> {
  const plan = await env.DB.prepare(
    `SELECT id, report_type, covers_from, covers_to, status
     FROM soc2_path_plans WHERE id = ?`,
  ).bind(input.planId).first<{
    id: string;
    report_type: ReportType;
    covers_from: number;
    covers_to: number;
    status: string;
  }>();
  if (!plan || (plan.status !== 'APPROVED' && plan.status !== 'ACTIVE')) {
    throw new Error('report issuance requires an approved or active plan');
  }
  const issuedAt = input.issuedAt ?? epochSeconds();
  if (issuedAt < plan.covers_to) {
    throw new Error('report issuance date must be on or after the plan period end');
  }
  const id = crypto.randomUUID();
  await env.DB.batch([
    env.DB.prepare(
      `INSERT INTO report_issuances
         (id, plan_id, report_type, report_cover_from, report_cover_to,
          issued_at, report_reference)
       VALUES (?, ?, ?, ?, ?, ?, ?)`,
    ).bind(
      id,
      plan.id,
      plan.report_type,
      plan.covers_from,
      plan.covers_to,
      issuedAt,
      requireText(input.reportReference, 'reportReference'),
    ),
    env.DB.prepare(
      `UPDATE soc2_path_plans SET status = 'COMPLETED' WHERE id = ?`,
    ).bind(plan.id),
  ]);
  return id;
}
```

`setPathPlanStatus` enforces the local plan lifecycle (`DRAFT` to `APPROVED` or `ABANDONED`, `APPROVED` to `ACTIVE` or `ABANDONED`, `ACTIVE` to `ABANDONED`); report issuance moves the plan to `COMPLETED`. `issueBridgeLetter` supersedes the current `ISSUED` letter and inserts the new one in a single `batch()`, so the partial unique index never sees two current letters. `recordReportIssuance` derives the report type and coverage from the plan rather than accepting them from the caller and batches the report insert with the plan completion update.

## 3. Verification

```sql
SELECT p.id, p.report_type, p.covers_from, p.covers_to, p.status, p.created_at,
       CASE
         WHEN p.report_type = 'TYPE_1' AND p.covers_from != p.covers_to
           THEN 'TYPE1_NOT_POINT_IN_TIME'
         WHEN p.report_type = 'TYPE_2' AND p.covers_to <= p.covers_from
           THEN 'TYPE2_PERIOD_INVALID'
         ELSE 'OK'
       END AS period_check,
       (SELECT COUNT(*) FROM soc2_path_scope s WHERE s.plan_id = p.id) AS scope_categories
FROM soc2_path_plans p
ORDER BY p.created_at, p.id;
```

```sql
SELECT p.id AS plan_id, p.report_type, p.status,
       COUNT(s.category) AS scope_categories,
       COALESCE(GROUP_CONCAT(s.category, ','), '') AS categories
FROM soc2_path_plans p
LEFT JOIN soc2_path_scope s ON s.plan_id = p.id
GROUP BY p.id, p.report_type, p.status
ORDER BY p.id;
```

```sql
SELECT m.id, m.plan_id, m.milestone_key, m.title, m.due_on, m.status, m.completed_at,
       CASE
         WHEN m.status = 'DONE' AND m.completed_at IS NULL THEN 'MISSING_COMPLETION'
         WHEN m.status != 'DONE' AND m.completed_at IS NOT NULL THEN 'UNEXPECTED_COMPLETION'
         WHEN m.status = 'PENDING'
          AND m.due_on IS NOT NULL
          AND m.due_on < CAST(strftime('%s','now') AS INTEGER) THEN 'OVERDUE'
         ELSE 'OK'
       END AS milestone_check
FROM soc2_path_milestones m
WHERE m.status != 'DONE'
   OR m.completed_at IS NULL
ORDER BY m.due_on, m.plan_id;
```

```sql
SELECT p.id AS plan_id, p.report_type, p.status AS plan_status, p.covers_to AS period_end,
       b.id AS bridge_id, b.covers_from, b.covers_to AS bridge_to,
       b.issued_at, b.material_changes, b.status AS bridge_status,
       CASE
         WHEN b.id IS NULL THEN 'NO_CURRENT_BRIDGE_LETTER'
         WHEN b.covers_from > p.covers_to THEN 'GAP_AFTER_PERIOD_END'
         WHEN b.covers_from < p.covers_to THEN 'OVERLAP_BEFORE_PERIOD_END'
         ELSE 'COVERED_FROM_PERIOD_END'
       END AS bridge_check
FROM soc2_path_plans p
LEFT JOIN bridge_letters b ON b.plan_id = p.id AND b.status = 'ISSUED'
WHERE p.status IN ('ACTIVE','COMPLETED')
ORDER BY p.id;
```

```sql
SELECT r.id, r.plan_id, r.report_type, r.report_cover_from, r.report_cover_to, r.issued_at,
       p.report_type AS plan_type, p.covers_from, p.covers_to, p.status AS plan_status,
       CASE
         WHEN p.id IS NULL THEN 'ORPHAN_REPORT'
         WHEN r.report_type != p.report_type THEN 'TYPE_MISMATCH'
         WHEN r.report_cover_from != p.covers_from
           OR r.report_cover_to != p.covers_to THEN 'COVERAGE_MISMATCH'
         WHEN r.issued_at < p.covers_to THEN 'ISSUED_BEFORE_PERIOD_END'
         ELSE 'OK'
       END AS issuance_check
FROM report_issuances r
LEFT JOIN soc2_path_plans p ON p.id = r.plan_id
ORDER BY r.issued_at;
```

```sql
SELECT p.id, p.report_type, p.status,
       (SELECT COUNT(*) FROM soc2_path_scope s WHERE s.plan_id = p.id) AS scope_categories,
       (SELECT COUNT(*) FROM soc2_path_decisions d WHERE d.plan_id = p.id) AS decisions,
       (SELECT COUNT(*) FROM soc2_path_milestones m
        WHERE m.plan_id = p.id AND m.status = 'DONE') AS completed_milestones,
       (SELECT COUNT(*) FROM report_issuances r WHERE r.plan_id = p.id) AS reports
FROM soc2_path_plans p
WHERE NOT EXISTS (SELECT 1 FROM soc2_path_scope s WHERE s.plan_id = p.id)
   OR NOT EXISTS (SELECT 1 FROM soc2_path_decisions d WHERE d.plan_id = p.id)
   OR (p.status = 'COMPLETED'
       AND NOT EXISTS (SELECT 1 FROM report_issuances r WHERE r.plan_id = p.id))
ORDER BY p.id;
```

## Anti-patterns

- Describing SOC 2 as a certification or treating Type 1 and Type 2 as certification levels. Both are examination reports issued by an independent CPA firm; Type 2 adds the operating-effectiveness opinion and the auditor's detailed tests and results.
- Fixing the Type 2 period at 3, 6 or 12 months as a TSC rule, or assuming every engagement must include security or exclude privacy. The period is agreed in the engagement and category selection follows TSC .11, .14 and .15.
- Presenting market sayings ("every serious buyer asks for Type II", "buyers auto-reject Type I") or fixed report section numbers and opinion locations as facts. Procurement expectations and report presentation depend on the user entity and the AICPA SOC 2 guide.
- Treating a bridge letter as part of the SOC 2 report, assuming auditors routinely countersign it, or mandating a quarterly bridge-letter cadence. A bridge letter is a management assertion whose need, form and timing are contractual or local.
- Claiming criteria scope is permanent or that adding a category restarts all evidence, or claiming auditor capacity is seasonal around specific dates. Scope and scheduling are engagement planning matters handled with the CPA firm.
- Backfilling evidence or shifting dates to make a plan look complete. The verification queries flag issued reports whose coverage or date does not match the plan and missing scope or decision records.

## Gotchas

- TSC .16 distinguishes the engagements: a Type 2 SOC 2 engagement includes an opinion on operating effectiveness and a detailed description of tests performed and results, while a Type 1 report does not include an operating-effectiveness opinion or detailed test description. The schema uses `covers_from = covers_to` for Type 1 and `covers_to > covers_from` for Type 2.
- The TSC does not fix the Type 2 period length. Common annual periods, shorter first-year periods or specific date requests are engagement or contract choices; record the agreed bounds in `soc2_path_plans` and do not hardcode them in helpers or policies.
- Category scope follows the engagement criteria set. TSC .14 notes security is addressed in most trust services engagements; TSC .15 addresses the uncommon case without security. Selecting a category means the complete criteria set includes the common criteria plus that category's criteria; limited criterion non-applicability should be explained with a rationale.
- Bridge letters are not part of the SOC 2 report. The schema models a local record only: one current `ISSUED` letter per plan, superseded when a later letter is issued, covering from the plan period end onward. Whether a user entity accepts a bridge letter and whether the auditor is involved are contractual questions.
- `report_issuances` enforces a single issuance per plan and matching type and coverage through the trigger. The helper also marks the plan `COMPLETED` in a `batch()`. If a second report is issued for the same period, create a new plan or amend through a documented process rather than bypassing the trigger.
- The verification queries do not assert buyer acceptance, prices, auditor names or fixed durations. They check structural consistency of the path records: date semantics, scope selection, milestone state, bridge coverage, report issuance match and missing decision or scope records.
- A plan that is `ABANDONED` has no report issuance. If procurement requirements change from Type 1 to Type 2, create a new plan with the appropriate period and keep the original plan's decision history for the record.
- All date fields are integer epoch seconds. Use one unit consistently when querying; `strftime('%s','now')` returns epoch seconds as text, cast to integer in the verification query for the overdue milestone flag.

## Related

- [SOC 2 compliance overview](soc2-compliance.md)
- [SOC 2 Type II audit preparation](soc2-type-ii-audit-preparation.md)
- [SOC 2 evidence collection automation](soc2-evidence-collection-automation.md)
- [SOC 2 Type II controls for engineering teams](soc2-type2-controls-engineering.md)
- [SOC 2 Type 2 controls mapping](soc2-type2-controls-mapping.md)
- [SOC 2 continuous compliance](soc2-continuous-compliance.md)
- [SOC 2 CC6 logical access controls](soc2-cc6-logical-access-controls.md)

## Sources

- AICPA 2017 Trust Services Criteria (with revised points of focus 2022): https://www.aicpa-cima.com/resources/download/2017-trust-services-criteria-with-revised-points-of-focus-2022
- AICPA Trust Services Criteria resource page: https://www.aicpa-cima.com/resources/article/2017-trust-services-criteria-with-revised-points-of-focus-2022
- AICPA SOC 2 audit and assurance topic: https://www.aicpa-cima.com/topic/audit-assurance/audit-and-assurance-greater-than-soc-2/
- AICPA SOC suite of services: https://www.aicpa-cima.com/resources/landing/system-and-organization-controls-soc-suite-of-services
- AICPA maintaining high standards for SOC engagements: https://www.aicpa-cima.com/professional-insights/video/maintaining-high-standards-for-soc-engagements
- Cloudflare D1 SQL statements: https://developers.cloudflare.com/d1/sql-api/sql-statements/
- Cloudflare D1 platform limits: https://developers.cloudflare.com/d1/platform/limits/
