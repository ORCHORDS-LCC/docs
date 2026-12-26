# GDPR Right-to-Erasure Pipeline in Cloudflare Workers

Date: 2026-08-24 / Author: example.com / Status: production

## Status correction

Corrected on 2026-12-26 against Regulation (EU) 2016/679 (GDPR) Articles 4(1), 5(1)(e), 5(2), 12(2)–(6), 17, 19, 28(3)(g) and 32, Recital 26, EDPB Guidelines 01/2022 on data subject rights — right of access (version 2.1, adopted 28 March 2023, minor corrections 30 May 2024), EDPB Guidelines 01/2025 on Pseudonymisation (version 1, adopted 16 January 2025), Article 29 Working Party Opinion 05/2014 (WP216), and Cloudflare D1, R2, KV and Queues documentation.

Earlier revisions accepted `userId` and `requestedBy` from the unauthenticated request body, interpolated table names into a deletion loop, referenced `deletion_jobs` before declaring any `CREATE TABLE`, promised a 30-day statutory SLA, mixed ISO strings with `datetime('now')`, wrote the raw `userId` into an R2 "immutable" audit log, reset `completed_at` on later status updates, claimed D1 `batch()` is transactional only with `BEGIN`/`COMMIT`, claimed R2 object lock must be enabled at bucket creation, and omitted legal holds, backups, logs and processors. Corrected positions:

- **Authenticated, server-derived identity**: the deletion subject comes from the authenticated session or an authorised admin action; never accept `userId` or `requestedBy` from a request body. A subject cannot nominate another account, and an admin cannot be impersonated by setting `requestedBy: 'admin'`. The Queue message carries only `jobId`, not the user identifier.
- **One calendar month, not 30 days**: Article 12(3) requires action without undue delay and at the latest within one calendar month of receipt, extendable by up to two further months for complexity or number of requests; the extension and reasons must be notified within one month of receipt. Use UTC calendar-month arithmetic with end-of-month clamping rather than adding 30 days. Article 12(4) requires reasons and complaint and judicial remedy information where the controller refuses or does not act; Article 12(5) makes requests free of charge save manifestly unfounded or excessive requests; Article 12(6) permits proportionate identity verification only where there are reasonable doubts. EDPB Guidelines 01/2022 paragraph 159 recognises a possible suspension while awaiting identity information where the controller asked without undue delay.
- **Article 17 scope**: erasure applies on the Article 17(1)(a)–(f) grounds, subject to the narrow Article 17(3)(a)–(e) exceptions; a private DMCA notice or generic internal policy is not a legal obligation. Pseudonymised rows remain personal data (Article 4(5), Recital 26). Article 19 requires notifying recipients of erasure unless impossible or disproportionate effort, and Article 28(3)(g) requires processors to delete or return data.
- **Schema exists before code**: the card now declares the product tables, `deletion_jobs`, `deletion_tasks` and `deletion_events` before the TypeScript. The job and all per-store tasks are created in one D1 `batch()`, so the workflow never runs against an undeclared table.
- **No dynamic table names**: deletion statements are explicit constants for the known tables (`user_profiles`, `user_sessions`, `user_uploads`, `users`) inside one transaction; no table name or column name from the database or request is interpolated into SQL. Child rows are deleted before the parent, and the batch commits or rolls back together.
- **Consistent timestamps and terminal states**: all timestamps are integer Unix seconds with `unixepoch()`. `completed_at` is set once on the terminal `completed` transition and is never cleared by intermediate `processing` updates; the old `CASE WHEN ? IN ('completed','failed') THEN datetime('now') ELSE NULL END` wiped the completion time and used a different text format from `toISOString()`.
- **D1 and foreign-key facts**: D1 rejects SQL transaction control statements (`BEGIN`, `COMMIT`, `END`, `ROLLBACK`, `SAVEPOINT`, `RELEASE`, `ROLLBACK TO`) when executed through the binding or REST API; `env.DB.batch([...])` always runs its statements in order in one SQLite transaction and commits or rolls back together. Foreign keys are enforced by default, equivalent to `PRAGMA foreign_keys = on` for every transaction; `PRAGMA defer_foreign_keys = on` does not disable `ON DELETE CASCADE` and cannot switch enforcement off in a query.
- **Queue delivery is at-least-once**: design the consumer to be idempotent, carry only `jobId` in the message, acknowledge only after the job is complete or waiting on manual verification, and retry failures with delay. Configure a dead-letter queue because messages that reach `max_retries` are deleted permanently without one. `message.attempts` starts at 1. Sending a Queue message is not atomic with the D1 write: persist the job and tasks first, then enqueue, and let a scheduled sweeper re-drive `queued` jobs if enqueueing fails.
- **Minimal audit evidence and R2 bucket locks**: the completion evidence stores job reference, task kinds, counts, timestamps and evidence references, never the raw user ID, email address or R2/KV locator. The D1 task clears its work when finished and the job clears `subject_ref` on completion. R2 bucket locks are retention rules that can be added to existing or new buckets via the dashboard, CLI or API for a duration, a date or indefinitely; they protect existing and newly created objects, prevent a bucket from being emptied while rules exist, and can still be removed by an account with bucket-configuration permission. They deter accidental or premature deletion but are not true WORM storage against the account owner and do not make D1 rows immutable.
- **Stores beyond D1, R2 and KV**: the task model includes manual tasks for backups/Time Travel restore-and-delete, Logpush/log retention and processor notifications, which stay `blocked` until an operator records evidence. Cache API, Durable Objects, Queues and dead-letter queues must also be covered by an inventory or task.
- **Code and links**: replaced the Hono body-trusting handler, dynamic deletion loop, raw-ID R2 audit and placeholder verification with a complete schema, calendar-month intake, Queue consumer with conditional task claims and retries, paginated R2/KV deletion, redacted R2 completion summary, manual task completion, DLQ configuration, relative links and official sources.

## Symptom / Use-case

A support form submits a deletion request as `{"userId":"...","requestedBy":"admin"}`. The Worker accepts it unauthenticated, enqueues the raw user ID, loops over a hardcoded array of table names interpolated into SQL, deletes child rows with separate `.run()` calls, lists R2 objects, deletes one KV key, writes an audit object containing the raw user ID, and returns a 202 with a "30-day" deadline. The `deletion_jobs` table was only added later in a migration, `completed_at` flips between text and ISO formats, a Worker crash halfway leaves half the rows deleted with no retry state, and nobody can answer whether backups, logs or processors still hold the data.

The platform needs server-derived authentication, one calendar-month deadlines with extension notices, a schema-first job and task state machine, an at-least-once Queue consumer that is safe to replay, paginated and correctly batched D1/R2/KV operations, minimal redacted evidence, and explicit manual handling for backups, logs and processors.

## Context

Key requirements in force on 26 December 2026:

- **Article 17(1)–(3) and Article 12(2)–(6)**: grounds, narrow exceptions, facilitation, one-month deadline with extension notice, refusal reasons and remedies, free-charge rule, proportionate identity verification.
- **Article 19 and Article 28(3)(g)**: recipient notification and processor deletion or return.
- **Article 5(1)(e), 5(2), 32**: storage limitation and security for jobs, tasks, evidence and locators.
- **Cloudflare D1**: `batch()` is one SQLite transaction; transaction control statements are rejected; foreign keys are enforced by default; conditional `UPDATE ... RETURNING` claims tasks atomically.
- **Cloudflare R2 and KV**: R2 list returns at most 1000 keys with `truncated`/`cursor`, delete accepts up to 1000 keys per call, R2 is strongly consistent; KV list returns at most 1000 keys with `list_complete`/`cursor`, and KV is eventually consistent with changes taking up to 60 seconds or more in other locations.
- **Cloudflare Queues**: at-least-once delivery, `message.attempts` starts at 1, `message.retry({ delaySeconds })`, `max_retries` and `dead_letter_queue` consumer configuration.

## 1. Schema — Product Tables, Jobs, Tasks and Events

```sql
-- migrations/0001_deletion_pipeline.sql
PRAGMA foreign_keys = ON;

CREATE TABLE IF NOT EXISTS users (
  id         TEXT PRIMARY KEY,
  email      TEXT NOT NULL,
  created_at INTEGER NOT NULL
);

CREATE TABLE IF NOT EXISTS user_profiles (
  user_id      TEXT PRIMARY KEY REFERENCES users(id) ON DELETE CASCADE,
  display_name TEXT
);

CREATE TABLE IF NOT EXISTS user_sessions (
  id         TEXT PRIMARY KEY,
  user_id    TEXT NOT NULL REFERENCES users(id) ON DELETE CASCADE,
  created_at INTEGER NOT NULL
);
CREATE INDEX IF NOT EXISTS idx_user_sessions_user
  ON user_sessions(user_id);

CREATE TABLE IF NOT EXISTS user_uploads (
  object_key  TEXT PRIMARY KEY CHECK (object_key LIKE 'uploads/%'),
  user_id     TEXT NOT NULL REFERENCES users(id) ON DELETE CASCADE,
  uploaded_at INTEGER NOT NULL
);
CREATE INDEX IF NOT EXISTS idx_user_uploads_user
  ON user_uploads(user_id);

CREATE TABLE IF NOT EXISTS deletion_jobs (
  id                    TEXT PRIMARY KEY,
  reference             TEXT NOT NULL UNIQUE,
  subject_ref           TEXT,
  request_source        TEXT NOT NULL CHECK (request_source IN ('web', 'ios', 'android', 'api', 'admin')),
  received_at           INTEGER NOT NULL CHECK (received_at > 0),
  due_at                INTEGER NOT NULL,
  extended_due_at       INTEGER,
  extension_notified_at INTEGER,
  status                TEXT NOT NULL DEFAULT 'queued' CHECK (status IN ('queued', 'processing', 'awaiting_manual', 'completed', 'failed', 'refused')),
  completed_at          INTEGER,
  last_error            TEXT,
  created_at            INTEGER NOT NULL DEFAULT (unixepoch()),
  updated_at            INTEGER NOT NULL DEFAULT (unixepoch()),
  CHECK (due_at > received_at),
  CHECK (extended_due_at IS NULL OR extended_due_at > due_at),
  CHECK (extended_due_at IS NULL OR extension_notified_at IS NOT NULL),
  CHECK (status != 'completed' OR subject_ref IS NULL),
  CHECK (status != 'completed' OR completed_at IS NOT NULL),
  CHECK (status != 'refused' OR length(COALESCE(last_error, '')) > 0)
);
CREATE INDEX IF NOT EXISTS idx_deletion_jobs_subject
  ON deletion_jobs(subject_ref, status);
CREATE INDEX IF NOT EXISTS idx_deletion_jobs_due
  ON deletion_jobs(status, due_at);

CREATE TABLE IF NOT EXISTS deletion_tasks (
  id              TEXT PRIMARY KEY,
  job_id          TEXT NOT NULL REFERENCES deletion_jobs(id),
  store           TEXT NOT NULL CHECK (store IN ('d1', 'r2', 'kv', 'manual')),
  target_kind     TEXT NOT NULL CHECK (target_kind IN ('core_tables', 'r2_uploads', 'kv_sessions', 'backup_logs', 'processor_notify')),
  target_locator  TEXT,
  status          TEXT NOT NULL DEFAULT 'pending' CHECK (status IN ('pending', 'running', 'done', 'failed', 'blocked')),
  attempts        INTEGER NOT NULL DEFAULT 0 CHECK (attempts >= 0),
  next_attempt_at INTEGER NOT NULL,
  last_error      TEXT,
  evidence_ref    TEXT,
  completed_at    INTEGER,
  created_at      INTEGER NOT NULL DEFAULT (unixepoch()),
  updated_at      INTEGER NOT NULL DEFAULT (unixepoch()),
  UNIQUE (job_id, target_kind),
  CHECK (status != 'done' OR target_locator IS NULL),
  CHECK (store != 'd1' OR target_kind = 'core_tables'),
  CHECK (store != 'r2' OR target_kind = 'r2_uploads'),
  CHECK (store != 'kv' OR target_kind = 'kv_sessions'),
  CHECK (store != 'manual' OR target_kind IN ('backup_logs', 'processor_notify'))
);
CREATE INDEX IF NOT EXISTS idx_deletion_tasks_due
  ON deletion_tasks(status, next_attempt_at);
CREATE INDEX IF NOT EXISTS idx_deletion_tasks_job
  ON deletion_tasks(job_id, status);

CREATE TABLE IF NOT EXISTS deletion_events (
  id          TEXT PRIMARY KEY,
  job_id      TEXT NOT NULL REFERENCES deletion_jobs(id),
  event_type  TEXT NOT NULL CHECK (event_type IN (
                'request_received', 'queue_send_failed', 'deadline_extended',
                'task_claimed', 'task_completed', 'task_failed',
                'manual_verified', 'job_completed'
              )),
  occurred_at INTEGER NOT NULL,
  actor       TEXT NOT NULL CHECK (length(actor) > 0),
  detail_ref  TEXT
);
CREATE INDEX IF NOT EXISTS idx_deletion_events_job
  ON deletion_events(job_id, occurred_at ASC);
```

`subject_ref` is the internal user ID only while the job is open. The Queue message contains just `jobId`; the consumer loads `subject_ref` from D1, so the identifier is not broadcast through Queue payloads or logs. `target_locator` holds the R2 or KV prefix only while that task is pending or retrying and is set to `NULL` when the task completes.

## 2. Intake and Queue Enqueue

```typescript
// src/deletion/intake.ts
export interface Env {
  DB: D1Database;
  USER_FILES: R2Bucket;
  USER_CACHE: KVNamespace;
  AUDIT_BUCKET: R2Bucket;
  DELETION_QUEUE: Queue<{ jobId: string }>;
}

export type RequestSource = 'web' | 'ios' | 'android' | 'api' | 'admin';

export function addMonths(epochSeconds: number, months: number): number {
  const date = new Date(epochSeconds * 1000);
  const day = date.getUTCDate();
  const firstOfTarget = new Date(Date.UTC(
    date.getUTCFullYear(),
    date.getUTCMonth() + months,
    1,
    date.getUTCHours(),
    date.getUTCMinutes(),
    date.getUTCSeconds(),
  ));
  const lastDay = new Date(Date.UTC(
    firstOfTarget.getUTCFullYear(),
    firstOfTarget.getUTCMonth() + 1,
    0,
  )).getUTCDate();
  firstOfTarget.setUTCDate(Math.min(day, lastDay));
  return Math.floor(firstOfTarget.getTime() / 1000);
}

export interface SubmittedJob {
  jobId: string;
  reference: string;
  dueAt: number;
  existing: boolean;
}

export async function submitDeletionRequest(
  env: Env,
  actor: string,
  subjectId: string,
  source: RequestSource,
  now = Math.floor(Date.now() / 1000),
): Promise<SubmittedJob> {
  // subjectId and actor come from the authenticated session (or a verified
  // admin role check) at the route boundary, never from the request body.
  if (!subjectId || !actor) throw new Error('authenticated subject required');

  const existing = await env.DB.prepare(
    `SELECT id, reference, due_at
       FROM deletion_jobs
      WHERE subject_ref = ? AND status IN ('queued', 'processing', 'awaiting_manual')
      ORDER BY created_at DESC
      LIMIT 1`,
  )
    .bind(subjectId)
    .first<{ id: string; reference: string; due_at: number }>();

  if (existing) {
    return {
      jobId: existing.id,
      reference: existing.reference,
      dueAt: existing.due_at,
      existing: true,
    };
  }

  const user = await env.DB.prepare('SELECT id FROM users WHERE id = ?')
    .bind(subjectId)
    .first<{ id: string }>();
  if (!user) throw new Error('user not found');

  const jobId = crypto.randomUUID();
  const reference = crypto.randomUUID();
  const dueAt = addMonths(now, 1);

  const tasks: Array<{
    store: 'd1' | 'r2' | 'kv' | 'manual';
    kind: 'core_tables' | 'r2_uploads' | 'kv_sessions' | 'backup_logs' | 'processor_notify';
    locator: string | null;
    status: 'pending' | 'blocked';
  }> = [
    { store: 'd1', kind: 'core_tables', locator: null, status: 'pending' },
    { store: 'r2', kind: 'r2_uploads', locator: `uploads/${subjectId}/`, status: 'pending' },
    { store: 'kv', kind: 'kv_sessions', locator: `session:user:${subjectId}:`, status: 'pending' },
    { store: 'manual', kind: 'backup_logs', locator: null, status: 'blocked' },
    { store: 'manual', kind: 'processor_notify', locator: null, status: 'blocked' },
  ];

  const statements: D1PreparedStatement[] = [
    env.DB.prepare(
      `INSERT INTO deletion_jobs
         (id, reference, subject_ref, request_source, received_at, due_at,
          status, created_at, updated_at)
       VALUES (?, ?, ?, ?, ?, ?, 'queued', ?, ?)`,
    ).bind(jobId, reference, subjectId, source, now, dueAt, now, now),
    env.DB.prepare(
      `INSERT INTO deletion_events
         (id, job_id, event_type, occurred_at, actor, detail_ref)
       VALUES (?, ?, 'request_received', ?, ?, ?)`,
    ).bind(crypto.randomUUID(), jobId, now, actor, source),
  ];

  for (const task of tasks) {
    statements.push(
      env.DB.prepare(
        `INSERT INTO deletion_tasks
           (id, job_id, store, target_kind, target_locator, status,
            next_attempt_at, created_at, updated_at)
         VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)`,
      ).bind(
        crypto.randomUUID(),
        jobId,
        task.store,
        task.kind,
        task.locator,
        task.status,
        now,
        now,
        now,
      ),
    );
  }

  // The job and all five tasks are committed together or not at all.
  await env.DB.batch(statements);

  try {
    // Queue only the job identifier. D1 remains the source of truth.
    await env.DELETION_QUEUE.send({ jobId });
  } catch (error) {
    // Do not fail the accepted request: a scheduled sweeper re-enqueues
    // queued jobs, and the failure is recorded without the user identifier.
    await env.DB.prepare(
      `INSERT INTO deletion_events
         (id, job_id, event_type, occurred_at, actor, detail_ref)
       VALUES (?, ?, 'queue_send_failed', ?, ?, ?)`,
    )
      .bind(
        crypto.randomUUID(),
        jobId,
        now,
        'system',
        error instanceof Error ? error.message.slice(0, 200) : 'enqueue failed',
      )
      .run();
  }

  return { jobId, reference, dueAt, existing: false };
}

export async function extendDeletionDeadline(
  env: Env,
  actor: string,
  jobId: string,
  reason: string,
  now = Math.floor(Date.now() / 1000),
): Promise<{ extendedDueAt: number }> {
  if (!reason.trim()) throw new Error('extension reason is required');
  const job = await env.DB.prepare(
    `SELECT received_at, due_at, extended_due_at FROM deletion_jobs WHERE id = ?`,
  )
    .bind(jobId)
    .first<{ received_at: number; due_at: number; extended_due_at: number | null }>();
  if (!job) throw new Error('job not found');
  if (job.extended_due_at != null) throw new Error('deadline already extended');
  if (now > job.due_at) throw new Error('extension notice is late');

  const extendedDueAt = addMonths(job.received_at, 3);
  await env.DB.batch([
    env.DB.prepare(
      `UPDATE deletion_jobs
          SET extended_due_at = ?, extension_notified_at = ?, updated_at = ?
        WHERE id = ? AND extended_due_at IS NULL`,
    ).bind(extendedDueAt, now, now, jobId),
    env.DB.prepare(
      `INSERT INTO deletion_events
         (id, job_id, event_type, occurred_at, actor, detail_ref)
       VALUES (?, ?, 'deadline_extended', ?, ?, ?)`,
    ).bind(crypto.randomUUID(), jobId, now, actor, reason.trim().slice(0, 240)),
  ]);

  return { extendedDueAt };
}
```

Because D1 and Queue writes are not one transaction, the order is fixed: commit the job and tasks first, then enqueue the job identifier. If enqueueing fails, the request is still durable and a Cron sweeper can select `status = 'queued'` jobs older than a short interval and send `{ jobId }` again. A duplicate message is harmless because every task is claimed conditionally.

## 3. Queue Consumer and Idempotent Task Execution

```typescript
// src/deletion/consumer.ts
import type { Env } from './intake';

const MAX_TASK_ATTEMPTS = 5;
const TASK_LEASE_SECONDS = 300;
const MAX_TASKS_PER_RUN = 20;

type JobRow = {
  id: string;
  reference: string;
  status: string;
  subject_ref: string | null;
};

type TaskRow = {
  id: string;
  job_id: string;
  store: 'd1' | 'r2' | 'kv' | 'manual';
  target_kind: 'core_tables' | 'r2_uploads' | 'kv_sessions' | 'backup_logs' | 'processor_notify';
  target_locator: string | null;
  attempts: number;
};

async function recoverStaleTasks(env: Env, now: number): Promise<void> {
  await env.DB.prepare(
    `UPDATE deletion_tasks
        SET status = 'failed',
            last_error = COALESCE(last_error, 'worker lease expired'),
            next_attempt_at = ?,
            updated_at = ?
      WHERE status = 'running' AND next_attempt_at <= ?`,
  )
    .bind(now, now, now)
    .run();
}

async function claimTask(env: Env, taskId: string, now: number): Promise<TaskRow | null> {
  return env.DB.prepare(
    `UPDATE deletion_tasks
        SET status = 'running', attempts = attempts + 1,
            next_attempt_at = ?, updated_at = ?
      WHERE id = ?
        AND status IN ('pending', 'failed')
        AND attempts < ?
        AND next_attempt_at <= ?
      RETURNING id, job_id, store, target_kind, target_locator, attempts`,
  )
    .bind(now + TASK_LEASE_SECONDS, now, taskId, MAX_TASK_ATTEMPTS, now)
    .first<TaskRow>();
}

async function eraseR2Prefix(bucket: R2Bucket, prefix: string): Promise<number> {
  let deleted = 0;
  for (let page = 0; page < 10000; page += 1) {
    const listed = await bucket.list({ prefix, limit: 1000 });
    if (listed.objects.length === 0) return deleted;
    const keys = listed.objects.map((object) => object.key);
    // Workers R2 delete accepts a single key or an array of up to 1000 keys.
    for (let index = 0; index < keys.length; index += 1000) {
      const chunk = keys.slice(index, index + 1000);
      await bucket.delete(chunk);
      deleted += chunk.length;
    }
  }
  throw new Error('R2 prefix deletion exceeded page safety limit');
}

async function eraseKvPrefix(namespace: KVNamespace, prefix: string): Promise<number> {
  let cursor: string | undefined;
  let deleted = 0;
  for (let page = 0; page < 10000; page += 1) {
    const listed = await namespace.list({ prefix, cursor, limit: 1000 });
    for (const key of listed.keys) {
      await namespace.delete(key.name);
      deleted += 1;
    }
    if (listed.list_complete) return deleted;
    cursor = listed.cursor;
  }
  throw new Error('KV prefix deletion exceeded page safety limit');
}

async function writeRedactedCompletionSummary(
  env: Env,
  jobId: string,
  completedAt: number,
): Promise<void> {
  const { results: tasks } = await env.DB.prepare(
    `SELECT store, target_kind, status, evidence_ref, completed_at
       FROM deletion_tasks WHERE job_id = ? ORDER BY target_kind ASC`,
  )
    .bind(jobId)
    .all<{
      store: string;
      target_kind: string;
      status: string;
      evidence_ref: string | null;
      completed_at: number | null;
    }>();

  // No user identifier, email address, R2 key or KV prefix is written here.
  const summary = JSON.stringify({
    job_id: jobId,
    completed_at: completedAt,
    tasks: tasks.map((task) => ({
      store: task.store,
      target_kind: task.target_kind,
      status: task.status,
      evidence_ref: task.evidence_ref,
      completed_at: task.completed_at,
    })),
  });

  await env.AUDIT_BUCKET.put(`audit/erasure/${jobId}.json`, summary, {
    httpMetadata: { contentType: 'application/json' },
  });
}

async function completeJobIfDone(
  env: Env,
  jobId: string,
  actor: string,
  now: number,
): Promise<boolean> {
  const pending = await env.DB.prepare(
    `SELECT COUNT(*) AS count FROM deletion_tasks WHERE job_id = ? AND status != 'done'`,
  )
    .bind(jobId)
    .first<{ count: number }>();
  if (!pending || pending.count > 0) return false;

  const job = await env.DB.prepare(
    `SELECT id, status FROM deletion_jobs WHERE id = ?`,
  )
    .bind(jobId)
    .first<{ id: string; status: string }>();
  if (!job || job.status === 'completed') return false;

  await writeRedactedCompletionSummary(env, jobId, now);

  // completed_at and the scrubbed subject_ref are set in one conditional
  // terminal transition and are never cleared by later status updates.
  const completed = await env.DB.prepare(
    `UPDATE deletion_jobs
        SET status = 'completed', subject_ref = NULL, completed_at = ?,
            last_error = NULL, updated_at = ?
      WHERE id = ?
        AND status != 'completed'
        AND NOT EXISTS (
          SELECT 1 FROM deletion_tasks WHERE job_id = deletion_jobs.id AND status != 'done'
        )
      RETURNING id`,
  )
    .bind(now, now, jobId)
    .first<{ id: string }>();

  if (!completed) return false;

  await env.DB.prepare(
    `INSERT INTO deletion_events
       (id, job_id, event_type, occurred_at, actor)
     VALUES (?, ?, 'job_completed', ?, ?)`,
  )
    .bind(crypto.randomUUID(), jobId, now, actor)
    .run();
  return true;
}

async function refreshJobState(
  env: Env,
  jobId: string,
  actor: string,
  now: number,
): Promise<{ pending: number; nextAttemptAt: number | null }> {
  const counts = await env.DB.prepare(
    `SELECT
       SUM(CASE WHEN store != 'manual' AND status != 'done' THEN 1 ELSE 0 END) AS open_auto,
       SUM(CASE WHEN store = 'manual' AND status != 'done' THEN 1 ELSE 0 END) AS open_manual,
       SUM(CASE WHEN store != 'manual' AND (status = 'blocked' OR (status = 'failed' AND attempts >= ?)) THEN 1 ELSE 0 END) AS blocked,
       MIN(CASE WHEN status != 'done' THEN next_attempt_at END) AS next_at
     FROM deletion_tasks WHERE job_id = ?`,
  )
    .bind(MAX_TASK_ATTEMPTS, jobId)
    .first<{
      open_auto: number | null;
      open_manual: number | null;
      blocked: number | null;
      next_at: number | null;
    }>();

  const openAuto = counts?.open_auto ?? 0;
  const openManual = counts?.open_manual ?? 0;
  const blocked = counts?.blocked ?? 0;

  if (blocked > 0) {
    await env.DB.prepare(
      `UPDATE deletion_jobs
          SET status = 'failed', last_error = ?, updated_at = ?
        WHERE id = ? AND status != 'completed'`,
    )
      .bind('one or more erasure tasks are blocked', now, jobId)
      .run();
    return { pending: 0, nextAttemptAt: null };
  }
  if (openAuto === 0 && openManual === 0) {
    await completeJobIfDone(env, jobId, actor, now);
    return { pending: 0, nextAttemptAt: null };
  }
  if (openAuto === 0 && openManual > 0) {
    await env.DB.prepare(
      `UPDATE deletion_jobs
          SET status = 'awaiting_manual', updated_at = ?
        WHERE id = ? AND status != 'completed'`,
    )
      .bind(now, jobId)
      .run();
    return { pending: 0, nextAttemptAt: null };
  }

  await env.DB.prepare(
    `UPDATE deletion_jobs
        SET status = 'processing', updated_at = ?
      WHERE id = ? AND status NOT IN ('completed', 'refused')`,
  )
    .bind(now, jobId)
    .run();
  return { pending: openAuto, nextAttemptAt: counts?.next_at ?? now };
}

async function runTask(
  env: Env,
  job: JobRow,
  taskId: string,
  actor: string,
  now: number,
): Promise<void> {
  const task = await claimTask(env, taskId, now);
  if (!task) return;

  try {
    if (!job.subject_ref) throw new Error('open job has no subject reference');
    const subjectId = job.subject_ref;
    if (task.store === 'manual') throw new Error('manual tasks require operator verification');

    await env.DB.prepare(
      `INSERT INTO deletion_events
         (id, job_id, event_type, occurred_at, actor)
       VALUES (?, ?, 'task_claimed', ?, ?)`,
    )
      .bind(crypto.randomUUID(), job.id, now, actor)
      .run();

    let evidenceRef: string;

    if (task.target_kind === 'core_tables') {
      // Explicit, constant SQL only. No table name is read from input or the
      // database and interpolated. Children are deleted before the parent.
      const results = await env.DB.batch([
        env.DB.prepare('DELETE FROM user_profiles WHERE user_id = ?').bind(subjectId),
        env.DB.prepare('DELETE FROM user_sessions WHERE user_id = ?').bind(subjectId),
        env.DB.prepare('DELETE FROM user_uploads WHERE user_id = ?').bind(subjectId),
        env.DB.prepare('DELETE FROM users WHERE id = ?').bind(subjectId),
      ]);
      const changes = results.reduce((total, result) => total + (result.meta.changes ?? 0), 0);
      evidenceRef = `d1:${changes}`;
    } else if (task.target_kind === 'r2_uploads') {
      const prefix = task.target_locator;
      if (!prefix || !prefix.startsWith('uploads/')) {
        throw new Error('invalid R2 target locator');
      }
      evidenceRef = `r2:${await eraseR2Prefix(env.USER_FILES, prefix)}`;
    } else {
      const prefix = task.target_locator;
      if (!prefix || !prefix.startsWith('session:user:')) {
        throw new Error('invalid KV target locator');
      }
      evidenceRef = `kv:${await eraseKvPrefix(env.USER_CACHE, prefix)}`;
    }

    await env.DB.batch([
      env.DB.prepare(
        `UPDATE deletion_tasks
            SET status = 'done', target_locator = NULL, evidence_ref = ?,
                last_error = NULL, completed_at = ?, updated_at = ?
          WHERE id = ? AND status = 'running'`,
      ).bind(evidenceRef, now, now, task.id),
      env.DB.prepare(
        `INSERT INTO deletion_events
           (id, job_id, event_type, occurred_at, actor, detail_ref)
         VALUES (?, ?, 'task_completed', ?, ?, ?)`,
      ).bind(crypto.randomUUID(), job.id, now, actor, evidenceRef),
    ]);
  } catch (error) {
    const message = error instanceof Error ? error.message : String(error);
    const blocked = task.attempts >= MAX_TASK_ATTEMPTS;
    const retryAt = now + Math.min(3600, 60 * 2 ** Math.max(0, task.attempts - 1));
    await env.DB.batch([
      env.DB.prepare(
        `UPDATE deletion_tasks
            SET status = ?, last_error = ?, next_attempt_at = ?, updated_at = ?
          WHERE id = ? AND status = 'running'`,
      ).bind(blocked ? 'blocked' : 'failed', message.slice(0, 500), retryAt, now, task.id),
      env.DB.prepare(
        `INSERT INTO deletion_events
           (id, job_id, event_type, occurred_at, actor, detail_ref)
         VALUES (?, ?, 'task_failed', ?, ?, ?)`,
      ).bind(
        crypto.randomUUID(),
        job.id,
        now,
        actor,
        blocked ? 'blocked-after-max-attempts' : `retry:${task.attempts}`,
      ),
    ]);
  }
}

export async function processJob(
  env: Env,
  jobId: string,
  actor: string,
  now = Math.floor(Date.now() / 1000),
): Promise<{ pending: number; nextAttemptAt: number | null }> {
  const job = await env.DB.prepare(
    `SELECT id, reference, status, subject_ref FROM deletion_jobs WHERE id = ?`,
  )
    .bind(jobId)
    .first<JobRow>();
  if (!job) return { pending: 0, nextAttemptAt: null };
  if (job.status === 'completed' || job.status === 'refused') {
    return { pending: 0, nextAttemptAt: null };
  }
  if (!job.subject_ref) throw new Error('open job has no subject reference');

  const { results: dueTasks } = await env.DB.prepare(
    `SELECT id FROM deletion_tasks
      WHERE job_id = ?
        AND store != 'manual'
        AND status IN ('pending', 'failed')
        AND attempts < ?
        AND next_attempt_at <= ?
      ORDER BY next_attempt_at ASC
      LIMIT ?`,
  )
    .bind(job.id, MAX_TASK_ATTEMPTS, now, MAX_TASKS_PER_RUN)
    .all<{ id: string }>();

  for (const row of dueTasks) {
    await runTask(env, job, row.id, actor, now);
  }

  return refreshJobState(env, job.id, actor, now);
}

export async function completeManualTask(
  env: Env,
  actor: string,
  taskId: string,
  evidenceRef: string,
  now = Math.floor(Date.now() / 1000),
): Promise<{ completed: boolean }> {
  if (!evidenceRef.trim()) throw new Error('operator evidence reference is required');
  const task = await env.DB.prepare(
    `SELECT id, job_id, store, status FROM deletion_tasks WHERE id = ?`,
  )
    .bind(taskId)
    .first<{ id: string; job_id: string; store: string; status: string }>();
  if (!task || task.store !== 'manual') throw new Error('manual task not found');
  if (task.status === 'done') return { completed: false };

  await env.DB.batch([
    env.DB.prepare(
      `UPDATE deletion_tasks
          SET status = 'done', target_locator = NULL, evidence_ref = ?,
              last_error = NULL, completed_at = ?, updated_at = ?
        WHERE id = ? AND status != 'done'`,
    ).bind(evidenceRef.trim().slice(0, 240), now, now, task.id),
    env.DB.prepare(
      `INSERT INTO deletion_events
         (id, job_id, event_type, occurred_at, actor, detail_ref)
       VALUES (?, ?, 'manual_verified', ?, ?, ?)`,
    ).bind(
      crypto.randomUUID(),
      task.job_id,
      now,
      actor,
      evidenceRef.trim().slice(0, 240),
    ),
  ]);

  const refreshed = await refreshJobState(env, task.job_id, actor, now);
  void refreshed;
  return { completed: true };
}

export default {
  async queue(
    batch: MessageBatch<{ jobId: string }>,
    env: Env,
  ): Promise<void> {
    const now = Math.floor(Date.now() / 1000);
    await recoverStaleTasks(env, now);

    for (const message of batch.messages) {
      const jobId = message.body?.jobId;
      if (!jobId || typeof jobId !== 'string') {
        console.error('[erasure] malformed queue message');
        message.ack();
        continue;
      }
      try {
        const result = await processJob(env, jobId, 'queue-consumer', now);
        if (result.pending > 0) {
          const waitSeconds = result.nextAttemptAt
            ? Math.min(300, Math.max(30, result.nextAttemptAt - now))
            : 60;
          message.retry({ delaySeconds: waitSeconds });
        } else {
          message.ack();
        }
      } catch (error) {
        // Log only the job identifier, never the subject or locator.
        console.error('[erasure] queue processing failed', {
          jobId,
          attempt: message.attempts,
          error: error instanceof Error ? error.message : 'unknown error',
        });
        message.retry({ delaySeconds: Math.min(300, 60 * message.attempts) });
      }
    }
  },
} satisfies ExportedHandler<Env>;
```

The consumer never sends a deletion message with a user identifier, never acknowledges a failed automated task, and never marks a manual task done automatically. Manual tasks are created in `blocked` state; they keep the job in `awaiting_manual` until an operator calls `completeManualTask`, while an automated task that exhausts five attempts moves the job to `failed` for operator intervention. Failed messages are retried with delay; configure a dead-letter queue so messages exceeding `max_retries` are preserved for inspection instead of being deleted permanently. Task attempts have their own backoff; a scheduled sweeper should select `queued` jobs and tasks with `next_attempt_at <= now` to recover from enqueue failures and delivery delays.

```toml
# wrangler.toml — Queue and DLQ configuration
[[queues.producers]]
binding = "DELETION_QUEUE"
queue = "gdpr-deletion-queue"

[[queues.consumers]]
queue = "gdpr-deletion-queue"
max_batch_size = 10
max_retries = 5
retry_delay = 60
dead_letter_queue = "gdpr-deletion-dlq"
```

## 4. Status, Evidence Retention and R2 Audit Notes

The status endpoint must authenticate the requester and authorise access to the job by `reference` or `jobId`. Return `reference`, `status`, `received_at`, `due_at`, `extended_due_at`, `completed_at` and per-task `store`, `target_kind`, `status`, `evidence_ref`, `completed_at`; never return `subject_ref` or `target_locator`. Once a job is completed the account session is gone, so issue a signed, expiring receipt at intake, or provide an authenticated support path with the actor recorded in `deletion_events`. An endpoint that looks up jobs by `jobId` without authentication leaks status and identifiers.

The completion summary written to `audit/erasure/${jobId}.json` contains only the job ID, completion timestamp and task results. Keep `AUDIT_BUCKET` private, restrict read access, and define a retention period under Article 5(1)(e) for both D1 events and audit objects. An R2 bucket lock rule can protect `audit/` objects from accidental deletion or overwrite for a fixed duration or indefinitely, but it is a retention control rather than legal WORM: rules can be added to an existing bucket and removed by an account with bucket-configuration permission. Do not rely on "immutable" R2 objects to justify keeping raw user identifiers forever.

## Anti-patterns

- **Accepting `userId` or `requestedBy` from the request body** — derive the subject from the authenticated session and authorise admin actions with a server-side role check; never trust caller-supplied roles.
- **Interpolating table names into SQL** — explicit statements for known tables are auditable, parameterised and safe; dynamic identifiers from a list or database are injection and drift hazards.
- **Promise of a 30-day SLA** — use one calendar month and add at most two further calendar months with notice within one month of receipt and reasons.
- **Deleting rows in separate autocommit calls** — a crash halfway leaves partial erasure; use one `batch()` for the ordered D1 deletes and durable task states for R2 and KV.
- **Writing the raw user ID to an audit bucket "for proof"** — evidence must not recreate the erased identity; store job-scoped events, store names, counts and timestamps, and scrub locators on completion.
- **Treating `completed_at` as a mutable field** — set it once when the job becomes terminal, never null it on a later status refresh.
- **Marking manual work done automatically** — backups, logs and processor notifications need operator-confirmed evidence; keep the task `blocked` until then.
- **Acknowledging a failed queue message** — retrying preserves at-least-once semantics; configure a dead-letter queue so exhausted messages are not silently discarded.

## Gotchas

- D1 `batch()` runs all statements in one SQLite transaction, commits them together and rolls back all changes if any statement fails. It rejects transaction control statements; do not wrap the batch statements in `BEGIN`/`COMMIT`.
- D1 enforces foreign keys by default (`PRAGMA foreign_keys = on` equivalent). Deleting `users` before child rows can fail or cascade depending on the declared action; delete children explicitly first, and remember `PRAGMA defer_foreign_keys = on` does not disable `ON DELETE CASCADE`.
- `R2Bucket.list()` returns up to 1000 objects, may return fewer, and indicates more with `truncated` and `cursor`. `R2Bucket.delete()` accepts up to 1000 keys per call and is strongly consistent once resolved.
- `KVNamespace.list()` returns up to 1000 keys, uses `list_complete` and `cursor`, and requires the same `prefix` on every paginated call. KV is eventually consistent: changes usually appear at the writing location but other locations may take up to 60 seconds or more, and negative lookups are cached. Deleting a KV session prefix is not an immediate global logout; check D1 or a Durable Object for session validity.
- Workers subrequest limits matter when deleting many KV keys one by one: paid Workers default to 10,000 subrequests per invocation (configurable via `limits.subrequests`), while the free plan is limited to 50 external subrequests and 1,000 Cloudflare-service subrequests. For large jobs, process a bounded number of keys per task run or configure the limit accordingly.
- Cloudflare Queues uses at-least-once delivery and `message.attempts` starts at 1. Without `dead_letter_queue`, messages reaching `max_retries` are deleted permanently; with a DLQ, configure a consumer or replay path because unconsumed DLQ messages expire (four days on Workers Paid, 24 hours on Workers Free).
- `message.retry({ delaySeconds })` must use a positive integer. A batch failure without explicit per-message `ack()` retries the entire batch, so claim each task conditionally and ack completed jobs individually.
- R2 bucket locks protect existing and newly created objects matching a prefix; a bucket with lock rules cannot be emptied until the rules are removed. They are not a replacement for deleting data at the end of a lawful retention period or for access controls.

## Verification

```sql
-- 1. Open jobs with the effective calendar-month deadline and manual state.
SELECT reference, status,
       datetime(received_at, 'unixepoch') AS received_utc,
       datetime(due_at, 'unixepoch') AS due_utc,
       datetime(COALESCE(extended_due_at, due_at), 'unixepoch') AS effective_due_utc,
       CASE WHEN COALESCE(extended_due_at, due_at) <= unixepoch('now') THEN 'overdue' ELSE 'open' END AS deadline_state
  FROM deletion_jobs
 WHERE status NOT IN ('completed', 'refused')
 ORDER BY COALESCE(extended_due_at, due_at) ASC;

-- 2. Extension notices recorded after the original one-month period.
SELECT reference, datetime(received_at, 'unixepoch') AS received_utc,
       datetime(extension_notified_at, 'unixepoch') AS notified_utc,
       datetime(due_at, 'unixepoch') AS original_due_utc
  FROM deletion_jobs
 WHERE extended_due_at IS NOT NULL
   AND extension_notified_at > due_at;

-- 3. Queue and task progress by job, including retries and blocked tasks.
SELECT j.reference, j.status AS job_status,
       SUM(CASE WHEN t.store = 'manual' AND t.status = 'blocked' THEN 1 ELSE 0 END) AS manual_blocked,
       SUM(CASE WHEN t.store != 'manual' AND t.status IN ('pending', 'running', 'failed') THEN 1 ELSE 0 END) AS auto_open,
       SUM(CASE WHEN t.status = 'blocked' THEN 1 ELSE 0 END) AS blocked_total,
       MAX(t.attempts) AS max_attempts
  FROM deletion_jobs j
  JOIN deletion_tasks t ON t.job_id = j.id
 WHERE j.status NOT IN ('completed', 'refused')
 GROUP BY j.id
 ORDER BY j.received_at ASC;

-- 4. Failed or blocked tasks and their last error (no locator is shown).
SELECT j.reference, t.store, t.target_kind, t.status, t.attempts,
       t.last_error, datetime(t.next_attempt_at, 'unixepoch') AS next_attempt_utc
  FROM deletion_tasks t
  JOIN deletion_jobs j ON j.id = t.job_id
 WHERE t.status IN ('failed', 'blocked')
 ORDER BY t.next_attempt_at ASC;

-- 5. Completed jobs retaining a subject reference, task locator or missing timestamp.
SELECT j.reference, t.store, t.target_kind, j.completed_at
  FROM deletion_jobs j
  LEFT JOIN deletion_tasks t ON t.job_id = j.id
 WHERE j.status = 'completed'
   AND (j.subject_ref IS NOT NULL
        OR j.completed_at IS NULL
        OR t.target_locator IS NOT NULL);

-- 6. Manual backup, log and processor tasks awaiting operator verification.
SELECT j.reference, t.target_kind, t.status, t.completed_at, t.evidence_ref
  FROM deletion_tasks t
  JOIN deletion_jobs j ON j.id = t.job_id
 WHERE t.store = 'manual' AND t.status != 'done'
 ORDER BY j.received_at ASC;

-- 7. Enqueue failures recorded without user identifiers.
SELECT j.reference, datetime(e.occurred_at, 'unixepoch') AS occurred_utc, e.detail_ref
  FROM deletion_events e
  JOIN deletion_jobs j ON j.id = e.job_id
 WHERE e.event_type = 'queue_send_failed'
 ORDER BY e.occurred_at DESC
 LIMIT 50;
```

## Related

- [GDPR Right to Erasure — D1 and R2 Pipeline](gdpr-right-to-erasure-d1-r2-pipeline.md)
- [Workers GDPR Right to Erasure D1](workers-gdpr-right-to-erasure-d1.md)
- [GDPR Right to Erasure — Implementation Guide](gdpr-right-to-erasure-implementation.md)
- [GDPR Article 17 Right to Erasure](gdpr-article-17-erasure.md)
- [GDPR Data Subject Rights API](gdpr-data-subject-rights-api.md)
- [GDPR Data Retention Policy](gdpr-data-retention-policy.md)
- [Audit Log Mandatory](audit-log-mandatory.md)
- [Audit Log Immutable R2](workers-audit-log-immutable-r2.md)
- [Workers GDPR Data Portability R2](workers-gdpr-data-portability-r2.md)
- [Workers HIPAA Audit Log D1](workers-hipaa-audit-log-d1.md)

## Sources

- Regulation (EU) 2016/679 (GDPR), official consolidated text: https://eur-lex.europa.eu/eli/reg/2016/679/oj
- EDPB Guidelines 01/2022 on data subject rights — right of access: https://www.edpb.europa.eu/documents/guideline/guidelines-012022-data-subject-rights-right-access_en
- EDPB Guidelines 01/2025 on Pseudonymisation (version 1, adopted 16 January 2025): https://www.edpb.europa.eu/documents/guidelines/guidelines-012025-on-pseudonymisation_en
- Article 29 Working Party Opinion 05/2014 on Anonymisation Techniques (WP216): https://ec.europa.eu/justice/article-29/documentation/opinion-recommendation/files/2014/wp216_en.pdf
- Cloudflare D1 documentation: https://developers.cloudflare.com/d1/
- Cloudflare D1 — SQL statements and transactions: https://developers.cloudflare.com/d1/sql-api/sql-statements/
- Cloudflare D1 — Define foreign keys: https://developers.cloudflare.com/d1/sql-api/foreign-keys/
- Cloudflare D1 Database API: https://developers.cloudflare.com/d1/worker-api/d1-database/
- Cloudflare Queues — JavaScript APIs: https://developers.cloudflare.com/queues/configuration/javascript-apis/
- Cloudflare Queues — Batching and retries: https://developers.cloudflare.com/queues/configuration/batching-retries/
- Cloudflare Queues — Dead letter queues: https://developers.cloudflare.com/queues/configuration/dead-letter-queues/
- Cloudflare R2 — Workers API reference: https://developers.cloudflare.com/r2/api/workers/workers-api-reference/
- Cloudflare R2 — Bucket locks: https://developers.cloudflare.com/r2/buckets/bucket-locks/
- Cloudflare KV — How KV works: https://developers.cloudflare.com/kv/concepts/how-kv-works/
- Cloudflare KV — List keys: https://developers.cloudflare.com/kv/api/list-keys/
- Cloudflare Workers — Limits: https://developers.cloudflare.com/workers/platform/limits/
