# GDPR Article 17 Right-to-Erasure in Cloudflare Workers with D1

Date: 2026-08-24 / Author: example.com / Status: production

## Status correction

Corrected on 2026-12-26 against Regulation (EU) 2016/679 (GDPR) Articles 4(1), 4(5), 5(1)(e), 5(2), 12(2)–(6), 17, 19, 28(3)(g) and 32, Recital 26, EDPB Guidelines 01/2022 on data subject rights — right of access (version 2.1, adopted 28 March 2023, minor corrections 30 May 2024), EDPB Guidelines 01/2025 on Pseudonymisation (version 1, adopted 16 January 2025), Article 29 Working Party Opinion 05/2014 on Anonymisation Techniques (WP216), and Cloudflare D1, R2, KV and Workers documentation.

Earlier revisions promised erasure "within 30 days", kept the raw `user_id` in an `erasure_audit` table forever, returned a hardcoded user identity from `resolveUserId`, used test email addresses and example domains in code and verification, deleted KV only for one hardcoded session key, deleted R2 objects with one unbounded `Promise.all`, relied on `ON DELETE CASCADE` while claiming D1 transaction behaviour without qualification, exposed an unauthenticated status endpoint keyed only by reference, counted deletion attempts as completed deletions, mixed epoch milliseconds with D1 conventions, and omitted queues, logs, backups and processor copies. Corrected positions:

- **One calendar month, not 30 days**: Article 12(3) requires action without undue delay and at the latest within one calendar month of receipt, extendable by up to two further months for complexity or number of requests; the extension and its reasons must be notified within one month of receipt. Use UTC calendar-month arithmetic with end-of-month clamping (a request received on 31 August is due by 30 September), not a fixed 30-day millisecond value. Article 12(4) requires reasons and complaint and judicial remedy information where the controller refuses or does not act; Article 12(5) makes requests free of charge save manifestly unfounded or excessive requests; Article 12(6) permits additional identity information only where there are reasonable doubts and is limited to what is necessary.
- **Awareness, suspension and identity**: the period starts when the request reaches the controller through an official channel. EDPB Guidelines 01/2022 paragraph 159 recognises a possible suspension while the controller awaits identity information where it asked without undue delay; do not use that as a reason to delay routine verification. Re-authentication or proportionate identity checks must not become a demand for excessive identity documents.
- **Article 17 scope and exceptions**: erasure applies on the Article 17(1)(a)–(f) grounds, with the narrow Article 17(3)(a)–(e) exceptions; a generic internal policy or private complaint is not a legal obligation. Pseudonymised rows remain personal data (Article 4(5), Recital 26) and replacing identifiers with a linkable token is not erasure. Article 19 requires notifying recipients of erasure unless impossible or disproportionate effort, and Article 28(3)(g) requires processors to delete or return data at the end or on instruction.
- **D1 transaction and foreign-key semantics**: D1 does not support interactive `BEGIN`/`COMMIT` transactions; it rejects `BEGIN`, `COMMIT`, `END`, `ROLLBACK`, `SAVEPOINT`, `RELEASE` and `ROLLBACK TO` through the binding or REST API. `env.DB.batch([...])` runs all prepared statements in order in one SQLite transaction and commits or rolls back together. Foreign keys are enforced by default, equivalent to `PRAGMA foreign_keys = on` for every transaction; `PRAGMA defer_foreign_keys = on` defers checks within a transaction but does not disable `ON DELETE CASCADE` and cannot be used to switch enforcement off in a query. Delete child tables and the parent explicitly in one batch rather than assuming a single parent delete covers every future table.
- **Idempotent per-store work and minimal evidence**: create the request and per-store tasks in one D1 batch, claim tasks with a conditional `UPDATE ... RETURNING`, retry failures with bounded backoff, and mark a task done only after the store operation verifies. Clear `target_locator` (R2 prefix, KV prefix) when a task completes and clear the request's `subject_ref` when all stores are finished, so the audit trail does not recreate the erased identity. Keep request-scoped evidence (store, action, counts, timestamps, event types) only as long as a documented retention period requires; the old `erasure_audit` table was never actually immutable in D1.
- **List and batch correctly**: `R2Bucket.list()` returns up to 1000 keys and paginates with `truncated`/`cursor`; delete in batches of at most 1000 keys (`delete(array)` accepts up to 1000 keys per call); R2 reads and deletes are strongly consistent. `KVNamespace.list()` returns up to 1000 keys, paginates with `list_complete` and `cursor` (include the same `prefix` on every page), and KV is eventually consistent: changes usually appear at the writing location but not guaranteed, and other locations may take up to 60 seconds or more. Do not treat KV as the authoritative authorization state after erasure; gate sessions on D1 or a serialised Durable Object.
- **Status access without leaking data**: the old unauthenticated `/v1/erasure/status/:reference` route let anyone holding a reference read status fields. Replace it with a signed, expiring status receipt (HMAC over reference and expiry) issued only to the requester at intake, returning status, dates and per-store progress without any raw identifier, email address or locator.
- **Stores beyond the old three**: live D1 tables, R2 objects (including multipart uploads and versions where configured), KV keys, Cache API and CDN cache, Durable Objects, Queues and dead-letter queues, Workers Logs and Logpush destinations, analytics, backups and D1 Time Travel restores, and third-party processors all need a task or documented manual procedure. This card models D1, R2, KV and a manual backup/log/processor task; see the linked D1/R2 pipeline card for a broader multi-store task model.
- **Code and links**: replaced the partial schema, hardcoded auth stub, unbatched R2 deletion, single-key KV delete, unbounded audit retention and placeholder verification with a complete schema for product and erasure tables, a calendar-month deadline helper, idempotent task processing, paginated R2 and KV deletion, signed status receipts, minimal evidence and relative links to existing compliance cards.

## Symptom / Use-case

A user asks for account deletion from inside the product. The platform stores profile and session rows in D1, uploads and avatars in R2 under a per-user prefix, session cache entries in KV, and keeps backups and processor copies. A first implementation returns "erasure complete" immediately, deletes only the `users` row and a single KV key, leaves R2 uploads and audit rows containing the raw `user_id`, computes the deadline as 30 days and lets anyone poll the status route by reference alone. Days later the deleted user can still be resolved from the audit table, old uploads remain downloadable, and the team cannot show when each store was actually cleared.

The platform needs an authenticated intake, one-calendar-month deadlines with extension notices, atomic request and task creation, idempotent per-store execution with retries, bounded identifier retention, and a status mechanism that proves progress without exposing personal data.

## Context

Key requirements in force on 26 December 2026:

- **Article 17(1)–(3)**: erasure grounds and narrow exceptions; Article 12(2) facilitation; Article 19 recipient notification; Article 28(3)(g) processor deletion.
- **Article 12(3)–(6)**: one month from receipt, two-month extension with notice within one month of receipt and reasons, refusal reasons and remedies, free of charge except manifestly unfounded or excessive requests, proportionate identity verification where reasonable doubts.
- **Article 5(1)(e), 5(2), 32**: storage limitation and security for request records, evidence, tasks and locators; do not retain raw identifiers after completion.
- **Pseudonymisation does not equal erasure**: Article 4(5), Recital 26, EDPB Guidelines 01/2025 and WP216; linkable tokens remain personal data.
- **Cloudflare**: D1 batch transaction, foreign-key enforcement and conditional `UPDATE ... RETURNING`; R2 list/delete pagination and strong consistency; KV eventual consistency and cursor pagination; Workers secrets for HMAC signing.

## 1. D1 Schema — Product Tables and Erasure Workflow

```sql
-- migrations/0001_erasure_d1.sql
PRAGMA foreign_keys = ON;

-- Product tables. Child rows are deleted explicitly in one D1 batch as well
-- as being declared ON DELETE CASCADE for defense in depth.
CREATE TABLE IF NOT EXISTS users (
  id         TEXT PRIMARY KEY,
  email      TEXT NOT NULL,
  created_at INTEGER NOT NULL
);

CREATE TABLE IF NOT EXISTS user_profiles (
  user_id      TEXT PRIMARY KEY REFERENCES users(id) ON DELETE CASCADE,
  display_name TEXT,
  bio          TEXT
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

-- Erasure request. subject_ref is the internal user identifier while the
-- request is open; it is cleared when every store task is complete.
CREATE TABLE IF NOT EXISTS erasure_requests (
  id                    TEXT PRIMARY KEY,
  reference             TEXT NOT NULL UNIQUE,
  subject_ref           TEXT,
  request_source        TEXT NOT NULL CHECK (request_source IN ('web', 'ios', 'android', 'api', 'admin')),
  received_at           INTEGER NOT NULL,
  due_at                INTEGER NOT NULL,
  extended_due_at       INTEGER,
  extension_notified_at INTEGER,
  completed_at          INTEGER,
  status                TEXT NOT NULL DEFAULT 'received' CHECK (status IN ('received', 'processing', 'blocked', 'completed', 'refused')),
  refusal_reason        TEXT,
  created_at            INTEGER NOT NULL DEFAULT (unixepoch()),
  updated_at            INTEGER NOT NULL DEFAULT (unixepoch()),
  CHECK (received_at > 0),
  CHECK (due_at > received_at),
  CHECK (extended_due_at IS NULL OR extended_due_at > due_at),
  CHECK (extended_due_at IS NULL OR extension_notified_at IS NOT NULL),
  CHECK (status != 'completed' OR subject_ref IS NULL),
  CHECK (status != 'refused' OR (refusal_reason IS NOT NULL AND length(refusal_reason) > 0))
);
CREATE INDEX IF NOT EXISTS idx_erasure_requests_subject
  ON erasure_requests(subject_ref, status);
CREATE INDEX IF NOT EXISTS idx_erasure_requests_due
  ON erasure_requests(status, due_at);

-- Per-store tasks. target_locator stores the R2 or KV prefix only while the
-- task is being processed and is cleared on completion. The non-sensitive
-- target_kind and store remain as evidence.
CREATE TABLE IF NOT EXISTS erasure_tasks (
  id              TEXT PRIMARY KEY,
  request_id      TEXT NOT NULL REFERENCES erasure_requests(id),
  store           TEXT NOT NULL CHECK (store IN ('d1', 'r2', 'kv', 'manual')),
  target_kind     TEXT NOT NULL CHECK (target_kind IN ('core_tables', 'r2_uploads', 'kv_sessions', 'backup_logs')),
  target_locator  TEXT,
  status          TEXT NOT NULL DEFAULT 'pending' CHECK (status IN ('pending', 'running', 'done', 'failed', 'blocked')),
  attempts        INTEGER NOT NULL DEFAULT 0 CHECK (attempts >= 0),
  next_attempt_at INTEGER NOT NULL,
  last_error      TEXT,
  evidence_ref    TEXT,
  completed_at    INTEGER,
  created_at      INTEGER NOT NULL DEFAULT (unixepoch()),
  updated_at      INTEGER NOT NULL DEFAULT (unixepoch()),
  UNIQUE (request_id, target_kind),
  CHECK (status != 'done' OR target_locator IS NULL),
  CHECK (store != 'r2' OR target_kind = 'r2_uploads'),
  CHECK (store != 'kv' OR target_kind = 'kv_sessions'),
  CHECK (store != 'd1' OR target_kind = 'core_tables'),
  CHECK (store != 'manual' OR target_kind = 'backup_logs')
);
CREATE INDEX IF NOT EXISTS idx_erasure_tasks_due
  ON erasure_tasks(status, next_attempt_at);
CREATE INDEX IF NOT EXISTS idx_erasure_tasks_request
  ON erasure_tasks(request_id, status);

-- Minimal audit events. No raw user identifier, email address or R2/KV prefix.
CREATE TABLE IF NOT EXISTS erasure_events (
  id          TEXT PRIMARY KEY,
  request_id  TEXT NOT NULL REFERENCES erasure_requests(id),
  event_type  TEXT NOT NULL CHECK (event_type IN (
                'request_received', 'deadline_extended', 'task_started',
                'task_completed', 'task_failed', 'manual_verified', 'request_completed'
              )),
  occurred_at INTEGER NOT NULL,
  actor       TEXT NOT NULL CHECK (length(actor) > 0),
  detail_ref  TEXT
);
CREATE INDEX IF NOT EXISTS idx_erasure_events_request
  ON erasure_events(request_id, occurred_at ASC);
```

`user_uploads` keys must all live under `uploads/${subjectId}/`, which is the prefix the R2 task validates and deletes. If product objects can live outside that prefix, add an exact-key index and an additional task rather than guessing.

## 2. Request Intake, Calendar-Month Deadlines and Extension Notices

```typescript
// src/erasure/requests.ts
export interface Env {
  DB: D1Database;
  USER_UPLOADS: R2Bucket;
  SESSION_CACHE: KVNamespace;
  RECEIPT_HMAC_KEY: string;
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

function base64Url(bytes: Uint8Array): string {
  let binary = '';
  for (const byte of bytes) binary += String.fromCharCode(byte);
  return btoa(binary).replace(/\+/g, '-').replace(/\//g, '_').replace(/=+$/g, '');
}

async function hmacKey(secret: string): Promise<CryptoKey> {
  return crypto.subtle.importKey(
    'raw',
    new TextEncoder().encode(secret),
    { name: 'HMAC', hash: 'SHA-256' },
    false,
    ['sign', 'verify'],
  );
}

export async function issueStatusReceipt(
  env: Env,
  reference: string,
  expiresAt: number,
): Promise<string> {
  const payload = `${reference}.${expiresAt}`;
  const signature = await crypto.subtle.sign(
    'HMAC',
    await hmacKey(env.RECEIPT_HMAC_KEY),
    new TextEncoder().encode(payload),
  );
  return `${expiresAt}.${base64Url(new Uint8Array(signature))}`;
}

export async function verifyStatusReceipt(
  env: Env,
  reference: string,
  receipt: string,
  now = Math.floor(Date.now() / 1000),
): Promise<boolean> {
  const separator = receipt.indexOf('.');
  if (separator <= 0) return false;
  const expiresAt = Number(receipt.slice(0, separator));
  if (!Number.isInteger(expiresAt) || expiresAt <= now) return false;
  const encoded = receipt.slice(separator + 1);
  let raw: string;
  try {
    const base64 = encoded.replace(/-/g, '+').replace(/_/g, '/');
    raw = atob(base64.padEnd(Math.ceil(base64.length / 4) * 4, '='));
  } catch {
    return false;
  }
  const signature = Uint8Array.from(raw, (char) => char.charCodeAt(0));
  const payload = `${reference}.${expiresAt}`;
  return crypto.subtle.verify(
    'HMAC',
    await hmacKey(env.RECEIPT_HMAC_KEY),
    signature,
    new TextEncoder().encode(payload),
  );
}

export interface CreatedRequest {
  reference: string;
  dueAt: number;
  receipt: string;
  existing: boolean;
}

export async function createErasureRequest(
  env: Env,
  actor: string,
  subjectId: string,
  source: RequestSource,
  now = Math.floor(Date.now() / 1000),
): Promise<CreatedRequest> {
  // The caller derives subjectId from the authenticated session (or an
  // authenticated admin action); never accept it from an untrusted body.
  if (!subjectId) throw new Error('subjectId is required');
  if (!env.RECEIPT_HMAC_KEY || env.RECEIPT_HMAC_KEY.length < 32) {
    throw new Error('RECEIPT_HMAC_KEY must be configured with at least 32 characters');
  }

  const existing = await env.DB.prepare(
    `SELECT reference, due_at
       FROM erasure_requests
      WHERE subject_ref = ? AND status IN ('received', 'processing', 'blocked')
      ORDER BY created_at DESC
      LIMIT 1`,
  )
    .bind(subjectId)
    .first<{ reference: string; due_at: number }>();

  if (existing) {
    return {
      reference: existing.reference,
      dueAt: existing.due_at,
      receipt: await issueStatusReceipt(env, existing.reference, now + 30 * 86400),
      existing: true,
    };
  }

  const user = await env.DB.prepare('SELECT id FROM users WHERE id = ?')
    .bind(subjectId)
    .first<{ id: string }>();
  if (!user) throw new Error('user not found');

  const requestId = crypto.randomUUID();
  const reference = crypto.randomUUID();
  const dueAt = addMonths(now, 1);

  const tasks: Array<{
    store: 'd1' | 'r2' | 'kv' | 'manual';
    kind: 'core_tables' | 'r2_uploads' | 'kv_sessions' | 'backup_logs';
    locator: string | null;
    status: 'pending' | 'blocked';
  }> = [
    { store: 'd1', kind: 'core_tables', locator: null, status: 'pending' },
    { store: 'r2', kind: 'r2_uploads', locator: `uploads/${subjectId}/`, status: 'pending' },
    { store: 'kv', kind: 'kv_sessions', locator: `session:user:${subjectId}:`, status: 'pending' },
    { store: 'manual', kind: 'backup_logs', locator: null, status: 'blocked' },
  ];

  const statements: D1PreparedStatement[] = [
    env.DB.prepare(
      `INSERT INTO erasure_requests
         (id, reference, subject_ref, request_source, received_at, due_at,
          status, created_at, updated_at)
       VALUES (?, ?, ?, ?, ?, ?, 'received', ?, ?)`,
    ).bind(requestId, reference, subjectId, source, now, dueAt, now, now),
    env.DB.prepare(
      `INSERT INTO erasure_events
         (id, request_id, event_type, occurred_at, actor, detail_ref)
       VALUES (?, ?, 'request_received', ?, ?, ?)`,
    ).bind(crypto.randomUUID(), requestId, now, actor, source),
  ];

  for (const task of tasks) {
    statements.push(
      env.DB.prepare(
        `INSERT INTO erasure_tasks
           (id, request_id, store, target_kind, target_locator, status,
            next_attempt_at, created_at, updated_at)
         VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)`,
      ).bind(
        crypto.randomUUID(),
        requestId,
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

  // One SQLite transaction: the request and all four tasks exist together or
  // not at all. Do not put BEGIN or COMMIT inside batch().
  await env.DB.batch(statements);

  return {
    reference,
    dueAt,
    receipt: await issueStatusReceipt(env, reference, now + 30 * 86400),
    existing: false,
  };
}

export async function extendDeadline(
  env: Env,
  actor: string,
  requestId: string,
  reason: string,
  now = Math.floor(Date.now() / 1000),
): Promise<{ extendedDueAt: number }> {
  if (!reason.trim()) throw new Error('extension reason is required');

  const request = await env.DB.prepare(
    `SELECT received_at, due_at, extended_due_at
       FROM erasure_requests WHERE id = ?`,
  )
    .bind(requestId)
    .first<{ received_at: number; due_at: number; extended_due_at: number | null }>();
  if (!request) throw new Error('request not found');
  if (request.extended_due_at != null) throw new Error('deadline already extended');
  // The extension notice must reach the data subject within one month of receipt.
  if (now > request.due_at) throw new Error('extension notice is late');

  const extendedDueAt = addMonths(request.received_at, 3);

  await env.DB.batch([
    env.DB.prepare(
      `UPDATE erasure_requests
          SET extended_due_at = ?, extension_notified_at = ?, updated_at = ?
        WHERE id = ? AND extended_due_at IS NULL`,
    ).bind(extendedDueAt, now, now, requestId),
    env.DB.prepare(
      `INSERT INTO erasure_events
         (id, request_id, event_type, occurred_at, actor, detail_ref)
       VALUES (?, ?, 'deadline_extended', ?, ?, ?)`,
    ).bind(crypto.randomUUID(), requestId, now, actor, reason.trim().slice(0, 240)),
  ]);

  return { extendedDueAt };
}
```

`extendDeadline` records that the extension notice was sent within the original one-month period; the caller must actually deliver the notice with the reasons before or when calling it. The extended deadline is three calendar months from receipt, not the original due date plus 60 days.

## 3. Idempotent Task Processing Across D1, R2, KV and Manual Stores

```typescript
// src/erasure/process.ts
import type { Env } from './requests';

type TaskRow = {
  id: string;
  request_id: string;
  store: 'd1' | 'r2' | 'kv' | 'manual';
  target_kind: 'core_tables' | 'r2_uploads' | 'kv_sessions' | 'backup_logs';
  target_locator: string | null;
  attempts: number;
};

const MAX_ATTEMPTS = 5;
const LEASE_SECONDS = 300;

export async function recoverStaleTasks(env: Env, now = Math.floor(Date.now() / 1000)): Promise<void> {
  // A Worker that dies mid-task leaves status='running'; after the lease it
  // becomes retryable again. next_attempt_at is the lease expiry while running.
  await env.DB.prepare(
    `UPDATE erasure_tasks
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
    `UPDATE erasure_tasks
        SET status = 'running', attempts = attempts + 1,
            next_attempt_at = ?, updated_at = ?
      WHERE id = ?
        AND status IN ('pending', 'failed')
        AND attempts < ?
        AND next_attempt_at <= ?
      RETURNING id, request_id, store, target_kind, target_locator, attempts`,
  )
    .bind(now + LEASE_SECONDS, now, taskId, MAX_ATTEMPTS, now)
    .first<TaskRow>();
}

async function eraseR2Prefix(bucket: R2Bucket, prefix: string): Promise<number> {
  let deleted = 0;
  for (let page = 0; page < 10000; page += 1) {
    const listed = await bucket.list({ prefix, limit: 1000 });
    if (listed.objects.length === 0) return deleted;
    const keys = listed.objects.map((object) => object.key);
    // R2 delete accepts at most 1000 keys per call and is strongly consistent.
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
    if (listed.keys.length > 0) {
      await Promise.all(listed.keys.map((key) => namespace.delete(key.name)));
      deleted += listed.keys.length;
    }
    if (listed.list_complete) return deleted;
    cursor = listed.cursor;
  }
  throw new Error('KV prefix deletion exceeded page safety limit');
}

async function completeIfAllTasksDone(
  env: Env,
  requestId: string,
  actor: string,
  now: number,
): Promise<boolean> {
  const completed = await env.DB.prepare(
    `UPDATE erasure_requests
        SET status = 'completed', subject_ref = NULL, completed_at = ?, updated_at = ?
      WHERE id = ?
        AND status IN ('received', 'processing', 'blocked')
        AND NOT EXISTS (
          SELECT 1 FROM erasure_tasks
           WHERE request_id = erasure_requests.id AND status != 'done'
        )
      RETURNING id`,
  )
    .bind(now, now, requestId)
    .first<{ id: string }>();

  if (!completed) return false;

  await env.DB.prepare(
    `INSERT INTO erasure_events
       (id, request_id, event_type, occurred_at, actor)
     VALUES (?, ?, 'request_completed', ?, ?)`,
  )
    .bind(crypto.randomUUID(), requestId, now, actor)
    .run();
  return true;
}

export async function processTask(
  env: Env,
  taskId: string,
  actor: string,
  now = Math.floor(Date.now() / 1000),
): Promise<{ completed: boolean; skipped?: boolean }> {
  const task = await claimTask(env, taskId, now);
  if (!task) return { completed: false, skipped: true };
  if (task.target_kind === 'backup_logs' || task.store === 'manual') {
    throw new Error('manual tasks must be completed with recorded operator evidence');
  }

  try {
    const request = await env.DB.prepare(
      `SELECT subject_ref FROM erasure_requests WHERE id = ?`,
    )
      .bind(task.request_id)
      .first<{ subject_ref: string | null }>();
    if (!request?.subject_ref) throw new Error('request subject reference is unavailable');
    const subjectId = request.subject_ref;

    await env.DB.prepare(
      `INSERT INTO erasure_events
         (id, request_id, event_type, occurred_at, actor)
       VALUES (?, ?, 'task_started', ?, ?)`,
    )
      .bind(crypto.randomUUID(), task.request_id, now, actor)
      .run();

    let evidenceRef: string;

    if (task.target_kind === 'core_tables') {
      // Delete children first and the parent last in one transaction. D1
      // enforces foreign keys by default, and batch() is all-or-nothing.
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
      const deleted = await eraseR2Prefix(env.USER_UPLOADS, prefix);
      evidenceRef = `r2:${deleted}`;
    } else {
      const prefix = task.target_locator;
      if (!prefix || !prefix.startsWith('session:user:')) {
        throw new Error('invalid KV target locator');
      }
      const deleted = await eraseKvPrefix(env.SESSION_CACHE, prefix);
      evidenceRef = `kv:${deleted}`;
    }

    await env.DB.batch([
      env.DB.prepare(
        `UPDATE erasure_tasks
            SET status = 'done', target_locator = NULL, evidence_ref = ?,
                last_error = NULL, completed_at = ?, updated_at = ?
          WHERE id = ? AND status = 'running'`,
      ).bind(evidenceRef, now, now, task.id),
      env.DB.prepare(
        `INSERT INTO erasure_events
           (id, request_id, event_type, occurred_at, actor, detail_ref)
         VALUES (?, ?, 'task_completed', ?, ?, ?)`,
      ).bind(crypto.randomUUID(), task.request_id, now, actor, evidenceRef),
      env.DB.prepare(
        `UPDATE erasure_requests
            SET status = 'processing', updated_at = ?
          WHERE id = ? AND status IN ('received', 'blocked')
            AND NOT EXISTS (
              SELECT 1 FROM erasure_tasks
               WHERE request_id = erasure_requests.id
                 AND store != 'manual' AND status != 'done'
            )`,
      ).bind(now, task.request_id),
    ]);

    const completed = await completeIfAllTasksDone(env, task.request_id, actor, now);
    return { completed };
  } catch (error) {
    const message = error instanceof Error ? error.message : String(error);
    const blocked = task.attempts >= MAX_ATTEMPTS;
    const retryAt = now + Math.min(3600, 60 * 2 ** Math.max(0, task.attempts - 1));
    await env.DB.batch([
      env.DB.prepare(
        `UPDATE erasure_tasks
            SET status = ?, last_error = ?, next_attempt_at = ?, updated_at = ?
          WHERE id = ? AND status = 'running'`,
      ).bind(blocked ? 'blocked' : 'failed', message.slice(0, 500), retryAt, now, task.id),
      env.DB.prepare(
        `INSERT INTO erasure_events
           (id, request_id, event_type, occurred_at, actor, detail_ref)
         VALUES (?, ?, 'task_failed', ?, ?, ?)`,
      ).bind(
        crypto.randomUUID(),
        task.request_id,
        now,
        actor,
        blocked ? 'blocked-after-max-attempts' : `retry:${task.attempts}`,
      ),
    ]);
    return { completed: false };
  }
}

export async function processDueTasks(
  env: Env,
  actor: string,
  limit = 25,
  now = Math.floor(Date.now() / 1000),
): Promise<{ processed: number }> {
  await recoverStaleTasks(env, now);
  const { results } = await env.DB.prepare(
    `SELECT id FROM erasure_tasks
      WHERE store != 'manual'
        AND status IN ('pending', 'failed')
        AND attempts < ?
        AND next_attempt_at <= ?
      ORDER BY next_attempt_at ASC
      LIMIT ?`,
  )
    .bind(MAX_ATTEMPTS, now, limit)
    .all<{ id: string }>();

  let processed = 0;
  for (const row of results) {
    await processTask(env, row.id, actor, now);
    processed += 1;
  }
  return { processed };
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
    `SELECT id, request_id, store, target_kind, status
       FROM erasure_tasks WHERE id = ?`,
  )
    .bind(taskId)
    .first<{
      id: string;
      request_id: string;
      store: string;
      target_kind: string;
      status: string;
    }>();
  if (!task || task.store !== 'manual' || task.target_kind !== 'backup_logs') {
    throw new Error('manual task not found');
  }
  if (task.status === 'done') return { completed: false };

  await env.DB.batch([
    env.DB.prepare(
      `UPDATE erasure_tasks
          SET status = 'done', target_locator = NULL, evidence_ref = ?,
              last_error = NULL, completed_at = ?, updated_at = ?
        WHERE id = ? AND status != 'done'`,
    ).bind(evidenceRef.trim().slice(0, 240), now, now, task.id),
    env.DB.prepare(
      `INSERT INTO erasure_events
         (id, request_id, event_type, occurred_at, actor, detail_ref)
       VALUES (?, ?, 'manual_verified', ?, ?, ?)`,
    ).bind(crypto.randomUUID(), task.request_id, now, actor, evidenceRef.trim().slice(0, 240)),
  ]);

  const completed = await completeIfAllTasksDone(env, task.request_id, actor, now);
  return { completed };
}
```

The manual task is created in `blocked` state so the scheduler never pretends backups, logs or processor copies were erased. An operator completes it with an evidence reference only after verifying the backup or Time Travel restore-and-delete procedure, Logpush destination retention, and processor notifications. For the D1 task, deleting child rows before `users` works whether or not the foreign keys cascade, and the batch commits all four deletes together; if any statement fails, none apply and the task retries.

## 4. Signed Status Receipts Without Identifiers

```typescript
// src/erasure/status.ts
import { verifyStatusReceipt, type Env } from './requests';

export async function getStatusByReceipt(
  env: Env,
  reference: string,
  receipt: string,
  now = Math.floor(Date.now() / 1000),
) {
  if (!(await verifyStatusReceipt(env, reference, receipt, now))) {
    return { status: 403 as const, body: { error: 'invalid_or_expired_receipt' } };
  }

  const request = await env.DB.prepare(
    `SELECT reference, request_source, status, received_at, due_at,
            extended_due_at, extension_notified_at, completed_at
       FROM erasure_requests WHERE reference = ?`,
  )
    .bind(reference)
    .first<{
      reference: string;
      request_source: string;
      status: string;
      received_at: number;
      due_at: number;
      extended_due_at: number | null;
      extension_notified_at: number | null;
      completed_at: number | null;
    }>();
  if (!request) return { status: 404 as const, body: { error: 'not_found' } };

  const { results: tasks } = await env.DB.prepare(
    `SELECT t.store, t.target_kind, t.status, t.attempts, t.evidence_ref,
            t.completed_at
       FROM erasure_tasks t
       JOIN erasure_requests r ON r.id = t.request_id
      WHERE r.reference = ?
      ORDER BY t.created_at ASC`,
  )
    .bind(reference)
    .all();

  return {
    status: 200 as const,
    body: {
      reference: request.reference,
      request_source: request.request_source,
      status: request.status,
      received_at: request.received_at,
      due_at: request.due_at,
      extended_due_at: request.extended_due_at,
      completed_at: request.completed_at,
      tasks: tasks.map((task) => ({
        store: (task as { store: string }).store,
        target_kind: (task as { target_kind: string }).target_kind,
        status: (task as { status: string }).status,
        attempts: (task as { attempts: number }).attempts,
        evidence_ref: (task as { evidence_ref: string | null }).evidence_ref,
        completed_at: (task as { completed_at: number | null }).completed_at,
      })),
    },
  };
}
```

The receipt is an HMAC-SHA256 signature over `reference.expiresAt` using a Workers secret; it contains no personal data and only authorizes reading that one request's non-sensitive progress fields. Route registration must verify the receipt before querying D1, and the Worker must not log the receipt or the `reference` at info level. The response deliberately omits `subject_ref` and `target_locator`; both are cleared at completion anyway.

## Anti-patterns

- **Deleting only the parent row and hoping cascades cover everything** — declare foreign keys, delete children explicitly and in order in one batch, and inventory every table that stores the subject; a future table without a foreign key will otherwise be missed.
- **Promising "within 30 days"** — use one calendar month and UTC month arithmetic; add at most two further calendar months with a notice sent within one month of receipt and a recorded reason.
- **Keeping the raw user ID in an audit table** — evidence should hold request-scoped events, store names, counts and timestamps; scrub locators on task completion and `subject_ref` on request completion.
- **Treating pseudonymisation as erasure** — replacing an email with a random or hashed token still leaves personal data if the link can be re-made; delete the mapping and the underlying rows.
- **Unbounded `Promise.all` for R2 or KV deletion** — page through keys, respect the 1000-key R2 batch limit, and handle KV eventual consistency explicitly instead of assuming deletion is instantly visible globally.
- **Unlocking a status route by reference alone** — references can leak through tickets and logs; require a signed, expiring receipt and return only non-sensitive progress data.
- **Marking a manual task done because a job was scheduled** — require operator evidence that backups, logs and processors were actually handled, and keep the task blocked until then.
- **Relying on D1 `batch()` with `BEGIN` or `COMMIT` statements inside** — D1 rejects transaction control statements; batch already runs in one transaction.

## Gotchas

- D1 rejects transaction control statements (`BEGIN`, `COMMIT`, `END`, `ROLLBACK`, `SAVEPOINT`, `RELEASE`, `ROLLBACK TO`) when executed through the binding or REST API; `batch()` is the supported all-or-nothing multi-statement mechanism.
- D1 foreign key enforcement is equivalent to `PRAGMA foreign_keys = on` for every transaction. `PRAGMA defer_foreign_keys = on` defers checks until transaction end but does not disable `ON DELETE CASCADE`; you cannot turn `foreign_keys` off inside a query.
- `R2Bucket.list()` returns at most 1000 keys, may return fewer than the limit, and uses `truncated` plus `cursor`; `R2Bucket.delete()` accepts a single key or an array of up to 1000 keys and is strongly consistent once the promise resolves.
- `KVNamespace.list()` returns at most 1000 keys; check `list_complete`, keep passing the same `prefix` with the `cursor`, and note that an empty `keys` array does not mean there are no more keys because tombstones can occupy a page.
- KV changes may take up to 60 seconds or more to become visible in other locations, and negative lookups are cached. Deleting a session prefix is not an immediate global logout; check a D1 session/revocation record on each request or route state through a Durable Object.
- The status receipt expiry is a UX and security choice, not a statutory period; keep it short, rotate `RECEIPT_HMAC_KEY` with overlap, and treat a lost receipt as requiring the authenticated account session (while it still exists) or an admin-assisted lookup with recorded actor.
- `user_uploads` rows are deleted by the D1 task, but the R2 task must not depend on that index to find keys: it re-lists the prefix, handles objects written after intake, and fails safely if the prefix contains locked objects.
- Backups and D1 Time Travel can resurrect erased rows after a restore. Record the request reference in the restore runbook and re-run deletion after any restore before reopening the environment; a legal hold applies only to the specific held data and period, not the whole account.

## Verification

```sql
-- 1. Open requests with the effective calendar-month due date.
SELECT reference, status,
       datetime(received_at, 'unixepoch') AS received_utc,
       datetime(due_at, 'unixepoch') AS due_utc,
       datetime(COALESCE(extended_due_at, due_at), 'unixepoch') AS effective_due_utc,
       CASE WHEN COALESCE(extended_due_at, due_at) <= unixepoch('now') THEN 'overdue' ELSE 'open' END AS deadline_state
  FROM erasure_requests
 WHERE status NOT IN ('completed', 'refused')
 ORDER BY COALESCE(extended_due_at, due_at) ASC;

-- 2. Extension notices recorded outside the original one-month period.
SELECT reference, datetime(received_at, 'unixepoch') AS received_utc,
       datetime(extension_notified_at, 'unixepoch') AS notified_utc,
       datetime(due_at, 'unixepoch') AS original_due_utc
  FROM erasure_requests
 WHERE extended_due_at IS NOT NULL
   AND extension_notified_at > due_at;

-- 3. Unfinished tasks, retries and blocked manual work.
SELECT r.reference, t.store, t.target_kind, t.status, t.attempts,
       datetime(t.next_attempt_at, 'unixepoch') AS next_attempt_utc,
       t.last_error
  FROM erasure_tasks t
  JOIN erasure_requests r ON r.id = t.request_id
 WHERE t.status IN ('pending', 'running', 'failed', 'blocked')
 ORDER BY t.next_attempt_at ASC;

-- 4. Completed requests that still retain a subject reference or store locator.
SELECT r.reference, t.store, t.target_kind
  FROM erasure_requests r
  LEFT JOIN erasure_tasks t ON t.request_id = r.id
 WHERE r.status = 'completed'
   AND (r.subject_ref IS NOT NULL OR t.target_locator IS NOT NULL);

-- 5. Manual backup, log and processor tasks still awaiting operator evidence.
SELECT r.reference, t.target_kind, t.status, t.evidence_ref
  FROM erasure_tasks t
  JOIN erasure_requests r ON r.id = t.request_id
 WHERE t.store = 'manual' AND t.status = 'blocked'
 ORDER BY r.received_at ASC;

-- 6. Evidence timeline for requests completed in the last 30 days.
SELECT r.reference, e.event_type, datetime(e.occurred_at, 'unixepoch') AS occurred_utc,
       e.detail_ref
  FROM erasure_events e
  JOIN erasure_requests r ON r.id = e.request_id
 WHERE r.completed_at IS NOT NULL
   AND e.occurred_at >= unixepoch('now') - 2592000
 ORDER BY r.received_at DESC, e.occurred_at ASC
 LIMIT 100;
```

## Related

- [GDPR Right to Erasure — D1 and R2 Pipeline](gdpr-right-to-erasure-d1-r2-pipeline.md)
- [GDPR Right to Erasure — Implementation Guide](gdpr-right-to-erasure-implementation.md)
- [GDPR Article 17 Right to Erasure](gdpr-article-17-erasure.md)
- [GDPR Data Retention Policy](gdpr-data-retention-policy.md)
- [GDPR Data Subject Rights API](gdpr-data-subject-rights-api.md)
- [Workers GDPR Data Deletion Pipeline](workers-gdpr-data-deletion-pipeline.md)
- [Workers GDPR Data Portability R2](workers-gdpr-data-portability-r2.md)
- [Workers GDPR Data Subject Rights API](workers-gdpr-data-subject-rights-api.md)
- [Workers CCPA Opt-Out GPC Header](workers-ccpa-opt-out-gpc-header.md)
- [Workers HIPAA Audit Log D1](workers-hipaa-audit-log-d1.md)

## Sources

- Regulation (EU) 2016/679 (GDPR), official consolidated text: https://eur-lex.europa.eu/eli/reg/2016/679/oj
- EDPB Guidelines 01/2022 on data subject rights — right of access: https://www.edpb.europa.eu/documents/guideline/guidelines-012022-data-subject-rights-right-access_en
- EDPB Guidelines 01/2025 on Pseudonymisation (version 1, adopted 16 January 2025): https://www.edpb.europa.eu/documents/guidelines/guidelines-012025-on-pseudonymisation_en
- Article 29 Working Party Opinion 05/2014 on Anonymisation Techniques (WP216): https://ec.europa.eu/justice/article-29/documentation/opinion-recommendation/files/2014/wp216_en.pdf
- Cloudflare D1 documentation: https://developers.cloudflare.com/d1/
- Cloudflare D1 — SQL statements and transactions: https://developers.cloudflare.com/d1/sql-api/sql-statements/
- Cloudflare D1 — Define foreign keys: https://developers.cloudflare.com/d1/sql-api/foreign-keys/
- Cloudflare D1 Database API (batch, RETURNING, Sessions): https://developers.cloudflare.com/d1/worker-api/d1-database/
- Cloudflare R2 — Workers API reference: https://developers.cloudflare.com/r2/api/workers/workers-api-reference/
- Cloudflare KV — How KV works: https://developers.cloudflare.com/kv/concepts/how-kv-works/
- Cloudflare KV — List keys: https://developers.cloudflare.com/kv/api/list-keys/
