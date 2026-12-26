# GDPR Right to Erasure — Cascade Deletion Pipeline Across D1 and R2

**Project:** example project (example.com) — 21+ anonymous social platform
**Author:** example.com
**Scope:** EU/US users, GDPR Article 17, Cloudflare D1 + R2 deletion pipeline, mobile UX
**Last reviewed:** 2025-08

## Status correction

Corrected on 2026-12-26 against Regulation (EU) 2016/679 (GDPR) Articles 4(1), 5(1)(e), 5(2), 12(2)–(5), 17, 19, 28(3)(g) and 32, Recital 26, EDPB Guidelines 01/2022 on the right of access, EDPB Guidelines 01/2025 on Pseudonymisation (v1, adopted 16 January 2025), WP29 Opinion 05/2014 on Anonymisation Techniques (WP216), and Cloudflare D1, R2, KV, Cache, Queues, Logpush and Workers documentation.

Earlier revisions treated a private DMCA notice or a generic fraud investigation as an automatic Article 17(3) exemption, said replacing personal data with "irreversible pseudonyms" satisfies Article 17, cited non-existent EDPB Guidelines 05/2014 and 05/2018 on the right to erasure, called retaining `consent_audit` a legal obligation without qualification, stated a 30-day notice for legal-hold deferrals instead of the Article 12(3) one-month clock and Article 12(4) reasons, tied mobile account deletion to Article 7(3) withdrawal of consent, claimed KV cannot list prefixes, kept the raw `user_id` in an "append-only" audit table after erasure, left `erasure_requests` and other referenced tables without `CREATE TABLE` declarations, and covered only D1, R2, KV and CDN cache while omitting logs, backups, Durable Objects, Queues, third-party processors and local device data. Corrected positions:

- **Article 17 grounds and exceptions**: erasure applies on the Article 17(1)(a)–(f) grounds: no longer necessary; consent withdrawn and no other legal basis; objection upheld under Article 21(1); unlawful processing; compliance with a Union or Member State legal obligation; or data collected in connection with information society services offered directly to a child under Article 8(1). Where the controller made the data public, Article 17(2) requires reasonable steps, including technical measures, to inform other controllers. Article 17(3)(a)–(e) provides five narrow exceptions: freedom of expression and information; compliance with a legal obligation, public-interest task or official authority; public health under Article 9(2)(h)–(i); archiving, research or statistics under Article 89(1) where erasure would make the objective impossible or seriously impair it; and the establishment, exercise or defence of legal claims.
- **Legal holds are specific and time-bounded**: a private DMCA notice or an internal fraud investigation is not automatically an Article 17(3)(b) legal obligation. Retain only the specific data needed for an identified Union or Member State legal obligation, public-interest task or active legal claim, for the period required, separated from product data and inaccessible for unrelated purposes. Document the legal reference, scope, decision maker, review date and release condition; obtain legal advice where a US statute and EU law interact. A hold is not a blanket exemption for the whole account.
- **Anonymisation is not a synonym for pseudonyms**: pseudonymised data remain personal data where the subject can be attributed using additional information (Article 4(5), Recital 26). Replacing a user ID with a linkable token is not erasure and does not satisfy Article 17. Only data rendered anonymous under Recital 26 — assessed against all means reasonably likely to be used, including singling out, linkability and inference (WP216) — falls outside the GDPR. Keep only genuinely anonymous aggregates and document the assessment; do not describe pseudonymous rows as anonymised.
- **Proof of consent and evidence are not blanket "legal obligation" retention**: Article 7(1) requires the controller to demonstrate consent and Article 5(1)(e) requires storage limitation. Keep the minimal proof needed to demonstrate compliance (including a pseudonymous or request-scoped reference and timestamps) only as long as needed for accountability or an active legal claim; delete or anonymise the rest. Do not keep raw content, IP addresses or the full user profile under a consent-proof label.
- **One-month clock and refusal reasons**: act on the request without undue delay and at the latest within one calendar month of receipt; extend by up to two further months for complexity or number of requests, notifying the data subject within one month of receipt with the reasons. There is no 30-day legal-hold notice rule. If a request is refused or only partly fulfilled because of a legal hold or an Article 17(3) exception, respond without undue delay and within one month, giving the reasons and information about complaint and judicial remedy under Article 12(4). Children have no separate immediate deadline; Article 17(1)(f) adds a ground for information society services collected under Article 8(1) with the same clock.
- **Facilitation and identity verification (§ 12(2), § 12(6))**: make the deletion path easy to find and use; for account deletion in a mobile app, Article 17 and Article 12(2) are the relevant duties, not Article 7(3) (which concerns withdrawal of consent). Ask only for additional identity information reasonably necessary when there are doubts, re-authenticate to protect the account, and do not condition deletion on requesting a portability export; offer export separately where Article 20 applies and proceed with deletion regardless.
- **"Anonymous-first" is not automatically anonymous**: pseudonymous accounts, device tokens, push identifiers, media metadata, IP addresses and combinations of posts and timestamps can still identify a person. Assess identifiability under Recital 26 for the actual platform; the metadata description "anonymous" is not a legal conclusion.
- **Stores beyond D1 and R2**: erase across D1 tables, R2 live and raw objects, KV keys, Cache API and CDN cache, Durable Objects, Queues and dead-letter queues, Workers logs and Logpush destinations, analytics, search indexes, backups and D1 Time Travel, third-party processors and mobile local storage (keychain, SQLite/Core Data, cached media, push token). KV `list()` and R2 `list()` support prefix and cursor pagination; loop until the list is complete rather than assuming a single page. Check R2 object versions and incomplete multipart uploads where enabled, and configure bounded log/backup retention with restore-and-delete procedures because historical logs and snapshots cannot be edited in place like a D1 row.
- **Idempotent per-store tasks and evidence**: create a `erasure_requests` row and `erasure_store_tasks` rows in one D1 batch; process each task with a conditional claim, retry backoff and dead-letter state; use Queue/Durable Object or cron sweeps for durable fan-out; record per-store evidence and minimal audit events. Do not retain raw identifiers in the audit trail after erasure; the `erasure_evidence` table should hold request-scoped references, event types, timestamps and controlled evidence references, not the erased profile. The old `erasure_audit` table was never truly immutable in D1; use access controls, a controlled append-only store or versioned object storage if stronger integrity is required.
- **Code and links**: replaced missing tables, placeholder requests and incomplete stores with request, task, legal-hold, evidence and R2-index schemas; TypeScript for request intake with calendar-month deadlines, legal-hold scoping, idempotent task execution with paginated R2/KV deletion, cache purge, processor notification and manual-evidence completion; relative links; and official sources.

## Symptom / Use-case

A user requests account deletion. The platform deletes the D1 profile, clears post bodies with `[deleted]`, deletes obvious R2 objects and returns "completed". Weeks later, an old R2 object version, an R2 multipart upload, a KV session key, a Logpush export and a backup snapshot still contain the user's email or device token, a legal hold kept the entire account instead of the disputed records, and the internal audit table still stores the raw user ID as proof. The due date was calculated as 30 days instead of one calendar month, and a mobile deletion flow was labelled as Article 7(3). A supervisory authority asks for the request timeline, the scope of the legal hold, the recipients notified, the erasure evidence for every store, and the outcome of the backup restore process. The platform needs a precise legal basis for any retention, a durable per-store erasure pipeline and minimal evidence that does not itself recreate the personal data.

## Context

Key requirements in force on 26 December 2026:

- **Article 17(1)–(3)**: grounds, public-data steps and five exceptions; the controller bears the burden of justifying retention.
- **Article 12(2)–(5)**: facilitate rights; one-month deadline with two-month extension and notice within one month; refusal reasons and remedies; free of charge save manifestly unfounded or excessive requests; identity verification limited to what is necessary.
- **Article 19 and Article 28(3)(g)**: notify recipients of erasure unless impossible or disproportionate effort; processor must delete or return data at the end or on the controller's instruction.
- **Storage limitation and security**: Article 5(1)(e), 5(2) and 32; retention schedules for requests, evidence, holds and backups; access controls.
- **Pseudonymisation and anonymisation**: Article 4(5) and Recital 26; EDPB Guidelines 01/2025 on Pseudonymisation; WP216 anonymisation risks.
- **Cloudflare**: D1 batch transaction and Time Travel/backups; R2 object listing and deletion including versions and multipart uploads; KV prefix listing and eventual consistency; Cache purge; Queues at-least-once delivery; Logpush retention configured at the destination.

## 1. Erasure Request, Task, Hold, Evidence and R2 Index Schema

```sql
-- migrations/0001_erasure_pipeline.sql
CREATE TABLE IF NOT EXISTS erasure_requests (
  id                  TEXT PRIMARY KEY,
  subject_ref         TEXT NOT NULL,
  request_source      TEXT NOT NULL CHECK (request_source IN ('web', 'ios', 'android', 'api', 'admin')),
  received_at         INTEGER NOT NULL,
  due_at              INTEGER NOT NULL,
  extended_due_at     INTEGER,
  extension_notified_at INTEGER,
  response_sent_at    INTEGER,
  status              TEXT NOT NULL CHECK (status IN (
                        'received', 'processing', 'blocked', 'partial', 'completed', 'refused'
                      )),
  refusal_reason      TEXT,
  created_at          INTEGER NOT NULL,
  updated_at          INTEGER NOT NULL
);
CREATE INDEX IF NOT EXISTS idx_erasure_requests_due
  ON erasure_requests(status, due_at);
CREATE INDEX IF NOT EXISTS idx_erasure_requests_subject
  ON erasure_requests(subject_ref, received_at DESC);

CREATE TABLE IF NOT EXISTS erasure_store_tasks (
  id              TEXT PRIMARY KEY,
  request_id      TEXT NOT NULL REFERENCES erasure_requests(id),
  store           TEXT NOT NULL CHECK (store IN (
                    'd1', 'r2', 'kv', 'cache', 'processor', 'queue', 'durable_object', 'manual'
                  )),
  target_ref      TEXT NOT NULL,
  data_category   TEXT NOT NULL,
  action          TEXT NOT NULL CHECK (action IN ('delete', 'anonymise', 'purge', 'notify', 'verify')),
  status          TEXT NOT NULL DEFAULT 'pending' CHECK (status IN (
                    'pending', 'running', 'done', 'failed', 'dead_letter', 'blocked'
                  )),
  attempts        INTEGER NOT NULL DEFAULT 0,
  next_attempt_at INTEGER NOT NULL,
  idempotency_key TEXT NOT NULL UNIQUE,
  evidence_ref    TEXT,
  last_error      TEXT,
  started_at      INTEGER,
  completed_at    INTEGER
);
CREATE INDEX IF NOT EXISTS idx_erasure_tasks_due
  ON erasure_store_tasks(status, next_attempt_at);
CREATE INDEX IF NOT EXISTS idx_erasure_tasks_request
  ON erasure_store_tasks(request_id, status);

CREATE TABLE IF NOT EXISTS erasure_legal_holds (
  id                TEXT PRIMARY KEY,
  subject_ref       TEXT NOT NULL,
  request_id        TEXT REFERENCES erasure_requests(id),
  data_categories   TEXT NOT NULL,
  scope_description TEXT NOT NULL,
  legal_basis_ref   TEXT NOT NULL,
  authority         TEXT NOT NULL,
  started_at        INTEGER NOT NULL,
  review_at         INTEGER NOT NULL,
  ends_at           INTEGER,
  released_at       INTEGER,
  created_by        TEXT NOT NULL
);
CREATE INDEX IF NOT EXISTS idx_hold_subject
  ON erasure_legal_holds(subject_ref, released_at);

CREATE TABLE IF NOT EXISTS erasure_evidence (
  id            TEXT PRIMARY KEY,
  request_id    TEXT NOT NULL REFERENCES erasure_requests(id),
  event_type    TEXT NOT NULL CHECK (event_type IN (
                  'request_received', 'deadline_extended', 'response_sent',
                  'hold_applied', 'hold_released', 'task_completed',
                  'task_failed', 'manual_verified', 'refused'
                )),
  occurred_at   INTEGER NOT NULL,
  actor         TEXT NOT NULL,
  detail_ref    TEXT
);
CREATE INDEX IF NOT EXISTS idx_evidence_request
  ON erasure_evidence(request_id, occurred_at ASC);

CREATE TABLE IF NOT EXISTS erasure_r2_index (
  bucket             TEXT NOT NULL,
  object_key         TEXT NOT NULL,
  subject_ref        TEXT NOT NULL,
  uploaded_at        INTEGER NOT NULL,
  PRIMARY KEY (bucket, object_key)
);
CREATE INDEX IF NOT EXISTS idx_r2_index_subject
  ON erasure_r2_index(subject_ref, bucket);
```

`erasure_r2_index` is itself personal data while it links a subject to an object key. Delete the index rows for the objects once the R2 task is verified rather than keeping a permanent index of deleted content. R2 tasks encode `bucket:prefix` in `target_ref` (for example `live:uploads/`); the handler validates the bucket, paginates `bucket.list()` with the cursor, deletes returned keys in batches and then clears any index rows for that subject. Legal holds record `data_categories` as a JSON array of category names (for example `["billing","dmca"]`); the task's `data_category` is compared with the hold categories so a hold blocks only the covered data, not the whole request.

## 2. Request Intake, Calendar Deadlines and Legal Holds

```typescript
// src/erasure/requests.ts
export interface Env {
  DB: D1Database;
  R2_LIVE: R2Bucket;
  R2_RAW: R2Bucket;
  CONSENT_KV: KVNamespace;
  ERASURE_QUEUE: Queue<{ requestId: string }>;
  PROCESSOR_API_BASE: string;
  PROCESSOR_TOKEN: string;
  CF_ZONE_ID: string;
  CF_API_TOKEN: string;
}

export type StoreTarget = {
  store: 'd1' | 'r2' | 'kv' | 'cache' | 'processor' | 'queue' | 'durable_object' | 'manual';
  targetRef: string;
  dataCategory: string;
  action: 'delete' | 'anonymise' | 'purge' | 'notify' | 'verify';
};

export function addMonths(epochSeconds: number, months: number): number {
  const date = new Date(epochSeconds * 1000);
  const day = date.getUTCDate();
  const targetMonth = date.getUTCMonth() + months;
  const firstOfTarget = new Date(Date.UTC(
    date.getUTCFullYear(),
    targetMonth,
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

export async function createErasureRequest(
  env: Env,
  subjectRef: string,
  requestSource: 'web' | 'ios' | 'android' | 'api' | 'admin',
  targets: StoreTarget[],
  now = Math.floor(Date.now() / 1000),
): Promise<{ requestId: string; dueAt: number }> {
  if (targets.length === 0) throw new Error('erasure request requires at least one store target');
  const requestId = crypto.randomUUID();
  const dueAt = addMonths(now, 1);
  const statements: D1PreparedStatement[] = [
    env.DB.prepare(
      `INSERT INTO erasure_requests
         (id, subject_ref, request_source, received_at, due_at, status, created_at, updated_at)
       VALUES (?, ?, ?, ?, ?, 'received', ?, ?)`,
    ).bind(requestId, subjectRef, requestSource, now, dueAt, now, now),
    env.DB.prepare(
      `INSERT INTO erasure_evidence
         (id, request_id, event_type, occurred_at, actor, detail_ref)
       VALUES (?, ?, 'request_received', ?, ?, ?)`,
    ).bind(crypto.randomUUID(), requestId, now, requestSource, null),
  ];

  for (const target of targets) {
    const key = `${requestId}:${target.store}:${target.targetRef}`;
    statements.push(
      env.DB.prepare(
        `INSERT INTO erasure_store_tasks
           (id, request_id, store, target_ref, data_category, action, status,
            attempts, next_attempt_at, idempotency_key)
         VALUES (?, ?, ?, ?, ?, ?, 'pending', 0, ?, ?)`,
      ).bind(
        key, requestId, target.store, target.targetRef, target.dataCategory,
        target.action, now, key,
      ),
    );
  }

  await env.DB.batch(statements);
  await env.ERASURE_QUEUE.send({ requestId });
  return { requestId, dueAt };
}

export async function extendDeadline(
  env: Env,
  requestId: string,
  reason: string,
  actor: string,
  now = Math.floor(Date.now() / 1000),
): Promise<{ extendedDueAt: number }> {
  const request = await env.DB.prepare(
    `SELECT received_at, extended_due_at FROM erasure_requests WHERE id = ?`,
  ).bind(requestId).first<{ received_at: number; extended_due_at: number | null }>();
  if (!request) throw new Error('request not found');
  if (request.extended_due_at) throw new Error('deadline already extended');
  // Article 12(3): extend by two further months and notify within one month of receipt.
  if (now > addMonths(request.received_at, 1)) {
    throw new Error('extension notice is late');
  }
  const extendedDueAt = addMonths(request.received_at, 3);
  await env.DB.batch([
    env.DB.prepare(
      `UPDATE erasure_requests
          SET extended_due_at = ?, extension_notified_at = ?, updated_at = ?
        WHERE id = ?`,
    ).bind(extendedDueAt, now, now, requestId),
    env.DB.prepare(
      `INSERT INTO erasure_evidence
         (id, request_id, event_type, occurred_at, actor, detail_ref)
       VALUES (?, ?, 'deadline_extended', ?, ?, ?)`,
    ).bind(crypto.randomUUID(), requestId, now, actor, reason.slice(0, 240)),
  ]);
  return { extendedDueAt };
}

export async function applyLegalHold(
  env: Env,
  input: {
    subjectRef: string;
    requestId?: string | null;
    dataCategories: string[];
    scopeDescription: string;
    legalBasisRef: string;
    authority: string;
    reviewAt: number;
    endsAt?: number | null;
    createdBy: string;
  },
  now = Math.floor(Date.now() / 1000),
): Promise<{ holdId: string }> {
  if (input.dataCategories.length === 0) throw new Error('hold requires data categories');
  if (!input.legalBasisRef.trim() || !input.scopeDescription.trim()) {
    throw new Error('hold requires specific legal basis and scope');
  }
  if (input.reviewAt <= now) throw new Error('reviewAt must be in the future');
  const holdId = crypto.randomUUID();
  await env.DB.prepare(
    `INSERT INTO erasure_legal_holds
       (id, subject_ref, request_id, data_categories, scope_description,
        legal_basis_ref, authority, started_at, review_at, ends_at, created_by)
     VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)`,
  ).bind(
    holdId,
    input.subjectRef,
    input.requestId ?? null,
    JSON.stringify(input.dataCategories),
    input.scopeDescription.trim(),
    input.legalBasisRef.trim(),
    input.authority.trim(),
    now,
    input.reviewAt,
    input.endsAt ?? null,
    input.createdBy.trim(),
  ).run();
  return { holdId };
}

export function categoryHeld(holds: Array<{ data_categories: string }>, category: string): boolean {
  return holds.some((hold) => {
    try {
      const categories = JSON.parse(hold.data_categories) as unknown;
      return Array.isArray(categories) && categories.includes(category);
    } catch {
      return true; // fail closed on malformed hold data
    }
  });
}

export async function releaseLegalHold(
  env: Env,
  holdId: string,
  actor: string,
  now = Math.floor(Date.now() / 1000),
): Promise<void> {
  const hold = await env.DB.prepare(
    `SELECT id, request_id, subject_ref FROM erasure_legal_holds
      WHERE id = ? AND released_at IS NULL`,
  ).bind(holdId).first<{ id: string; request_id: string | null; subject_ref: string }>();
  if (!hold) throw new Error('active hold not found');

  const statements: D1PreparedStatement[] = [
    env.DB.prepare(
      `UPDATE erasure_legal_holds SET released_at = ? WHERE id = ?`,
    ).bind(now, holdId),
    env.DB.prepare(
      `UPDATE erasure_store_tasks
          SET status = 'pending', next_attempt_at = ?
        WHERE status = 'blocked'
          AND request_id IN (
            SELECT id FROM erasure_requests WHERE subject_ref = ?
          )`,
    ).bind(now, hold.subject_ref),
  ];
  if (hold.request_id) {
    statements.push(
      env.DB.prepare(
        `INSERT INTO erasure_evidence
           (id, request_id, event_type, occurred_at, actor, detail_ref)
         VALUES (?, ?, 'hold_released', ?, ?, ?)`,
      ).bind(crypto.randomUUID(), hold.request_id, now, actor, holdId),
    );
  }
  await env.DB.batch(statements);
}
```

`applyLegalHold` does not itself decide whether the hold is lawful; it records a decision with a specific legal reference and review date. A hold with malformed `data_categories` fails closed and blocks the affected task rather than deleting potentially relevant data.

## 3. Paginated Store Deletion and Task Execution

```typescript
// src/erasure/execute.ts
import type { Env } from './requests';
import { categoryHeld } from './requests';

const MAX_ATTEMPTS = 5;
const TASK_BATCH = 20;

interface ErasureTask {
  id: string;
  request_id: string;
  store: 'd1' | 'r2' | 'kv' | 'cache' | 'processor' | 'queue' | 'durable_object' | 'manual';
  target_ref: string;
  data_category: string;
  action: 'delete' | 'anonymise' | 'purge' | 'notify' | 'verify';
  attempts: number;
}

const D1_DELETE_STATEMENTS: Record<string, string> = {
  profile: 'DELETE FROM user_profiles WHERE subject_ref = ?',
  posts: 'DELETE FROM posts WHERE subject_ref = ?',
  sessions: 'DELETE FROM sessions WHERE subject_ref = ?',
  push_tokens: 'DELETE FROM push_tokens WHERE subject_ref = ?',
  age_verify: 'DELETE FROM age_verify WHERE subject_ref = ?',
  analytics: 'DELETE FROM analytics_events WHERE subject_ref = ?',
  marketing: 'DELETE FROM marketing_segments WHERE subject_ref = ?',
};

export async function processErasureTasks(
  env: Env,
  requestId: string,
  now = Math.floor(Date.now() / 1000),
): Promise<{ completed: number; pending: number; deadLettered: number }> {
  const request = await env.DB.prepare(
    `SELECT subject_ref FROM erasure_requests WHERE id = ?`,
  ).bind(requestId).first<{ subject_ref: string }>();
  if (!request) throw new Error('request not found');
  const subjectRef = request.subject_ref;

  const { results: holds } = await env.DB.prepare(
    `SELECT data_categories FROM erasure_legal_holds
      WHERE subject_ref = ? AND released_at IS NULL
        AND (ends_at IS NULL OR ends_at > ?)`,
  ).bind(subjectRef, now).all<{ data_categories: string }>();

  const { results: tasks } = await env.DB.prepare(
    `SELECT id, request_id, store, target_ref, data_category, action, attempts
       FROM erasure_store_tasks
      WHERE request_id = ?
        AND store NOT IN ('manual', 'queue', 'durable_object')
        AND status IN ('pending', 'failed')
        AND next_attempt_at <= ?
      ORDER BY next_attempt_at ASC
      LIMIT ?`,
  ).bind(requestId, now, TASK_BATCH).all<ErasureTask>();

  let completed = 0;
  let deadLettered = 0;

  for (const task of tasks) {
    if (categoryHeld(holds, task.data_category)) {
      await env.DB.prepare(
        `UPDATE erasure_store_tasks SET status = 'blocked', last_error = 'active legal hold'
          WHERE id = ? AND status IN ('pending', 'failed')`,
      ).bind(task.id).run();
      continue;
    }

    const claim = await env.DB.prepare(
      `UPDATE erasure_store_tasks
          SET status = 'running', started_at = ?, attempts = attempts + 1
        WHERE id = ? AND status IN ('pending', 'failed')`,
    ).bind(now, task.id).run();
    if (!claim.meta.changes) continue;

    try {
      const evidenceRef = await executeTask(env, task, subjectRef);
      await env.DB.batch([
        env.DB.prepare(
          `UPDATE erasure_store_tasks
              SET status = 'done', completed_at = ?, evidence_ref = ?, last_error = NULL
            WHERE id = ?`,
        ).bind(now, evidenceRef, task.id),
        env.DB.prepare(
          `INSERT INTO erasure_evidence
             (id, request_id, event_type, occurred_at, actor, detail_ref)
           VALUES (?, ?, 'task_completed', ?, 'erasure-worker', ?)`,
        ).bind(crypto.randomUUID(), requestId, now, `${task.store}:${task.target_ref}`),
      ]);
      completed += 1;
    } catch (error) {
      const message = error instanceof Error ? error.message : 'unknown error';
      const exhausted = task.attempts + 1 >= MAX_ATTEMPTS;
      const delayMs = Math.min(60 * 60 * 1000, 60 * 1000 * 2 ** task.attempts);
      await env.DB.batch([
        env.DB.prepare(
          `UPDATE erasure_store_tasks
              SET status = ?, next_attempt_at = ?, last_error = ?
            WHERE id = ?`,
        ).bind(
          exhausted ? 'dead_letter' : 'failed',
          now + delayMs,
          message.slice(0, 300),
          task.id,
        ),
        env.DB.prepare(
          `INSERT INTO erasure_evidence
             (id, request_id, event_type, occurred_at, actor, detail_ref)
           VALUES (?, ?, 'task_failed', ?, 'erasure-worker', ?)`,
        ).bind(crypto.randomUUID(), requestId, now, `${task.store}:${task.target_ref}`),
      ]);
      if (exhausted) deadLettered += 1;
    }
  }

  const counts = await env.DB.prepare(
    `SELECT
       SUM(CASE WHEN status IN ('pending', 'failed', 'running') THEN 1 ELSE 0 END) AS active_tasks,
       SUM(CASE WHEN status = 'dead_letter' THEN 1 ELSE 0 END) AS dead_letter_tasks,
       SUM(CASE WHEN status = 'blocked' THEN 1 ELSE 0 END) AS blocked_tasks
     FROM erasure_store_tasks WHERE request_id = ?`,
  ).bind(requestId).first<{
    active_tasks: number | null;
    dead_letter_tasks: number | null;
    blocked_tasks: number | null;
  }>();

  const pending = counts?.active_tasks ?? 0;
  const dead = counts?.dead_letter_tasks ?? 0;
  const blocked = counts?.blocked_tasks ?? 0;
  const requestStatus = pending > 0 ? 'processing' : (dead > 0 || blocked > 0 ? 'partial' : 'completed');
  await env.DB.prepare(
    `UPDATE erasure_requests SET status = ?, updated_at = ? WHERE id = ?`,
  ).bind(requestStatus, now, requestId).run();

  return { completed, pending, deadLettered };
}

async function executeTask(env: Env, task: ErasureTask, subjectRef: string): Promise<string | null> {
  switch (task.store) {
    case 'd1': {
      const sql = D1_DELETE_STATEMENTS[task.target_ref];
      if (!sql) throw new Error('unknown D1 target');
      await env.DB.prepare(sql).bind(subjectRef).run();
      return `d1:${task.target_ref}`;
    }
    case 'r2':
      return await eraseR2Prefix(env, task.target_ref, subjectRef);
    case 'kv':
      return await eraseKvPrefix(env, task.target_ref);
    case 'cache':
      return await purgeCache(env, task.target_ref);
    case 'processor':
      return await notifyProcessor(env, task.target_ref, task.id, subjectRef);
    default:
      throw new Error(`store ${task.store} requires manual verification`);
  }
}

async function eraseR2Prefix(env: Env, targetRef: string, subjectRef: string): Promise<string> {
  const separator = targetRef.indexOf(':');
  if (separator <= 0) throw new Error('R2 target_ref must be bucket:prefix');
  const bucketName = targetRef.slice(0, separator);
  const prefix = targetRef.slice(separator + 1);
  if (!prefix) throw new Error('R2 erasure requires a non-empty key prefix');

  let bucket: R2Bucket;
  if (bucketName === 'raw') {
    bucket = env.R2_RAW;
  } else if (bucketName === 'live') {
    bucket = env.R2_LIVE;
  } else {
    throw new Error('unknown R2 bucket target');
  }

  // Paginate R2 list results; do not assume the first page contains every object.
  let deleted = 0;
  let cursor: string | undefined;
  for (;;) {
    const page = await bucket.list({ prefix, cursor, limit: 1000 });
    if (page.objects.length > 0) {
      const keys = page.objects.map((object) => object.key);
      await bucket.delete(keys);
      deleted += keys.length;
    }
    if (!page.truncated) break;
    cursor = page.cursor;
  }

  // Also remove any indexed objects outside the prefix and the index rows.
  const { results } = await env.DB.prepare(
    `SELECT bucket, object_key FROM erasure_r2_index
      WHERE bucket = ? AND subject_ref = ?`,
  ).bind(bucketName, subjectRef).all<{ bucket: string; object_key: string }>();

  for (const row of results) {
    if (row.object_key.startsWith(prefix)) continue;
    await bucket.delete(row.object_key);
    deleted += 1;
  }
  for (const row of results) {
    await env.DB.prepare(
      `DELETE FROM erasure_r2_index WHERE bucket = ? AND object_key = ?`,
    ).bind(row.bucket, row.object_key).run();
  }
  return `r2:${bucketName}:deleted:${deleted}`;
}

async function eraseKvPrefix(env: Env, prefix: string): Promise<string> {
  let cursor: string | undefined;
  let deleted = 0;
  for (;;) {
    const page = await env.CONSENT_KV.list({ prefix, cursor, limit: 1000 });
    for (const key of page.keys) {
      await env.CONSENT_KV.delete(key.name);
      deleted += 1;
    }
    if (page.list_complete) break;
    cursor = page.cursor;
  }
  return `kv:deleted:${deleted}`;
}

async function purgeCache(env: Env, urlsJson: string): Promise<string> {
  let urls: unknown;
  try {
    urls = JSON.parse(urlsJson);
  } catch {
    throw new Error('cache target_ref must be a JSON array of URLs');
  }
  if (
    !Array.isArray(urls) ||
    urls.length === 0 ||
    !urls.every((url) => {
      if (typeof url !== 'string') return false;
      try {
        return new URL(url).protocol === 'https:';
      } catch {
        return false;
      }
    })
  ) {
    throw new Error('invalid cache URL list');
  }
  const response = await fetch(
    `https://api.cloudflare.com/client/v4/zones/${env.CF_ZONE_ID}/purge_cache`,
    {
      method: 'POST',
      headers: {
        Authorization: `Bearer ${env.CF_API_TOKEN}`,
        'Content-Type': 'application/json',
      },
      body: JSON.stringify({ files: urls }),
      signal: AbortSignal.timeout(10_000),
    },
  );
  if (!response.ok) throw new Error(`cache purge failed: ${response.status}`);
  return `cache:purged:${urls.length}`;
}

async function notifyProcessor(
  env: Env,
  processorId: string,
  idempotencyKey: string,
  subjectRef: string,
): Promise<string> {
  const base = new URL(env.PROCESSOR_API_BASE);
  if (base.protocol !== 'https:') throw new Error('processor endpoint must use HTTPS');
  const endpoint = new URL(`/gdpr/erasure/${encodeURIComponent(processorId)}`, base);
  const response = await fetch(endpoint.toString(), {
    method: 'POST',
    headers: {
      Authorization: `Bearer ${env.PROCESSOR_TOKEN}`,
      'Content-Type': 'application/json',
    },
    body: JSON.stringify({ subjectRef, idempotencyKey }),
    signal: AbortSignal.timeout(10_000),
  });
  if (!response.ok) throw new Error(`processor erasure failed: ${response.status}`);
  return `processor:${processorId}`;
}

export async function completeManualTask(
  env: Env,
  taskId: string,
  evidenceRef: string,
  actor: string,
  now = Math.floor(Date.now() / 1000),
): Promise<void> {
  if (!evidenceRef.trim() || !actor.trim()) throw new Error('evidence and actor are required');
  const task = await env.DB.prepare(
    `SELECT request_id, store, status FROM erasure_store_tasks WHERE id = ?`,
  ).bind(taskId).first<{ request_id: string; store: string; status: string }>();
  if (!task) throw new Error('task not found');
  if (!['manual', 'queue', 'durable_object'].includes(task.store)) {
    throw new Error('task does not require manual verification');
  }
  if (!['pending', 'failed', 'running'].includes(task.status)) throw new Error('task is not open');

  await env.DB.batch([
    env.DB.prepare(
      `UPDATE erasure_store_tasks
          SET status = 'done', evidence_ref = ?, completed_at = ?, last_error = NULL
        WHERE id = ?`,
    ).bind(evidenceRef.trim(), now, taskId),
    env.DB.prepare(
      `INSERT INTO erasure_evidence
         (id, request_id, event_type, occurred_at, actor, detail_ref)
       VALUES (?, ?, 'manual_verified', ?, ?, ?)`,
    ).bind(crypto.randomUUID(), task.request_id, now, actor.trim(), evidenceRef.trim()),
    env.DB.prepare(
      `UPDATE erasure_requests
          SET status = CASE
                WHEN EXISTS (
                  SELECT 1 FROM erasure_store_tasks t
                   WHERE t.request_id = erasure_requests.id
                     AND t.status NOT IN ('done', 'blocked')
                ) THEN 'processing'
                WHEN EXISTS (
                  SELECT 1 FROM erasure_store_tasks t
                   WHERE t.request_id = erasure_requests.id AND t.status = 'blocked'
                ) THEN 'partial'
                ELSE 'completed'
              END,
              updated_at = ?
        WHERE id = ?`,
    ).bind(now, task.request_id),
  ]);
}

// Worker entry point: Queue consumer and retry sweeper.
export default {
  async queue(
    batch: MessageBatch<{ requestId: string }>,
    env: Env,
  ): Promise<void> {
    for (const message of batch.messages) {
      try {
        const outcome = await processErasureTasks(env, message.body.requestId);
        if (outcome.pending > 0) {
          message.retry({ delaySeconds: 60 });
        } else {
          message.ack();
        }
      } catch {
        message.retry({ delaySeconds: 30 });
      }
    }
  },

  async scheduled(_event: ScheduledEvent, env: Env): Promise<void> {
    const { results } = await env.DB.prepare(
      `SELECT DISTINCT request_id FROM erasure_store_tasks
        WHERE status IN ('pending', 'failed') AND next_attempt_at <= ?
        LIMIT 100`,
    ).bind(Math.floor(Date.now() / 1000)).all<{ request_id: string }>();
    for (const row of results) {
      await env.ERASURE_QUEUE.send({ requestId: row.request_id });
    }
  },
} satisfies ExportedHandler<Env>;
```

Manual tasks cover stores that cannot be erased by this Worker alone: Logpush destination retention configuration, D1 Time Travel/backup restore-and-delete, queues or durable objects awaiting a replay, and third-party processors without an API. The operator must record the evidence reference after verifying the outcome; do not mark a manual task complete on the basis of a scheduled job that has not run.

## Anti-patterns

- Treating an internal fraud investigation, a suspended account or a private copyright complaint as an automatic Article 17(3) legal obligation or legal claim. Identify and document the specific legal basis, scope and duration.
- Retaining the whole account under a "legal hold" when only billing records or a specific disputed post are covered. Holds must be scoped and reviewed.
- Replacing personal data with a linkable pseudonym and calling it erasure. Pseudonymised rows remain personal data; only a documented Recital 26 anonymisation assessment removes them from scope.
- Keeping raw user IDs, emails or device tokens in an "immutable" audit table as proof of erasure. Keep request-scoped references and minimal evidence, and control its retention.
- Deleting only the first R2/KV list page. Loop until `list_complete` or cursor exhaustion, and account for R2 object versions and incomplete multipart uploads.
- Treating Cloudflare KV deletion as immediately consistent everywhere. KV is eventually consistent; verify the key is gone, do not use KV as the only copy of a deletion record, and design gates to tolerate propagation.
- Deleting a D1 row and stopping there. Check D1 Time Travel/backups, Logpush/log destinations, Queue messages, Durable Object storage, cache and processors.
- Sending the confirmation email to an address that was just erased by retaining the email solely for that purpose; use an in-app confirmation before deletion or a deliberately retained, minimised contact under a documented basis.
- Marking a request "completed" while any task is blocked, failed or dead-lettered. Status must reflect the real per-store outcome.

## Gotchas

- One calendar month is not 30 days. Use UTC month arithmetic with day clamping; an extension must be notified within one month of receipt and adds at most two further months, not an open-ended postponement.
- If a request is refused or partly unfulfilled because of a legal hold or Article 17(3) exception, send the reasons and the complaint/judicial remedy information within one month under Article 12(4); do not leave the data subject waiting for the hold to end.
- Never condition erasure on requesting a portability export. Offer export separately where Article 20 applies; proceed with erasure regardless.
- R2 `list()` supports cursor pagination and `bucket.delete()` accepts batches; respect the documented limits and check for versioned objects and multipart uploads separately. Deleting a key does not necessarily delete old versions if versioning is enabled.
- KV `list()` returns `list_complete` and a cursor; deletion is eventually consistent across locations. Keep a short-lived task record and verify absence before closing a high-risk erasure.
- Cache purge is asynchronous at the edge; URLs must belong to the configured zone. Do not log the API token; use a scoped token with cache purge permission only.
- A D1 backup or Time Travel restore can resurrect erased data. Record the erasure in the restore runbook and re-apply deletion after any restore before reopening the environment.
- If a processor is a controller for its own copy, the erasure instruction does not override its legal obligations; record the response, and consider Article 19 notice and a reasoned refusal to the data subject.
- Requests can arrive for anonymous or pseudonymous users; make sure the identity-verified request is linked to a pseudonymous subject reference that actually matches all store rows, without collecting more identity information than necessary.
- A later legal hold does not undo a completed erasure; if data was already erased, record that fact. Design holds before destructive processing when litigation is anticipated.

## Verification

```sql
-- 1. Open requests with statutory due dates and any extension.
SELECT id, request_source, status, received_at, due_at, extended_due_at,
       datetime(COALESCE(extended_due_at, due_at), 'unixepoch') AS effective_due_utc,
       CASE WHEN COALESCE(extended_due_at, due_at) <= unixepoch('now') THEN 'overdue' ELSE 'open' END AS deadline_state
  FROM erasure_requests
 WHERE status NOT IN ('completed', 'refused')
 ORDER BY COALESCE(extended_due_at, due_at) ASC;

-- 2. Unfinished, blocked or dead-lettered store tasks.
SELECT request_id, store, target_ref, data_category, status, attempts,
       next_attempt_at, last_error
  FROM erasure_store_tasks
 WHERE status IN ('pending', 'running', 'failed', 'blocked', 'dead_letter')
 ORDER BY next_attempt_at ASC;

-- 3. Active legal holds with review dates, including any passed review date.
SELECT subject_ref, data_categories, legal_basis_ref, authority,
       datetime(started_at, 'unixepoch') AS started_utc,
       datetime(review_at, 'unixepoch') AS review_utc,
       CASE WHEN review_at <= unixepoch('now') THEN 'review-overdue' ELSE 'active' END AS hold_state
  FROM erasure_legal_holds
 WHERE released_at IS NULL
 ORDER BY review_at ASC;

-- 4. Evidence completeness for requests marked completed.
SELECT r.id, r.status,
       (SELECT COUNT(*) FROM erasure_store_tasks t
         WHERE t.request_id = r.id AND t.status = 'done') AS done_tasks,
       (SELECT COUNT(*) FROM erasure_store_tasks t
         WHERE t.request_id = r.id AND t.status != 'done') AS open_tasks,
       (SELECT MAX(occurred_at) FROM erasure_evidence e
         WHERE e.request_id = r.id) AS last_evidence_at
  FROM erasure_requests r
 WHERE r.status IN ('completed', 'partial')
 ORDER BY r.updated_at DESC
 LIMIT 20;
```

## Related

- [GDPR Article 17 Right to Erasure](gdpr-article-17-erasure.md)
- [GDPR Article 17 Right to Erasure — Implementation Guide](gdpr-right-to-erasure-implementation.md)
- [GDPR Pseudonymization vs Anonymization — Technical Controls in Workers + D1](gdpr-pseudonymization-anonymization-workers-d1.md)
- [GDPR Data Retention Policy](gdpr-data-retention-policy.md)
- [GDPR Data Subject Rights API](gdpr-data-subject-rights-api.md)
- [Workers GDPR Data Deletion Pipeline](workers-gdpr-data-deletion-pipeline.md)
- [Workers GDPR Right to Erasure D1](workers-gdpr-right-to-erasure-d1.md)
- [Audit Log Mandatory](audit-log-mandatory.md)
- [Data Classification Policy](data-classification-policy.md)

## Sources

- Regulation (EU) 2016/679 (GDPR), official consolidated text: https://eur-lex.europa.eu/eli/reg/2016/679/oj
- EDPB Guidelines 01/2022 on data subject rights — right of access: https://www.edpb.europa.eu/documents/guideline/guidelines-012022-data-subject-rights-right-access_en
- EDPB Guidelines 01/2025 on Pseudonymisation (v1, 17 January 2025): https://www.edpb.europa.eu/documents/guidelines/guidelines-012025-on-pseudonymisation_en
- Article 29 Working Party Opinion 05/2014 on Anonymisation Techniques (WP216): https://ec.europa.eu/justice/article-29/documentation/opinion-recommendation/files/2014/wp216_en.pdf
- Cloudflare D1 documentation (including Time Travel and backups): https://developers.cloudflare.com/d1/
- Cloudflare R2 documentation: https://developers.cloudflare.com/r2/
- Cloudflare Workers KV — How KV works: https://developers.cloudflare.com/kv/concepts/how-kv-works/
- Cloudflare Cache documentation: https://developers.cloudflare.com/cache/
- Cloudflare Queues documentation: https://developers.cloudflare.com/queues/
- Cloudflare Logpush documentation: https://developers.cloudflare.com/logs/logpush/
