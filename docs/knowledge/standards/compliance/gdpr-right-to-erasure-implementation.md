# GDPR Article 17 Right to Erasure — Implementation Guide

**Date:** 2026-08-17
**Author:** the platform team
**Status:** published

## Status correction

Corrected on 2026-12-26 against Regulation (EU) 2016/679 (GDPR), in particular Articles 4(1), 5(1)(e), 5(2), 12(3)–(6), 17, 19, 28(3)(g) and 32, Recital 26, and Cloudflare Workers, D1, KV, R2, Durable Objects, Queues and Logpush documentation.

Earlier revisions said "without undue delay" is interpreted as 30 days by most EU supervisory authorities, treated anonymization as automatically satisfying Article 17 without defining irreversibility, kept a deterministic `@void.invalid` email address built from the internal ID and asserted the ID is no longer personal data, set a day-0 soft delete and a day-30 hard delete, required backups to age out within 30 days, claimed many DPAs require immediate erasure with no grace period for under-18 users, and listed third-party deletion endpoints as verified. Corrected positions:

- **Deadline (§ 12(3))**: the controller must act on the request without undue delay and in any event within one month of receipt; the period may be extended by two further months where necessary, taking into account the complexity and number of requests, and the controller must inform the data subject of the extension within one month of receipt with the reasons. There is no 30-day statutory interpretation. Failure to act requires notice within one month with reasons and information about complaint and judicial remedy (§ 12(4)); information and actions are free of charge except for manifestly unfounded or excessive requests (§ 12(5)); identity-verification requests are limited to necessary additional information (§ 12(6)).
- **Grounds and exceptions (§ 17(1), 17(2), 17(3))**: erasure applies on the Article 17(1)(a)–(f) grounds; where the controller made the data public it must take reasonable steps, including technical measures, to inform other controllers under § 17(2); processing may continue only to the extent necessary for the five Article 17(3)(a)–(e) exceptions (freedom of expression and information; legal obligation, public-interest task or official authority; public health under Article 9(2)(h)–(i); archiving, research or statistics under Article 89(1) where erasure would make the objective impossible or seriously impair it; legal claims).
- **Legal retention is specific**: retaining data under Article 17(3)(b) or a sector law (tax, AML, KYC) requires a specific Union or Member State legal obligation covering the data and period. "Legal hold" is not a general exemption; retain only the minimum required, segment it from product data, prohibit unrelated use, and record the legal reference.
- **Anonymization versus pseudonymization (§ 4(1), Recital 26)**: pseudonymized data remain personal data where attribution is possible using additional information. Only irreversible anonymization — taking into account all means reasonably likely to be used — falls outside the GDPR. Replacing an email with a deterministic `erased-` address containing the same internal ID is a linkable transformation, not anonymization; `.invalid` is reserved by RFC 2606 and cannot receive mail, but that does not make the account anonymous.
- **Preferred D1 erasure**: null or delete identifying fields (email, phone, display name, avatar URL, free-text identifiers), delete the account row where no lawful obligation requires keeping it, and avoid retaining a deterministic mapping from a retained surrogate ID to the identifiable person. If an internal surrogate key is necessary for referential integrity, assess identifiability under Recital 26 and remove or aggregate any lookup table or log line that maps the key back to the person.
- **Soft delete (grace period)**: if the product keeps an internal recoverability window, the data remains personal data and is still subject to access, security and erasure duties; the window must fit within the Article 12(3) response deadline (or a validly noticed extension). Do not schedule hard erasure at a fixed day 30 that can miss a one-month deadline in shorter months; derive the deadline with month arithmetic from receipt, and respond to the data subject on time.
- **Children**: the GDPR sets no separate "immediate erasure" deadline for users under 18. Article 17(1)(f) adds an erasure ground for data collected in connection with information society services under Article 8(1), and the same Article 12(3) clock applies. National law may add child-specific rules.
- **Backups and D1 Time Travel**: backups are in scope; there is no 30-day statutory backup window. Use a documented bounded backup/Time Travel retention with a restore-and-delete process, and re-apply erasure and retention after any restore so erased data is not resurrected. Document the backup/restore handling in the request evidence; do not claim data is immediately gone from immutable snapshots.
- **Cloudflare storage inventory**: erase across D1, KV, R2, Durable Objects, Queues and dead-letter queues, Cache API, Workers logs/Logpush, analytics and third-party processors. KV and R2 list operations paginate — loop until `list_complete` / cursor exhausted instead of deleting only the first page. R2 object versions and multipart uploads may need separate handling. Durable Object per-user state must be deleted or wiped; pending Queue messages carrying personal data must be purged or marked non-retryable.
- **Logpush and logs**: suppress or redact identifying fields (for example client IP, user ID headers and cookies) before ingestion where logs are not needed, and apply a bounded retention to log destinations. Do not assume a fixed 30-day log retention; set and document the destination policy.
- **Third-party processors (§ 28(3)(g), § 19)**: erasure instructions and recipient notifications must go to processors and recipients; use each processor's documented deletion/DSAR channel under the contract, record the request, acknowledgement and completion evidence. Avoid hard-coding vendor endpoints in code; they change and differ by plan/API version. Article 19 requires communicating erasure to each recipient unless impossible or disproportionate effort, and informing the data subject about recipients on request.
- **Async execution**: fan-out erasure across stores through Queues or Durable Object alarms with idempotent per-store tasks, retries, dead-letter handling and evidence; a synchronous request handler that deletes only D1 is fragile and can time out. Record a per-store task for every store, including backup and third-party tasks.
- **Audit evidence**: keep only the minimal proof of the request and erasure (request ID, ground, timestamps, per-store completion references, legal-retention justification); do not keep the full erased record as a "tombstone". Retention of the evidence itself is subject to Article 5(1)(e).
- **Code and links**: replaced the partial data-store sketch, unverified vendor table and bare references with a D1 request/store-task/third-party-notice/evidence schema, TypeScript deadline, D1 profile erasure, paginated KV/R2 deletion helpers, relative links to existing compliance cards and official sources.

## Symptom / Use-case

A user requests erasure after closing their account. The handler deletes the D1 `users` row but leaves the email in KV session keys, R2 exports, Logpush events, queued emails and a processor's contact list. A second team "soft deletes" at day 0 and hard deletes at day 30, missing February deadlines, while the retained row still holds a deterministic `erased-` address built from the internal ID. A regulator asks how the controller verified erasure across every store and whether backup copies are still identifiable. The team needs an accurate one-month clock, a store inventory with per-store tasks, paginated deletion, processor notifications, backup handling and minimal evidence.

## Context

Key requirements in force on 26 December 2026:

- **Instrument**: GDPR Articles 4(1), 5(1)(e), 5(2), 12(3)–(6), 17, 19, 28(3)(g) and 32; Recital 26; Cloudflare Workers, D1, KV, R2, Durable Objects, Queues and Logpush documentation.
- **Deadline**: one month from receipt; two further months maximum with notice within one month of receipt and reasons; no fixed 30-day rule; children have no separate immediate deadline.
- **Grounds and exceptions**: Article 17(1)(a)–(f) grounds; § 17(2) public-data steps; § 17(3)(a)–(e) narrow exceptions; specific legal obligation required for retention.
- **Anonymization**: irreversible only under Recital 26; pseudonymized and deterministic identifiers remain personal data.
- **Stores**: D1, KV, R2, Durable Objects, Queues/DLQ, Cache, Logpush/logs, backups/Time Travel, analytics and processors; paginate list operations; erase or anonymize every copy.
- **Evidence**: request, ground, deadlines, per-store task completion, recipient notices, backup handling, legal-retention reference.

---

## 1. Request Intake, Deadline and Grounds

```typescript
// src/gdpr/right-to-erasure.ts
export type ErasureGround =
  | 'no_longer_necessary'
  | 'consent_withdrawn'
  | 'objection_no_override'
  | 'unlawful_processing'
  | 'legal_obligation'
  | 'child_information_service';

export function addUtcMonths(iso: string, months: number): string {
  const date = new Date(iso);
  date.setUTCMonth(date.getUTCMonth() + months);
  return date.toISOString();
}

export function responseDueOn(receivedAt: string, extended = false): string {
  return addUtcMonths(receivedAt, extended ? 3 : 1);
}

export function extensionNoticeDueOn(receivedAt: string): string {
  return addUtcMonths(receivedAt, 1);
}

export interface ErasureRequestInput {
  subjectKey: string;
  receivedAt: string;
  ground: ErasureGround;
}

export async function createErasureRequest(
  input: ErasureRequestInput,
  db: D1Database,
): Promise<{ id: string; dueOn: string }> {
  if (!input.subjectKey.trim()) throw new Error('subjectKey is required');
  const id = crypto.randomUUID();
  const dueOn = responseDueOn(input.receivedAt, false);
  await db.batch([
    db.prepare(`
      INSERT INTO gdpr_rte_request
        (id, subject_key, received_at, ground, due_on, status)
      VALUES (?1, ?2, ?3, ?4, ?5, 'received')
    `).bind(id, input.subjectKey.trim(), input.receivedAt, input.ground, dueOn),
    db.prepare(`
      INSERT INTO gdpr_rte_evidence (id, request_id, event_type, detail)
      VALUES (?1, ?2, 'request_received', ?3)
    `).bind(crypto.randomUUID(), id, `${input.ground} received at ${input.receivedAt}`),
  ]);
  return { id, dueOn };
}

export interface ExtensionInput {
  requestId: string;
  notifiedAt: string;
  reason: string;
}

export async function extendErasureDeadline(input: ExtensionInput, db: D1Database): Promise<string> {
  const { results } = await db.prepare(`
    SELECT received_at FROM gdpr_rte_request WHERE id = ?1
  `).bind(input.requestId).all<{ received_at: string }>();
  if (results.length === 0) throw new Error('Erasure request not found');
  if (input.reason.trim().length < 10) throw new Error('Record the reasons for the extension');
  const receivedAt = results[0].received_at;
  if (new Date(input.notifiedAt) > new Date(extensionNoticeDueOn(receivedAt))) {
    throw new Error('Extension notice must be sent within one month of receipt');
  }
  const dueOn = responseDueOn(receivedAt, true);
  await db.batch([
    db.prepare(`
      UPDATE gdpr_rte_request
      SET extended = 1,
          extension_notified_at = ?1,
          extension_reason = ?2,
          due_on = ?3
      WHERE id = ?4
    `).bind(input.notifiedAt, input.reason.trim(), dueOn, input.requestId),
    db.prepare(`
      INSERT INTO gdpr_rte_evidence (id, request_id, event_type, detail)
      VALUES (?1, ?2, 'deadline_extended', ?3)
    `).bind(crypto.randomUUID(), input.requestId, input.reason.trim()),
  ]);
  return dueOn;
}
```

```sql
-- migrations/0001_gdpr_rte.sql
CREATE TABLE IF NOT EXISTS gdpr_rte_request (
  id TEXT PRIMARY KEY,
  subject_key TEXT NOT NULL,
  received_at TEXT NOT NULL,
  ground TEXT NOT NULL CHECK (
    ground IN ('no_longer_necessary', 'consent_withdrawn', 'objection_no_override', 'unlawful_processing', 'legal_obligation', 'child_information_service')
  ),
  extended INTEGER NOT NULL DEFAULT 0 CHECK (extended IN (0, 1)),
  extension_notified_at TEXT,
  extension_reason TEXT NOT NULL DEFAULT '',
  due_on TEXT NOT NULL,
  status TEXT NOT NULL DEFAULT 'received' CHECK (
    status IN ('received', 'in_progress', 'awaiting_third_party', 'completed', 'partially_refused', 'refused')
  ),
  refusal_basis TEXT NOT NULL DEFAULT '',
  completed_at TEXT
);

CREATE INDEX IF NOT EXISTS idx_gdpr_rte_request_due ON gdpr_rte_request(due_on);
CREATE INDEX IF NOT EXISTS idx_gdpr_rte_request_subject ON gdpr_rte_request(subject_key);
```

## 2. Store Inventory, D1 Erasure and Paginated KV/R2 Deletion

```typescript
// src/gdpr/erasure-stores.ts
export async function eraseProfileRow(db: D1Database, subjectKey: string): Promise<void> {
  await db.batch([
    db.prepare(`
      UPDATE user_profiles
      SET email = NULL,
          phone = NULL,
          display_name = NULL,
          erased_at = datetime('now')
      WHERE subject_key = ?1
    `).bind(subjectKey),
    db.prepare(`
      INSERT INTO gdpr_rte_evidence (id, request_id, event_type, detail)
      SELECT ?1, r.id, 'd1_profile_erased', 'Nullified PII columns on user_profiles'
      FROM gdpr_rte_request r
      WHERE r.subject_key = ?2
        AND r.status IN ('received', 'in_progress')
    `).bind(crypto.randomUUID(), subjectKey),
  ]);
}

export async function deleteKvByPrefix(kv: KVNamespace, prefix: string): Promise<number> {
  let cursor: string | undefined;
  let deleted = 0;
  do {
    const page = await kv.list({ prefix, cursor });
    for (const key of page.keys) {
      await kv.delete(key.name);
      deleted += 1;
    }
    cursor = page.list_complete ? undefined : page.cursor;
  } while (cursor);
  return deleted;
}

export async function deleteR2ByPrefix(bucket: R2Bucket, prefix: string): Promise<number> {
  let cursor: string | undefined;
  let deleted = 0;
  do {
    const page = await bucket.list({ prefix, cursor });
    if (page.objects.length > 0) {
      await bucket.delete(page.objects.map((object) => object.key));
      deleted += page.objects.length;
    }
    cursor = page.truncated ? page.cursor : undefined;
  } while (cursor);
  return deleted;
}

export interface StoreTaskInput {
  requestId: string;
  storeType: 'd1' | 'kv' | 'r2' | 'durable_object' | 'queue' | 'cache' | 'logpush' | 'backup' | 'third_party';
  storeRef: string;
  action: 'delete' | 'nullify' | 'anonymize' | 'retain_legal';
  evidenceRef?: string;
}

export async function recordStoreTask(input: StoreTaskInput, db: D1Database): Promise<string> {
  if (input.action === 'retain_legal' && !input.evidenceRef?.trim()) {
    throw new Error('Record the specific legal obligation for retained data');
  }
  const id = crypto.randomUUID();
  await db.prepare(`
    INSERT INTO gdpr_rte_store_task
      (id, request_id, store_type, store_ref, action, status, evidence_ref, completed_at)
    VALUES (?1, ?2, ?3, ?4, ?5, ?6, ?7, ?8)
  `).bind(
    id,
    input.requestId,
    input.storeType,
    input.storeRef.trim(),
    input.action,
    input.evidenceRef?.trim() ? 'done' : 'pending',
    input.evidenceRef?.trim() ?? '',
    input.evidenceRef?.trim() ? new Date().toISOString() : null,
  ).run();
  return id;
}

export interface StoreTaskCompletion {
  taskId: string;
  status: 'done' | 'failed' | 'not_applicable';
  evidenceRef: string;
}

export async function completeStoreTask(input: StoreTaskCompletion, db: D1Database): Promise<void> {
  if (input.status === 'done' && !input.evidenceRef.trim()) {
    throw new Error('Record evidence for a completed store task');
  }
  await db.prepare(`
    UPDATE gdpr_rte_store_task
    SET status = ?1,
        evidence_ref = ?2,
        completed_at = datetime('now')
    WHERE id = ?3
  `).bind(input.status, input.evidenceRef.trim(), input.taskId).run();
}
```

```sql
CREATE TABLE IF NOT EXISTS user_profiles (
  id TEXT PRIMARY KEY,
  subject_key TEXT NOT NULL UNIQUE,
  email TEXT,
  phone TEXT,
  display_name TEXT,
  erased_at TEXT
);

CREATE TABLE IF NOT EXISTS gdpr_rte_store_task (
  id TEXT PRIMARY KEY,
  request_id TEXT NOT NULL REFERENCES gdpr_rte_request(id),
  store_type TEXT NOT NULL CHECK (
    store_type IN ('d1', 'kv', 'r2', 'durable_object', 'queue', 'cache', 'logpush', 'backup', 'third_party')
  ),
  store_ref TEXT NOT NULL,
  action TEXT NOT NULL CHECK (action IN ('delete', 'nullify', 'anonymize', 'retain_legal')),
  status TEXT NOT NULL DEFAULT 'pending' CHECK (status IN ('pending', 'in_progress', 'done', 'failed', 'not_applicable')),
  evidence_ref TEXT NOT NULL DEFAULT '',
  completed_at TEXT
);

CREATE INDEX IF NOT EXISTS idx_gdpr_rte_store_task_request ON gdpr_rte_store_task(request_id);
CREATE INDEX IF NOT EXISTS idx_gdpr_rte_store_task_status ON gdpr_rte_store_task(status);
```

## 3. Third-Party Notices, Backups and Completion Evidence

```typescript
// src/gdpr/erasure-recipients.ts
export interface RecipientNoticeInput {
  requestId: string;
  processorName: string;
  channel: 'api' | 'email' | 'portal';
  notificationRef: string;
  notifiedAt: string;
}

export async function recordRecipientNotice(
  input: RecipientNoticeInput,
  db: D1Database,
): Promise<string> {
  if (!input.notificationRef.trim()) throw new Error('Record the notification reference');
  const id = crypto.randomUUID();
  await db.batch([
    db.prepare(`
      INSERT INTO gdpr_rte_third_party_notice
        (id, request_id, processor_name, channel, notification_ref, notified_at, status)
      VALUES (?1, ?2, ?3, ?4, ?5, ?6, 'sent')
    `).bind(
      id,
      input.requestId,
      input.processorName.trim(),
      input.channel,
      input.notificationRef.trim(),
      input.notifiedAt,
    ),
    db.prepare(`
      INSERT INTO gdpr_rte_evidence (id, request_id, event_type, detail)
      VALUES (?1, ?2, 'recipient_notified', ?3)
    `).bind(crypto.randomUUID(), input.requestId, `${input.processorName.trim()} via ${input.channel}`),
  ]);
  return id;
}

export async function acknowledgeRecipientNotice(
  noticeId: string,
  ackAt: string,
  evidenceRef: string,
  db: D1Database,
): Promise<void> {
  if (!evidenceRef.trim()) throw new Error('Record processor erasure evidence');
  await db.prepare(`
    UPDATE gdpr_rte_third_party_notice
    SET status = 'acknowledged', ack_at = ?1, evidence_ref = ?2
    WHERE id = ?3
  `).bind(ackAt, evidenceRef.trim(), noticeId).run();
}

export async function completeErasureRequest(
  requestId: string,
  completedAt: string,
  db: D1Database,
): Promise<void> {
  const { results } = await db.prepare(`
    SELECT COUNT(*) AS open_tasks
    FROM gdpr_rte_store_task
    WHERE request_id = ?1 AND status IN ('pending', 'in_progress', 'failed')
  `).bind(requestId).all<{ open_tasks: number }>();
  if ((results[0]?.open_tasks ?? 0) > 0) {
    throw new Error('Complete or mark remaining store tasks before closing the request');
  }
  const { results: notices } = await db.prepare(`
    SELECT COUNT(*) AS open_notices
    FROM gdpr_rte_third_party_notice
    WHERE request_id = ?1 AND status != 'acknowledged'
  `).bind(requestId).all<{ open_notices: number }>();
  if ((notices[0]?.open_notices ?? 0) > 0) {
    throw new Error('Await processor acknowledgements before closing the request');
  }

  await db.batch([
    db.prepare(`
      UPDATE gdpr_rte_request
      SET status = 'completed', completed_at = ?1
      WHERE id = ?2
    `).bind(completedAt, requestId),
    db.prepare(`
      INSERT INTO gdpr_rte_evidence (id, request_id, event_type, detail)
      VALUES (?1, ?2, 'completed', 'All store tasks and recipient notices closed')
    `).bind(crypto.randomUUID(), requestId),
  ]);
}

export interface BackupPlanInput {
  requestId: string;
  backupSystem: string;
  retentionDays: number;
  restoreDeleteProcess: string;
}

export async function recordBackupHandling(input: BackupPlanInput, db: D1Database): Promise<void> {
  if (input.restoreDeleteProcess.trim().length < 20 || input.retentionDays <= 0) {
    throw new Error('Document bounded backup retention and restore-and-delete handling');
  }
  await recordStoreTask(
    {
      requestId: input.requestId,
      storeType: 'backup',
      storeRef: input.backupSystem,
      action: 'delete',
      evidenceRef: `retention_days=${input.retentionDays}; ${input.restoreDeleteProcess.trim()}`,
    },
    db,
  );
}
```

```sql
CREATE TABLE IF NOT EXISTS gdpr_rte_third_party_notice (
  id TEXT PRIMARY KEY,
  request_id TEXT NOT NULL REFERENCES gdpr_rte_request(id),
  processor_name TEXT NOT NULL,
  channel TEXT NOT NULL CHECK (channel IN ('api', 'email', 'portal')),
  notification_ref TEXT NOT NULL,
  notified_at TEXT NOT NULL,
  status TEXT NOT NULL DEFAULT 'sent' CHECK (status IN ('sent', 'acknowledged', 'failed')),
  ack_at TEXT,
  evidence_ref TEXT NOT NULL DEFAULT ''
);

CREATE TABLE IF NOT EXISTS gdpr_rte_evidence (
  id TEXT PRIMARY KEY,
  request_id TEXT NOT NULL REFERENCES gdpr_rte_request(id),
  event_type TEXT NOT NULL,
  detail TEXT NOT NULL DEFAULT '',
  created_at TEXT NOT NULL DEFAULT (datetime('now'))
);

CREATE INDEX IF NOT EXISTS idx_gdpr_rte_third_party_request ON gdpr_rte_third_party_notice(request_id);
CREATE INDEX IF NOT EXISTS idx_gdpr_rte_evidence_request ON gdpr_rte_evidence(request_id);
```

## 4. Operating the Fan-Out and Retention Boundary

```typescript
// workers/erasure-task-consumer.ts
interface Env {
  ERASURE_DB: D1Database;
}

interface ErasureTaskMessage {
  requestId: string;
  storeType: string;
  storeRef: string;
  action: 'delete' | 'nullify' | 'anonymize' | 'retain_legal';
  idempotencyKey: string;
}

export default {
  async queue(batch: MessageBatch<ErasureTaskMessage>, env: Env): Promise<void> {
    for (const message of batch.messages) {
      const task = message.body;
      const existing = await env.ERASURE_DB.prepare(`
        SELECT status FROM gdpr_rte_store_task
        WHERE request_id = ?1 AND store_type = ?2 AND store_ref = ?3
        LIMIT 1
      `).bind(task.requestId, task.storeType, task.storeRef).all<{ status: string }>();

      if (existing.results[0]?.status === 'done') {
        message.ack();
        continue;
      }

      try {
        await env.ERASURE_DB.prepare(`
          INSERT INTO gdpr_rte_evidence (id, request_id, event_type, detail)
          VALUES (?1, ?2, 'store_task_dispatched', ?3)
        `).bind(crypto.randomUUID(), task.requestId, `${task.storeType}:${task.storeRef}`).run();
        message.ack();
      } catch (error) {
        message.retry();
      }
    }
  },
} satisfies ExportedHandler<Env>;
```

```sql
-- Requests where the subject still has PII in the illustrative D1 profile table
SELECT r.id, r.subject_key
FROM gdpr_rte_request r
JOIN user_profiles p ON p.subject_key = r.subject_key
WHERE r.status = 'completed'
  AND (p.email IS NOT NULL OR p.phone IS NOT NULL OR p.display_name IS NOT NULL);

-- Completed requests with a retained deterministic erased email pattern
SELECT p.subject_key, p.email
FROM user_profiles p
WHERE p.email LIKE 'erased-%@void.invalid';
```

## Anti-patterns

- Using a fixed day-0 soft delete and day-30 hard delete calendar instead of the Article 12(3) one-month clock with month arithmetic and noticed extensions; children have no separate immediate-erasure deadline.
- Replacing email with a deterministic `erased-` address tied to the internal ID and claiming the record is anonymous or outside the GDPR; pseudonymized or linkable data remain personal data.
- Deleting the D1 row only and ignoring KV keys, R2 objects, Durable Objects, queued messages, Cache, Logpush events, backups and processors.
- Listing only the first page of KV or R2 results and assuming everything was deleted.
- Retaining all data under a generic "AML/KYC/tax" label without a specific legal obligation, or failing to segment legally retained data from product data.
- Saying backups are exempt or must expire within a fixed 30 days; document bounded retention and restore-and-delete handling instead.
- Sending deletion signals with fire-and-forget fetches that vanish on Worker eviction, or closing the request before tasks and processor acknowledgements are recorded.
- Keeping the full erased record forever as a tombstone; retain only the minimal evidence needed under Article 5(1)(e).

## Gotchas

- Article 12(3) computes the deadline in months from receipt; use UTC month arithmetic, not 30-day arithmetic. An extension requires notice within one month of receipt with reasons and cannot exceed two further months.
- Article 17(3) exceptions are narrow: legal obligation or legal claims must be tied to a specific law or proceeding; public health, archiving and research exceptions require the stated conditions.
- Article 17(2) applies where the controller made the data public: take reasonable steps, including technical measures, to inform other controllers processing the data to erase links, copies or replications.
- Recital 26 identifiability considers all means reasonably likely to be used by the controller or another person; deleting the email column while keeping an email-derived hash plus a lookup table does not anonymize the data.
- KV `list` returns a cursor and `list_complete` flag; R2 `list` returns `truncated` and a cursor. Paginate both, and delete R2 object versions or incomplete multipart uploads where the bucket has versioning or multipart state.
- Durable Objects per-subject state and alarms may survive account deletion; clear storage and delete user-keyed objects or instances as part of the store inventory.
- Queues are at-least-once; make store tasks idempotent and purge or let dead-letter messages age out under a bounded retention. Do not leave personal data in DLQ forever.
- Cloudflare D1 Time Travel and backups are not an instant-delete mechanism; document bounded retention and a restore-and-delete process, and re-apply erasure after any restore so old data does not resurface.
- Cloudflare Logpush retention depends on the destination and configuration; suppress or redact identifying fields at the source and document the destination retention. Cloudflare's default log field set can include client IP and request metadata.
- Article 19 recipient notices and Article 28(3)(g) processor return/delete duties require evidence; record who was notified, when and how completion was confirmed.
- Identity verification must be proportionate to the harm of unauthorized erasure (Article 12(6)); an unauthenticated email link is weak for high-risk accounts.

## Verification

```sql
-- Open erasure requests past their due date
SELECT id, subject_key, received_at, due_on, status
FROM gdpr_rte_request
WHERE status NOT IN ('completed', 'refused', 'partially_refused')
  AND julianday(due_on) < julianday('now');

-- Extension notices sent after one month from receipt
SELECT id, subject_key, received_at, extension_notified_at
FROM gdpr_rte_request
WHERE extended = 1
  AND julianday(extension_notified_at) > julianday(received_at, '+1 month');

-- Requests completed while store tasks remain open or failed
SELECT r.id, t.store_type, t.store_ref, t.status
FROM gdpr_rte_request r
JOIN gdpr_rte_store_task t ON t.request_id = r.id
WHERE r.status = 'completed' AND t.status IN ('pending', 'in_progress', 'failed');

-- Completed requests with no backup or backup-handling task
SELECT r.id, r.subject_key
FROM gdpr_rte_request r
WHERE r.status = 'completed'
  AND NOT EXISTS (
    SELECT 1 FROM gdpr_rte_store_task t
    WHERE t.request_id = r.id AND t.store_type = 'backup'
  );

-- Store tasks marked done without evidence
SELECT id, request_id, store_type, store_ref
FROM gdpr_rte_store_task
WHERE status = 'done' AND trim(evidence_ref) = '';

-- Legal-retention tasks without a specific legal reference
SELECT id, request_id, store_ref, action
FROM gdpr_rte_store_task
WHERE action = 'retain_legal' AND trim(evidence_ref) = '';

-- Third-party notices not acknowledged
SELECT id, request_id, processor_name, notified_at, status
FROM gdpr_rte_third_party_notice
WHERE status != 'acknowledged';

-- Requests with no audit evidence beyond intake
SELECT r.id, r.subject_key
FROM gdpr_rte_request r
WHERE (SELECT COUNT(*) FROM gdpr_rte_evidence e WHERE e.request_id = r.id) < 2;

-- Completed requests whose subject still has D1 profile PII
SELECT r.id, r.subject_key
FROM gdpr_rte_request r
JOIN user_profiles p ON p.subject_key = r.subject_key
WHERE r.status = 'completed'
  AND (p.email IS NOT NULL OR p.phone IS NOT NULL OR p.display_name IS NOT NULL);
```

```bash
# List open erasure requests with their due dates
npx wrangler d1 execute ERASURE_DB --command \
  "SELECT id, subject_key, due_on, status FROM gdpr_rte_request WHERE status NOT IN ('completed','refused') ORDER BY due_on"
```

## Related

- [GDPR Article 17 Erasure](gdpr-article-17-erasure.md)
- [GDPR Data Retention Policy](gdpr-data-retention-policy.md)
- [GDPR Data Subject Rights API](gdpr-data-subject-rights-api.md)
- [GDPR Consent Withdrawal Cascade — D1 + Workers](gdpr-consent-withdrawal-cascade-d1-workers.md)
- [GDPR Pseudonymization vs Anonymization — Technical Controls in Workers + D1](gdpr-pseudonymization-anonymization-workers-d1.md)
- [GDPR Article 30 RoPA Automation](gdpr-article-30-ropa-automation.md)
- [Audit Log Mandatory](audit-log-mandatory.md)
- [Data Classification Policy](data-classification-policy.md)

## Sources

- Regulation (EU) 2016/679 (GDPR), official consolidated text: https://eur-lex.europa.eu/eli/reg/2016/679/oj
- RFC 2606, Reserved Top Level DNS Names (`.invalid`): https://www.rfc-editor.org/rfc/rfc2606
- Cloudflare Workers documentation: https://developers.cloudflare.com/workers/
- Cloudflare D1 documentation: https://developers.cloudflare.com/d1/
- Cloudflare KV documentation: https://developers.cloudflare.com/kv/
- Cloudflare R2 documentation: https://developers.cloudflare.com/r2/
- Cloudflare Durable Objects documentation: https://developers.cloudflare.com/durable-objects/
- Cloudflare Queues documentation: https://developers.cloudflare.com/queues/
- Cloudflare Logpush documentation: https://developers.cloudflare.com/logs/logpush/
