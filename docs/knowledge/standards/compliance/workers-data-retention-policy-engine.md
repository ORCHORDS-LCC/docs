# Configurable Data Retention Policy Engine in Cloudflare Workers

Date: 2026-08-24 / Author: example.com / Status: production

## Status correction

Corrected on 2026-12-26 against Regulation (EU) 2016/679 (GDPR) Articles 5(1)(e), 5(2), 17, 30(1)(f) and Recital 39, and Cloudflare D1 and Workers documentation.

Earlier revisions presented fixed retention periods (`consent_records` 1825 days, `marketing_leads` 730 days, `breach_notifications` 2555 days and a seven-year deletion-log rule) as legally mandated constants, exposed unauthenticated policy routes that accepted arbitrary table and column names, interpolated those identifiers into SQL, declared policies for tables that had no schema in the card, allowed zero or negative retention values, compared JavaScript ISO strings with SQLite `datetime('now')` strings, deleted rows and wrote the audit row in separate statements, and called the D1 audit table immutable and never-deleted. Corrected positions:

- **Retention periods are documented policy decisions, not universal statutory constants**: GDPR Article 5(1)(e) requires that personal data be kept in a form permitting identification for no longer than necessary for the purposes, and Recital 39 calls for time limits for erasure or periodic review. Article 30(1)(f) asks for envisaged erasure time limits in the record of processing activities where possible; Article 5(2) requires the controller to demonstrate compliance. The GDPR does not prescribe one table of 90-day session logs, 365-day analytics, five-year consent evidence, two-year marketing leads or seven-year breach records. Sector and tax laws can impose minimum retention for particular records (such as accounting or transaction records) in a given jurisdiction; those periods must be researched from the applicable official sources per processing purpose. The card no longer asserts LGPD, NDPR or PDPA article numbers as equivalent constants; verify each applicable law's official text separately.
- **Policies start disabled and carry their justification**: every `retention_policies` row now requires a positive integer `retention_days` (minimum 1, enforced by a database `CHECK` and input validation), a `legal_basis_ref`, a written `justification`, an accountable `owner`, and a future `review_at` date. No seed rows are inserted. An operator saves a policy only after documenting the purpose, the legal basis or legitimate interest, any minimum retention obligation, and the periodic review that keeps the period necessary (Article 5(1)(e), Article 5(2), Recital 39).
- **Policy administration is authenticated and allowlisted**: the old Hono `GET`, `PUT` and `POST` routes accepted unauthenticated requests; `target_table` and `date_column` came from request or database data, the purge handler's allowlist was only a last-moment check, and the create route did not validate at all. The corrected card exposes no policy HTTP routes. Domain functions are called only after the Worker's admin authentication and authorization check. Targets are compile-time keys in `RETENTION_TARGETS`; all SQL is static per target, and no table or column name from a request or database row is interpolated into SQL. The schema also constrains `target_key` to the same fixed list.
- **Schema exists before code**: the old card referenced target tables (`session_logs`, `analytics_events`, `lgpd_consent`, `marketing_leads`, `ndpr_breach_log`, `pdpa_consents`) that it never created, and referenced `deletion_log` before defining it. This revision declares three product tables (`session_logs`, `analytics_events`, `marketing_leads`), the policy, policy-event, run, lock and deletion-log tables, and the indexes used by the purge queries before any TypeScript.
- **Consistent integer Unix-second timestamps**: all timestamps are integer Unix seconds written with `unixepoch()` or converted from `scheduledTime`. The old cutoff used `new Date().toISOString().slice(0, 19)`, producing `YYYY-MM-DDTHH:MM:SS` with a `T`, while SQLite `datetime('now')` stores `YYYY-MM-DD HH:MM:SS` with a space. Text comparison against a `T` cutoff sorts same-day rows as older than the cutoff (`T` sorts after a space), so same-day rows could be deleted early; the new schema uses integers and numeric comparison. Cutoff is `now - retention_days * 86400`.
- **Batched transactional deletes**: the old handler ran one unbounded `DELETE` and then a separate `INSERT` into `deletion_log`; a crash or failure between them lost either the audit record or the evidence of which deletion succeeded, and a large delete could exceed query limits. Each batch now selects up to 50 expired row IDs, deletes those IDs with `DELETE ... WHERE id IN (SELECT value FROM json_each(?))`, and inserts the `deletion_log` row in the same `env.DB.batch([...])` call. D1 runs the statements in one SQLite transaction and rolls the batch back together on failure; transaction control statements such as `BEGIN` and `COMMIT` are rejected by D1. D1 allows 100 bound parameters per query and a maximum SQL query duration of 30 seconds, so batching keeps each statement small and bounded; per target per run the engine stops after 20 batches and leaves the rest for the next run.
- **Failed batches are visible and retryable**: the batch failure path writes a `failed` row with a short error code (not a raw database message or deleted content), and the remaining expired rows stay eligible for the next scheduled run. The engine does not copy deleted personal data into the log; only target, cutoff, count, status and time are recorded. If keeping specific row identifiers is legally required, store the minimum reference under its own access controls and retention period rather than archiving deleted content wholesale.
- **Idempotent scheduled execution**: a single-row lease in `retention_run_lock` prevents overlapping Cron invocations from counting the same deletion twice; the lease is cleared when the run finishes and expires after 15 minutes, matching the Workers Cron wall-time limit, so a crashed invocation does not block later runs. Deletion by age is idempotent, so a retried or delayed run safely continues from what remains. The old advice to cap work by relying on a 30-second CPU timeout was imprecise: on Workers Paid, HTTP requests and Cron Triggers with intervals under one hour default to 30 seconds of CPU and can be raised to 5 minutes; Cron Triggers with intervals of one hour or more have a 15-minute CPU limit, and every Cron invocation has a 15-minute wall-time limit. The engine caps its own work instead of relying on termination.
- **The audit trail is mutable and time-bounded**: `deletion_log` is an ordinary D1 table, not immutable storage; credentials with D1 access can change it. The card no longer says the log is "never deleted" or that seven years is generally required. The `retention_audit` target prunes old `deletion_log` rows under its own reviewed policy and records the pruned count in `retention_runs`; `retention_policy_events`, `retention_runs` and database backups/logs need their own documented retention, access control and deletion or archival process. D1 does not provide WORM guarantees.
- **Code and verification**: removed the unauthenticated Hono routes, the placeholder HTTP requests, unsafe dynamic table and column interpolation, and the non-existent `wrangler triggers invoke` command. The card now documents local Cron testing with `npx wrangler dev --test-scheduled` and the local scheduled route, uses relative links to existing compliance cards, and cites official GDPR and Cloudflare sources.

## Symptom / Use-case

A Worker stores session logs, analytics events and marketing leads in D1. Each category has a different business and legal retention rationale, and the team wants one scheduled engine that reads centrally managed policies and deletes expired rows without scattering date arithmetic across the codebase. The previous implementation seeded periods from memory, let anyone on the internet change a policy through a JSON endpoint, stored table and column names in the policy table, and wrote a deletion count after a separate delete call. A policy could point at a table that did not exist, the cutoff format made today's rows look expired, a crash left rows deleted without a log entry, and the deletion log grew forever.

The platform needs a schema-first retention engine with documented, reviewed policies; compile-time allowlisted targets and static SQL; integer Unix-second cutoffs; bounded, atomic delete-and-log batches; a run lease for overlapping Cron invocations; visible failures that retry on the next run; and a bounded, access-controlled audit trail that does not itself become an indefinite personal-data store.

## Context

Key requirements in force on 26 December 2026:

- **GDPR Article 5(1)(e)**: personal data must be kept in a form which permits identification of data subjects for no longer than is necessary for the purposes for which the personal data are processed.
- **GDPR Recital 39**: the controller should establish time limits for erasure or for a periodic review, and storage periods should be limited to a strict minimum.
- **GDPR Article 5(2) and Article 30(1)(f)**: accountability and documented time limits for erasure of the different categories of personal data where possible.
- **GDPR Article 17**: erasure obligations and exceptions, including legal claims and legal obligations; a retention schedule must not delete records subject to a legal hold or a specific retention obligation.
- **No universal retention table**: periods are specific to purpose, jurisdiction, sector, contract and legal obligation. Fixed seeds in a generic engine are not legal advice and become stale; record the basis and review date instead.
- **Cloudflare D1**: `batch()` executes statements in order in one SQLite transaction and rolls back together on failure; SQL transaction control statements are rejected; max bound parameters per query is 100; max SQL query duration is 30 seconds; the database is single-threaded per database instance; large deletes should be batched; `json_each()` expands a JSON array parameter for an `IN` query; D1 tables are mutable and are not WORM storage.
- **Cloudflare Workers Cron Triggers**: schedules run on UTC cron expressions; `scheduled()` receives `controller.scheduledTime` in epoch milliseconds; the `scheduled()` invocation has a 15-minute wall-time limit; Workers Paid HTTP requests and Cron Triggers with intervals under one hour default to 30 seconds of CPU (configurable up to 5 minutes), while Cron Triggers with intervals of one hour or more have a 15-minute CPU limit; Workers memory is 128 MB per isolate.
- **Local testing**: Wrangler exposes the local scheduled route with `npx wrangler dev --test-scheduled`; the route accepts a `cron` query parameter. The old `wrangler triggers invoke` command does not exist.

## 1. Schema — Product Tables, Policies, Runs, Lock and Audit Log

```sql
-- migrations/0001_retention_engine.sql
PRAGMA foreign_keys = ON;

-- Product tables referenced by the retention targets. Timestamps are integer
-- Unix seconds so cutoffs compare numerically, never as formatted text.
CREATE TABLE IF NOT EXISTS session_logs (
  id         TEXT PRIMARY KEY,
  created_at INTEGER NOT NULL CHECK (created_at > 0)
);
CREATE INDEX IF NOT EXISTS idx_session_logs_created
  ON session_logs(created_at, id);

CREATE TABLE IF NOT EXISTS analytics_events (
  id         TEXT PRIMARY KEY,
  created_at INTEGER NOT NULL CHECK (created_at > 0)
);
CREATE INDEX IF NOT EXISTS idx_analytics_events_created
  ON analytics_events(created_at, id);

CREATE TABLE IF NOT EXISTS marketing_leads (
  id         TEXT PRIMARY KEY,
  created_at INTEGER NOT NULL CHECK (created_at > 0)
);
CREATE INDEX IF NOT EXISTS idx_marketing_leads_created
  ON marketing_leads(created_at, id);

-- One policy per allowlisted target. No seed rows: an operator creates a
-- policy only after documenting the purpose, basis and review date.
CREATE TABLE IF NOT EXISTS retention_policies (
  target_key       TEXT PRIMARY KEY CHECK (target_key IN (
                     'session_logs',
                     'analytics_events',
                     'marketing_leads',
                     'retention_audit'
                   )),
  retention_days   INTEGER NOT NULL CHECK (retention_days >= 1),
  enabled          INTEGER NOT NULL DEFAULT 0 CHECK (enabled IN (0, 1)),
  legal_basis_ref  TEXT NOT NULL CHECK (length(trim(legal_basis_ref)) > 0),
  justification    TEXT NOT NULL CHECK (length(trim(justification)) > 0),
  owner            TEXT NOT NULL CHECK (length(trim(owner)) > 0),
  review_at        INTEGER NOT NULL CHECK (review_at > 0),
  updated_at       INTEGER NOT NULL DEFAULT (unixepoch()),
  updated_by       TEXT NOT NULL CHECK (length(trim(updated_by)) > 0)
);

-- Audit trail of policy changes. This table is metadata, not a place for
-- personal data from the target tables.
CREATE TABLE IF NOT EXISTS retention_policy_events (
  id              TEXT PRIMARY KEY,
  target_key      TEXT NOT NULL CHECK (target_key IN (
                    'session_logs',
                    'analytics_events',
                    'marketing_leads',
                    'retention_audit'
                  )),
  actor           TEXT NOT NULL CHECK (length(trim(actor)) > 0),
  retention_days  INTEGER NOT NULL CHECK (retention_days >= 1),
  enabled         INTEGER NOT NULL CHECK (enabled IN (0, 1)),
  legal_basis_ref TEXT NOT NULL CHECK (length(trim(legal_basis_ref)) > 0),
  justification   TEXT NOT NULL CHECK (length(trim(justification)) > 0),
  review_at       INTEGER NOT NULL CHECK (review_at > 0),
  occurred_at     INTEGER NOT NULL DEFAULT (unixepoch())
);
CREATE INDEX IF NOT EXISTS idx_retention_policy_events_target
  ON retention_policy_events(target_key, occurred_at DESC);

-- One row per Cron invocation that acquired the lease.
CREATE TABLE IF NOT EXISTS retention_runs (
  id                TEXT PRIMARY KEY,
  started_at        INTEGER NOT NULL CHECK (started_at > 0),
  finished_at       INTEGER,
  status            TEXT NOT NULL DEFAULT 'running'
                    CHECK (status IN ('running', 'completed', 'failed')),
  targets_processed INTEGER NOT NULL DEFAULT 0 CHECK (targets_processed >= 0),
  rows_deleted      INTEGER NOT NULL DEFAULT 0 CHECK (rows_deleted >= 0),
  audit_rows_pruned INTEGER NOT NULL DEFAULT 0 CHECK (audit_rows_pruned >= 0),
  error_code        TEXT,
  CHECK (status = 'running' OR finished_at IS NOT NULL),
  CHECK (status != 'failed' OR length(COALESCE(error_code, '')) > 0)
);
CREATE INDEX IF NOT EXISTS idx_retention_runs_started
  ON retention_runs(started_at DESC);

-- Single-row lease that stops overlapping Cron invocations from double-logging
-- the same batch. Expires after the Workers Cron wall-time limit.
CREATE TABLE IF NOT EXISTS retention_run_lock (
  singleton    INTEGER PRIMARY KEY CHECK (singleton = 1),
  run_id       TEXT NOT NULL,
  locked_until INTEGER NOT NULL CHECK (locked_until > 0)
);

-- One row per successful delete batch (or failed batch attempt). The log keeps
-- counts and cutoffs only, never the deleted rows or their personal data.
CREATE TABLE IF NOT EXISTS deletion_log (
  id           TEXT PRIMARY KEY,
  run_id       TEXT NOT NULL REFERENCES retention_runs(id),
  target_key   TEXT NOT NULL CHECK (target_key IN (
                 'session_logs',
                 'analytics_events',
                 'marketing_leads',
                 'retention_audit'
               )),
  cutoff_at    INTEGER NOT NULL CHECK (cutoff_at > 0),
  rows_deleted INTEGER NOT NULL CHECK (rows_deleted >= 0),
  status       TEXT NOT NULL CHECK (status IN ('deleted', 'failed')),
  error_code   TEXT,
  logged_at    INTEGER NOT NULL DEFAULT (unixepoch()),
  CHECK (status != 'failed' OR length(COALESCE(error_code, '')) > 0)
);
CREATE INDEX IF NOT EXISTS idx_deletion_log_run
  ON deletion_log(run_id);
CREATE INDEX IF NOT EXISTS idx_deletion_log_target_logged
  ON deletion_log(target_key, logged_at);
CREATE INDEX IF NOT EXISTS idx_deletion_log_logged_at
  ON deletion_log(logged_at, id);
```

`retention_policies` starts with no rows. A policy is saved with `enabled = 0` until the owner and reviewer have documented the legal basis, any minimum retention obligation, and the review date; enabling it is an explicit change that is recorded in `retention_policy_events`. The old seed periods (90 days for sessions, 365 days for analytics, 1,825 days for consent records, 730 days for leads and 2,555 days for breach evidence) were invented defaults, not statutory periods, and were removed.

## 2. Admin Policy Configuration

The functions below are domain helpers. Call them only from a route or internal tool that has already authenticated an administrator and checked the authorization policy for retention settings; the card intentionally does not provide an unauthenticated HTTP route.

```typescript
// src/retention/policy.ts
export interface Env {
  DB: D1Database;
}

// Compile-time allowlist. The table name and timestamp column exist only in
// these static SQL strings; neither is ever read from a request or a DB row.
export const RETENTION_TARGETS = {
  session_logs: {
    selectExpiredSql:
      'SELECT id FROM session_logs WHERE created_at < ? ORDER BY created_at, id LIMIT ?',
    deleteSql:
      'DELETE FROM session_logs WHERE id IN (SELECT value FROM json_each(?))',
  },
  analytics_events: {
    selectExpiredSql:
      'SELECT id FROM analytics_events WHERE created_at < ? ORDER BY created_at, id LIMIT ?',
    deleteSql:
      'DELETE FROM analytics_events WHERE id IN (SELECT value FROM json_each(?))',
  },
  marketing_leads: {
    selectExpiredSql:
      'SELECT id FROM marketing_leads WHERE created_at < ? ORDER BY created_at, id LIMIT ?',
    deleteSql:
      'DELETE FROM marketing_leads WHERE id IN (SELECT value FROM json_each(?))',
  },
  retention_audit: {
    selectExpiredSql:
      'SELECT id FROM deletion_log WHERE logged_at < ? ORDER BY logged_at, id LIMIT ?',
    deleteSql:
      'DELETE FROM deletion_log WHERE id IN (SELECT value FROM json_each(?))',
  },
} as const;

export type RetentionTargetKey = keyof typeof RETENTION_TARGETS;

export interface RetentionPolicyInput {
  targetKey: RetentionTargetKey;
  retentionDays: number;
  enabled: boolean;
  legalBasisRef: string;
  justification: string;
  owner: string;
  reviewAt: number;
}

function requireText(value: string, field: string, maxLength: number): string {
  const trimmed = value.trim();
  if (trimmed.length === 0 || trimmed.length > maxLength) {
    throw new Error(`${field} must be between 1 and ${maxLength} characters`);
  }
  return trimmed;
}

export async function saveRetentionPolicy(
  env: Env,
  actor: string,
  input: RetentionPolicyInput,
  now = Math.floor(Date.now() / 1000),
): Promise<void> {
  // The route must authenticate the admin and authorize retention.manage
  // before calling this function; actor is the authenticated admin identifier.
  const actorText = requireText(actor, 'actor', 200);

  if (!Object.prototype.hasOwnProperty.call(RETENTION_TARGETS, input.targetKey)) {
    throw new Error('unknown retention target');
  }
  if (!Number.isInteger(input.retentionDays) || input.retentionDays < 1) {
    throw new Error('retentionDays must be a positive integer');
  }
  if (input.retentionDays > 36500) {
    throw new Error('retentionDays exceeds the configured maximum');
  }
  if (!Number.isInteger(input.reviewAt) || input.reviewAt <= now) {
    throw new Error('reviewAt must be a future Unix timestamp');
  }

  const legalBasisRef = requireText(input.legalBasisRef, 'legalBasisRef', 300);
  const justification = requireText(input.justification, 'justification', 1000);
  const owner = requireText(input.owner, 'owner', 200);
  const enabled = input.enabled ? 1 : 0;
  const eventId = crypto.randomUUID();

  // The policy row and its change event commit or roll back together.
  await env.DB.batch([
    env.DB.prepare(
      `INSERT INTO retention_policies
         (target_key, retention_days, enabled, legal_basis_ref, justification,
          owner, review_at, updated_at, updated_by)
       VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
       ON CONFLICT(target_key) DO UPDATE SET
         retention_days = excluded.retention_days,
         enabled = excluded.enabled,
         legal_basis_ref = excluded.legal_basis_ref,
         justification = excluded.justification,
         owner = excluded.owner,
         review_at = excluded.review_at,
         updated_at = excluded.updated_at,
         updated_by = excluded.updated_by`,
    ).bind(
      input.targetKey,
      input.retentionDays,
      enabled,
      legalBasisRef,
      justification,
      owner,
      input.reviewAt,
      now,
      actorText,
    ),
    env.DB.prepare(
      `INSERT INTO retention_policy_events
         (id, target_key, actor, retention_days, enabled, legal_basis_ref,
          justification, review_at, occurred_at)
       VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)`,
    ).bind(
      eventId,
      input.targetKey,
      actorText,
      input.retentionDays,
      enabled,
      legalBasisRef,
      justification,
      input.reviewAt,
      now,
    ),
  ]);
}
```

The `retention_audit` target points only at `deletion_log`. Pruning the deletion log does not write another `deletion_log` row (which would recreate the table it is pruning); the number removed is recorded in `retention_runs.audit_rows_pruned`. `retention_policy_events` and `retention_runs` are small metadata tables but still need a documented review, access control and pruning or archival process; they are not exempt from storage limitation merely because they are called audit metadata.

## 3. Cron Purge Engine

```typescript
// src/retention/purge.ts
import {
  RETENTION_TARGETS,
  type Env,
  type RetentionTargetKey,
} from './policy';

const BATCH_SIZE = 50;
// 20 batches x 50 rows bounds one target to at most 1,000 rows per run.
// A large backlog continues on later runs instead of risking the invocation.
const MAX_BATCHES_PER_TARGET = 20;
const RUN_LOCK_SECONDS = 900; // 15-minute Worker Cron wall-time limit

type PolicyRow = {
  target_key: string;
  retention_days: number;
};

type RunCounters = {
  targetsProcessed: number;
  rowsDeleted: number;
  auditRowsPruned: number;
};

function isTargetKey(value: string): value is RetentionTargetKey {
  return Object.prototype.hasOwnProperty.call(RETENTION_TARGETS, value);
}

async function acquireRunLock(
  env: Env,
  runId: string,
  now: number,
): Promise<boolean> {
  // Insert the singleton lease, or take it over only when the previous lease
  // has expired. WHERE false on conflict changes zero rows.
  const result = await env.DB.prepare(
    `INSERT INTO retention_run_lock (singleton, run_id, locked_until)
     VALUES (1, ?, ?)
     ON CONFLICT(singleton) DO UPDATE SET
       run_id = excluded.run_id,
       locked_until = excluded.locked_until
     WHERE retention_run_lock.locked_until <= ?`,
  )
    .bind(runId, now + RUN_LOCK_SECONDS, now)
    .run();
  return result.meta.changes === 1;
}

async function logFailure(
  env: Env,
  runId: string,
  targetKey: RetentionTargetKey,
  cutoffAt: number,
  errorCode: string,
): Promise<void> {
  try {
    await env.DB.prepare(
      `INSERT INTO deletion_log
         (id, run_id, target_key, cutoff_at, rows_deleted, status, error_code, logged_at)
       VALUES (?, ?, ?, ?, 0, 'failed', ?, unixepoch())`,
    )
      .bind(
        crypto.randomUUID(),
        runId,
        targetKey,
        cutoffAt,
        errorCode.slice(0, 120),
      )
      .run();
  } catch {
    // If the failure cannot be written, the run summary update still records
    // the run-level error when possible; the lock expires after its TTL.
  }
}

async function purgeTarget(
  env: Env,
  runId: string,
  targetKey: RetentionTargetKey,
  retentionDays: number,
  now: number,
  counters: RunCounters,
): Promise<void> {
  const cutoffAt = now - retentionDays * 86_400;
  const target = RETENTION_TARGETS[targetKey];

  for (let batch = 0; batch < MAX_BATCHES_PER_TARGET; batch += 1) {
    const page = await env.DB.prepare(target.selectExpiredSql)
      .bind(cutoffAt, BATCH_SIZE)
      .all<{ id: string }>();
    const ids = page.results.map((row) => row.id);
    if (ids.length === 0) break;

    const payload = JSON.stringify(ids);

    try {
      if (targetKey === 'retention_audit') {
        // Do not write a deletion_log row for deleting deletion_log rows;
        // record the count on the run summary instead.
        const result = await env.DB.prepare(target.deleteSql).bind(payload).run();
        counters.auditRowsPruned += result.meta.changes;
      } else {
        // The delete and its audit row commit or roll back together.
        await env.DB.batch([
          env.DB.prepare(target.deleteSql).bind(payload),
          env.DB.prepare(
            `INSERT INTO deletion_log
               (id, run_id, target_key, cutoff_at, rows_deleted, status, logged_at)
             VALUES (?, ?, ?, ?, ?, 'deleted', unixepoch())`,
          ).bind(
            crypto.randomUUID(),
            runId,
            targetKey,
            cutoffAt,
            ids.length,
          ),
        ]);
        counters.rowsDeleted += ids.length;
      }
    } catch (error) {
      const errorCode =
        error instanceof Error && error.name.length > 0
          ? error.name
          : 'DeleteBatchFailed';
      await logFailure(env, runId, targetKey, cutoffAt, errorCode);
      // Leave remaining expired rows for the next scheduled run.
      break;
    }

    if (ids.length < BATCH_SIZE) break;
  }
}

export async function runRetentionPurge(
  env: Env,
  now = Math.floor(Date.now() / 1000),
): Promise<{
  skipped: boolean;
  rowsDeleted: number;
  auditRowsPruned: number;
}> {
  const runId = crypto.randomUUID();
  if (!(await acquireRunLock(env, runId, now))) {
    return { skipped: true, rowsDeleted: 0, auditRowsPruned: 0 };
  }

  const counters: RunCounters = {
    targetsProcessed: 0,
    rowsDeleted: 0,
    auditRowsPruned: 0,
  };
  let status: 'completed' | 'failed' = 'completed';
  let errorCode: string | null = null;

  try {
    await env.DB.prepare(
      `INSERT INTO retention_runs (id, started_at, status)
       VALUES (?, ?, 'running')`,
    )
      .bind(runId, now)
      .run();

    const { results } = await env.DB.prepare(
      `SELECT target_key, retention_days
         FROM retention_policies
        WHERE enabled = 1
        ORDER BY target_key`,
    ).all<PolicyRow>();

    for (const policy of results) {
      // The table CHECK also prevents unknown target keys.
      if (!isTargetKey(policy.target_key)) continue;
      try {
        await purgeTarget(
          env,
          runId,
          policy.target_key,
          policy.retention_days,
          now,
          counters,
        );
        counters.targetsProcessed += 1;
      } catch (error) {
        const cutoffAt = now - policy.retention_days * 86_400;
        const code =
          error instanceof Error && error.name.length > 0
            ? error.name
            : 'TargetPurgeFailed';
        await logFailure(env, runId, policy.target_key, cutoffAt, code);
      }
    }
  } catch (error) {
    status = 'failed';
    errorCode =
      error instanceof Error && error.name.length > 0
        ? error.name
        : 'RetentionRunFailed';
  } finally {
    try {
      // Close the run and release the lease together; otherwise the lease
      // expires on its own after RUN_LOCK_SECONDS.
      await env.DB.batch([
        env.DB.prepare(
          `UPDATE retention_runs
              SET finished_at = unixepoch(),
                  status = ?,
                  targets_processed = ?,
                  rows_deleted = ?,
                  audit_rows_pruned = ?,
                  error_code = ?
            WHERE id = ? AND status = 'running'`,
        ).bind(
          status,
          counters.targetsProcessed,
          counters.rowsDeleted,
          counters.auditRowsPruned,
          errorCode,
          runId,
        ),
        env.DB.prepare(
          `DELETE FROM retention_run_lock
            WHERE singleton = 1 AND run_id = ?`,
        ).bind(runId),
      ]);
    } catch {
      // A later run can take over once the lease TTL has passed.
    }
  }

  return {
    skipped: false,
    rowsDeleted: counters.rowsDeleted,
    auditRowsPruned: counters.auditRowsPruned,
  };
}
```

```typescript
// src/index.ts
import { runRetentionPurge } from './retention/purge';
import type { Env } from './retention/policy';

export default {
  async scheduled(
    controller: ScheduledController,
    env: Env,
  ): Promise<void> {
    // controller.scheduledTime is epoch milliseconds; D1 stores epoch seconds.
    const now = Math.floor(controller.scheduledTime / 1000);
    await runRetentionPurge(env, now);
  },
};
```

```toml
# wrangler.toml — daily at 02:00 UTC
[triggers]
crons = ["0 2 * * *"]
```

A successful batch writes one `deletion_log` row per target batch; a 500-row purge therefore produces ten rows by default (ten batches of 50), not one aggregate row. If a policy is disabled or a target has no policy, the target is not touched. If a batch fails, the transaction rolls back the delete and the log insert, a failed row with `rows_deleted = 0` and an `error_code` is attempted, and the next run retries the still-expired rows. Failure rows contain no raw database error text, so object identifiers or values from an exception message do not leak into the log.

## Anti-patterns

- **Storing or accepting table and column names for retention targets** — a policy row that names `target_table` and `date_column` turns configuration data into SQL structure. Keep targets in a compile-time map with static SQL and constrain `target_key` in the schema as well.
- **Exposing policy update routes without authentication or authorization** — listing and editing retention policy is an administrative operation. Authenticate and authorize before calling `saveRetentionPolicy`, validate every field, and log the authenticated actor.
- **Seeding invented statutory periods** — a seeded row such as "breach evidence: 2,555 days" or "consent records: 1,825 days" looks authoritative but is not in the GDPR. Require a legal basis reference, written justification, accountable owner and review date; start disabled and record the review.
- **Treating `retention_days = 0` or negative values as valid** — zero deletes newly inserted rows on the next run and a negative value deletes future-dated rows. Enforce an integer minimum of 1 in both the database constraint and the input validation.
- **Comparing ISO strings with SQLite `datetime('now')` strings** — the `T` separator vs the space separator changes text ordering (`T` sorts after a space), so same-day rows can be treated as expired. Store integer Unix seconds and compare numbers.
- **Deleting and logging in separate calls** — a failure between `DELETE` and `INSERT INTO deletion_log` leaves an unlogged deletion or a log row for a deletion that never committed. Use one `env.DB.batch([...])` with the delete and log insert together, or rely on idempotent retry with visible failed rows.
- **Unbounded `DELETE` statements** — a large delete can exceed D1's 30-second query-duration limit and consume the invocation's CPU budget. Select a bounded ID page, delete with `json_each()` and a known maximum, and stop when the batch is smaller than the page size or the per-run cap is reached.
- **Calling the deletion log immutable and never-deleted** — D1 tables are mutable by any principal with database access, and an indefinitely retained deletion log becomes its own storage-limitation problem. Restrict access, set a reviewed `retention_audit` policy, and keep row identifiers and personal data out of the log.
- **Copying deleted rows into an archive by default** — archiving the rows you just deleted defeats the retention policy and creates a second store to secure and erase. Log counts only; if a specific legal obligation requires retaining a record or identifier, store the minimum necessary under its own basis, access controls and retention period.
- **Relying on a Cron timeout to stop a runaway run** — a timeout kills the invocation mid-work and leaves cleanup unclear. Bound batches and per-run work in code, use the lease to avoid overlapping runs, and let the next invocation continue.
- **Assuming a retention engine overrides legal holds** — a blanket age cutoff will delete records that must be preserved for litigation, investigation or a statutory minimum. Exclude held rows or pause the target through the reviewed admin path, and record the reason; do not silently disable a policy.

## Gotchas

- `env.DB.batch()` runs its statements in order in one SQLite transaction and commits or rolls back together; D1 rejects `BEGIN`, `COMMIT`, `END`, `ROLLBACK`, `SAVEPOINT`, `RELEASE` and `ROLLBACK TO` as transaction control statements, so do not wrap a batch in explicit transaction SQL.
- D1 allows 100 bound parameters per query and a maximum SQL query duration of 30 seconds. The code binds two parameters for the page select and a single JSON string for the delete; `json_each()` expands the JSON array to the IDs, so the number of placeholders does not grow with the batch size. Keep the batch bounded anyway so each statement stays short.
- Do not depend on the SQLite `DELETE ... LIMIT` extension being available. Select the expired IDs first with an indexed `ORDER BY ... LIMIT`, then delete those IDs; the explicit index on `(created_at, id)` or `(logged_at, id)` supports the page query.
- D1 calculates `meta.changes` for the rows affected by a statement. The successful batch logs `ids.length`, which is the number selected under the run lease. If an external process deletes rows between the select and the batch, the logged count can be slightly higher than the rows removed; do not run manual deletes against a target while the purge is active, and treat the log as an operational count rather than a ledger of individual subjects.
- The run lease uses a single-row table with `ON CONFLICT ... DO UPDATE ... WHERE locked_until <= now`. If the upsert changes zero rows, another invocation holds a live lease and the new run returns `skipped: true` without writing a run or log row. The lease lasts 900 seconds, matching the 15-minute Cron wall-time limit, and is cleared in the same batch that closes the run; after a crash it expires.
- A Cron Trigger with a daily expression runs at 02:00 UTC; convert and document time zones in the policy justification, not in the cron expression. The `scheduledTime` value is epoch milliseconds, while D1 columns store epoch seconds; divide by 1000 once at the handler boundary.
- Workers Paid defaults to 30 seconds of CPU for HTTP requests and Cron Triggers with intervals under one hour, with a configurable limit up to 5 minutes; Cron Triggers with intervals of one hour or more have a 15-minute CPU limit, and all Cron invocations have a 15-minute wall-time limit. Workers memory is 128 MB per isolate. The per-run cap of 20 batches of 50 rows keeps the work predictable; raise it only after measuring and keeping the wall-time and CPU limits in mind.
- Test the schedule locally with `npx wrangler dev --test-scheduled` and request the local scheduled route, for example `curl "http://localhost:8787/cdn-cgi/local/scheduled?cron=0+2+*+*+*"`. The old `wrangler triggers invoke --name=...` command used in earlier revisions does not exist. A local HTTP 200 only means the route was reached; check the run and log rows or local logs for the outcome.
- D1 is not immutable storage and has no WORM guarantee. The deletion log is mutable by database credentials; restrict who can write D1, back up according to your recovery policy, and keep the `retention_audit` policy under review so the log itself does not become an indefinite store. If longer evidentiary retention is genuinely required, assess it against Article 5(1)(e) and Article 5(2) and use access-controlled storage with a documented period.
- The retention policy is not the same as a legal hold, a data subject erasure request or a backup expiry process. The erasure workflow, a legal hold register, backup/Time Travel expiry, Logpush retention and processor deletion need their own controls; coordinate them with this engine and document any target whose deletion is paused.

## Verification

```sql
-- 1. All configured policies with review dates and ownership.
SELECT target_key, retention_days, enabled, legal_basis_ref, owner,
       datetime(review_at, 'unixepoch') AS review_due_utc,
       datetime(updated_at, 'unixepoch') AS updated_utc,
       updated_by
  FROM retention_policies
 ORDER BY target_key;

-- 2. Enabled policies whose review date has passed.
SELECT target_key, owner, retention_days,
       datetime(review_at, 'unixepoch') AS review_due_utc,
       CAST((unixepoch('now') - review_at) / 86400 AS INTEGER) AS days_overdue
  FROM retention_policies
 WHERE enabled = 1 AND review_at <= unixepoch('now')
 ORDER BY review_at ASC;

-- 3. Recent runs, including skipped-lease visibility via the absence of a run
--    row and any run-level error code.
SELECT id, status,
       datetime(started_at, 'unixepoch') AS started_utc,
       datetime(finished_at, 'unixepoch') AS finished_utc,
       targets_processed, rows_deleted, audit_rows_pruned, error_code
  FROM retention_runs
 ORDER BY started_at DESC
 LIMIT 20;

-- 4. Stuck runs or an expired/live lease.
SELECT id, datetime(started_at, 'unixepoch') AS started_utc,
       datetime(finished_at, 'unixepoch') AS finished_utc, status
  FROM retention_runs
 WHERE status = 'running'
   AND started_at < unixepoch('now') - 900;

SELECT run_id, datetime(locked_until, 'unixepoch') AS locked_until_utc
  FROM retention_run_lock;

-- 5. Failed delete batches with error codes (no personal data in the log).
SELECT r.id AS run_id, l.target_key,
       datetime(l.cutoff_at, 'unixepoch') AS cutoff_utc,
       l.error_code, datetime(l.logged_at, 'unixepoch') AS logged_utc
  FROM deletion_log l
  JOIN retention_runs r ON r.id = l.run_id
 WHERE l.status = 'failed'
 ORDER BY l.logged_at DESC
 LIMIT 50;

-- 6. Expired rows still waiting for a future run, per enabled target.
SELECT 'session_logs' AS target_key, COUNT(*) AS expired_rows
  FROM session_logs s
  JOIN retention_policies p ON p.target_key = 'session_logs'
 WHERE p.enabled = 1
   AND s.created_at < unixepoch('now') - p.retention_days * 86400
UNION ALL
SELECT 'analytics_events' AS target_key, COUNT(*) AS expired_rows
  FROM analytics_events e
  JOIN retention_policies p ON p.target_key = 'analytics_events'
 WHERE p.enabled = 1
   AND e.created_at < unixepoch('now') - p.retention_days * 86400
UNION ALL
SELECT 'marketing_leads' AS target_key, COUNT(*) AS expired_rows
  FROM marketing_leads m
  JOIN retention_policies p ON p.target_key = 'marketing_leads'
 WHERE p.enabled = 1
   AND m.created_at < unixepoch('now') - p.retention_days * 86400;

-- 7. Audit-log size and oldest entry against the retention_audit policy.
SELECT COUNT(*) AS log_rows,
       datetime(MIN(logged_at), 'unixepoch') AS oldest_log_utc,
       datetime(MAX(logged_at), 'unixepoch') AS newest_log_utc
  FROM deletion_log;

SELECT target_key, retention_days, enabled,
       datetime(review_at, 'unixepoch') AS review_due_utc
  FROM retention_policies
 WHERE target_key = 'retention_audit';

-- 8. Policy change history with the authenticated actor.
SELECT target_key, actor, retention_days, enabled, legal_basis_ref,
       datetime(review_at, 'unixepoch') AS review_due_utc,
       datetime(occurred_at, 'unixepoch') AS occurred_utc
  FROM retention_policy_events
 ORDER BY occurred_at DESC
 LIMIT 50;
```

## Related

- [GDPR Data Retention Policy](gdpr-data-retention-policy.md)
- [Workers GDPR Right to Erasure D1](workers-gdpr-right-to-erasure-d1.md)
- [Workers GDPR Data Deletion Pipeline](workers-gdpr-data-deletion-pipeline.md)
- [GDPR Right to Erasure — D1 and R2 Pipeline](gdpr-right-to-erasure-d1-r2-pipeline.md)
- [GDPR Article 30 ROPA Automation](gdpr-article-30-ropa-automation.md)
- [Audit Log Mandatory](audit-log-mandatory.md)
- [Workers Audit Log Immutable R2](workers-audit-log-immutable-r2.md)
- [Workers Privacy by Design Data Minimisation](workers-privacy-by-design-data-minimisation.md)
- [Brazil LGPD Workers D1 Consent](brazil-lgpd-workers-d1-consent.md)
- [Thailand PDPA Workers D1](thailand-pdpa-workers-d1.md)
- [Nigeria NDPR Workers D1](nigeria-ndpr-workers-d1.md)

## Sources

- Regulation (EU) 2016/679 (GDPR), official consolidated text: https://eur-lex.europa.eu/eli/reg/2016/679/oj
- Cloudflare D1 documentation: https://developers.cloudflare.com/d1/
- Cloudflare D1 — Platform limits: https://developers.cloudflare.com/d1/platform/limits/
- Cloudflare D1 — Prepared statements: https://developers.cloudflare.com/d1/worker-api/prepared-statements/
- Cloudflare D1 — Query JSON: https://developers.cloudflare.com/d1/sql-api/query-json/
- Cloudflare D1 — SQL statements and transactions: https://developers.cloudflare.com/d1/sql-api/sql-statements/
- Cloudflare D1 Database API: https://developers.cloudflare.com/d1/worker-api/d1-database/
- Cloudflare Workers — Cron Triggers: https://developers.cloudflare.com/workers/configuration/cron-triggers/
- Cloudflare Workers — Multiple Cron Triggers example: https://developers.cloudflare.com/workers/examples/multiple-cron-triggers/
- Cloudflare Workers — Limits: https://developers.cloudflare.com/workers/platform/limits/
