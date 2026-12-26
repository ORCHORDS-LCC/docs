# SOX Financial Audit Trail Using Cloudflare Workers + D1

Date: 2026-08-24
Author: example.com
Status: production

## Status correction

Corrected on 2026-12-26 against the Sarbanes-Oxley Act of 2002 (Public Law 107-204), SEC rules 17 CFR 240.13a-15 and 17 CFR 229.308, PCAOB Auditing Standard AS 2201, 18 U.S.C. 1519 and 1520, 17 CFR 210.2-06, and Cloudflare D1, R2, Durable Objects and Workers documentation.

Earlier revisions claimed SOX requires tamper-evident application audit logs of every transaction, configuration change and access event; said SOX Section 302/404 itself requires hash-chained logs; cited SEC Rule 17a-4 as a seven-year retention rule for financial application logs; computed a row hash that omitted entity type, entity identifier, amount, currency and actor IP; serialized sequence assignment with a read-then-insert that had no transaction or lock; inserted into a missing `audit_log_archive` table with `SELECT *`; seeded fixed retention years without a legal basis; exposed unauthenticated write, verify and report endpoints; and stated that D1 is eventually consistent across regions because of `smart_placement`. Corrected positions:

- **SOX Section 302 and 404 are internal-control and reporting requirements**: Section 302 requires principal executive and financial officers to certify that they reviewed each annual or quarterly report, that the report is fairly presented, that they are responsible for internal controls, that they evaluated effectiveness within the prior 90 days, that they disclosed significant deficiencies and material weaknesses and fraud to auditors and the audit committee, and that they indicated significant changes in internal controls. Section 404 requires the annual report to contain management's assessment of internal control over financial reporting (ICFR) as of fiscal year end and, for applicable issuers, an auditor attestation. The SEC implements these through 17 CFR 240.13a-15 and 17 CFR 229.308 (Item 308), and PCAOB AS 2201 governs the integrated audit of ICFR. None of these provisions prescribes a hash chain, a specific application log schema or a fixed list of events.
- **ICFR is broader than an event log**: 17 CFR 240.13a-15(f) defines ICFR as a process providing reasonable assurance about reliable financial reporting and the preparation of financial statements in accordance with GAAP, including records that accurately and fairly reflect transactions and dispositions of assets, authorization of transactions, and prevention or timely detection of unauthorized acquisition, use or disposition of assets that could materially affect the financial statements. An immutable audit trail can be part of evidence for ICFR controls, but it does not by itself satisfy Section 404 and must be scoped to the relevant financial reporting risks.
- **Retention citations were wrong**: 17 CFR 240.17a-4 is a broker-dealer recordkeeping rule, not a general issuer application-log rule. SOX Section 802 added 18 U.S.C. 1519, which criminalizes destroying, altering or falsifying records with intent to impede a federal investigation or bankruptcy, and 18 U.S.C. 1520, which requires accountants to keep audit or review workpapers for five years; SEC Rule 17 CFR 210.2-06 requires accountants to retain audit or review records for seven years. Those periods govern accountants' workpapers, not every application log. An issuer's audit-log retention is set by its records policy, contractual obligations and applicable law; the example retention table stores a policy without seeding a universal seven-year value.
- **Hash canonicalization and serialization**: the old hash omitted `entity_type`, `entity_id`, `amount_cents`, `currency` and `actor_ip`, so a privileged change to the amount or entity would pass verification. The rewrite hashes a JSON array of all durable fields including the event ID, occurrence time, actor, event type, entity, amount, currency, payload and previous hash. A Durable Object serializes read-compute-insert with `blockConcurrencyWhile` and uses `RETURNING seq`; D1 rejects SQL transaction control statements through bindings, so a read followed by a separate insert is not a transaction and can race under concurrent writers.
- **Archive and retention execution**: `audit_log_archive` did not exist in the schema, `INSERT INTO ... SELECT *` copied columns by position, and the delete query deleted rows after copying them. The rewrite archives bounded rows to deterministic NDJSON objects in R2, records the archive key and digest in `sox_archive_runs` and `sox_audit_anchors`, and does not automatically delete the D1 chain rows. Disposition of D1 rows after the retention period and legal-hold review is a separate reviewed administrative procedure; R2 bucket locks are removable retention rules, not immutable WORM storage.
- **Authentication and query safety**: the old `POST /audit/log`, `GET /audit/verify` and `GET /audit/report` routes had no authentication, took `actorId` from the request body and accepted an arbitrary `entityType` cast. The rewrite exposes only authenticated verification and report handlers using a bearer token compared by SHA-256, validates ranges and entity types, records report requests in `sox_report_requests`, uses explicit columns, Unix-second timestamps and bounded paging, and does not provide an unauthenticated event-ingestion route.
- **Verification and D1 facts**: the old verifier started a range by trusting the first row's `prev_hash`, checked at most 10,000 rows by default and reported the wrong checked count for ranges. The rewrite pages in batches of 500, checks chain linkage and recomputed hashes, records the result as `valid`, `broken` or `incomplete` in `sox_verification_runs`, and reports whether the chain was verified over all available pages. D1 read replication is opt-in through the Sessions API; without a session, queries go to the primary and writes always go to the primary. D1 limits include 100 bound parameters per query, 30 seconds per query, 100 KB per statement, 2 MB per row, a 50 MB query result limit effective 4 November 2026, and 10 GB paid or 500 MB free per database. Workers request body limits are 100 MB on Free and Pro and 200 MB on Business by domain plan, not the previously claimed 1 MB.
- **Code and evidence**: replaced the unauthenticated endpoints, incomplete hash, race-prone insert and broken archive logic with `sox_audit_events`, `sox_verification_runs`, `sox_audit_anchors`, `sox_report_requests`, `sox_retention_policies` and `sox_archive_runs`, a serialized Durable Object append path, paged verification, authenticated report generation, bounded archival helpers and six Verification SQL queries.

## Symptom / Use-case

A Workers application records financial transactions, configuration changes and access events relevant to internal control over financial reporting. You need an audit trail that detects after-the-fact edits to transaction amounts and entities, survives concurrent writers, supports auditor verification and reporting, and handles retention and legal holds without pretending SOX mandates a particular schema or hash chain.

## Context

The Sarbanes-Oxley Act of 2002 (Public Law 107-204) applies to issuers and other persons subject to SEC reporting. Section 302 (15 U.S.C. 7241) certification requirements and Section 404 (15 U.S.C. 7262) management assessment of internal control over financial reporting are implemented by SEC rules:

- 17 CFR 240.13a-15(a) requires issuers to maintain disclosure controls and procedures and ICFR; (c) requires management to evaluate ICFR effectiveness as of fiscal year end using a suitable, recognized control framework; (d) requires evaluation of changes in ICFR; (e) defines disclosure controls and procedures; (f) defines ICFR, including records that accurately and fairly reflect transactions and dispositions of assets, authorization of transactions, and prevention or timely detection of unauthorized acquisition, use or disposition of assets that could materially affect the financial statements.
- 17 CFR 229.308 (Item 308) requires management's report on ICFR, disclosure of material weaknesses, the auditor attestation report where required, disclosure of changes in ICFR and retention of evidential matter supporting management's assessment.
- PCAOB AS 2201 establishes requirements for an audit of ICFR integrated with the financial statement audit; it identifies IT general controls, access to programs and data, program changes and computer operations as matters that can affect automated application controls.
- 18 U.S.C. 1519 and 1520 and 17 CFR 210.2-06 address obstruction of federal investigations and retention of accountants' audit and review workpapers; they do not prescribe application-log hash chains.

Cloudflare D1 is SQLite-compatible. D1 rejects SQL transaction control statements through bindings, supports `RETURNING` and atomic `batch()` executions, and writes to the primary database. Read replication is opt-in via the Sessions API. Hash chaining with periodic anchors supports integrity evidence, but a privileged administrator who can rewrite D1 rows and recompute the whole chain can produce a self-consistent forgery unless a trusted anchor or separate administrative control exists. R2 bucket lock rules can prevent deletion or overwriting of archive objects for a configured period but can be removed by the account and are not WORM storage.

## 1. Schema — Audit Events, Verification Runs, Anchors, Report Requests, Retention Policy and Archive Runs

```sql
CREATE TABLE IF NOT EXISTS sox_audit_events (
  seq          INTEGER PRIMARY KEY AUTOINCREMENT,
  event_id     TEXT    NOT NULL UNIQUE,
  occurred_at  INTEGER NOT NULL CHECK (occurred_at > 0),
  actor_ref    TEXT    NOT NULL,
  event_type   TEXT    NOT NULL CHECK (event_type IN ('TRANSACTION', 'ACCESS', 'CONFIG')),
  entity_type  TEXT    NOT NULL CHECK (entity_type IN ('Payment', 'LedgerEntry', 'Account', 'Config', 'Report')),
  entity_id    TEXT    NOT NULL,
  amount_cents INTEGER CHECK (amount_cents IS NULL OR amount_cents >= 0),
  currency     TEXT    CHECK (currency IS NULL OR length(currency) = 3),
  payload_json TEXT    NOT NULL DEFAULT '{}',
  prev_hash    TEXT    NOT NULL CHECK (length(prev_hash) = 64),
  own_hash     TEXT    NOT NULL UNIQUE CHECK (length(own_hash) = 64),
  CHECK (event_type = 'TRANSACTION' OR amount_cents IS NULL)
);

CREATE INDEX IF NOT EXISTS idx_sox_events_time
  ON sox_audit_events (occurred_at, seq);
CREATE INDEX IF NOT EXISTS idx_sox_events_actor
  ON sox_audit_events (actor_ref, occurred_at);
CREATE INDEX IF NOT EXISTS idx_sox_events_entity
  ON sox_audit_events (entity_type, entity_id);

CREATE TRIGGER IF NOT EXISTS sox_audit_events_no_update
BEFORE UPDATE ON sox_audit_events
BEGIN
  SELECT RAISE(ABORT, 'sox_audit_events is append-only');
END;

CREATE TRIGGER IF NOT EXISTS sox_audit_events_no_delete
BEFORE DELETE ON sox_audit_events
BEGIN
  SELECT RAISE(ABORT, 'sox_audit_events is append-only');
END;

CREATE TABLE IF NOT EXISTS sox_verification_runs (
  run_id       TEXT    PRIMARY KEY,
  started_at   INTEGER NOT NULL CHECK (started_at > 0),
  finished_at  INTEGER,
  from_seq     INTEGER NOT NULL DEFAULT 1,
  through_seq  INTEGER NOT NULL,
  checked_rows INTEGER NOT NULL DEFAULT 0 CHECK (checked_rows >= 0),
  result       TEXT    NOT NULL CHECK (result IN ('valid', 'broken', 'incomplete')),
  broken_seq   INTEGER,
  CHECK (finished_at IS NULL OR finished_at >= started_at)
);

CREATE TABLE IF NOT EXISTS sox_audit_anchors (
  anchor_id      TEXT    PRIMARY KEY,
  through_seq    INTEGER NOT NULL CHECK (through_seq > 0),
  chain_hash     TEXT    NOT NULL CHECK (length(chain_hash) = 64),
  archive_key    TEXT    NOT NULL UNIQUE,
  archive_sha256 TEXT    NOT NULL CHECK (length(archive_sha256) = 64),
  recorded_at    INTEGER NOT NULL CHECK (recorded_at > 0)
);

CREATE TABLE IF NOT EXISTS sox_report_requests (
  request_id        TEXT    PRIMARY KEY,
  requested_by      TEXT    NOT NULL,
  from_time         INTEGER NOT NULL CHECK (from_time > 0),
  to_time           INTEGER NOT NULL CHECK (to_time >= from_time),
  entity_type       TEXT,
  row_count         INTEGER NOT NULL CHECK (row_count >= 0),
  total_amount_cents INTEGER NOT NULL CHECK (total_amount_cents >= 0),
  chain_valid       INTEGER NOT NULL CHECK (chain_valid IN (0, 1)),
  generated_at      INTEGER NOT NULL CHECK (generated_at > 0)
);

CREATE TABLE IF NOT EXISTS sox_retention_policies (
  entity_type    TEXT    PRIMARY KEY CHECK (entity_type IN ('Payment', 'LedgerEntry', 'Account', 'Config', 'Report')),
  retention_days INTEGER NOT NULL CHECK (retention_days >= 1),
  legal_hold     INTEGER NOT NULL DEFAULT 0 CHECK (legal_hold IN (0, 1)),
  updated_by     TEXT    NOT NULL,
  updated_at     INTEGER NOT NULL CHECK (updated_at > 0)
);

CREATE TABLE IF NOT EXISTS sox_archive_runs (
  run_id         TEXT    PRIMARY KEY,
  entity_type    TEXT    NOT NULL CHECK (entity_type IN ('Payment', 'LedgerEntry', 'Account', 'Config', 'Report')),
  cutoff_at      INTEGER NOT NULL CHECK (cutoff_at > 0),
  first_seq      INTEGER NOT NULL CHECK (first_seq > 0),
  last_seq       INTEGER NOT NULL CHECK (last_seq >= first_seq),
  archived_rows  INTEGER NOT NULL CHECK (archived_rows > 0),
  archive_key    TEXT    NOT NULL UNIQUE,
  archive_sha256 TEXT    NOT NULL CHECK (length(archive_sha256) = 64),
  status         TEXT    NOT NULL CHECK (status IN ('completed', 'failed')),
  ran_at         INTEGER NOT NULL CHECK (ran_at > 0)
);
```

## 2. TypeScript — Serialized Append, Paged Verification, Authorized Report, Bounded Archive

```typescript
import { DurableObject } from 'cloudflare:workers';

export interface Env {
  DB: D1Database;
  ARCHIVE_BUCKET: R2Bucket;
  SOX_CHAIN: DurableObjectNamespace<SoxAuditChainDO>;
  AUDITOR_TOKEN_SHA256: string;
}

export type SoxEventType = 'TRANSACTION' | 'ACCESS' | 'CONFIG';
export type SoxEntityType = 'Payment' | 'LedgerEntry' | 'Account' | 'Config' | 'Report';

export interface SoxEventInput {
  eventId?: string;
  occurredAt?: number;
  actorRef: string;
  eventType: SoxEventType;
  entityType: SoxEntityType;
  entityId: string;
  amountCents?: number | null;
  currency?: string | null;
  payload?: Record<string, unknown>;
}

interface SoxRow {
  seq: number;
  event_id: string;
  occurred_at: number;
  actor_ref: string;
  event_type: SoxEventType;
  entity_type: SoxEntityType;
  entity_id: string;
  amount_cents: number | null;
  currency: string | null;
  payload_json: string;
  prev_hash: string;
  own_hash: string;
}

export interface SoxVerificationResult {
  valid: boolean;
  complete: boolean;
  brokenSeq?: number;
  checked: number;
  lastSeq: number;
  lastHash: string;
}

const GENESIS_HASH = '0'.repeat(64);
const EVENT_ID_PATTERN = /^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$/i;
const ACTOR_PATTERN = /^[A-Za-z0-9_.:@| -]{1,128}$/;
const ENTITY_ID_PATTERN = /^[A-Za-z0-9_.:@/-]{1,128}$/;
const EVENT_TYPES: SoxEventType[] = ['TRANSACTION', 'ACCESS', 'CONFIG'];
const ENTITY_TYPES: SoxEntityType[] = ['Payment', 'LedgerEntry', 'Account', 'Config', 'Report'];

function nowSeconds(): number {
  return Math.floor(Date.now() / 1000);
}

export async function sha256Hex(value: string): Promise<string> {
  const digest = await crypto.subtle.digest('SHA-256', new TextEncoder().encode(value));
  return Array.from(new Uint8Array(digest))
    .map((byte) => byte.toString(16).padStart(2, '0'))
    .join('');
}

function timingSafeHexEqual(left: string, right: string): boolean {
  if (left.length !== right.length) return false;
  let difference = 0;
  for (let index = 0; index < left.length; index += 1) {
    difference |= left.charCodeAt(index) ^ right.charCodeAt(index);
  }
  return difference === 0;
}

function canonicalSoxEvent(event: {
  eventId: string;
  occurredAt: number;
  actorRef: string;
  eventType: SoxEventType;
  entityType: SoxEntityType;
  entityId: string;
  amountCents: number | null;
  currency: string | null;
  payloadJson: string;
  prevHash: string;
}): string {
  return JSON.stringify([
    event.eventId,
    event.occurredAt,
    event.actorRef,
    event.eventType,
    event.entityType,
    event.entityId,
    event.amountCents,
    event.currency,
    event.payloadJson,
    event.prevHash,
  ]);
}

function validateSoxInput(input: SoxEventInput): void {
  if (input.eventId && !EVENT_ID_PATTERN.test(input.eventId)) throw new Error('invalid event id');
  if (!ACTOR_PATTERN.test(input.actorRef)) throw new Error('invalid actor reference');
  if (!EVENT_TYPES.includes(input.eventType)) throw new Error('invalid event type');
  if (!ENTITY_TYPES.includes(input.entityType)) throw new Error('invalid entity type');
  if (!ENTITY_ID_PATTERN.test(input.entityId)) throw new Error('invalid entity id');
  if (input.amountCents !== undefined && input.amountCents !== null) {
    if (!Number.isInteger(input.amountCents) || input.amountCents < 0) throw new Error('invalid amount');
    if (input.eventType !== 'TRANSACTION') throw new Error('amount is only allowed for TRANSACTION');
  }
  if (input.currency !== undefined && input.currency !== null) {
    if (!/^[A-Za-z]{3}$/.test(input.currency)) throw new Error('invalid currency');
  }
  if (input.occurredAt !== undefined && (!Number.isInteger(input.occurredAt) || input.occurredAt <= 0)) {
    throw new Error('invalid occurred_at');
  }
}

export class SoxAuditChainDO extends DurableObject<Env> {
  async append(input: SoxEventInput): Promise<{ seq: number; eventId: string; ownHash: string }> {
    validateSoxInput(input);
    const eventId = input.eventId ?? crypto.randomUUID();
    const occurredAt = input.occurredAt ?? nowSeconds();
    const payloadJson = JSON.stringify(input.payload ?? {});
    if (new TextEncoder().encode(payloadJson).byteLength > 16_384) {
      throw new Error('payload exceeds 16 KiB');
    }
    const amountCents = input.eventType === 'TRANSACTION' ? input.amountCents ?? null : null;
    const currency = input.eventType === 'TRANSACTION' ? (input.currency ?? null) : null;

    let result: { seq: number; eventId: string; ownHash: string } | null = null;
    let failure: unknown = null;
    await this.ctx.blockConcurrencyWhile(async () => {
      try {
        const last = await this.env.DB.prepare(
          'SELECT seq, own_hash FROM sox_audit_events ORDER BY seq DESC LIMIT 1',
        ).first<{ seq: number; own_hash: string }>();
        const prevHash = last?.own_hash ?? GENESIS_HASH;
        const ownHash = await sha256Hex(canonicalSoxEvent({
          eventId,
          occurredAt,
          actorRef: input.actorRef,
          eventType: input.eventType,
          entityType: input.entityType,
          entityId: input.entityId,
          amountCents,
          currency,
          payloadJson,
          prevHash,
        }));
        const row = await this.env.DB.prepare(
          `INSERT INTO sox_audit_events
             (event_id, occurred_at, actor_ref, event_type, entity_type, entity_id,
              amount_cents, currency, payload_json, prev_hash, own_hash)
           VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
           RETURNING seq`,
        ).bind(
          eventId,
          occurredAt,
          input.actorRef,
          input.eventType,
          input.entityType,
          input.entityId,
          amountCents,
          currency,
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

export async function appendSoxEvent(env: Env, input: SoxEventInput) {
  const id = env.SOX_CHAIN.idFromName('primary-sox-chain');
  return env.SOX_CHAIN.get(id).append(input);
}

export async function verifySoxChain(
  db: D1Database,
  pageSize = 500,
  maxPages = 20,
): Promise<SoxVerificationResult> {
  let afterSeq = 0;
  let expectedPrev = GENESIS_HASH;
  let checked = 0;
  let complete = true;

  for (let page = 0; page < maxPages; page += 1) {
    const { results } = await db.prepare(
      `SELECT seq, event_id, occurred_at, actor_ref, event_type, entity_type, entity_id,
              amount_cents, currency, payload_json, prev_hash, own_hash
       FROM sox_audit_events
       WHERE seq > ?
       ORDER BY seq ASC
       LIMIT ?`,
    ).bind(afterSeq, pageSize).all<SoxRow>();
    if (results.length === 0) {
      complete = true;
      break;
    }
    for (const row of results) {
      if (row.prev_hash !== expectedPrev) {
        return { valid: false, complete: false, brokenSeq: row.seq, checked, lastSeq: afterSeq, lastHash: expectedPrev };
      }
      const recomputed = await sha256Hex(canonicalSoxEvent({
        eventId: row.event_id,
        occurredAt: row.occurred_at,
        actorRef: row.actor_ref,
        eventType: row.event_type,
        entityType: row.entity_type,
        entityId: row.entity_id,
        amountCents: row.amount_cents,
        currency: row.currency,
        payloadJson: row.payload_json,
        prevHash: row.prev_hash,
      }));
      if (recomputed !== row.own_hash) {
        return { valid: false, complete: false, brokenSeq: row.seq, checked, lastSeq: afterSeq, lastHash: expectedPrev };
      }
      expectedPrev = row.own_hash;
      afterSeq = row.seq;
      checked += 1;
    }
    if (results.length < pageSize) {
      complete = true;
      break;
    }
    if (page === maxPages - 1) complete = false;
  }
  return { valid: true, complete, checked, lastSeq: afterSeq, lastHash: expectedPrev };
}

export async function verifyAndRecord(db: D1Database): Promise<SoxVerificationResult> {
  const runId = crypto.randomUUID();
  const startedAt = nowSeconds();
  const result = await verifySoxChain(db);
  const outcome = !result.valid ? 'broken' : result.complete ? 'valid' : 'incomplete';
  await db.prepare(
    `INSERT INTO sox_verification_runs
       (run_id, started_at, finished_at, from_seq, through_seq, checked_rows, result, broken_seq)
     VALUES (?, ?, ?, 1, ?, ?, ?, ?)`,
  ).bind(
    runId,
    startedAt,
    nowSeconds(),
    result.lastSeq,
    result.checked,
    outcome,
    result.brokenSeq ?? null,
  ).run();
  return result;
}

async function authorizeAuditor(request: Request, env: Env): Promise<boolean> {
  const header = request.headers.get('Authorization');
  if (!header || !header.startsWith('Bearer ')) return false;
  const digest = await sha256Hex(header.slice(7).trim());
  return timingSafeHexEqual(digest, env.AUDITOR_TOKEN_SHA256.toLowerCase());
}

export async function generateSoxReport(
  env: Env,
  input: { requestedBy: string; from: number; to: number; entityType: SoxEntityType | null },
): Promise<Record<string, unknown>> {
  if (!ACTOR_PATTERN.test(input.requestedBy)) throw new Error('invalid requester');
  if (!Number.isInteger(input.from) || !Number.isInteger(input.to) || input.from <= 0 || input.to < input.from || input.to - input.from > 366 * 86400) {
    throw new Error('invalid report range');
  }
  if (input.entityType !== null && !ENTITY_TYPES.includes(input.entityType)) throw new Error('invalid entity type');

  const verification = await verifySoxChain(env.DB);
  const aggregate = await env.DB.prepare(
    `SELECT COUNT(*) AS row_count, COALESCE(SUM(amount_cents), 0) AS total_amount_cents
     FROM sox_audit_events
     WHERE occurred_at >= ? AND occurred_at <= ?
       AND (? IS NULL OR entity_type = ?)`,
  ).bind(input.from, input.to, input.entityType, input.entityType)
    .first<{ row_count: number; total_amount_cents: number }>();
  const { results } = await env.DB.prepare(
    `SELECT seq, event_id, occurred_at, actor_ref, event_type, entity_type, entity_id,
            amount_cents, currency, own_hash, prev_hash
     FROM sox_audit_events
     WHERE occurred_at >= ? AND occurred_at <= ?
       AND (? IS NULL OR entity_type = ?)
     ORDER BY seq ASC
     LIMIT 500`,
  ).bind(input.from, input.to, input.entityType, input.entityType)
    .all<Omit<SoxRow, 'payload_json'>>();

  const totalRows = aggregate?.row_count ?? 0;
  const totalAmountCents = aggregate?.total_amount_cents ?? 0;
  const chainValid = verification.valid && verification.complete;
  const requestId = crypto.randomUUID();
  const generatedAt = nowSeconds();
  await env.DB.prepare(
    `INSERT INTO sox_report_requests
       (request_id, requested_by, from_time, to_time, entity_type, row_count,
        total_amount_cents, chain_valid, generated_at)
     VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)`,
  ).bind(
    requestId,
    input.requestedBy,
    input.from,
    input.to,
    input.entityType,
    totalRows,
    totalAmountCents,
    chainValid ? 1 : 0,
    generatedAt,
  ).run();

  return {
    requestId,
    requestedBy: input.requestedBy,
    period: { from: input.from, to: input.to },
    entityType: input.entityType,
    rowCount: totalRows,
    returnedRows: results.length,
    truncated: totalRows > results.length,
    totalAmountCents,
    chainIntegrity: verification,
    entries: results,
  };
}

export async function archiveExpiredForEntity(
  env: Env,
  entityType: SoxEntityType,
  now = nowSeconds(),
): Promise<{ archived: number; archiveKey: string | null }> {
  if (!ENTITY_TYPES.includes(entityType)) throw new Error('invalid entity type');
  const policy = await env.DB.prepare(
    'SELECT retention_days, legal_hold FROM sox_retention_policies WHERE entity_type = ?',
  ).bind(entityType).first<{ retention_days: number; legal_hold: number }>();
  if (!policy || policy.legal_hold === 1) return { archived: 0, archiveKey: null };

  const cutoffAt = now - policy.retention_days * 86400;
  const { results } = await env.DB.prepare(
    `SELECT seq, event_id, occurred_at, actor_ref, event_type, entity_type, entity_id,
            amount_cents, currency, payload_json, prev_hash, own_hash
     FROM sox_audit_events
     WHERE entity_type = ? AND occurred_at < ?
     ORDER BY seq ASC
     LIMIT 100`,
  ).bind(entityType, cutoffAt).all<SoxRow>();
  if (results.length === 0) return { archived: 0, archiveKey: null };

  const firstSeq = results[0].seq;
  const lastSeq = results[results.length - 1].seq;
  const body = results.map((row) => JSON.stringify(row)).join('\n') + '\n';
  const archiveSha256 = await sha256Hex(body);
  const archiveKey = `sox-archive/${entityType}/${firstSeq}-${lastSeq}.ndjson`;
  const stored = await env.ARCHIVE_BUCKET.put(archiveKey, body, {
    httpMetadata: { contentType: 'application/x-ndjson' },
    customMetadata: { entityType, firstSeq: String(firstSeq), lastSeq: String(lastSeq), sha256: archiveSha256 },
    onlyIf: new Headers({ 'If-None-Match': '*' }),
  });
  if (!stored) {
    const existing = await env.ARCHIVE_BUCKET.get(archiveKey);
    if (!existing) throw new Error('archive object exists but could not be read');
    if (await sha256Hex(await existing.text()) !== archiveSha256) {
      throw new Error('archive object conflict for deterministic key');
    }
  }

  const ranAt = nowSeconds();
  const runId = crypto.randomUUID();
  const lastRow = results[results.length - 1];
  await env.DB.batch([
    env.DB.prepare(
      `INSERT INTO sox_archive_runs
         (run_id, entity_type, cutoff_at, first_seq, last_seq, archived_rows,
          archive_key, archive_sha256, status, ran_at)
       VALUES (?, ?, ?, ?, ?, ?, ?, ?, 'completed', ?)
       ON CONFLICT(archive_key) DO NOTHING`,
    ).bind(runId, entityType, cutoffAt, firstSeq, lastSeq, results.length, archiveKey, archiveSha256, ranAt),
    env.DB.prepare(
      `INSERT INTO sox_audit_anchors
         (anchor_id, through_seq, chain_hash, archive_key, archive_sha256, recorded_at)
       VALUES (?, ?, ?, ?, ?, ?)
       ON CONFLICT(archive_key) DO NOTHING`,
    ).bind(crypto.randomUUID(), lastSeq, lastRow.own_hash, archiveKey, archiveSha256, ranAt),
  ]);
  return { archived: results.length, archiveKey };
}

export default {
  async fetch(request: Request, env: Env): Promise<Response> {
    if (!(await authorizeAuditor(request, env))) {
      return new Response('Unauthorized', { status: 401 });
    }
    const url = new URL(request.url);
    if (request.method === 'GET' && url.pathname === '/audit/verify') {
      const result = await verifyAndRecord(env.DB);
      return Response.json(result);
    }
    if (request.method === 'GET' && url.pathname === '/audit/report') {
      const from = Number(url.searchParams.get('from'));
      const to = Number(url.searchParams.get('to'));
      const rawEntity = url.searchParams.get('entityType');
      const entityType = rawEntity === null ? null : (rawEntity as SoxEntityType);
      if (entityType !== null && !ENTITY_TYPES.includes(entityType)) {
        return Response.json({ error: 'invalid entity type' }, { status: 400 });
      }
      try {
        const report = await generateSoxReport(env, {
          requestedBy: 'auditor-token',
          from,
          to,
          entityType,
        });
        return Response.json(report);
      } catch (error) {
        const message = error instanceof Error ? error.message : 'invalid request';
        return Response.json({ error: message }, { status: 400 });
      }
    }
    return new Response('Not Found', { status: 404 });
  },
} satisfies ExportedHandler<Env>;
```

## 3. Verification

```sql
WITH ordered AS (
  SELECT
    seq,
    prev_hash,
    LAG(own_hash) OVER (ORDER BY seq) AS previous_hash
  FROM sox_audit_events
)
SELECT seq, prev_hash, previous_hash
FROM ordered
WHERE prev_hash <> COALESCE(previous_hash, '0000000000000000000000000000000000000000000000000000000000000000')
ORDER BY seq
LIMIT 50;
```

```sql
SELECT own_hash, COUNT(*) AS copies
FROM sox_audit_events
GROUP BY own_hash
HAVING COUNT(*) > 1
LIMIT 50;
```

```sql
SELECT
  (SELECT COALESCE(MAX(seq), 0) FROM sox_audit_events) AS latest_seq,
  (SELECT COALESCE(MAX(through_seq), 0) FROM sox_audit_anchors) AS anchored_seq,
  (SELECT COALESCE(MAX(seq), 0) FROM sox_audit_events)
    - (SELECT COALESCE(MAX(through_seq), 0) FROM sox_audit_anchors) AS unanchored_rows;
```

```sql
SELECT run_id, started_at, finished_at, through_seq, checked_rows, result, broken_seq
FROM sox_verification_runs
WHERE result <> 'valid'
ORDER BY started_at DESC
LIMIT 50;
```

```sql
SELECT request_id, requested_by, from_time, to_time, entity_type, row_count,
       total_amount_cents, generated_at
FROM sox_report_requests
WHERE chain_valid = 0
ORDER BY generated_at DESC
LIMIT 50;
```

```sql
SELECT
  p.entity_type,
  p.retention_days,
  p.legal_hold,
  COUNT(e.seq) AS expired_unarchived
FROM sox_retention_policies p
JOIN sox_audit_events e
  ON e.entity_type = p.entity_type
 AND e.occurred_at < unixepoch() - p.retention_days * 86400
WHERE p.legal_hold = 0
  AND NOT EXISTS (
    SELECT 1
    FROM sox_archive_runs a
    WHERE a.entity_type = p.entity_type
      AND a.status = 'completed'
      AND e.seq BETWEEN a.first_seq AND a.last_seq
  )
GROUP BY p.entity_type, p.retention_days, p.legal_hold
LIMIT 50;
```

## Anti-patterns

- Claiming SOX Section 302 or 404 mandates hash-chained application logs. The rules require certification and management assessment of ICFR; logging is one possible control and must be scoped to financial reporting risks.
- Hashing only selected fields such as actor and payload while leaving amount, currency, entity or event type outside the digest. Any mutable field that matters to the control must be covered by canonical serialization.
- Reading the last sequence and hash, computing in JavaScript and inserting in a separate D1 call without a serializer. D1 rejects explicit transaction control statements, so use one Durable Object per chain or an equivalent single-writer design.
- Deleting rows from the audit chain to implement retention without a reviewed disposition procedure and backup. Archive bounded copies with recorded digests; keep legal holds separate.
- Exposing unauthenticated ingestion, verification or reporting endpoints, or taking `actorId` and `entityType` from untrusted request bodies without validation.
- Citing broker-dealer Rule 17a-4 or accountants' workpaper retention as a universal seven-year rule for application logs.

## Gotchas

- `blockConcurrencyWhile` has a 30-second timeout and resets the object when its callback throws. The example catches errors inside the callback and rethrows afterward; callers should retry transient failures with the same event ID so the unique constraint prevents duplicates.
- Chain verification is bounded to 20 pages of 500 rows per invocation by default (10,000 rows). A large chain returns `complete: false` and records an `incomplete` run; continue from `lastSeq` with the returned `lastHash` or schedule segmented verification. Incomplete verification must not be reported as full assurance.
- D1 read replication is opt-in via the Sessions API; default queries go to the primary and writes go to the primary. Do not assume regionally eventual consistency or toggle `smart_placement`.
- D1 limits a single query to 100 bound parameters, 30 seconds, 100 KB of SQL text and a 2 MB row; a query result is limited to 50 MB effective 4 November 2026. Keep payloads small and store large supporting documents in R2 with a reference in the event payload.
- Archive keys include the first and last sequence, and R2 writes use `If-None-Match: *`; a retry returns the existing object and compares digests instead of overwriting it. R2 bucket lock rules can protect archive objects for a configured period but can be removed by the account; they are not WORM storage.
- Report totals come from a SQL aggregate over the full matching range while the returned entry list is capped at 500 rows. The `truncated` flag and `rowCount` disclose the difference; do not present the returned rows as the complete period.

## Related

- [SOX compliance engineering controls](sox-compliance-engineering-controls.md)
- [SOC 2 audit log immutability with Workers and D1](soc2-audit-log-immutability-workers-d1.md)
- [Immutable audit log storage in R2 with Workers](workers-audit-log-immutable-r2.md)
- [Access control audit logging in Workers](workers-access-control-audit.md)
- [ISO 27001 internal audit process](iso-27001-internal-audit-process.md)
- [Document retention and legal hold](document-retention-legal-hold.md)
- [Data retention policy engineering](data-retention-policy-engineering.md)

## Sources

- Sarbanes-Oxley Act of 2002 (PCAOB copy): https://pcaobus.org/About/History/Documents/PDFs/Sarbanes_Oxley_Act_of_2002.pdf
- PCAOB AS 2201: https://pcaobus.org/oversight/standards/auditing-standards/details/AS2201
- 17 CFR 240.13a-15 (Cornell LII): https://www.law.cornell.edu/cfr/text/17/240.13a-15
- 17 CFR 229.308 (Cornell LII): https://www.law.cornell.edu/cfr/text/17/229.308
- 17 CFR 210.2-06 (Cornell LII): https://www.law.cornell.edu/cfr/text/17/210.2-06
- 18 U.S.C. 1519 (Cornell LII): https://www.law.cornell.edu/uscode/text/18/1519
- 18 U.S.C. 1520 (Cornell LII): https://www.law.cornell.edu/uscode/text/18/1520
- Cloudflare D1 platform limits: https://developers.cloudflare.com/d1/platform/limits/
- Cloudflare D1 SQL statements: https://developers.cloudflare.com/d1/sql-api/sql-statements/
- Cloudflare D1 read replication: https://developers.cloudflare.com/d1/best-practices/read-replication/
- Cloudflare D1 data security: https://developers.cloudflare.com/d1/reference/data-security/
- Cloudflare Durable Objects state API: https://developers.cloudflare.com/durable-objects/api/state/
- Cloudflare R2 bucket locks: https://developers.cloudflare.com/r2/buckets/bucket-locks/
- Cloudflare Workers limits: https://developers.cloudflare.com/workers/platform/limits/
