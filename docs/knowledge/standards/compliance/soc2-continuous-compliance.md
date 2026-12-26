# soc2-continuous-compliance

**Issue:** Maintaining SOC 2 compliance year-round rather than scrambling before audits
**Date:** 2026-08-11
**Status:** documented

## Status correction

Corrected on 2026-12-26 against the AICPA 2017 Trust Services Criteria with revised points of focus (2022), the AICPA SOC 2 guidance pages and Cloudflare D1 documentation.

Earlier revisions stated that Type II auditors "typically" sample across a 12-month period as if the TSC fixed that length, prescribed a monthly, quarterly and annual compliance calendar with named tools (AWS Config, Terraform Sentinel), a 30-day certificate expiry alert, a RACI matrix, compliance-platform reminders, PR security checklists, mandatory change-ticket references in deployment pipelines and vendor onboarding workflows, and asserted that a one-month lapse can result in exceptions, pre-audit work cannot backfill ten months, personnel changes reset training clocks and intermittent monitoring is worse than no monitoring. The AICPA TSC does not fix the Type 2 examination period at 12 months; the period is specified in the engagement, although 12 months is common market practice. The TSC does not prescribe monthly, quarterly or annual cadences, a RACI matrix, a compliance platform, specific cloud configuration tools, certificate expiry windows, training reset rules, PR templates or pipeline gates. Those are local readiness and control-design choices that should map to criteria such as CC4.1 ongoing and separate evaluations, CC4.2 evaluation and communication of deficiencies and corrective action, CC6, CC7, CC8 and CC9. The card now separates the TSC operating-effectiveness principle from local cadence and exception policy, replaces the fixed calendar with an audit-period, activity, run, evidence-index and exception schema, and adds closure checks that prevent an audit period from being marked closed while runs are incomplete, exceptions are open or active activities lack completed evidence.

- **Period:** Type 2 covers the suitability of design and operating effectiveness of controls throughout a specified period; the TSC does not set the period length. The schema uses engagement-specific period start and end dates rather than hardcoding 12 months.
- **Criteria mapping:** CC4.1 requires selecting, developing and performing ongoing and/or separate evaluations to ascertain whether components of internal control are present and functioning; CC4.2 requires evaluating and communicating deficiencies in a timely manner to responsible parties and senior management and monitoring corrective action. Cadence, owners and tooling are local implementation choices.
- **Evidence over the period:** evidence must be contemporaneous with the period it supports; retrospective screenshots and reconstructed logs cannot replace evidence that the control operated during the period, and deviations during the period should be recorded as exceptions and evaluated rather than hidden.
- **Local policy constants:** the seven-day missed-run grace period and 365-day default evidence retention in the example are local policy examples, not TSC requirements. TSC does not require a compliance platform, a RACI matrix, monthly scans or a 30-day certificate alert.
- **Code and evidence:** replaced the calendar with `audit_periods`, `compliance_activities`, `compliance_activity_runs`, `control_evidence_index` and `compliance_exceptions`, TypeScript helpers for scheduling, overdue marking, completion with SHA-256 evidence, exception closure and period closure, and six Verification SQL queries.

## Symptom / Use-case

A SOC 2 Type 2 examination covers a specified period. The team starts collecting evidence two months before the audit and discovers that access reviews were skipped during a quarter, vulnerability scan evidence is missing for several months, exceptions were discussed in chat but never resolved, and nobody can demonstrate that corrective action was tracked. They need a continuous operation register that:

- Defines recurring control activities with owners, frequencies and control references.
- Schedules runs for each audit period and tracks due dates, overdue and missed states with exceptions.
- Completes runs with SHA-256 evidence digests and bounds evidence to the period covered by the run.
- Prevents audit-period closure while runs are incomplete, exceptions remain open or active activities have no completed evidence.
- Provides verification queries that find runs without evidence, open exceptions and period closure gaps.

## Context

Under the AICPA 2017 Trust Services Criteria (with revised points of focus 2022), a Type 2 SOC 2 engagement reports on the suitability of design and operating effectiveness of controls included in management's description of a service organization's system throughout a specified period. The report contains an opinion on operating effectiveness and a detailed description of the service auditor's tests of controls and results. The period is chosen for the engagement and stated in the report; the TSC does not require it to be 12 months. Customers may ask for a bridge letter covering time after the report period, which is a contractual expectation rather than a TSC rule.

Continuous compliance is the operational practice of performing controls throughout the period and retaining evidence, not a separate AICPA standard. Two common criteria are directly relevant:

- **CC4.1:** the entity selects, develops and performs ongoing and/or separate evaluations to ascertain whether the components of internal control are present and functioning. Points of focus include a mix of ongoing and separate evaluations, considering the rate of change, using knowledgeable personnel, integrating evaluations with business processes, adjusting scope and frequency based on risk, and performing objective evaluations; the additional point of focus for trust services mentions examples such as first- and second-line monitoring and control testing, internal audit assessments, compliance assessments, resilience assessments, vulnerability scans, security assessment, penetration testing and third-party assessments. No fixed monthly, quarterly or annual cadence is stated.
- **CC4.2:** the entity evaluates and communicates internal control deficiencies in a timely manner to those parties responsible for taking corrective action, including senior management and the board of directors as appropriate. Points of focus include assessing results, communicating deficiencies and monitoring corrective action.

Other criteria depend on the scope: CC6 for logical access reviews and provisioning evidence, CC7 for monitoring, vulnerability and incident evidence, CC8 for change approval and test evidence, CC9.2 for vendor risk evidence and A1 for availability evidence. A continuous compliance calendar is a local way to organize those controls. The cadence, owner assignments and tooling below are examples of local policy, not AICPA requirements. The schema treats each scheduled instance of an activity in an audit period as a run with a covered period, due date and state; exceptions record overdue or missed runs; evidence rows record the artifact digest and source for completed runs.

## 1. Schema — Audit Periods, Activities, Runs, Evidence Index and Exceptions

```sql
-- migrations/0011_soc2_continuous_compliance.sql
CREATE TABLE IF NOT EXISTS audit_periods (
  id           TEXT PRIMARY KEY,
  label        TEXT NOT NULL CHECK (length(trim(label)) > 0),
  period_start INTEGER NOT NULL,
  period_end   INTEGER NOT NULL,
  status       TEXT NOT NULL CHECK (status IN ('OPEN','CLOSED')),
  closed_at    INTEGER,
  closed_by    TEXT,
  CHECK (period_end > period_start),
  CHECK (
    (status = 'OPEN' AND closed_at IS NULL AND closed_by IS NULL)
    OR (status = 'CLOSED' AND closed_at IS NOT NULL AND closed_by IS NOT NULL
        AND length(trim(closed_by)) > 0 AND closed_at >= period_end)
  )
);

CREATE TABLE IF NOT EXISTS compliance_activities (
  id           TEXT PRIMARY KEY,
  name         TEXT NOT NULL CHECK (length(trim(name)) > 0),
  control_code TEXT NOT NULL CHECK (length(trim(control_code)) > 0),
  owner        TEXT NOT NULL CHECK (length(trim(owner)) > 0),
  frequency    TEXT NOT NULL CHECK (
    frequency IN ('CONTINUOUS','DAILY','WEEKLY','MONTHLY','QUARTERLY','ANNUAL','EVENT_DRIVEN')
  ),
  active       INTEGER NOT NULL CHECK (active IN (0,1)),
  created_at   INTEGER NOT NULL,
  UNIQUE (name, control_code)
);

CREATE TABLE IF NOT EXISTS compliance_activity_runs (
  id              TEXT PRIMARY KEY,
  activity_id     TEXT NOT NULL REFERENCES compliance_activities(id),
  audit_period_id TEXT NOT NULL REFERENCES audit_periods(id),
  covers_start    INTEGER NOT NULL,
  covers_end      INTEGER NOT NULL,
  due_at          INTEGER NOT NULL,
  status          TEXT NOT NULL CHECK (status IN ('SCHEDULED','OVERDUE','MISSED','COMPLETED')),
  completed_at    INTEGER,
  completed_by    TEXT,
  notes           TEXT,
  CHECK (covers_end > covers_start),
  CHECK (due_at >= covers_end),
  CHECK (
    (status = 'COMPLETED' AND completed_at IS NOT NULL AND completed_by IS NOT NULL
      AND length(trim(completed_by)) > 0)
    OR (status != 'COMPLETED' AND completed_at IS NULL AND completed_by IS NULL)
  ),
  CHECK (completed_at IS NULL OR completed_at >= covers_start),
  UNIQUE (activity_id, audit_period_id, covers_start, covers_end)
);

CREATE TABLE IF NOT EXISTS control_evidence_index (
  id              TEXT PRIMARY KEY,
  run_id          TEXT NOT NULL UNIQUE REFERENCES compliance_activity_runs(id),
  activity_id     TEXT NOT NULL REFERENCES compliance_activities(id),
  control_code    TEXT NOT NULL CHECK (length(trim(control_code)) > 0),
  collected_at    INTEGER NOT NULL,
  period_start    INTEGER NOT NULL,
  period_end      INTEGER NOT NULL,
  sha256          TEXT NOT NULL CHECK (length(sha256) = 64 AND sha256 NOT GLOB '*[^0-9a-f]*'),
  source_ref      TEXT NOT NULL CHECK (length(trim(source_ref)) > 0),
  retention_until INTEGER NOT NULL CHECK (retention_until >= collected_at),
  CHECK (period_end > period_start),
  CHECK (collected_at >= period_start)
);

CREATE TRIGGER IF NOT EXISTS trg_evidence_matches_completed_run
BEFORE INSERT ON control_evidence_index
BEGIN
  SELECT CASE
    WHEN NOT EXISTS (
      SELECT 1
      FROM compliance_activity_runs r
      JOIN compliance_activities a ON a.id = r.activity_id
      WHERE r.id = NEW.run_id
        AND r.status = 'COMPLETED'
        AND r.activity_id = NEW.activity_id
        AND a.control_code = NEW.control_code
        AND NEW.period_start >= r.covers_start
        AND NEW.period_end <= r.covers_end
    )
    THEN RAISE(ABORT, 'evidence must match a completed run and its covered period')
  END;
END;

CREATE TRIGGER IF NOT EXISTS trg_evidence_no_update
BEFORE UPDATE ON control_evidence_index
BEGIN
  SELECT RAISE(ABORT, 'control_evidence_index is append-only');
END;

CREATE TRIGGER IF NOT EXISTS trg_evidence_no_delete
BEFORE DELETE ON control_evidence_index
BEGIN
  SELECT RAISE(ABORT, 'control_evidence_index is append-only');
END;

CREATE TABLE IF NOT EXISTS compliance_exceptions (
  id                 TEXT PRIMARY KEY,
  run_id             TEXT NOT NULL REFERENCES compliance_activity_runs(id),
  severity           TEXT NOT NULL CHECK (severity IN ('HIGH','MEDIUM','LOW')),
  description        TEXT NOT NULL CHECK (length(trim(description)) > 0),
  owner              TEXT NOT NULL CHECK (length(trim(owner)) > 0),
  opened_at          INTEGER NOT NULL,
  closed_at          INTEGER,
  closed_by          TEXT,
  resolution_summary TEXT,
  CHECK (
    (closed_at IS NULL AND closed_by IS NULL AND resolution_summary IS NULL)
    OR (closed_at IS NOT NULL AND closed_by IS NOT NULL AND length(trim(closed_by)) > 0
        AND resolution_summary IS NOT NULL AND length(trim(resolution_summary)) > 0
        AND closed_at >= opened_at)
  )
);

CREATE UNIQUE INDEX IF NOT EXISTS idx_compliance_open_exception
  ON compliance_exceptions(run_id)
  WHERE closed_at IS NULL;

CREATE INDEX IF NOT EXISTS idx_compliance_runs_period
  ON compliance_activity_runs(audit_period_id, status, due_at);
CREATE INDEX IF NOT EXISTS idx_compliance_runs_activity
  ON compliance_activity_runs(activity_id, covers_start);
CREATE INDEX IF NOT EXISTS idx_compliance_exceptions_run
  ON compliance_exceptions(run_id, closed_at);
```

The unique partial index allows one open exception per run while preserving closed exception history. `control_evidence_index.run_id` is unique, so a completed run cannot have two primary evidence records; the trigger requires the run to be completed and the evidence period to sit inside the run's covered interval, and the evidence rows are append-only. A run that becomes overdue or missed stays in the run table with its covered period and due date; it can still be completed late, but an exception remains until it is explicitly closed with a resolution.

## 2. TypeScript — Activity Scheduling, Overdue Marking, Completion, Exceptions and Period Closure

The helpers use local policy constants: a seven-day grace period before an overdue run becomes missed and a 365-day default evidence retention window. Both are examples. Change them to match the entity's documented retention and exception policy, and do not describe them as AICPA TSC requirements.

```typescript
export {};

type Frequency = 'CONTINUOUS' | 'DAILY' | 'WEEKLY' | 'MONTHLY' | 'QUARTERLY' | 'ANNUAL' | 'EVENT_DRIVEN';
type RunStatus = 'SCHEDULED' | 'OVERDUE' | 'MISSED' | 'COMPLETED';
type ExceptionSeverity = 'HIGH' | 'MEDIUM' | 'LOW';

const MISSED_AFTER_SECONDS = 7 * 86400;
const DEFAULT_EVIDENCE_RETENTION_DAYS = 365;

interface DbResult<T> {
  results: T[];
  success: boolean;
  meta: { changes: number };
}

interface PreparedStatement {
  bind(...values: unknown[]): PreparedStatement;
  first<T = Record<string, unknown>>(): Promise<T | null>;
  all<T = Record<string, unknown>(): Promise<{ results: T[] }>;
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

async function sha256Hex(content: string): Promise<string> {
  const bytes = new TextEncoder().encode(content);
  const hash = await crypto.subtle.digest('SHA-256', bytes);
  return Array.from(new Uint8Array(hash), (byte) =>
    byte.toString(16).padStart(2, '0'),
  ).join('');
}

export async function createAuditPeriod(
  env: Env,
  input: { label: string; periodStart: number; periodEnd: number },
): Promise<string> {
  if (input.periodEnd <= input.periodStart) {
    throw new Error('periodEnd must be later than periodStart');
  }
  const id = crypto.randomUUID();
  await env.DB.prepare(
    `INSERT INTO audit_periods (id, label, period_start, period_end, status)
     VALUES (?, ?, ?, ?, 'OPEN')`,
  ).bind(
    id,
    requireText(input.label, 'label'),
    input.periodStart,
    input.periodEnd,
  ).run();
  return id;
}

export async function defineActivity(
  env: Env,
  input: {
    name: string;
    controlCode: string;
    owner: string;
    frequency: Frequency;
    active?: boolean;
    createdAt?: number;
  },
): Promise<string> {
  const id = crypto.randomUUID();
  await env.DB.prepare(
    `INSERT INTO compliance_activities
       (id, name, control_code, owner, frequency, active, created_at)
     VALUES (?, ?, ?, ?, ?, ?, ?)`,
  ).bind(
    id,
    requireText(input.name, 'name'),
    requireText(input.controlCode, 'controlCode'),
    requireText(input.owner, 'owner'),
    input.frequency,
    input.active === false ? 0 : 1,
    input.createdAt ?? epochSeconds(),
  ).run();
  return id;
}

export async function scheduleActivityRun(
  env: Env,
  input: {
    activityId: string;
    auditPeriodId: string;
    coversStart: number;
    coversEnd: number;
    dueAt: number;
  },
): Promise<string> {
  if (input.coversEnd <= input.coversStart) {
    throw new Error('coversEnd must be later than coversStart');
  }
  if (input.dueAt < input.coversEnd) {
    throw new Error('dueAt must not be earlier than coversEnd');
  }

  const period = await env.DB.prepare(
    `SELECT id, period_start, period_end, status FROM audit_periods WHERE id = ?`,
  ).bind(input.auditPeriodId).first<{
    id: string;
    period_start: number;
    period_end: number;
    status: string;
  }>();
  if (!period) {
    throw new Error('audit period not found');
  }
  if (period.status !== 'OPEN') {
    throw new Error('audit period is closed');
  }
  if (input.coversStart < period.period_start || input.coversEnd > period.period_end) {
    throw new Error('run coverage must sit inside the audit period');
  }

  const activity = await env.DB.prepare(
    `SELECT id, active FROM compliance_activities WHERE id = ?`,
  ).bind(input.activityId).first<{ id: string; active: number }>();
  if (!activity || activity.active !== 1) {
    throw new Error('activity not found or inactive');
  }

  const id = crypto.randomUUID();
  await env.DB.prepare(
    `INSERT INTO compliance_activity_runs
       (id, activity_id, audit_period_id, covers_start, covers_end, due_at, status)
     VALUES (?, ?, ?, ?, ?, ?, 'SCHEDULED')`,
  ).bind(
    id,
    activity.id,
    period.id,
    input.coversStart,
    input.coversEnd,
    input.dueAt,
  ).run();
  return id;
}

export async function markOverdueAndMissedRuns(
  env: Env,
  now: number = epochSeconds(),
  limit = 100,
): Promise<{ markedOverdue: number; markedMissed: number }> {
  const candidates = await env.DB.prepare(
    `SELECT id, activity_id, due_at, status
     FROM compliance_activity_runs
     WHERE status IN ('SCHEDULED','OVERDUE')
       AND due_at < ?
     ORDER BY due_at
     LIMIT ?`,
  ).bind(now, limit).all<{
    id: string;
    activity_id: string;
    due_at: number;
    status: 'SCHEDULED' | 'OVERDUE';
  }>();

  let markedOverdue = 0;
  let markedMissed = 0;

  for (const run of candidates.results) {
    const nextStatus: RunStatus = now - run.due_at > MISSED_AFTER_SECONDS ? 'MISSED' : 'OVERDUE';
    const severity: ExceptionSeverity = nextStatus === 'MISSED' ? 'HIGH' : 'MEDIUM';
    const exceptionId = crypto.randomUUID();
    const description = `Compliance activity run ${run.id} is ${nextStatus} (due at ${run.due_at})`;

    const results = await env.DB.batch<{ id: string }>([
      env.DB.prepare(
        `UPDATE compliance_activity_runs
         SET status = ?
         WHERE id = ? AND status IN ('SCHEDULED','OVERDUE')
         RETURNING id`,
      ).bind(nextStatus, run.id),
      env.DB.prepare(
        `INSERT INTO compliance_exceptions
           (id, run_id, severity, description, owner, opened_at)
         SELECT ?, r.id, ?, ?, a.owner, ?
         FROM compliance_activity_runs r
         JOIN compliance_activities a ON a.id = r.activity_id
         WHERE r.id = ?
           AND r.status = ?
           AND NOT EXISTS (
             SELECT 1 FROM compliance_exceptions e
             WHERE e.run_id = r.id AND e.closed_at IS NULL
           )`,
      ).bind(exceptionId, severity, description, now, run.id, nextStatus),
    ]);

    if (results[0].meta.changes === 1) {
      if (nextStatus === 'MISSED') {
        markedMissed += 1;
      } else {
        markedOverdue += 1;
      }
    }
  }

  return { markedOverdue, markedMissed };
}

export async function completeActivityRun(
  env: Env,
  input: {
    runId: string;
    completedBy: string;
    evidenceContent: string;
    sourceRef: string;
    periodStart: number;
    periodEnd: number;
    collectedAt?: number;
    retentionUntil?: number;
    notes?: string | null;
  },
): Promise<{ evidenceId: string; sha256: string; late: boolean }> {
  const run = await env.DB.prepare(
    `SELECT r.id, r.activity_id, r.audit_period_id, r.covers_start, r.covers_end, r.due_at,
            r.status, a.control_code, p.status AS period_status
     FROM compliance_activity_runs r
     JOIN compliance_activities a ON a.id = r.activity_id
     JOIN audit_periods p ON p.id = r.audit_period_id
     WHERE r.id = ?`,
  ).bind(input.runId).first<{
    id: string;
    activity_id: string;
    audit_period_id: string;
    covers_start: number;
    covers_end: number;
    due_at: number;
    status: RunStatus;
    control_code: string;
    period_status: string;
  }>();

  if (!run) {
    throw new Error('activity run not found');
  }
  if (run.status === 'COMPLETED') {
    throw new Error('activity run is already completed');
  }
  if (run.period_status !== 'OPEN') {
    throw new Error('audit period is closed');
  }
  if (input.periodEnd <= input.periodStart) {
    throw new Error('evidence periodEnd must be later than periodStart');
  }
  if (input.periodStart < run.covers_start || input.periodEnd > run.covers_end) {
    throw new Error('evidence period must sit inside the run coverage');
  }

  const completedAt = epochSeconds();
  const collectedAt = input.collectedAt ?? completedAt;
  if (collectedAt < input.periodStart) {
    throw new Error('evidence cannot be collected before its coverage period starts');
  }
  if (collectedAt > completedAt) {
    throw new Error('evidence collection time cannot be in the future');
  }
  const retentionUntil = input.retentionUntil
    ?? collectedAt + DEFAULT_EVIDENCE_RETENTION_DAYS * 86400;
  if (retentionUntil < collectedAt) {
    throw new Error('retentionUntil must not be earlier than collectedAt');
  }

  const digest = await sha256Hex(input.evidenceContent);
  if (!/^[0-9a-f]{64}$/.test(digest)) {
    throw new Error('SHA-256 digest is malformed');
  }
  const evidenceId = crypto.randomUUID();
  const results = await env.DB.batch<{ id: string }>([
    env.DB.prepare(
      `UPDATE compliance_activity_runs
       SET status = 'COMPLETED', completed_at = ?, completed_by = ?, notes = ?
       WHERE id = ? AND status != 'COMPLETED'
       RETURNING id`,
    ).bind(
      completedAt,
      requireText(input.completedBy, 'completedBy'),
      input.notes ?? null,
      run.id,
    ),
    env.DB.prepare(
      `INSERT INTO control_evidence_index
         (id, run_id, activity_id, control_code, collected_at,
          period_start, period_end, sha256, source_ref, retention_until)
       VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)`,
    ).bind(
      evidenceId,
      run.id,
      run.activity_id,
      run.control_code,
      collectedAt,
      input.periodStart,
      input.periodEnd,
      digest,
      requireText(input.sourceRef, 'sourceRef'),
      retentionUntil,
    ),
  ]);

  if (results[0].meta.changes !== 1 || results[1].meta.changes !== 1) {
    throw new Error('activity run changed concurrently');
  }

  return { evidenceId, sha256: digest, late: completedAt > run.due_at };
}

export async function closeException(
  env: Env,
  input: {
    exceptionId: string;
    closedBy: string;
    resolutionSummary: string;
    closedAt?: number;
  },
): Promise<void> {
  const closedAt = input.closedAt ?? epochSeconds();
  const result = await env.DB.prepare(
    `UPDATE compliance_exceptions
     SET closed_at = ?, closed_by = ?, resolution_summary = ?
     WHERE id = ? AND closed_at IS NULL
     RETURNING id`,
  ).bind(
    closedAt,
    requireText(input.closedBy, 'closedBy'),
    requireText(input.resolutionSummary, 'resolutionSummary'),
    input.exceptionId,
  ).run<{ id: string }>();
  if (result.meta.changes !== 1) {
    throw new Error('exception not found or already closed');
  }
}

export async function closeAuditPeriod(
  env: Env,
  input: { periodId: string; closedBy: string; closedAt?: number },
): Promise<void> {
  const closedBy = requireText(input.closedBy, 'closedBy');
  const closedAt = input.closedAt ?? epochSeconds();
  const period = await env.DB.prepare(
    `SELECT id, period_start, period_end, status FROM audit_periods WHERE id = ?`,
  ).bind(input.periodId).first<{
    id: string;
    period_start: number;
    period_end: number;
    status: string;
  }>();
  if (!period) {
    throw new Error('audit period not found');
  }
  if (period.status !== 'OPEN') {
    throw new Error('audit period is already closed');
  }
  if (closedAt < period.period_end) {
    throw new Error('audit period cannot close before period_end');
  }

  const incomplete = await env.DB.prepare(
    `SELECT COUNT(*) AS incomplete
     FROM compliance_activity_runs
     WHERE audit_period_id = ? AND status != 'COMPLETED'`,
  ).bind(period.id).first<{ incomplete: number }>();
  if (!incomplete || Number(incomplete.incomplete) > 0) {
    throw new Error('audit period has incomplete activity runs');
  }

  const openExceptions = await env.DB.prepare(
    `SELECT COUNT(*) AS open_exceptions
     FROM compliance_exceptions e
     JOIN compliance_activity_runs r ON r.id = e.run_id
     WHERE r.audit_period_id = ? AND e.closed_at IS NULL`,
  ).bind(period.id).first<{ open_exceptions: number }>();
  if (!openExceptions || Number(openExceptions.open_exceptions) > 0) {
    throw new Error('audit period has open exceptions');
  }

  const uncovered = await env.DB.prepare(
    `SELECT COUNT(*) AS uncovered
     FROM compliance_activities a
     WHERE a.active = 1
       AND a.created_at <= ?
       AND NOT EXISTS (
         SELECT 1
         FROM compliance_activity_runs r
         WHERE r.activity_id = a.id
           AND r.audit_period_id = ?
           AND r.status = 'COMPLETED'
       )`,
  ).bind(period.period_end, period.id).first<{ uncovered: number }>();
  if (!uncovered || Number(uncovered.uncovered) > 0) {
    throw new Error('audit period has active activities without completed runs');
  }

  const result = await env.DB.prepare(
    `UPDATE audit_periods
     SET status = 'CLOSED', closed_at = ?, closed_by = ?
     WHERE id = ? AND status = 'OPEN'
     RETURNING id`,
  ).bind(closedAt, closedBy, period.id).run<{ id: string }>();
  if (result.meta.changes !== 1) {
    throw new Error('audit period changed concurrently');
  }
}
```

`completeActivityRun` uses one D1 batch so the run completion and the evidence index row commit or roll back together; if the run was completed concurrently, the unique `run_id` on `control_evidence_index` makes the second insert fail and rolls back the batch. `markOverdueAndMissedRuns` limits work per invocation to stay inside D1 and Worker limits; schedule it on a cadence that processes the full backlog if the run count grows. `closeAuditPeriod` enforces local readiness rules: no incomplete runs, no open exceptions for runs in the period and at least one completed run for every active activity created before period end. If some activities are event-driven and legitimately have no run in a period, mark them inactive or adjust the policy and verification query consistently.

## 3. Verification

```sql
SELECT id, label, period_start, period_end, status, closed_at, closed_by
FROM audit_periods
WHERE period_end <= period_start
   OR (status = 'CLOSED'
       AND (closed_at IS NULL OR closed_by IS NULL OR closed_at < period_end))
   OR (status = 'OPEN' AND (closed_at IS NOT NULL OR closed_by IS NOT NULL))
ORDER BY period_start;
```

```sql
SELECT r.id, r.activity_id, a.name, a.owner, r.audit_period_id,
       r.covers_start, r.covers_end, r.due_at, r.status,
       CASE
         WHEN r.status IN ('SCHEDULED','OVERDUE','MISSED')
          AND r.due_at < CAST(strftime('%s','now') AS INTEGER)
         THEN CAST(strftime('%s','now') AS INTEGER) - r.due_at
         ELSE 0
       END AS seconds_overdue
FROM compliance_activity_runs r
JOIN compliance_activities a ON a.id = r.activity_id
JOIN audit_periods p ON p.id = r.audit_period_id
WHERE p.status = 'OPEN'
  AND r.status != 'COMPLETED'
ORDER BY r.due_at;
```

```sql
SELECT r.id AS run_id, r.activity_id, r.audit_period_id, r.completed_at,
       ev.id AS evidence_id, ev.sha256, ev.period_start, ev.period_end,
       CASE
         WHEN ev.id IS NULL THEN 'MISSING_EVIDENCE'
         WHEN length(ev.sha256) != 64 OR ev.sha256 GLOB '*[^0-9a-f]*' THEN 'BAD_DIGEST'
         WHEN ev.period_start < r.covers_start OR ev.period_end > r.covers_end
           THEN 'EVIDENCE_OUTSIDE_RUN_PERIOD'
         WHEN ev.collected_at < ev.period_start THEN 'COLLECTED_BEFORE_PERIOD'
         ELSE NULL
       END AS issue
FROM compliance_activity_runs r
LEFT JOIN control_evidence_index ev ON ev.run_id = r.id
WHERE r.status = 'COMPLETED'
  AND (
    ev.id IS NULL
    OR length(ev.sha256) != 64
    OR ev.sha256 GLOB '*[^0-9a-f]*'
    OR ev.period_start < r.covers_start
    OR ev.period_end > r.covers_end
    OR ev.collected_at < ev.period_start
  )
ORDER BY r.audit_period_id, r.id;
```

```sql
SELECT e.id, e.run_id, r.activity_id, a.name, e.severity, e.owner, e.opened_at,
       CAST(strftime('%s','now') AS INTEGER) - e.opened_at AS age_seconds,
       r.due_at, r.status AS run_status
FROM compliance_exceptions e
JOIN compliance_activity_runs r ON r.id = e.run_id
JOIN compliance_activities a ON a.id = r.activity_id
WHERE e.closed_at IS NULL
ORDER BY e.opened_at;
```

```sql
SELECT p.id, p.label, p.period_start, p.period_end,
       (SELECT COUNT(*) FROM compliance_activity_runs r
        WHERE r.audit_period_id = p.id AND r.status != 'COMPLETED') AS incomplete_runs,
       (SELECT COUNT(*) FROM compliance_exceptions e
        JOIN compliance_activity_runs r ON r.id = e.run_id
        WHERE r.audit_period_id = p.id AND e.closed_at IS NULL) AS open_exceptions,
       (SELECT COUNT(*) FROM compliance_activities a
        WHERE a.active = 1
          AND a.created_at <= p.period_end
          AND NOT EXISTS (
            SELECT 1 FROM compliance_activity_runs r
            WHERE r.activity_id = a.id
              AND r.audit_period_id = p.id
              AND r.status = 'COMPLETED'
          )) AS uncovered_activities
FROM audit_periods p
WHERE p.status = 'OPEN'
ORDER BY p.period_start;
```

```sql
SELECT p.id AS audit_period_id, a.control_code,
       COUNT(DISTINCT a.id) AS activities,
       COUNT(DISTINCT CASE WHEN r.status = 'COMPLETED' THEN r.id END) AS completed_runs,
       COUNT(DISTINCT ev.sha256) AS distinct_evidence_digests
FROM audit_periods p
JOIN compliance_activity_runs r ON r.audit_period_id = p.id
JOIN compliance_activities a ON a.id = r.activity_id
LEFT JOIN control_evidence_index ev ON ev.run_id = r.id
GROUP BY p.id, a.control_code
ORDER BY p.id, a.control_code;
```

## Anti-patterns

- Declaring that AICPA requires a 12-month Type 2 period, monthly scans, quarterly access reviews, annual penetration tests or a compliance platform. The TSC sets criteria outcomes; the period is an engagement term and cadence, owners and tools are local policy.
- Treating a one-month lapse as automatically a finding or assuming intermittent monitoring is "worse than no monitoring". Days or months of missed control operation are relevant to the auditor's operating-effectiveness conclusion and should be recorded and evaluated, but the audit conclusion depends on the nature, cause, frequency, compensating controls and auditor judgment.
- Reconstructing evidence after the fact to fill a missing month. Backdated or recreated screenshots are not contemporaneous evidence of operation; record the gap as an exception with remediation.
- Treating automated drift alerts or a compliance tool as the whole control. CC4.1 requires evaluation of whether internal control components are present and functioning, and CC4.2 requires evaluation and communication of deficiencies and tracking corrective action; alerts need owners, triage and resolution.
- Leaving overdue runs or open exceptions unresolved while closing the audit period. The helper blocks closure and the verification queries show the gaps.
- Treating "personnel changes reset training clocks" or "intermittent monitoring is worse than no monitoring" as TSC requirements. Training and onboarding cadence are local policy; record actual completion dates for the people in scope during the period.
- Assuming a RACI matrix, PR security checklist, mandatory deployment ticket reference or vendor onboarding workflow is required by the TSC. Those are local process designs; describe the actual control and map it to the relevant criteria.

## Gotchas

- The TSC does not set the Type 2 period length. Many organizations use 12 months, but the engagement letter and report state the actual period; if a customer needs coverage extending past the report period, a bridge letter is a separate contractual arrangement.
- CC4.1 uses ongoing and/or separate evaluations and lists risk-based scope and frequency as points of focus, with examples such as vulnerability scans, penetration testing and third-party assessments. Fixed monthly, quarterly and annual calendars are local policy choices that should be documented and followed consistently.
- A late-completed run retains its open exception until someone closes the exception with a resolution summary; completing the run does not close the exception automatically, and the verification query for open exceptions will show it.
- The seven-day `MISSED_AFTER_SECONDS` grace window and 365-day default retention are local policy examples in the code. TSC does not prescribe a log retention period or a missed-run grace window; retention may be driven by contracts, regulation or litigation holds.
- `control_evidence_index` stores one primary evidence record per run because `run_id` is unique. If a run produces multiple artifacts, concatenate or package them deterministically, hash the package or store additional artifacts in a separate evidence table keyed by run or artifact with their own digests.
- `control_evidence_index` requires the evidence period to sit inside the run's covered period and the evidence collection time to be on or after the period start. Choose the run coverage to match the actual control period; do not force monthly runs into a daily coverage window.
- `closeAuditPeriod` requires at least one completed run for every active activity created before period end, in addition to no incomplete runs and no open exceptions. Event-driven activities with no activity in a period need an explicit policy decision and either an inactive marking or a scheduled run with documented no-event evidence.
- D1 limits include 100 bound parameters per statement, 100 KB SQL text, 2 MB per row and 30-second query duration; `completeActivityRun` binds nine parameters per statement and batches two statements, and `markOverdueAndMissedRuns` processes at most 100 runs per call by default.
- The audit period closure checks are readiness rules in this schema, not a TSC certification that the period is complete. The service auditor independently selects samples and tests operating effectiveness; keep all underlying source artifacts available for testing.

## Related

- [SOC 2 compliance overview](soc2-compliance.md)
- [SOC 2 CC6 logical access controls](soc2-cc6-logical-access-controls.md)
- [SOC 2 CC7 system operations](soc2-cc7-system-operations.md)
- [SOC 2 CC8 change management](soc2-cc8-change-management.md)
- [SOC 2 Availability monitoring with Workers and D1](soc2-availability-monitoring-workers-d1.md)
- [SOC 2 evidence collection automation](soc2-evidence-collection-automation.md)
- [SOC 2 Type 2 controls mapping](soc2-type2-controls-mapping.md)

## Sources

- AICPA 2017 Trust Services Criteria (with revised points of focus 2022): https://www.aicpa-cima.com/resources/download/2017-trust-services-criteria-with-revised-points-of-focus-2022
- AICPA Trust Services Criteria resource page: https://www.aicpa-cima.com/resources/article/2017-trust-services-criteria-with-revised-points-of-focus-2022
- AICPA SOC 2 audit and assurance topic: https://www.aicpa-cima.com/topic/audit-assurance/audit-and-assurance-greater-than-soc-2/
- AICPA SOC suite of services: https://www.aicpa-cima.com/resources/landing/system-and-organization-controls-soc-suite-of-services
- Cloudflare Workers Cron Triggers: https://developers.cloudflare.com/workers/configuration/cron-triggers/
- Cloudflare D1 platform limits: https://developers.cloudflare.com/d1/platform/limits/
- Cloudflare D1 SQL statements: https://developers.cloudflare.com/d1/sql-api/sql-statements/
