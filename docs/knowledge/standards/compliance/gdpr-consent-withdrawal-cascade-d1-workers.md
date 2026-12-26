# GDPR Consent Withdrawal Cascade — D1 + Workers

Date: 2026-08-23 / Author: example.com / Status: production

## Status correction

Corrected on 2026-12-26 against Regulation (EU) 2016/679 (GDPR) Articles 4(1), 5(1)(e), 5(2), 7(1), 7(3), 12(2)–(4), 17, 19, 28(3)(f)–(g), 28(10) and 32, Recital 26, and Cloudflare D1, Workers, Queues, Durable Objects and KV documentation.

Earlier revisions quoted Article 7(3) as requiring processing to stop "without delay", treated replacing an analytics `user_id` with a random value as removing GDPR obligations, inserted into a `consent_audit` table that was never created, relied on a stale KV cache without an invalidation path, used placeholder D1 IDs, processor URLs, bearer tokens and test user IDs, acknowledged queue messages after `Promise.allSettled` without checking failures, and claimed D1 does not support savepoints without documenting batch transaction semantics. Corrected positions:

- **Withdrawal itself (§ 7(3))**: the data subject may withdraw consent at any time; withdrawal must be as easy as giving consent; before giving consent the data subject must be informed of the right to withdraw; withdrawal does not affect the lawfulness of processing carried out before withdrawal. The provision does not set a fixed "without delay" deadline for every internal operation, but processing for the withdrawn purpose must stop promptly. Where the withdrawal also asks for erasure or objecting under Articles 17 or 21, the Article 12(3) one-month response clock, Article 12(4) failure-to-act reasons and the applicable grounds apply.
- **Withdrawal is not automatically erasure**: withdrawing consent removes the Article 6(1)(a) basis for the withdrawn purpose. The controller must assess whether another Article 6 basis exists for data already collected. If no other basis applies, Article 17(1)(b) makes the data eligible for erasure unless an Article 17(3) exception applies. Pseudonymized data remain personal data where attribution is possible with additional information (Article 4(1), Recital 26); replacing identifiers with linkable tokens is not erasure or anonymization. Aggregate only where the result is genuinely anonymous, otherwise delete the rows.
- **KV caching is eventually consistent**: Cloudflare KV changes usually become visible at the writing location but are not guaranteed to be visible immediately anywhere, and other locations may take up to 60 seconds or more to see a change. Never treat KV deletion as proof that a withdrawal has taken effect globally. D1 is authoritative for consent-basis gates; if KV is used as a cache, bind its entries to the policy version and keep the TTL short, or bypass KV for high-risk purposes.
- **D1 batch atomicity**: `db.batch()` runs the statements in order inside one SQLite transaction and commits them together; if a statement fails or D1 cannot commit, none of the changes take effect. D1 manages the transaction, so transaction control statements must not be included inside a batch. Rely on one atomic batch for consent state, events and outbox tasks, and make retries idempotent with deterministic IDs or `INSERT OR IGNORE`.
- **Durable tasks and retries**: a single Worker invocation with sequential awaits loses work on eviction or timeout. Write per-target pending tasks in the same batch as the withdrawal, then execute them through a Queue consumer and a per-subject Durable Object with alarms and retry backoff. Conditional status claims and unique idempotency keys prevent double deletion or duplicate processor notification.
- **Queue delivery**: Queues deliver messages at least once. Acknowledge a message only after the cascade has been accepted or completed for that message; on failure use `msg.retry()` with a delay, and cap attempts into a dead-letter state or Queue. Do not log or ack after an unchecked `Promise.allSettled`.
- **Processor notification (§ 28(3)(f)–(g), § 28(10), § 19)**: where processors or subprocessors hold data derived from the withdrawn consent, send the withdrawal or deletion instruction through each processor's documented contract channel, record acknowledgement and completion, and apply retries. A processor that determines its own purposes and means is a controller for that processing and the instruction does not override its independent legal duties. Erasure also requires notifying recipients under Article 19 unless impossible or disproportionate effort.
- **Minimal evidence**: Article 7(1) requires the controller to demonstrate consent and Article 5(1)(e) requires storage limitation. Keep the request ID, purpose, policy version, timestamps, task references and a minimal proof record; do not keep raw identifiers, IP addresses or full audit payloads indefinitely in an append-only table. Segment and schedule retention for consent evidence, and apply erasure to audit copies when the retention basis ends.
- **Code and links**: replaced the partial schema, uncreated `consent_audit`, placeholder bindings and unchecked notification loop with purpose, consent-record, append-only event, cascade-task, processor-binding and example derivative tables; TypeScript for the atomic withdrawal, D1-authoritative gate, task processor, Durable Object and Queue consumer; relative links to existing compliance cards; and official sources.

## Symptom / Use-case

A user clicks "Withdraw all consent" in a preference centre. The platform holds consent records in D1, analytics events and marketing segments in derivative tables, cached decisions in KV, and has notified two processors that receive marketing and analytics data. A naive handler updates the consent row and stops; analytics events keep feeding a dashboard, marketing segments remain, one processor never receives the withdrawal, and a Worker eviction loses the notification. A regulator asks how the controller ensured processing stopped for the withdrawn purpose, how receipt and completion were proven for each processor, and why a cached "granted" decision persisted after withdrawal. The platform needs an atomic state change plus durable per-target tasks, D1-authoritative enforcement and minimal evidence.

## Context

Key requirements in force on 26 December 2026:

- **Withdrawal (§ 7(3))**: at any time, as easy as giving consent, prior notice of the right to withdraw, no retroactive effect; withdrawn consent ends the Article 6(1)(a) basis for that purpose.
- **Other bases**: a controller may rely on another Article 6 basis for lawfully collected data only if that basis genuinely applies; consent withdrawal cannot be used to switch to a purpose that is incompatible or undocumented.
- **Erasure (§ 17)**: withdrawal falls under Article 17(1)(b) where no other basis applies; Article 17(3) exceptions are narrow and must be documented; Article 19 recipient notices apply.
- **Modalities (§ 12)**: facilitate rights (§ 12(2)); respond without undue delay and within one month with two-month extension notice for requests under Articles 15–22 (§ 12(3)); give reasons for refusal (§ 12(4)); free of charge except manifestly unfounded or excessive requests (§ 12(5)).
- **Processors (§ 28)**: assistance to the controller (§ 28(3)(f)); delete or return at end or on instruction (§ 28(3)(g)); subprocessor flow-down (§ 28(2), (4)); processor-as-controller for its own purposes (§ 28(10)).
- **Storage limitation and security (§ 5(1)(e), § 5(2), § 32)**: keep consent and withdrawal evidence only as long as needed; protect consent data; use D1 transactions and Durable Objects/Queues for durable fan-out.

## 1. Consent Purpose, Record, Event and Task Schema

```sql
-- migrations/0001_consent_withdrawal.sql
CREATE TABLE IF NOT EXISTS consent_purposes (
  purpose_id     TEXT PRIMARY KEY,
  label          TEXT NOT NULL,
  lawful_basis   TEXT NOT NULL CHECK (lawful_basis IN (
                   'consent', 'contract', 'legal_obligation',
                   'vital_interests', 'public_task', 'legitimate_interest'
                 )),
  policy_version TEXT NOT NULL,
  active         INTEGER NOT NULL DEFAULT 1 CHECK (active IN (0, 1)),
  created_at     INTEGER NOT NULL
);

CREATE TABLE IF NOT EXISTS consent_records (
  subject_ref    TEXT NOT NULL,
  purpose_id     TEXT NOT NULL,
  status         TEXT NOT NULL CHECK (status IN ('granted', 'withdrawn', 'expired')),
  policy_version TEXT NOT NULL,
  granted_at     INTEGER,
  withdrawn_at   INTEGER,
  updated_at     INTEGER NOT NULL,
  PRIMARY KEY (subject_ref, purpose_id)
);

CREATE TABLE IF NOT EXISTS consent_events (
  id             TEXT PRIMARY KEY,
  request_id     TEXT NOT NULL,
  subject_ref    TEXT NOT NULL,
  purpose_id     TEXT NOT NULL,
  action         TEXT NOT NULL CHECK (action IN ('grant', 'withdraw', 'expire', 'refresh')),
  policy_version TEXT NOT NULL,
  occurred_at    INTEGER NOT NULL,
  evidence_ref   TEXT
);
CREATE INDEX IF NOT EXISTS idx_consent_events_subject
  ON consent_events(subject_ref, purpose_id, occurred_at DESC);

CREATE TABLE IF NOT EXISTS consent_cascade_tasks (
  id              TEXT PRIMARY KEY,
  request_id      TEXT NOT NULL,
  subject_ref     TEXT NOT NULL,
  purpose_id      TEXT NOT NULL,
  target          TEXT NOT NULL CHECK (target IN (
                    'analytics_events', 'marketing_segments', 'processor'
                  )),
  target_ref      TEXT NOT NULL,
  action          TEXT NOT NULL CHECK (action IN ('delete', 'notify', 'suppress')),
  status          TEXT NOT NULL DEFAULT 'pending' CHECK (status IN (
                    'pending', 'running', 'done', 'failed', 'dead_letter'
                  )),
  attempts        INTEGER NOT NULL DEFAULT 0,
  next_attempt_at INTEGER NOT NULL,
  idempotency_key TEXT NOT NULL UNIQUE,
  started_at      INTEGER,
  completed_at    INTEGER,
  last_error      TEXT
);
CREATE INDEX IF NOT EXISTS idx_cascade_due
  ON consent_cascade_tasks(status, next_attempt_at);
CREATE INDEX IF NOT EXISTS idx_cascade_subject
  ON consent_cascade_tasks(subject_ref, status);

-- Example derivative tables that are commonly fed by consent-based purposes.
CREATE TABLE IF NOT EXISTS analytics_events (
  id          TEXT PRIMARY KEY,
  subject_ref TEXT NOT NULL,
  purpose_id  TEXT NOT NULL,
  event_name  TEXT NOT NULL,
  recorded_at INTEGER NOT NULL
);
CREATE INDEX IF NOT EXISTS idx_analytics_subject
  ON analytics_events(subject_ref, purpose_id);

CREATE TABLE IF NOT EXISTS marketing_segments (
  subject_ref TEXT NOT NULL,
  purpose_id  TEXT NOT NULL,
  segment     TEXT NOT NULL,
  created_at  INTEGER NOT NULL,
  PRIMARY KEY (subject_ref, purpose_id, segment)
);

CREATE TABLE IF NOT EXISTS consent_processors (
  processor_id  TEXT PRIMARY KEY,
  name          TEXT NOT NULL,
  endpoint_path TEXT NOT NULL,
  active        INTEGER NOT NULL DEFAULT 1 CHECK (active IN (0, 1))
);

CREATE TABLE IF NOT EXISTS consent_processor_bindings (
  processor_id       TEXT NOT NULL,
  purpose_id         TEXT NOT NULL,
  notification_action TEXT NOT NULL CHECK (notification_action IN ('withdraw', 'delete')),
  PRIMARY KEY (processor_id, purpose_id)
);
```

`subject_ref` is a server-issued pseudonymous identifier. Do not store raw email addresses or IP addresses in consent tables when a pseudonymous reference is sufficient; if an identifier is needed for account recovery, keep it encrypted and separated and apply the retention schedule.

## 2. Atomic Withdrawal and D1-Authoritative Gate

```typescript
// src/consent/withdraw.ts
export interface Env {
  DB: D1Database;
  CONSENT_QUEUE: Queue<{ requestId: string; subjectRef: string }>;
  CONSENT_CASCADE: DurableObjectNamespace;
  CONSENT_KV?: KVNamespace;
  PROCESSOR_API_BASE: string;
  PROCESSOR_TOKEN: string;
}

export interface WithdrawalResult {
  requestId: string;
  withdrawnPurposes: string[];
  taskCount: number;
}

const MAX_PURPOSES = 50;

export async function withdrawConsent(
  env: Env,
  subjectRef: string,
  requestedPurposes: string[],
  requestId: string,
  now = Date.now(),
): Promise<WithdrawalResult> {
  const purposes = [...new Set(requestedPurposes)].filter(Boolean);
  if (purposes.length === 0 || purposes.length > MAX_PURPOSES) {
    throw new Error('invalid purpose list');
  }

  // Route handlers must derive subjectRef from the authenticated session,
  // never from an untrusted request body.
  const placeholders = purposes.map(() => '?').join(',');
  const { results: purposeRows } = await env.DB.prepare(
    `SELECT purpose_id, policy_version
       FROM consent_purposes
      WHERE active = 1 AND lawful_basis = 'consent'
        AND purpose_id IN (${placeholders})`,
  ).bind(...purposes).all<{ purpose_id: string; policy_version: string }>();

  if (purposeRows.length !== purposes.length) {
    throw new Error('unknown or non-consent purpose');
  }

  const purposeVersions = new Map(purposeRows.map((p) => [p.purpose_id, p.policy_version]));
  const { results: processors } = await env.DB.prepare(
    `SELECT b.processor_id, b.purpose_id, b.notification_action
       FROM consent_processor_bindings b
       JOIN consent_processors p ON p.processor_id = b.processor_id
      JOIN consent_purposes c ON c.purpose_id = b.purpose_id
      WHERE p.active = 1 AND c.active = 1
        AND c.lawful_basis = 'consent'
        AND b.purpose_id IN (${placeholders})`,
  ).bind(...purposes).all<{
    processor_id: string;
    purpose_id: string;
    notification_action: 'withdraw' | 'delete';
  }>();

  const processorsByPurpose = new Map<string, typeof processors>();
  for (const binding of processors) {
    const list = processorsByPurpose.get(binding.purpose_id) ?? [];
    list.push(binding);
    processorsByPurpose.set(binding.purpose_id, list);
  }

  const statements: D1PreparedStatement[] = [];

  for (const purposeId of purposes) {
    const policyVersion = purposeVersions.get(purposeId)!;
    statements.push(
      env.DB.prepare(
        `UPDATE consent_records
            SET status = 'withdrawn',
                withdrawn_at = COALESCE(withdrawn_at, ?),
                updated_at = ?
          WHERE subject_ref = ? AND purpose_id = ?`,
      ).bind(now, now, subjectRef, purposeId),
      env.DB.prepare(
        `INSERT OR IGNORE INTO consent_events
           (id, request_id, subject_ref, purpose_id, action, policy_version, occurred_at, evidence_ref)
         VALUES (?, ?, ?, ?, 'withdraw', ?, ?, NULL)`,
      ).bind(
        `${requestId}:evt:${purposeId}`,
        requestId,
        subjectRef,
        purposeId,
        policyVersion,
        now,
      ),
    );

    // Example derivative targets; replace with the stores discovered in the data map.
    const storeTargets: Array<{ target: 'analytics_events' | 'marketing_segments'; action: 'delete' }> = [
      { target: 'analytics_events', action: 'delete' },
      { target: 'marketing_segments', action: 'delete' },
    ];
    for (const store of storeTargets) {
      const key = `${requestId}:${purposeId}:${store.target}`;
      statements.push(
        env.DB.prepare(
          `INSERT OR IGNORE INTO consent_cascade_tasks
             (id, request_id, subject_ref, purpose_id, target, target_ref, action,
              status, attempts, next_attempt_at, idempotency_key)
           VALUES (?, ?, ?, ?, ?, ?, ?, 'pending', 0, ?, ?)`,
        ).bind(
          key, requestId, subjectRef, purposeId, store.target, purposeId,
          store.action, now, key,
        ),
      );
    }

    for (const binding of processorsByPurpose.get(purposeId) ?? []) {
      const key = `${requestId}:${purposeId}:processor:${binding.processor_id}`;
      statements.push(
        env.DB.prepare(
          `INSERT OR IGNORE INTO consent_cascade_tasks
             (id, request_id, subject_ref, purpose_id, target, target_ref, action,
              status, attempts, next_attempt_at, idempotency_key)
           VALUES (?, ?, ?, ?, 'processor', ?, 'notify', 'pending', 0, ?, ?)`,
        ).bind(
          key, requestId, subjectRef, purposeId, binding.processor_id,
          now, key,
        ),
      );
    }
  }

  // D1 runs the batch in one SQLite transaction; all statements commit or none do.
  await env.DB.batch(statements);

  // Best-effort cache purge. KV is eventually consistent, so this is not a
  // security boundary; gates below read D1 as authoritative.
  if (env.CONSENT_KV) {
    await Promise.allSettled(
      purposes.map((purposeId) =>
        env.CONSENT_KV!.delete(`consent:${subjectRef}:${purposeId}`),
      ),
    );
  }

  // Durable task rows exist even if the enqueue call fails; the cron sweeper
  // below re-enqueues pending tasks.
  await env.CONSENT_QUEUE.send({ requestId, subjectRef });

  return {
    requestId,
    withdrawnPurposes: purposes,
    taskCount: statements.length,
  };
}

export async function isPurposeAllowed(
  env: Env,
  subjectRef: string,
  purposeId: string,
  policyVersion: string,
): Promise<{ allowed: boolean; basis?: string; reason?: string }> {
  const purpose = await env.DB.prepare(
    `SELECT lawful_basis, policy_version, active
       FROM consent_purposes WHERE purpose_id = ?`,
  ).bind(purposeId).first<{
    lawful_basis: string;
    policy_version: string;
    active: number;
  }>();

  if (!purpose || purpose.active !== 1) {
    return { allowed: false, reason: 'unknown-or-inactive-purpose' };
  }

  if (purpose.lawful_basis !== 'consent') {
    // The non-consent basis must be documented in the RoPA or LIA before this
    // purpose is enabled; the gate does not replace that legal assessment.
    return { allowed: true, basis: purpose.lawful_basis };
  }

  if (purpose.policy_version !== policyVersion) {
    return { allowed: false, reason: 'policy-version-outdated' };
  }

  const record = await env.DB.prepare(
    `SELECT status, policy_version
       FROM consent_records
      WHERE subject_ref = ? AND purpose_id = ?`,
  ).bind(subjectRef, purposeId).first<{ status: string; policy_version: string }>();

  if (!record || record.status !== 'granted') {
    return { allowed: false, reason: 'no-active-consent' };
  }
  if (record.policy_version !== policyVersion) {
    return { allowed: false, reason: 'policy-version-outdated' };
  }
  return { allowed: true, basis: 'consent' };
}
```

## 3. Durable Task Fan-Out, Durable Object and Queue Consumer

```typescript
// src/consent/cascade.ts
export const MAX_ATTEMPTS = 5;
const TASK_BATCH = 20;

interface CascadeTask {
  id: string;
  subject_ref: string;
  purpose_id: string;
  target: 'analytics_events' | 'marketing_segments' | 'processor';
  target_ref: string;
  action: 'delete' | 'notify' | 'suppress';
  attempts: number;
}

export async function processCascadeTasks(
  env: Env,
  subjectRef: string,
  now = Date.now(),
): Promise<{ completed: number; pending: number; deadLettered: number }> {
  const { results: tasks } = await env.DB.prepare(
    `SELECT id, subject_ref, purpose_id, target, target_ref, action, attempts
       FROM consent_cascade_tasks
      WHERE subject_ref = ?
        AND status IN ('pending', 'failed')
        AND next_attempt_at <= ?
      ORDER BY next_attempt_at ASC
      LIMIT ?`,
  ).bind(subjectRef, now, TASK_BATCH).all<CascadeTask>();

  let completed = 0;
  let deadLettered = 0;

  for (const task of tasks) {
    const claim = await env.DB.prepare(
      `UPDATE consent_cascade_tasks
          SET status = 'running', started_at = ?, attempts = attempts + 1
        WHERE id = ? AND status IN ('pending', 'failed')`,
    ).bind(now, task.id).run();
    if (!claim.meta.changes) continue;

    try {
      if (task.target === 'analytics_events' || task.target === 'marketing_segments') {
        if (task.action !== 'delete') {
          throw new Error('unsupported store action');
        }
        const table = task.target === 'analytics_events' ? 'analytics_events' : 'marketing_segments';
        await env.DB.prepare(
          `DELETE FROM ${table} WHERE subject_ref = ? AND purpose_id = ?`,
        ).bind(subjectRef, task.purpose_id).run();
      } else {
        await notifyProcessor(env, task, subjectRef);
      }

      await env.DB.prepare(
        `UPDATE consent_cascade_tasks
            SET status = 'done', completed_at = ?, last_error = NULL
          WHERE id = ?`,
      ).bind(Date.now(), task.id).run();
      completed += 1;
    } catch (error) {
      const message = error instanceof Error ? error.message : 'unknown error';
      const exhausted = task.attempts + 1 >= MAX_ATTEMPTS;
      const delayMs = Math.min(60 * 60 * 1000, 60 * 1000 * 2 ** task.attempts);
      await env.DB.prepare(
        `UPDATE consent_cascade_tasks
            SET status = ?,
                next_attempt_at = ?,
                last_error = ?
          WHERE id = ?`,
      ).bind(
        exhausted ? 'dead_letter' : 'failed',
        Date.now() + delayMs,
        message.slice(0, 300),
        task.id,
      ).run();
      if (exhausted) deadLettered += 1;
    }
  }

  const remaining = await env.DB.prepare(
    `SELECT COUNT(*) AS c
       FROM consent_cascade_tasks
      WHERE subject_ref = ? AND status IN ('pending', 'failed', 'running')`,
  ).bind(subjectRef).first<{ c: number }>();

  return { completed, pending: remaining?.c ?? 0, deadLettered };
}

async function notifyProcessor(
  env: Env,
  task: CascadeTask,
  subjectRef: string,
): Promise<void> {
  const processor = await env.DB.prepare(
    `SELECT endpoint_path FROM consent_processors
      WHERE processor_id = ? AND active = 1`,
  ).bind(task.target_ref).first<{ endpoint_path: string }>();

  if (!processor) throw new Error('unknown or inactive processor');

  const base = new URL(env.PROCESSOR_API_BASE);
  if (base.protocol !== 'https:') throw new Error('processor endpoint must use HTTPS');
  const endpoint = new URL(processor.endpoint_path, base);
  if (endpoint.origin !== base.origin) throw new Error('processor endpoint origin mismatch');

  const response = await fetch(endpoint.toString(), {
    method: 'POST',
    headers: {
      Authorization: `Bearer ${env.PROCESSOR_TOKEN}`,
      'Content-Type': 'application/json',
    },
    body: JSON.stringify({
      requestId: task.id,
      subjectRef,
      purposeId: task.purpose_id,
      action: task.action,
      idempotencyKey: task.id,
    }),
    signal: AbortSignal.timeout(10_000),
  });

  if (!response.ok) {
    throw new Error(`processor responded ${response.status}`);
  }
}

// Durable Object: serialises work for one subject and owns retry alarms.
export class ConsentCascadeDO implements DurableObject {
  constructor(private state: DurableObjectState, private env: Env) {}

  async fetch(request: Request): Promise<Response> {
    const url = new URL(request.url);
    if (url.hostname !== 'consent-cascade.internal' || url.pathname !== '/run') {
      return new Response('not found', { status: 404 });
    }
    const { subjectRef } = await request.json<{ requestId: string; subjectRef: string }>();
    const outcome = await processCascadeTasks(this.env, subjectRef);
    if (outcome.pending > 0) {
      await this.state.storage.put('pendingSubject', subjectRef);
      await this.state.storage.setAlarm(Date.now() + 60_000);
    }
    return Response.json(outcome);
  }

  async alarm(): Promise<void> {
    const subjectRef = await this.state.storage.get<string>('pendingSubject');
    if (!subjectRef) return;
    const outcome = await processCascadeTasks(this.env, subjectRef);
    if (outcome.pending > 0) {
      await this.state.storage.setAlarm(Date.now() + 120_000);
    } else {
      await this.state.storage.delete('pendingSubject');
    }
  }
}

// Worker entry point: Queue consumer and cron sweeper.
export default {
  async queue(
    batch: MessageBatch<{ requestId: string; subjectRef: string }>,
    env: Env,
  ): Promise<void> {
    for (const message of batch.messages) {
      try {
        const id = env.CONSENT_CASCADE.idFromName(message.body.subjectRef);
        const stub = env.CONSENT_CASCADE.get(id);
        const response = await stub.fetch('https://consent-cascade.internal/run', {
          method: 'POST',
          headers: { 'Content-Type': 'application/json' },
          body: JSON.stringify(message.body),
        });
        if (!response.ok) throw new Error(`cascade failed: ${response.status}`);
        message.ack();
      } catch {
        message.retry({ delaySeconds: 30 });
      }
    }
  },

  async scheduled(_event: ScheduledEvent, env: Env): Promise<void> {
    const { results } = await env.DB.prepare(
      `SELECT DISTINCT subject_ref
         FROM consent_cascade_tasks
        WHERE status IN ('pending', 'failed')
          AND next_attempt_at <= ?
        LIMIT 100`,
    ).bind(Date.now()).all<{ subject_ref: string }>();

    for (const row of results) {
      const id = env.CONSENT_CASCADE.idFromName(row.subject_ref);
      const stub = env.CONSENT_CASCADE.get(id);
      await stub.fetch('https://consent-cascade.internal/run', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ requestId: 'sweeper', subjectRef: row.subject_ref }),
      });
    }
  },
};
```

The Queue message contains only the request ID and pseudonymous `subjectRef`. The Durable Object name is scoped to the subject, so concurrent requests for one subject coordinate through one object. The conditional `UPDATE ... WHERE status IN ('pending', 'failed')` claim and the unique `idempotency_key` keep retries safe. A dead-lettered task must alert the privacy team; never silently drop processor notifications.

## Anti-patterns

- Relying on a KV cache as the authoritative consent decision. KV is eventually consistent and deletion is not immediately visible everywhere; read D1 or a serialised per-subject Durable Object state for consent-basis gates.
- Pseudonymizing analytics rows with a fresh token and calling the result anonymous. The derivation, timestamps and device signals may still link to the person; use deletion or a documented anonymization assessment.
- Creating cascade tasks outside the same D1 batch as the consent withdrawal. A crash between writes leaves consent withdrawn while derivative processing continues, or tasks exist without a withdrawn record.
- Returning success before the batch commits, or sending the Queue message and then acknowledging the client while ignoring a failed batch.
- Marking a processor notification done because `Promise.allSettled` resolved. Inspect each response, record failures and retry.
- Logging the raw `subjectRef`, processor payload, bearer token or removed analytics rows in observability output.
- Keeping an indefinite append-only audit trail with raw identifiers. Keep minimal proof subject to Article 5(1)(e) and separate retention.

## Gotchas

- `db.batch()` is transactional, but a transaction rollback does not roll back an already sent Queue message or external processor call. Put the outbox rows in the batch and only enqueue or call after commit; tasks are retried until acknowledged.
- `UPDATE ... WHERE status IN ('pending', 'failed')` can legitimately change zero rows if another worker claimed the task; check `meta.changes` and skip.
- Cloudflare Queues are at-least-once, and Durable Object alarms can run more than once; use idempotency keys at the processor and make D1 deletes idempotent.
- Article 7(3) makes withdrawal as easy as granting consent; a settings screen that requires a support ticket or finds hidden menus is a compliance defect even if the backend cascade is correct.
- Withdrawal does not by itself require deleting records needed for another valid basis, tax, or legal claims, but the controller must identify and document that basis and stop the withdrawn purpose. Do not retain everything under a vague "audit" label.
- Check `consent_records` rows with missing `granted_at` or status changes arriving out of order; use event timestamps and reject stale events from offline clients.
- A processor that is a controller for its own purposes (Article 28(10)) may not accept a deletion instruction for data it holds for itself; record the response and assess the separate Article 17/19 analysis.

## Verification

```sql
-- 1. Confirm consent state and withdrawal events for consent-based purposes.
SELECT r.subject_ref, r.purpose_id, r.status, r.withdrawn_at,
       e.action, e.policy_version, e.occurred_at
  FROM consent_records r
  JOIN consent_events e
    ON e.subject_ref = r.subject_ref AND e.purpose_id = r.purpose_id
  JOIN consent_purposes p ON p.purpose_id = r.purpose_id
 WHERE p.lawful_basis = 'consent'
   AND r.status = 'withdrawn'
   AND e.action = 'withdraw'
 ORDER BY e.occurred_at DESC
 LIMIT 20;

-- 2. List unfinished cascade tasks, including overdue retries.
SELECT id, target, target_ref, action, status, attempts, next_attempt_at, last_error
  FROM consent_cascade_tasks
 WHERE status IN ('pending', 'running', 'failed', 'dead_letter')
 ORDER BY next_attempt_at ASC;

-- 3. Confirm no derivative rows remain for withdrawn consent purposes.
SELECT r.subject_ref, r.purpose_id,
       (SELECT COUNT(*) FROM analytics_events a
         WHERE a.subject_ref = r.subject_ref AND a.purpose_id = r.purpose_id) AS analytics_remaining,
       (SELECT COUNT(*) FROM marketing_segments m
         WHERE m.subject_ref = r.subject_ref AND m.purpose_id = r.purpose_id) AS segments_remaining
  FROM consent_records r
  JOIN consent_purposes p ON p.purpose_id = r.purpose_id
 WHERE p.lawful_basis = 'consent' AND r.status = 'withdrawn'
 ORDER BY r.withdrawn_at DESC
 LIMIT 20;

-- 4. Confirm each processor binding has a terminal notification task.
SELECT p.name, b.purpose_id, t.status, t.attempts, t.completed_at, t.last_error
  FROM consent_processor_bindings b
  JOIN consent_processors p ON p.processor_id = b.processor_id
  LEFT JOIN consent_cascade_tasks t
    ON t.target = 'processor'
   AND t.target_ref = b.processor_id
   AND t.purpose_id = b.purpose_id
 WHERE b.notification_action IN ('withdraw', 'delete')
 ORDER BY p.name, b.purpose_id;
```

For a specific investigation, join or filter on the pseudonymous subject reference in the request record rather than placing raw identifiers in shared query logs.

## Related

- [GDPR Consent Management](gdpr-consent-management.md)
- [GDPR Consent Management on Cloudflare Workers — TCF 2.0 at the Edge](gdpr-consent-management-cloudflare-workers.md)
- [GDPR Lawful Basis — Workers D1 Consent Event Log & Consent Gate Middleware](gdpr-lawful-basis-workers-d1-consent.md)
- [GDPR Right to Erasure — Cascade Deletion Pipeline Across D1 and R2](gdpr-right-to-erasure-d1-r2-pipeline.md)
- [GDPR Article 17 Right to Erasure](gdpr-article-17-erasure.md)
- [GDPR Data Retention Policy](gdpr-data-retention-policy.md)
- [Data Minimization — Workers D1 PII Redaction](data-minimization-workers-d1-pii-redaction.md)

## Sources

- Regulation (EU) 2016/679 (GDPR), official consolidated text: https://eur-lex.europa.eu/eli/reg/2016/679/oj
- EDPB Guidelines 05/2020 on consent under Regulation 2016/679: https://www.edpb.europa.eu/documents/guideline/guidelines-052020-on-consent-under-regulation-2016679_en
- EDPB Guidelines 01/2022 on data subject rights — right of access: https://www.edpb.europa.eu/documents/guideline/guidelines-012022-data-subject-rights-right-access_en
- Cloudflare D1 Database API (batch transactions): https://developers.cloudflare.com/d1/worker-api/d1-database/
- Cloudflare Workers KV — How KV works (consistency): https://developers.cloudflare.com/kv/concepts/how-kv-works/
- Cloudflare Queues documentation: https://developers.cloudflare.com/queues/
- Cloudflare Durable Objects documentation: https://developers.cloudflare.com/durable-objects/
