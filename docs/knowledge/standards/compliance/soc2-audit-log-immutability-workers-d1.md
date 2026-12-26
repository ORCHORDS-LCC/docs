# SOC 2 Audit Log Immutability — Cloudflare Workers + D1

Date: 2026-08-23 / Author: example.com / Status: production

## Status correction

Corrected on 2026-12-26 against the AICPA 2017 Trust Services Criteria (with revised points of focus 2022), 45 CFR Part 164 Subpart C where ePHI is involved, Cloudflare D1, R2, Durable Objects, Workers limits and Cloudflare Queues documentation.

Earlier revisions said a failing SOC 2 auditor finding under CC7.2 and CC9.1 requires append-only rows that application code cannot overwrite or delete, claimed the 2022 criteria update added an explicit logging-hardening expectation, used a missing `audit_log_seq` table, read the chain head outside a serialization boundary, treated R2 bucket locks as an Object Lock WORM guarantee that must be enabled at bucket creation, stored ISO text timestamps and returned whole rows from an unauthenticated evidence endpoint. Corrected positions:

- **SOC 2 is an attestation engagement, not a statute**: the AICPA 2017 Trust Services Criteria (with revised points of focus 2022) are criteria used in SOC 2 examinations. Criteria relevant to this card include CC6.1 logical access security, CC7.1 detection and monitoring procedures with change-detection mechanisms, CC7.2 monitoring system components for anomalies and analysing whether they are security events, CC7.3 evaluating security events, and CC7.4 incident response. CC7.2's points of focus mention logging of unusual system activities; no criterion uses the phrase append-only, hash chain, or WORM, and CC9.1 addresses risk mitigation for business disruptions rather than log immutability. Scope the controls and evidence with the auditor and the system description; do not present local controls as quoted criteria.
- **D1 triggers are available but are not a WORM boundary**: D1 supports SQLite `CREATE TRIGGER` statements, so `BEFORE UPDATE` and `BEFORE DELETE` abort triggers are a useful defense against accidental mutation. Anyone with schema or account access can drop a trigger or edit rows, and a D1 Workers binding does not document a read-only mode. Separate databases, least-privilege account administration, independently held anchors and review are required to support integrity assertions.
- **Hash chains need serialization and an independent anchor**: each row's `prev_hash` must be read and written under one serialized writer. A Durable Object's `blockConcurrencyWhile` serializes calls to one object (with a 30-second timeout and reset on an uncaught callback error); the card uses a dedicated object to read the prior hash from D1 and insert the next row with `RETURNING seq`. A chain stored only in the same D1 database can be recomputed by an administrator who can rewrite every row; record periodic anchors to a destination with different administrative control.
- **R2 is not an Object Lock WORM store**: R2 bucket locks prevent overwriting and deleting objects matching a prefix for a configured period or indefinitely, and rules can be added or removed through the dashboard, CLI or API. They are not S3 Object Lock compliance mode, they do not make objects immutable against the account that can remove the rule, and bucket lock rules can be removed before a bucket is emptied. Lifecycle rules can expire objects and bucket lock rules take precedence over lifecycle deletion. Archive copies to R2 as NDJSON with a deterministic key and record the anchor; treat bucket lock rules as a retention control, not an irreversible guarantee.
- **Timestamps and payload limits**: use Unix seconds in D1 and convert with `datetime(..., 'unixepoch')` only for display. D1 limits include 100 bound parameters per query, 100 KB per SQL statement, 30 seconds per query, 2 MB per row, a 50 MB query result limit effective 4 November 2026, and 10 GB paid or 500 MB free per database. R2 limits include 1,024-byte object keys, 8,192 bytes of object metadata and one concurrent write per second to the same key. Keep audit payloads bounded and redact secrets and unnecessary personal data.
- **Evidence access is itself controlled and recorded**: the prior evidence endpoint had no authentication and used `SELECT *` in the archive query. The rewrite requires a bearer token verified by SHA-256 comparison, uses explicit columns, validates the time range, records every export in `audit_evidence_exports`, and requires a recent successful chain verification before an export is treated as trusted evidence.
- **Code and evidence**: replaced the missing sequence table, in-memory chain pattern and unauthenticated handlers with `audit_events`, `audit_anchors`, `audit_verification_runs` and `audit_evidence_exports`, a Durable Object serialized append path, a paged chain verifier, an R2 anchor writer, an authorized evidence export and six Verification SQL queries.

## Symptom / Use-case

A SOC 2 readiness review finds that audit events in a D1 database can be edited or deleted by application code, that the hash chain is computed from a read that can race with another write, and that archived evidence depends on an R2 bucket setting treated as WORM storage. You need an honest integrity design:

- Append-only behavior that raises the cost of accidental or casual mutation, while documenting that D1 is not immutable storage.
- A serialized hash chain with a paged verifier and independent anchors.
- An out-of-band NDJSON archive with a recorded digest and retention rules that are described accurately.
- An authenticated evidence export that is itself recorded.

## Context

The AICPA 2017 Trust Services Criteria (revised points of focus 2022) CC7.1 through CC7.4 cover detection, monitoring, evaluation of security events and incident response. CC7.2 says the entity monitors system components and their operation for anomalies and analyses whether they represent security events; its points of focus include logging of unusual system activities. The criteria do not mandate a specific log schema, hash algorithm, append-only trigger or Merkle chain. SOC 2 is an examination against criteria selected for the engagement, and management designs controls that meet its commitments and system requirements. Where the same data includes ePHI, 45 CFR 164.312(b) separately requires mechanisms that record and examine activity and 164.312(c) requires protection against improper alteration or destruction.

Cloudflare D1 is SQLite-based. It supports `CREATE TRIGGER`, `RETURNING`, `batch()` and JSON functions, rejects transaction-control statements through bindings, and is mutable by any principal with sufficient account or schema access. Cloudflare R2 supports bucket lock rules and object lifecycle rules; neither is an Object Lock compliance mode. Cloudflare Queues provides at-least-once delivery and requires idempotent consumers; this card uses a Durable Object for serialized D1 writes instead of a queue for the chain head.

## 1. Schema — Append-Only Events, Anchors, Verification Runs and Evidence Exports

```sql
CREATE TABLE IF NOT EXISTS audit_events (
  seq         INTEGER PRIMARY KEY AUTOINCREMENT,
  event_id    TEXT    NOT NULL UNIQUE,
  occurred_at INTEGER NOT NULL,
  event_type  TEXT    NOT NULL CHECK (length(event_type) BETWEEN 1 AND 80),
  actor_ref   TEXT    NOT NULL,
  subject_ref TEXT,
  payload_json TEXT   NOT NULL DEFAULT '{}',
  prev_hash   TEXT    NOT NULL CHECK (length(prev_hash) = 64),
  own_hash    TEXT    NOT NULL UNIQUE CHECK (length(own_hash) = 64),
  CHECK (occurred_at > 0)
);

CREATE INDEX IF NOT EXISTS idx_audit_events_time
  ON audit_events (occurred_at, seq);

CREATE TRIGGER IF NOT EXISTS audit_events_no_update
BEFORE UPDATE ON audit_events
BEGIN
  SELECT RAISE(ABORT, 'audit_events is append-only');
END;

CREATE TRIGGER IF NOT EXISTS audit_events_no_delete
BEFORE DELETE ON audit_events
BEGIN
  SELECT RAISE(ABORT, 'audit_events is append-only');
END;

CREATE TABLE IF NOT EXISTS audit_anchors (
  anchor_id      TEXT    PRIMARY KEY,
  through_seq    INTEGER NOT NULL,
  chain_hash     TEXT    NOT NULL CHECK (length(chain_hash) = 64),
  anchor_target  TEXT    NOT NULL,
  anchor_sha256  TEXT    NOT NULL CHECK (length(anchor_sha256) = 64),
  recorded_at    INTEGER NOT NULL,
  CHECK (through_seq > 0),
  CHECK (recorded_at > 0)
);

CREATE TABLE IF NOT EXISTS audit_verification_runs (
  run_id       TEXT    PRIMARY KEY,
  started_at   INTEGER NOT NULL,
  finished_at  INTEGER,
  from_seq     INTEGER NOT NULL,
  through_seq  INTEGER NOT NULL,
  checked_rows INTEGER NOT NULL DEFAULT 0,
  result       TEXT    NOT NULL CHECK (result IN ('valid', 'broken', 'incomplete')),
  broken_seq   INTEGER,
  CHECK (checked_rows >= 0)
);

CREATE TABLE IF NOT EXISTS audit_evidence_exports (
  export_id    TEXT    PRIMARY KEY,
  requested_by TEXT    NOT NULL,
  from_time    INTEGER NOT NULL,
  to_time      INTEGER NOT NULL,
  row_count    INTEGER NOT NULL CHECK (row_count >= 0),
  chain_valid  INTEGER NOT NULL CHECK (chain_valid IN (0, 1)),
  exported_at  INTEGER NOT NULL,
  CHECK (to_time >= from_time)
);
```

## 2. TypeScript — Serialized Append, Paged Verification, R2 Anchors and Evidence Export

```typescript
import { DurableObject } from 'cloudflare:workers';

export interface Env {
  DB: D1Database;
  AUDIT_BUCKET: R2Bucket;
  AUDIT_CHAIN: DurableObjectNamespace<AuditChainDO>;
  AUDITOR_TOKEN_SHA256: string;
}

export interface AuditEventInput {
  eventId?: string;
  occurredAt?: number;
  eventType: string;
  actorRef: string;
  subjectRef?: string | null;
  payload?: Record<string, unknown>;
}

interface AuditRow {
  seq: number;
  event_id: string;
  occurred_at: number;
  event_type: string;
  actor_ref: string;
  subject_ref: string | null;
  payload_json: string;
  prev_hash: string;
  own_hash: string;
}

export interface VerificationResult {
  valid: boolean;
  brokenSeq?: number;
  checked: number;
  lastSeq: number;
  lastHash: string;
}

const GENESIS_HASH = '0'.repeat(64);
const EVENT_ID_PATTERN = /^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$/i;
const EVENT_TYPE_PATTERN = /^[a-z0-9][a-z0-9_.-]{0,79}$/;
const ACTOR_PATTERN = /^[A-Za-z0-9_.:@| -]{1,128}$/;

export async function sha256Hex(value: string): Promise<string> {
  const digest = await crypto.subtle.digest('SHA-256', new TextEncoder().encode(value));
  return Array.from(new Uint8Array(digest))
    .map((byte) => byte.toString(16).padStart(2, '0'))
    .join('');
}

function canonicalEvent(event: {
  eventId: string;
  occurredAt: number;
  eventType: string;
  actorRef: string;
  subjectRef: string | null;
  payloadJson: string;
  prevHash: string;
}): string {
  return [
    event.eventId,
    String(event.occurredAt),
    event.eventType,
    event.actorRef,
    event.subjectRef ?? '',
    event.payloadJson,
    event.prevHash,
  ].join('\n');
}

function validateEventInput(input: AuditEventInput): void {
  if (!EVENT_TYPE_PATTERN.test(input.eventType)) throw new Error('invalid event type');
  if (!ACTOR_PATTERN.test(input.actorRef)) throw new Error('invalid actor reference');
  if (input.subjectRef && !ACTOR_PATTERN.test(input.subjectRef)) throw new Error('invalid subject reference');
  if (input.eventId && !EVENT_ID_PATTERN.test(input.eventId)) throw new Error('invalid event id');
  if (input.occurredAt !== undefined && (!Number.isInteger(input.occurredAt) || input.occurredAt <= 0)) {
    throw new Error('invalid occurred_at');
  }
}

export class AuditChainDO extends DurableObject<Env> {
  async append(input: AuditEventInput): Promise<{ seq: number; eventId: string; ownHash: string }> {
    validateEventInput(input);
    const eventId = input.eventId ?? crypto.randomUUID();
    const occurredAt = input.occurredAt ?? Math.floor(Date.now() / 1000);
    const actorRef = input.actorRef;
    const subjectRef = input.subjectRef ?? null;
    const payloadJson = JSON.stringify(input.payload ?? {});
    if (new TextEncoder().encode(payloadJson).byteLength > 16_384) {
      throw new Error('payload exceeds 16 KiB');
    }

    let result: { seq: number; eventId: string; ownHash: string } | null = null;
    let failure: unknown = null;

    await this.ctx.blockConcurrencyWhile(async () => {
      try {
        const last = await this.env.DB.prepare(
          'SELECT seq, own_hash FROM audit_events ORDER BY seq DESC LIMIT 1',
        ).first<{ seq: number; own_hash: string }>();
        const prevHash = last?.own_hash ?? GENESIS_HASH;
        const ownHash = await sha256Hex(canonicalEvent({
          eventId,
          occurredAt,
          eventType: input.eventType,
          actorRef,
          subjectRef,
          payloadJson,
          prevHash,
        }));
        const row = await this.env.DB.prepare(
          `INSERT INTO audit_events
             (event_id, occurred_at, event_type, actor_ref, subject_ref, payload_json, prev_hash, own_hash)
           VALUES (?, ?, ?, ?, ?, ?, ?, ?)
           RETURNING seq`,
        ).bind(
          eventId,
          occurredAt,
          input.eventType,
          actorRef,
          subjectRef,
          payloadJson,
          prevHash,
          ownHash,
        ).first<{ seq: number }>();
        if (!row) throw new Error('append did not return a sequence');
        result = { seq: row.seq, eventId, ownHash };
      } catch (error) {
        failure = error;
      }
    });

    if (failure) throw failure;
    if (!result) throw new Error('append did not complete');
    return result;
  }
}

export async function appendAuditEvent(env: Env, input: AuditEventInput) {
  const id = env.AUDIT_CHAIN.idFromName('primary-soc2-audit-chain');
  return env.AUDIT_CHAIN.get(id).append(input);
}

export async function verifyAuditChain(db: D1Database, pageSize = 500): Promise<VerificationResult> {
  let afterSeq = 0;
  let expectedPrev = GENESIS_HASH;
  let checked = 0;

  for (;;) {
    const { results } = await db.prepare(
      `SELECT seq, event_id, occurred_at, event_type, actor_ref, subject_ref,
              payload_json, prev_hash, own_hash
       FROM audit_events
       WHERE seq > ?
       ORDER BY seq ASC
       LIMIT ?`,
    ).bind(afterSeq, pageSize).all<AuditRow>();

    if (results.length === 0) break;

    for (const row of results) {
      if (row.prev_hash !== expectedPrev) {
        return { valid: false, brokenSeq: row.seq, checked, lastSeq: afterSeq, lastHash: expectedPrev };
      }
      const recomputed = await sha256Hex(canonicalEvent({
        eventId: row.event_id,
        occurredAt: row.occurred_at,
        eventType: row.event_type,
        actorRef: row.actor_ref,
        subjectRef: row.subject_ref,
        payloadJson: row.payload_json,
        prevHash: row.prev_hash,
      }));
      if (recomputed !== row.own_hash) {
        return { valid: false, brokenSeq: row.seq, checked, lastSeq: afterSeq, lastHash: expectedPrev };
      }
      expectedPrev = row.own_hash;
      afterSeq = row.seq;
      checked += 1;
    }
    if (results.length < pageSize) break;
  }

  return { valid: true, checked, lastSeq: afterSeq, lastHash: expectedPrev };
}

export async function verifyAndRecord(db: D1Database): Promise<VerificationResult> {
  const runId = crypto.randomUUID();
  const startedAt = Math.floor(Date.now() / 1000);
  const result = await verifyAuditChain(db);
  await db.prepare(
    `INSERT INTO audit_verification_runs
       (run_id, started_at, finished_at, from_seq, through_seq, checked_rows, result, broken_seq)
     VALUES (?, ?, ?, ?, ?, ?, ?, ?)`,
  ).bind(
    runId,
    startedAt,
    Math.floor(Date.now() / 1000),
    1,
    result.lastSeq,
    result.checked,
    result.valid ? 'valid' : 'broken',
    result.brokenSeq ?? null,
  ).run();
  return result;
}

export async function archiveAuditSegment(
  env: Env,
  throughSeq: number,
): Promise<{ anchorId: string; objectKey: string; rows: number; sha256: string } | null> {
  const { results } = await env.DB.prepare(
    `SELECT seq, event_id, occurred_at, event_type, actor_ref, subject_ref,
            payload_json, prev_hash, own_hash
     FROM audit_events
     WHERE seq <= ?
     ORDER BY seq ASC
     LIMIT 2000`,
  ).bind(throughSeq).all<AuditRow>();
  if (results.length === 0) return null;

  const body = results.map((row) => JSON.stringify(row)).join('\n') + '\n';
  const digest = await sha256Hex(body);
  const objectKey = `audit-archive/${String(results[0].seq).padStart(12, '0')}-${String(results[results.length - 1].seq).padStart(12, '0')}.ndjson`;
  const lastRow = results[results.length - 1];
  const stored = await env.AUDIT_BUCKET.put(objectKey, body, {
    httpMetadata: { contentType: 'application/x-ndjson' },
    customMetadata: {
      throughSeq: String(lastRow.seq),
      chainHash: lastRow.own_hash,
      sha256: digest,
    },
  });
  if (!stored) throw new Error('R2 archive write returned null');

  const anchorId = crypto.randomUUID();
  await env.DB.prepare(
    `INSERT INTO audit_anchors
       (anchor_id, through_seq, chain_hash, anchor_target, anchor_sha256, recorded_at)
     VALUES (?, ?, ?, ?, ?, ?)`,
  ).bind(
    anchorId,
    lastRow.seq,
    lastRow.own_hash,
    objectKey,
    digest,
    Math.floor(Date.now() / 1000),
  ).run();
  return { anchorId, objectKey, rows: results.length, sha256: digest };
}

function timingSafeHexEqual(left: string, right: string): boolean {
  if (left.length !== right.length) return false;
  let difference = 0;
  for (let index = 0; index < left.length; index += 1) {
    difference |= left.charCodeAt(index) ^ right.charCodeAt(index);
  }
  return difference === 0;
}

async function authorizeAuditor(request: Request, env: Env): Promise<boolean> {
  const header = request.headers.get('Authorization');
  if (!header || !header.startsWith('Bearer ')) return false;
  const digest = await sha256Hex(header.slice(7).trim());
  return timingSafeHexEqual(digest, env.AUDITOR_TOKEN_SHA256.toLowerCase());
}

export async function exportAuditEvidence(request: Request, env: Env): Promise<Response> {
  if (!(await authorizeAuditor(request, env))) {
    return new Response('Unauthorized', { status: 401 });
  }
  const url = new URL(request.url);
  const from = Number(url.searchParams.get('from'));
  const to = Number(url.searchParams.get('to'));
  if (!Number.isInteger(from) || !Number.isInteger(to) || from <= 0 || to < from || to - from > 366 * 86400) {
    return Response.json({ error: 'invalid time range' }, { status: 400 });
  }

  const verification = await verifyAuditChain(env.DB);
  const { results } = await env.DB.prepare(
    `SELECT seq, event_id, occurred_at, event_type, actor_ref, subject_ref,
            own_hash, prev_hash
     FROM audit_events
     WHERE occurred_at >= ? AND occurred_at <= ?
     ORDER BY seq ASC
     LIMIT 1000`,
  ).bind(from, to).all<Omit<AuditRow, 'payload_json'>>();
  const exportId = crypto.randomUUID();
  await env.DB.prepare(
    `INSERT INTO audit_evidence_exports
       (export_id, requested_by, from_time, to_time, row_count, chain_valid, exported_at)
     VALUES (?, ?, ?, ?, ?, ?, ?)`,
  ).bind(
    exportId,
    'auditor-token',
    from,
    to,
    results.length,
    verification.valid ? 1 : 0,
    Math.floor(Date.now() / 1000),
  ).run();

  return Response.json({
    exportId,
    range: { from, to },
    verification,
    rowCount: results.length,
    rows: results,
  });
}
```

## 3. Verification

```sql
WITH ordered AS (
  SELECT
    seq,
    prev_hash,
    LAG(own_hash) OVER (ORDER BY seq) AS previous_hash
  FROM audit_events
)
SELECT seq, prev_hash, previous_hash
FROM ordered
WHERE prev_hash <> COALESCE(previous_hash, '0000000000000000000000000000000000000000000000000000000000000000')
ORDER BY seq
LIMIT 50;
```

```sql
SELECT own_hash, COUNT(*) AS copies
FROM audit_events
GROUP BY own_hash
HAVING COUNT(*) > 1
LIMIT 50;
```

```sql
SELECT
  (SELECT COALESCE(MAX(seq), 0) FROM audit_events) AS latest_seq,
  (SELECT COALESCE(MAX(through_seq), 0) FROM audit_anchors) AS anchored_seq,
  (SELECT COALESCE(MAX(seq), 0) FROM audit_events)
    - (SELECT COALESCE(MAX(through_seq), 0) FROM audit_anchors) AS unanchored_rows;
```

```sql
SELECT run_id, started_at, through_seq, result, broken_seq, checked_rows
FROM audit_verification_runs
WHERE result <> 'valid'
   OR finished_at IS NULL
   OR checked_rows = 0
ORDER BY started_at DESC
LIMIT 50;
```

```sql
SELECT e.export_id, e.requested_by, e.from_time, e.to_time, e.row_count, e.exported_at
FROM audit_evidence_exports e
WHERE e.chain_valid = 0
   OR NOT EXISTS (
     SELECT 1
     FROM audit_verification_runs v
     WHERE v.result = 'valid'
       AND v.finished_at BETWEEN e.exported_at - 3600 AND e.exported_at
   )
ORDER BY e.exported_at DESC
LIMIT 50;
```

```sql
SELECT
  date(occurred_at, 'unixepoch') AS day,
  event_type,
  COUNT(*) AS event_count
FROM audit_events
GROUP BY day, event_type
ORDER BY day DESC, event_count DESC
LIMIT 100;
```

## Anti-patterns

- Treating D1 triggers as immutable storage: triggers are schema objects that can be dropped, and privileged principals can still rewrite rows. Pair triggers with least-privilege administration, separate databases and independently held anchors.
- Computing the next hash from a separate SELECT outside a serialized writer, or keeping the chain head only in Durable Object memory. Use one serialized Durable Object per chain and read the prior hash from D1 inside `blockConcurrencyWhile`.
- Calling an R2 bucket lock rule an Object Lock compliance mode or assuming it cannot be removed. Rules can be removed and are not a substitute for an independently controlled anchor.
- Writing raw personal data, credentials or clinical payloads into audit payloads. Store opaque references and redact secrets.
- Using `SELECT *` in archive or evidence queries, accepting string ISO timestamps, or leaving the evidence endpoint unauthenticated.
- Returning an auditor report when the most recent chain verification is stale or failed; the export evidence is incomplete.

## Gotchas

- `blockConcurrencyWhile` has a 30-second timeout and resets the object if its callback throws. The example catches errors inside the callback and rethrows after the block so validation failures do not reset the object; a genuine storage failure propagates to the caller, which must retry safely.
- D1 may commit a write even if the caller times out waiting for the response. Use an idempotency key or unique event ID if retrying an insert; `audit_events.event_id` is unique and repeated inserts fail rather than duplicating a row.
- `RETURNING seq` on an `INTEGER PRIMARY KEY AUTOINCREMENT` table gives the durable row order without a separate sequence table. Do not rely on timestamps for chain order; clocks can be adjusted and requests can be delayed.
- R2 object keys are limited to 1,024 bytes and object metadata to 8,192 bytes. R2 allows one concurrent write per second to the same key; deterministic archive keys must be written by one serialized job.
- Bucket lock rules can be removed and a bucket cannot be emptied while any lock rule exists. Lifecycle expiration still runs after a bucket lock expires; review both rules against the documented retention schedule.
- A chain verified only up to a point does not prove that later rows were not deleted. Compare the maximum sequence with the latest anchor and alert when unanchored rows grow or an anchor is overdue.

## Related

- [SOC 2 CC7 system operations](soc2-cc7-system-operations.md)
- [SOC 2 evidence collection automation](soc2-evidence-collection-automation.md)
- [Audit log mandatory](audit-log-mandatory.md)
- [ISO 27001 continuous monitoring automation with Workers and D1](iso-27001-continuous-monitoring-automation-workers-d1.md)
- [Immutable audit log storage in R2 with Workers](workers-audit-log-immutable-r2.md)
- [Access control audit logging in Workers](workers-access-control-audit.md)
- [HIPAA immutable access log with D1 and Workers](hipaa-immutable-access-log-d1-workers.md)

## Sources

- AICPA 2017 Trust Services Criteria (with revised points of focus 2022): https://www.aicpa-cima.com/resources/download/2017-trust-services-criteria-with-revised-points-of-focus-2022
- AICPA Trust Services Criteria resource page: https://www.aicpa-cima.com/resources/article/2017-trust-services-criteria-with-revised-points-of-focus-2022
- Cloudflare R2 bucket locks: https://developers.cloudflare.com/r2/buckets/bucket-locks/
- Cloudflare R2 object lifecycles: https://developers.cloudflare.com/r2/buckets/object-lifecycles/
- Cloudflare R2 platform limits: https://developers.cloudflare.com/r2/platform/limits/
- Cloudflare D1 platform limits: https://developers.cloudflare.com/d1/platform/limits/
- Cloudflare D1 SQL statements: https://developers.cloudflare.com/d1/sql-api/sql-statements/
- Cloudflare D1 Workers binding API: https://developers.cloudflare.com/d1/worker-api/d1-database/
- Cloudflare Durable Objects state API: https://developers.cloudflare.com/durable-objects/api/state/
- Cloudflare Workers limits: https://developers.cloudflare.com/workers/platform/limits/
- Cloudflare Queues delivery guarantees: https://developers.cloudflare.com/queues/reference/delivery-guarantees/
- eCFR 45 CFR Part 164: https://www.ecfr.gov/current/title-45/subtitle-A/subchapter-C/part-164
