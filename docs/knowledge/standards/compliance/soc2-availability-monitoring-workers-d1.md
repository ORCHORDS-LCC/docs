# SOC 2 Availability (A1) Monitoring — Workers + D1

Date: 2026-08-23 / Author: example.com / Status: production

## Status correction

Corrected on 2026-12-26 against the AICPA 2017 Trust Services Criteria with revised points of focus (2022), the AICPA SOC 2 guidance pages and Cloudflare Workers, Cron Triggers, Scheduled Handler, Queues, KV and D1 documentation.

Earlier revisions presented continuous uptime monitoring, a 99.9% / 99.5% availability target, five-minute health checks and automatic SLA-breach incident creation as if A1 required them. The AICPA Availability criteria are A1.1 (maintain, monitor and evaluate current processing capacity and use of system components, manage capacity demand and enable additional capacity), A1.2 (authorize, design, acquire or develop, implement, operate, approve, maintain and monitor environmental protections, software, data backup processes and recovery infrastructure) and A1.3 (test recovery plan procedures supporting system recovery). The AICPA criteria also state that the availability objective does not in itself set a minimum acceptable performance level; uptime targets, cadences and severity tiers are local service commitments and monitoring choices that support A1.1 and A1.2 evidence and intersect CC7.2 anomaly monitoring, not TSC constants. The earlier schema had no `IF NOT EXISTS`, used a moving 30-day window start as a primary key with `INSERT OR REPLACE` so each run created another overlapping row, hardcoded endpoint URLs in source, relied on `globalThis.colo` although scheduled invocations run across Cloudflare's network without a region guarantee, fired `ctx.waitUntil()` for summary work, sent alert messages without recording a run or idempotency key and used bash commands instead of Verification SQL. The card now stores endpoints in D1, records each scheduled run, keys daily summaries by UTC day and endpoint with an upsert, computes p95 latency, correlates open and resolved incidents with a partial unique index, writes an alert outbox for Queue delivery retries and verifies the results with SQL.

- **Criteria mapping:** A1.1 and A1.2 are supported by capacity, reachability, latency and incident evidence; A1.3 requires actual testing of recovery plan procedures and is not satisfied by uptime checks alone.
- **Local policy:** availability targets, check cadence, timeouts, slow thresholds, severity mapping and degradation handling are local commitments and must match the service description and SLA.
- **Reliable scheduling:** each invocation creates a run record, awaits all checks and summary work, records failure, and uses stable keys so cron retries or manual runs do not duplicate checks for the same run.
- **Alerting:** incidents are unique while open, transitions are recorded in an outbox, and Queue delivery is treated as at-least-once with a `message_id` idempotency key for consumers.

## Symptom / Use-case

A SOC 2 examination that includes the Availability category tests A1.1 through A1.3. The team hosts services on Cloudflare Workers with D1 and needs evidence that capacity and availability are monitored, degradations are detected and triaged, incidents are tracked to resolution and availability reporting is complete for the audit period. They also need to avoid the common failure where a cron worker silently stops, overlapping rows make uptime percentages inconsistent, or an alert is sent twice and paged as two incidents.

## Context

The AICPA 2017 Trust Services Criteria (with revised points of focus 2022) define the additional availability criteria:

- **A1.1:** the entity maintains, monitors and evaluates current processing capacity and use of system components (infrastructure, data and software) to manage capacity demand and to enable the implementation of additional capacity to help meet its objectives.
- **A1.2:** the entity authorizes, designs, develops or acquires, implements, operates, approves, maintains and monitors environmental protections, software, data backup processes and recovery infrastructure to meet its objectives.
- **A1.3:** the entity tests recovery plan procedures supporting system recovery to meet its objectives.

Points of focus for A1.1 include measuring current usage, forecasting capacity and making changes based on forecasts. A1.2 points of focus include identifying environmental threats, detection measures, environmental protection mechanisms, alerts, backup determination and monitoring, offsite storage, alternate processing infrastructure and data recoverability. A1.3 points of focus include periodic business continuity plan testing and testing the integrity and completeness of backup data. Availability criteria apply in addition to the common criteria when the Availability category is included in the engagement; the AICPA TSC notes that if the security category is not addressed (uncommon), additional common control criteria relevant to availability are also considered.

A Cron Trigger invokes a Worker's `scheduled()` handler on Cloudflare infrastructure; changing, adding or deleting a Cron Trigger may take up to 15 minutes to propagate, and invocations missed during propagation are not replayed. Scheduled handlers run on underutilized machines across Cloudflare's network and do not use Worker Placement directly, so a scheduled measurement has no guaranteed geographic location. Workers limits include 15-minute wall time for Cron Triggers, 10 ms CPU time on Free, a default 30-second CPU limit on Paid for intervals under one hour (up to 5 minutes), a 15-minute CPU limit for intervals of one hour or more, 128 MB memory per isolate, and 50 subrequests per invocation on Free or 10,000 by default on Paid. D1 limits include 30-second query duration, 100,000-byte SQL statements, 100 bound parameters per statement, 2 MB per row, 50 MB query results effective 2026-11-04, 10 GB per database on Paid or 500 MB on Free, and 10,000 queries per Worker invocation on Paid or 1,000 on Free, with a batch counting as one query.

Cloudflare Queues provides at-least-once delivery by default and recommends an idempotency key when duplicate processing would matter; message size is 128 KB, retention is 24 hours on Free and configurable up to 14 days on Paid, and maximum consumer batch size is 100. Workers KV is eventually consistent, with changes visible in other locations after up to 60 seconds or more, and is not suitable for atomic operations or read-modify-write transactions; it should not be the audit evidence store. D1 raw check rows and summary rows are the durable evidence.

## 1. Availability monitoring schema and local targets

Endpoints are configured in D1 rather than hardcoded in Worker source. A run is unique per trigger name and scheduled timestamp, checks are unique per run and endpoint, daily summaries use a stable UTC day key so repeated runs upsert the same row, and at most one incident can be open per endpoint. Alert dispatches form an outbox with a unique transition per incident and a unique message identifier.

```sql
-- migrations/0009_availability_monitoring.sql
CREATE TABLE IF NOT EXISTS availability_endpoints (
  id             TEXT PRIMARY KEY,
  label          TEXT NOT NULL CHECK (length(trim(label)) > 0),
  url            TEXT NOT NULL UNIQUE,
  sla_target_pct REAL NOT NULL CHECK (sla_target_pct > 0 AND sla_target_pct <= 100),
  timeout_ms     INTEGER NOT NULL CHECK (timeout_ms >= 500 AND timeout_ms <= 30000),
  slow_ms        INTEGER NOT NULL CHECK (slow_ms > 0 AND slow_ms < timeout_ms),
  enabled        INTEGER NOT NULL CHECK (enabled IN (0,1)),
  created_at     INTEGER NOT NULL,
  updated_at     INTEGER NOT NULL
);

CREATE TABLE IF NOT EXISTS availability_runs (
  id            TEXT PRIMARY KEY,
  trigger_name  TEXT NOT NULL,
  scheduled_at  INTEGER NOT NULL,
  started_at    INTEGER NOT NULL,
  completed_at  INTEGER,
  status        TEXT NOT NULL CHECK (status IN ('RUNNING','COMPLETED','FAILED')),
  checked_count INTEGER NOT NULL DEFAULT 0 CHECK (checked_count >= 0),
  failed_count  INTEGER NOT NULL DEFAULT 0 CHECK (failed_count >= 0),
  error_text    TEXT,
  CHECK ((status = 'RUNNING' AND completed_at IS NULL)
      OR (status IN ('COMPLETED','FAILED') AND completed_at IS NOT NULL)),
  CHECK (completed_at IS NULL OR completed_at >= started_at),
  UNIQUE (trigger_name, scheduled_at)
);

CREATE TABLE IF NOT EXISTS uptime_checks (
  id          INTEGER PRIMARY KEY AUTOINCREMENT,
  run_id      TEXT NOT NULL REFERENCES availability_runs(id),
  endpoint_id TEXT NOT NULL REFERENCES availability_endpoints(id),
  observed_at INTEGER NOT NULL,
  status_code INTEGER,
  latency_ms  INTEGER CHECK (latency_ms IS NULL OR latency_ms >= 0),
  result      TEXT NOT NULL CHECK (result IN ('UP','DEGRADED','DOWN')),
  error_code  TEXT,
  CHECK (status_code IS NOT NULL OR error_code IS NOT NULL),
  UNIQUE (run_id, endpoint_id)
);

CREATE TABLE IF NOT EXISTS availability_daily_summaries (
  day_utc         TEXT NOT NULL CHECK (day_utc GLOB '[0-9][0-9][0-9][0-9]-[0-9][0-9]-[0-9][0-9]'),
  endpoint_id     TEXT NOT NULL REFERENCES availability_endpoints(id),
  total_checks    INTEGER NOT NULL CHECK (total_checks >= 0),
  up_checks       INTEGER NOT NULL CHECK (up_checks >= 0),
  degraded_checks INTEGER NOT NULL CHECK (degraded_checks >= 0),
  down_checks     INTEGER NOT NULL CHECK (down_checks >= 0),
  uptime_pct      REAL NOT NULL CHECK (uptime_pct >= 0 AND uptime_pct <= 100),
  p95_latency_ms  INTEGER CHECK (p95_latency_ms IS NULL OR p95_latency_ms >= 0),
  computed_at     INTEGER NOT NULL,
  PRIMARY KEY (day_utc, endpoint_id),
  CHECK (total_checks = up_checks + degraded_checks + down_checks)
);

CREATE TABLE IF NOT EXISTS availability_incidents (
  id               TEXT PRIMARY KEY,
  endpoint_id      TEXT NOT NULL REFERENCES availability_endpoints(id),
  opened_at        INTEGER NOT NULL,
  resolved_at      INTEGER,
  severity         TEXT NOT NULL CHECK (severity IN ('SEV1','SEV2','SEV3')),
  trigger_result   TEXT NOT NULL CHECK (trigger_result IN ('DEGRADED','DOWN')),
  summary          TEXT NOT NULL CHECK (length(trim(summary)) > 0),
  opened_by_run    TEXT NOT NULL REFERENCES availability_runs(id),
  resolved_by_run  TEXT REFERENCES availability_runs(id),
  CHECK (resolved_at IS NULL OR resolved_at >= opened_at),
  CHECK ((resolved_at IS NULL AND resolved_by_run IS NULL)
      OR (resolved_at IS NOT NULL AND resolved_by_run IS NOT NULL))
);

CREATE UNIQUE INDEX IF NOT EXISTS idx_availability_open_incident
  ON availability_incidents(endpoint_id)
  WHERE resolved_at IS NULL;

CREATE TABLE IF NOT EXISTS availability_alert_dispatches (
  id              TEXT PRIMARY KEY,
  incident_id     TEXT NOT NULL REFERENCES availability_incidents(id),
  transition      TEXT NOT NULL CHECK (transition IN ('OPENED','RESOLVED')),
  message_id      TEXT NOT NULL UNIQUE,
  status          TEXT NOT NULL CHECK (status IN ('QUEUED','SENT','FAILED')),
  attempts        INTEGER NOT NULL DEFAULT 0 CHECK (attempts >= 0),
  queued_at       INTEGER NOT NULL,
  last_attempt_at INTEGER,
  sent_at         INTEGER,
  error_text      TEXT,
  UNIQUE (incident_id, transition)
);

CREATE INDEX IF NOT EXISTS idx_uptime_checks_endpoint_time ON uptime_checks(endpoint_id, observed_at);
CREATE INDEX IF NOT EXISTS idx_uptime_checks_run ON uptime_checks(run_id);
CREATE INDEX IF NOT EXISTS idx_availability_runs_scheduled ON availability_runs(scheduled_at);
CREATE INDEX IF NOT EXISTS idx_alert_dispatches_pending ON availability_alert_dispatches(status, attempts, queued_at);
```

The daily summary primary key is `(day_utc, endpoint_id)`, not a moving period start, so every run updates the same row for that UTC day with `ON CONFLICT ... DO UPDATE`. `uptime_pct` counts both `UP` and `DEGRADED` as successful availability in this local policy; a stricter policy can change the definition in both the helper and the verification query. The partial unique index permits only one unresolved incident per endpoint while allowing a later incident after resolution.

## 2. Scheduled checks, summaries and incident escalation

The scheduled handler awaits `runAvailabilityChecks`; it does not pass required evidence work to `ctx.waitUntil()`. A run is created once per trigger name and scheduled timestamp. Checks run sequentially to stay within Workers subrequest and wall-time limits for a small endpoint set; if the endpoint count grows, split the schedule across Workers or shard endpoints so that fetch subrequests, D1 query counts and CPU remain within the limits in Context. Each check uses an abort timer so a hanging endpoint becomes a recorded `DOWN` result instead of blocking the whole run.

```typescript
export {};

type CheckResult = 'UP' | 'DEGRADED' | 'DOWN';
type Severity = 'SEV1' | 'SEV2' | 'SEV3';

const MAX_ALERT_ATTEMPTS = 5;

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

interface QueueBinding {
  send(body: unknown): Promise<void>;
}

interface Env {
  DB: Database;
  ALERT_QUEUE: QueueBinding;
}

interface EndpointRow {
  id: string;
  label: string;
  url: string;
  sla_target_pct: number;
  timeout_ms: number;
  slow_ms: number;
}

interface CheckRow {
  endpointId: string;
  observedAt: number;
  statusCode: number | null;
  latencyMs: number;
  result: CheckResult;
  errorCode: string | null;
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

function severityForTarget(slaTargetPct: number): Severity {
  if (slaTargetPct >= 99.9) {
    return 'SEV1';
  }
  if (slaTargetPct >= 99.5) {
    return 'SEV2';
  }
  return 'SEV3';
}

export function classifyCheck(statusCode: number, latencyMs: number, slowMs: number): CheckResult {
  if (statusCode < 200 || statusCode >= 400) {
    return 'DOWN';
  }
  return latencyMs > slowMs ? 'DEGRADED' : 'UP';
}

async function startRun(
  env: Env,
  triggerName: string,
  scheduledAt: number,
): Promise<{ runId: string; skipped: boolean }> {
  const now = epochSeconds();
  const candidateId = crypto.randomUUID();
  const inserted = await env.DB.prepare(
    `INSERT INTO availability_runs (id, trigger_name, scheduled_at, started_at, status)
     VALUES (?, ?, ?, ?, 'RUNNING')
     ON CONFLICT(trigger_name, scheduled_at) DO NOTHING
     RETURNING id`,
  ).bind(candidateId, triggerName, scheduledAt, now).run<{ id: string }>();

  if (inserted.results.length === 1) {
    return { runId: inserted.results[0].id, skipped: false };
  }

  const existing = await env.DB.prepare(
    `SELECT id FROM availability_runs WHERE trigger_name = ? AND scheduled_at = ?`,
  ).bind(triggerName, scheduledAt).first<{ id: string }>();
  if (!existing) {
    throw new Error('availability run could not be created');
  }
  return { runId: existing.id, skipped: true };
}

async function checkEndpoint(ep: EndpointRow, observedAt: number): Promise<CheckRow> {
  const controller = new AbortController();
  const timer = setTimeout(() => controller.abort(), ep.timeout_ms);
  const startedAt = Date.now();

  try {
    const response = await fetch(ep.url, {
      method: 'GET',
      signal: controller.signal,
      cf: { cacheTtl: 0 },
    });
    const latencyMs = Date.now() - startedAt;
    const statusCode = response.status;
    await response.body?.cancel();
    const result = classifyCheck(statusCode, latencyMs, ep.slow_ms);
    return {
      endpointId: ep.id,
      observedAt,
      statusCode,
      latencyMs,
      result,
      errorCode: result === 'DOWN' ? `HTTP_${statusCode}` : null,
    };
  } catch (error) {
    const latencyMs = Date.now() - startedAt;
    const errorCode = error instanceof Error && error.name === 'AbortError' ? 'TIMEOUT' : 'FETCH_ERROR';
    return {
      endpointId: ep.id,
      observedAt,
      statusCode: null,
      latencyMs,
      result: 'DOWN',
      errorCode,
    };
  } finally {
    clearTimeout(timer);
  }
}

async function refreshDailySummary(
  env: Env,
  endpointId: string,
  dayStart: number,
  computedAt: number,
): Promise<void> {
  const dayEnd = dayStart + 86400;
  const rows = await env.DB.prepare(
    `SELECT result, latency_ms
     FROM uptime_checks
     WHERE endpoint_id = ? AND observed_at >= ? AND observed_at < ?
     ORDER BY latency_ms IS NULL, latency_ms`,
  ).bind(endpointId, dayStart, dayEnd).all<{ result: CheckResult; latency_ms: number | null }>();

  if (rows.results.length === 0) {
    return;
  }

  let up = 0;
  let degraded = 0;
  let down = 0;
  const latencies: number[] = [];
  for (const row of rows.results) {
    if (row.result === 'UP') {
      up += 1;
    } else if (row.result === 'DEGRADED') {
      degraded += 1;
    } else {
      down += 1;
    }
    if (row.latency_ms !== null) {
      latencies.push(row.latency_ms);
    }
  }

  const total = up + degraded + down;
  const successful = up + degraded;
  const uptimePct = Math.round((successful / total) * 1000000) / 10000;
  const p95Index = latencies.length === 0
    ? -1
    : Math.min(latencies.length - 1, Math.ceil(latencies.length * 0.95) - 1);
  const p95Latency = p95Index >= 0 ? latencies[p95Index] : null;
  const dayUtc = new Date(dayStart * 1000).toISOString().slice(0, 10);

  await env.DB.prepare(
    `INSERT INTO availability_daily_summaries
       (day_utc, endpoint_id, total_checks, up_checks, degraded_checks, down_checks, uptime_pct, p95_latency_ms, computed_at)
     VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
     ON CONFLICT(day_utc, endpoint_id) DO UPDATE SET
       total_checks = excluded.total_checks,
       up_checks = excluded.up_checks,
       degraded_checks = excluded.degraded_checks,
       down_checks = excluded.down_checks,
       uptime_pct = excluded.uptime_pct,
       p95_latency_ms = excluded.p95_latency_ms,
       computed_at = excluded.computed_at`,
  ).bind(dayUtc, endpointId, total, up, degraded, down, uptimePct, p95Latency, computedAt).run();
}

async function refreshDailySummaries(
  env: Env,
  observedAt: number,
  endpointIds: string[],
  computedAt: number,
): Promise<void> {
  const todayStart = Math.floor(observedAt / 86400) * 86400;
  for (const endpointId of endpointIds) {
    await refreshDailySummary(env, endpointId, todayStart - 86400, computedAt);
    await refreshDailySummary(env, endpointId, todayStart, computedAt);
  }
}

async function correlateIncidents(
  env: Env,
  runId: string,
  checks: CheckRow[],
  endpointsById: Map<string, EndpointRow>,
  observedAt: number,
): Promise<void> {
  for (const check of checks) {
    if (check.result === 'DOWN') {
      const endpoint = endpointsById.get(check.endpointId);
      if (!endpoint) {
        throw new Error('endpoint missing during incident correlation');
      }
      const incidentId = crypto.randomUUID();
      const dispatchId = crypto.randomUUID();
      const severity = severityForTarget(endpoint.sla_target_pct);
      await env.DB.batch([
        env.DB.prepare(
          `INSERT INTO availability_incidents
             (id, endpoint_id, opened_at, severity, trigger_result, summary, opened_by_run)
           VALUES (?, ?, ?, ?, 'DOWN', ?, ?)
           ON CONFLICT(endpoint_id) WHERE resolved_at IS NULL DO NOTHING`,
        ).bind(
          incidentId,
          check.endpointId,
          observedAt,
          severity,
          `Health check returned HTTP ${check.statusCode ?? 'error'} (${check.errorCode ?? 'unknown'})`,
          runId,
        ),
        env.DB.prepare(
          `INSERT INTO availability_alert_dispatches
             (id, incident_id, transition, message_id, status, queued_at)
           SELECT ?, id, 'OPENED', ?, 'QUEUED', ?
           FROM availability_incidents
           WHERE id = ?`,
        ).bind(dispatchId, dispatchId, observedAt, incidentId),
      ]);
    } else if (check.result === 'UP') {
      const dispatchId = crypto.randomUUID();
      await env.DB.batch([
        env.DB.prepare(
          `UPDATE availability_incidents
           SET resolved_at = ?, resolved_by_run = ?
           WHERE endpoint_id = ? AND resolved_at IS NULL`,
        ).bind(observedAt, runId, check.endpointId),
        env.DB.prepare(
          `INSERT INTO availability_alert_dispatches
             (id, incident_id, transition, message_id, status, queued_at)
           SELECT ?, id, 'RESOLVED', ?, 'QUEUED', ?
           FROM availability_incidents
           WHERE endpoint_id = ? AND resolved_at = ? AND resolved_by_run = ?`,
        ).bind(dispatchId, dispatchId, observedAt, check.endpointId, observedAt, runId),
      ]);
    }
  }
}

async function dispatchPendingAlerts(env: Env): Promise<void> {
  const pending = await env.DB.prepare(
    `SELECT id, incident_id, transition
     FROM availability_alert_dispatches
     WHERE status IN ('QUEUED','FAILED') AND attempts < ?
     ORDER BY queued_at
     LIMIT 10`,
  ).bind(MAX_ALERT_ATTEMPTS).all<{ id: string; incident_id: string; transition: string }>();

  for (const dispatch of pending.results) {
    const attemptAt = epochSeconds();
    try {
      await env.ALERT_QUEUE.send({
        type: 'AVAILABILITY_ALERT',
        dispatchId: dispatch.id,
        messageId: dispatch.id,
        incidentId: dispatch.incident_id,
        transition: dispatch.transition,
      });
      await env.DB.prepare(
        `UPDATE availability_alert_dispatches
         SET status = 'SENT', attempts = attempts + 1, last_attempt_at = ?, sent_at = ?, error_text = NULL
         WHERE id = ?`,
      ).bind(attemptAt, attemptAt, dispatch.id).run();
    } catch (error) {
      const message = error instanceof Error ? error.message : String(error);
      await env.DB.prepare(
        `UPDATE availability_alert_dispatches
         SET status = 'FAILED', attempts = attempts + 1, last_attempt_at = ?, error_text = ?
         WHERE id = ?`,
      ).bind(attemptAt, message.slice(0, 500), dispatch.id).run();
    }
  }
}

export async function runAvailabilityChecks(
  env: Env,
  scheduledAt: number,
  triggerName = 'cron',
): Promise<{ runId: string; skipped: boolean; checked: number; failed: number }> {
  const run = await startRun(env, requireText(triggerName, 'triggerName'), scheduledAt);
  if (run.skipped) {
    return { runId: run.runId, skipped: true, checked: 0, failed: 0 };
  }

  const observedAt = epochSeconds();
  try {
    const endpointsResult = await env.DB.prepare(
      `SELECT id, label, url, sla_target_pct, timeout_ms, slow_ms
       FROM availability_endpoints
       WHERE enabled = 1
       ORDER BY id`,
    ).all<EndpointRow>();
    const endpoints = endpointsResult.results;
    const endpointsById = new Map<string, EndpointRow>(
      endpoints.map((endpoint): [string, EndpointRow] => [endpoint.id, endpoint]),
    );
    const checks: CheckRow[] = [];

    for (const endpoint of endpoints) {
      checks.push(await checkEndpoint(endpoint, observedAt));
    }

    if (checks.length > 0) {
      const inserts = checks.map((check) =>
        env.DB.prepare(
          `INSERT INTO uptime_checks
             (run_id, endpoint_id, observed_at, status_code, latency_ms, result, error_code)
           VALUES (?, ?, ?, ?, ?, ?, ?)`,
        ).bind(
          run.runId,
          check.endpointId,
          check.observedAt,
          check.statusCode,
          check.latencyMs,
          check.result,
          check.errorCode,
        ),
      );
      await env.DB.batch(inserts);
    }

    const completedAt = epochSeconds();
    await refreshDailySummaries(
      env,
      observedAt,
      endpoints.map((endpoint) => endpoint.id),
      completedAt,
    );
    await correlateIncidents(env, run.runId, checks, endpointsById, observedAt);
    await dispatchPendingAlerts(env);

    const failed = checks.filter((check) => check.result === 'DOWN').length;
    await env.DB.prepare(
      `UPDATE availability_runs
       SET status = 'COMPLETED', completed_at = ?, checked_count = ?, failed_count = ?
       WHERE id = ? AND status = 'RUNNING'`,
    ).bind(completedAt, checks.length, failed, run.runId).run();

    return { runId: run.runId, skipped: false, checked: checks.length, failed };
  } catch (error) {
    const message = error instanceof Error ? error.message : String(error);
    await env.DB.prepare(
      `UPDATE availability_runs
       SET status = 'FAILED', completed_at = ?, error_text = ?
       WHERE id = ? AND status = 'RUNNING'`,
    ).bind(epochSeconds(), message.slice(0, 500), run.runId).run();
    throw error;
  }
}

export default {
  async scheduled(
    controller: { scheduledTime: number },
    env: Env,
    _ctx: unknown,
  ): Promise<void> {
    await runAvailabilityChecks(
      env,
      Math.floor(controller.scheduledTime / 1000),
      'cron',
    );
  },
};
```

A run that already exists for the same `trigger_name` and `scheduled_at` is skipped rather than re-executed; a failed run is marked `FAILED` with its error text, and an operator retry should use a distinct trigger name and timestamp so the failed evidence row is preserved. Incident creation and its `OPENED` dispatch row are written in one batch, and resolution plus its `RESOLVED` dispatch row are also batched; the `SELECT` in the dispatch insert produces a row only when the corresponding incident state change occurred. The example opens incidents for `DOWN` checks and resolves them on the next `UP` check; `DEGRADED` results are recorded and summarized but do not open an incident in this local policy. Queue delivery is at-least-once, so the alert consumer must deduplicate using `messageId` (which equals `dispatchId`) before paging or creating a downstream ticket.

## 3. Verification

```sql
SELECT e.id, e.label, e.sla_target_pct, e.enabled,
       c.observed_at, c.result, c.status_code, c.latency_ms
FROM availability_endpoints e
LEFT JOIN uptime_checks c
  ON c.id = (
    SELECT c2.id
    FROM uptime_checks c2
    WHERE c2.endpoint_id = e.id
    ORDER BY c2.observed_at DESC, c2.id DESC
    LIMIT 1
  )
WHERE e.enabled = 1
ORDER BY e.label;
```

```sql
SELECT id, trigger_name, scheduled_at, started_at, completed_at, status,
       checked_count, failed_count, error_text
FROM availability_runs
WHERE scheduled_at >= CAST(strftime('%s','now') AS INTEGER) - 7 * 86400
ORDER BY scheduled_at DESC;
```

```sql
SELECT e.id, e.label, e.sla_target_pct,
       COUNT(c.id) AS total_checks,
       SUM(CASE WHEN c.result IN ('UP','DEGRADED') THEN 1 ELSE 0 END) AS successful_checks,
       ROUND(
         100.0 * SUM(CASE WHEN c.result IN ('UP','DEGRADED') THEN 1 ELSE 0 END) / NULLIF(COUNT(c.id), 0),
         4
       ) AS uptime_pct_30d
FROM availability_endpoints e
LEFT JOIN uptime_checks c
  ON c.endpoint_id = e.id
 AND c.observed_at >= CAST(strftime('%s','now') AS INTEGER) - 30 * 86400
WHERE e.enabled = 1
GROUP BY e.id, e.label, e.sla_target_pct
ORDER BY e.label;
```

```sql
WITH raw AS (
  SELECT date(observed_at, 'unixepoch') AS day_utc,
         endpoint_id,
         COUNT(*) AS total_checks,
         SUM(CASE WHEN result = 'UP' THEN 1 ELSE 0 END) AS up_checks,
         SUM(CASE WHEN result = 'DEGRADED' THEN 1 ELSE 0 END) AS degraded_checks,
         SUM(CASE WHEN result = 'DOWN' THEN 1 ELSE 0 END) AS down_checks
  FROM uptime_checks
  WHERE observed_at >= CAST(strftime('%s','now') AS INTEGER) - 7 * 86400
  GROUP BY date(observed_at, 'unixepoch'), endpoint_id
)
SELECT raw.day_utc, raw.endpoint_id, raw.total_checks AS raw_total,
       s.total_checks AS summary_total, raw.up_checks, s.up_checks,
       raw.degraded_checks, s.degraded_checks, raw.down_checks, s.down_checks
FROM raw
LEFT JOIN availability_daily_summaries s
  ON s.day_utc = raw.day_utc
 AND s.endpoint_id = raw.endpoint_id
WHERE s.endpoint_id IS NULL
   OR s.total_checks != raw.total_checks
   OR s.up_checks != raw.up_checks
   OR s.degraded_checks != raw.degraded_checks
   OR s.down_checks != raw.down_checks
ORDER BY raw.day_utc DESC, raw.endpoint_id;
```

```sql
SELECT i.id, i.endpoint_id, e.label, i.severity, i.trigger_result, i.opened_at,
       CAST(strftime('%s','now') AS INTEGER) - i.opened_at AS age_seconds
FROM availability_incidents i
JOIN availability_endpoints e ON e.id = i.endpoint_id
WHERE i.resolved_at IS NULL
ORDER BY i.opened_at;
```

```sql
SELECT i.id AS incident_id, i.endpoint_id, i.resolved_at,
       'MISSING_OPEN_DISPATCH' AS issue
FROM availability_incidents i
LEFT JOIN availability_alert_dispatches d
  ON d.incident_id = i.id
 AND d.transition = 'OPENED'
WHERE d.id IS NULL
UNION ALL
SELECT d.incident_id, i.endpoint_id, i.resolved_at,
       d.status || ':' || d.attempts || ':' || COALESCE(d.error_text, '') AS issue
FROM availability_alert_dispatches d
JOIN availability_incidents i ON i.id = d.incident_id
WHERE d.status != 'SENT'
ORDER BY issue, incident_id;
```

## Anti-patterns

- Treating a 99.9% target, five-minute cadence or automatic SLA incident as an AICPA A1 requirement; state them as local service commitments and monitoring policy, and separately record A1.3 recovery plan testing evidence.
- Using a moving 30-day window start as a primary key with `INSERT OR REPLACE`; each run creates a new overlapping key and hides history. Use the stable UTC day and endpoint key with `ON CONFLICT ... DO UPDATE`.
- Relying on Workers KV or a dashboard cache as the audit evidence store; KV is eventually consistent and lacks transactional guarantees. Keep D1 raw checks and summaries authoritative.
- Passing required summary or incident work to `ctx.waitUntil()` and returning; failures become invisible. Await the scheduled work and record run failure.
- Recording an alert only in memory or queueing without an outbox row; a queue send failure leaves no retryable evidence and a retry can duplicate alerts without a message identifier.
- Hardcoding endpoint URLs in the Worker or running the monitor in the same deployment unit as the service it monitors; configuration belongs in audited data and the monitor should remain independently deployable for resilience.

## Gotchas

- The AICPA TSC states that availability does not by itself set a minimum acceptable performance level. Uptime percentage targets come from contracts, SLAs or management objectives; the control is whether the entity monitors and manages availability against its objectives.
- A1.3 requires testing recovery plan procedures supporting system recovery; uptime checks and incident resolution records are not a substitute for recovery testing and backup restore evidence.
- Cron Trigger changes propagate in up to 15 minutes and missed invocations are not replayed; keep a run record and alert on missing or failed runs, and do not assume a cron invocation occurred during propagation windows.
- Scheduled handlers run on underutilized machines across Cloudflare's network and do not use Worker Placement directly; do not rely on `globalThis.colo` or any region value for evidence or routing decisions.
- Workers Cron limits include 15-minute wall time, 10 ms CPU on Free, a Paid default of 30 seconds CPU for intervals under one hour (up to 5 minutes), 15 minutes CPU for intervals of one hour or more, 128 MB memory and 50/10,000 subrequests; D1 limits include 30-second queries, 100 bound parameters, 100 KB SQL, 2 MB rows, 50 MB results and 1,000/10,000 queries per invocation.
- Queues provides at-least-once delivery by default; message size is 128 KB, retention is 24 hours Free or up to 14 days Paid, and consumer batch size is at most 100. The consumer must use the message identifier for deduplication.
- `ON CONFLICT(endpoint_id) WHERE resolved_at IS NULL DO NOTHING` matches the partial unique index; if a second check fails while an incident is already open, no new incident or dispatch row is created.
- A run with status `FAILED` may have committed some check rows before the error; use the daily summary mismatch and failed-run queries to reconcile before relying on the period report, and retry under a new trigger name or timestamp.

## Related

- [SOC 2 compliance overview](soc2-compliance.md)
- [SOC 2 CC7 system operations](soc2-cc7-system-operations.md)
- [SOC 2 continuous compliance](soc2-continuous-compliance.md)
- [SOC 2 Type 2 controls engineering](soc2-type2-controls-engineering.md)
- [Business continuity plan](business-continuity-plan.md)
- [SOC 2 evidence collection automation](soc2-evidence-collection-automation.md)

## Sources

- AICPA 2017 Trust Services Criteria (with revised points of focus 2022): https://www.aicpa-cima.com/resources/download/2017-trust-services-criteria-with-revised-points-of-focus-2022
- AICPA Trust Services Criteria resource page: https://www.aicpa-cima.com/resources/article/2017-trust-services-criteria-with-revised-points-of-focus-2022
- AICPA SOC 2 audit and assurance topic: https://www.aicpa-cima.com/topic/audit-assurance/audit-and-assurance-greater-than-soc-2/
- AICPA SOC suite of services: https://www.aicpa-cima.com/resources/landing/system-and-organization-controls-soc-suite-of-services
- Cloudflare Workers Cron Triggers: https://developers.cloudflare.com/workers/configuration/cron-triggers/
- Cloudflare Workers Scheduled Handler: https://developers.cloudflare.com/workers/runtime-apis/handlers/scheduled/
- Cloudflare Workers limits: https://developers.cloudflare.com/workers/platform/limits/
- Cloudflare Queues delivery guarantees: https://developers.cloudflare.com/queues/reference/delivery-guarantees/
- Cloudflare Queues limits: https://developers.cloudflare.com/queues/platform/limits/
- Cloudflare D1 platform limits: https://developers.cloudflare.com/d1/platform/limits/
- Cloudflare D1 SQL statements: https://developers.cloudflare.com/d1/sql-api/sql-statements/
- Cloudflare Workers KV how KV works: https://developers.cloudflare.com/kv/concepts/how-kv-works/
