# HIPAA-Compliant Audit Logging in Cloudflare Workers with D1

Date: 2026-08-24 / Author: example.com / Status: production

## Status correction

Corrected on 2026-12-26 against 45 CFR 160.103 and 164.308(a)(1)(ii)(D), 164.312(b), 164.312(c), 164.316(b)(2)(i), HHS OCR guidance, NIST SP 800-66 Rev. 2, and Cloudflare D1, R2, Workers Cron Triggers and Workers limits documentation.

Earlier revisions said HIPAA requires a tamper-evident audit log for six years, treated application policy as the immutability mechanism because "D1 does not yet offer row-level write locks", claimed R2 has no native object expiry, described archival files as Parquet-compatible, asserted that a Cron Trigger has a 30-second CPU limit on the free plan and 15 minutes on the paid plan, mixed millisecond and second timestamps, used a 5,000-row `IN` delete list, and treated R2 archive deletion as an atomic companion to D1 deletion. Corrected positions:

- **Audit controls and retention are distinct**: 164.312(b) requires mechanisms that record and examine activity in information systems that contain or use ePHI; 164.312(c)(1) requires policies protecting ePHI from improper alteration or destruction, with an addressable authentication mechanism in 164.312(c)(2); 164.308(a)(1)(ii)(D) requires regular review of information system activity. 164.316(b)(2)(i) requires retaining Subpart C documentation for six years from creation or the date last in effect, whichever is later. That is not a blanket six-year retention floor for every application log line; set log retention from a documented schedule covering ePHI, documentation, legal holds, state law and investigation needs.
- **D1 write behavior**: D1 supports SQLite triggers (`CREATE TRIGGER` examples appear in Cloudflare's D1 documentation), so append-only triggers are available as defense in depth. D1 rows remain editable by a principal with schema or account access, and triggers can be dropped; do not describe a D1 table secured only by application policy or triggers as tamper-proof. D1 also rejects transaction-control statements through bindings; use `batch()` for atomic multi-statement D1 writes.
- **Archive format and R2 lifecycle**: archive rows as newline-delimited JSON (NDJSON) objects, not Parquet. R2 supports object lifecycle rules that can delete objects after a configured period, typically within 24 hours of expiration, and R2 bucket lock rules that prevent deletion or overwriting for a configured period or indefinitely. Bucket lock rules can be removed; neither feature is immutable WORM storage by itself, and lifecycle expiry must follow the documented retention schedule and legal-hold review.
- **Cron limits and local testing**: Workers Free has 10 ms CPU per invocation; Workers Paid defaults to 30 seconds CPU for HTTP requests and Cron Triggers under one hour, can raise the HTTP/Cron-under-one-hour limit to 5 minutes, and gives Cron Triggers at intervals of one hour or more a 15-minute CPU limit. All Cron invocations have a 15-minute wall-time limit. Test locally with `/cdn-cgi/local/scheduled` on the local development server; the older `__scheduled` path is not the current documented endpoint.
- **Correct batching and atomicity**: D1 allows at most 100 bound parameters per query and 30 seconds per query, so a delete with thousands of placeholders fails; archive and delete in bounded batches and delete by a two-parameter sequence range after writing the object and recording its metadata. R2 and D1 do not share a transaction: if the Worker crashes after the R2 write and before the D1 delete, the next run must deterministically overwrite the same archive key and retry the D1 batch. If it crashes after deleting from D1 but before recording the archive object, the evidence is lost, so record archive metadata before deleting rows and verify the R2 write result.
- **Consistent timestamps and explicit columns**: use Unix seconds everywhere, convert to UTC with `datetime(..., 'unixepoch')` only for display, and select explicit columns instead of `SELECT *`. Derive the actor and resource reference from authenticated context; do not log PHI values, credentials or full request bodies.
- **Cloudflare BAA boundary**: the current Cloudflare HIPAA page states that a BAA is available to Enterprise-level customers and must be executed before PHI is processed; Workers, D1, R2, Durable Objects, KV, Queues and Logs appear in the current in-scope list. Confirm the signed BAA and scope before sending ePHI to any service or external destination.
- **Code and evidence**: replaced the unbounded archive loop and mixed-unit schema with `access_logs`, `audit_archive_runs`, `audit_archive_objects` and `audit_archive_lock`, a lease-protected R2/D1 batching helper, six Verification SQL queries, relative Related links and official sources.

## Symptom / Use-case

A healthcare Worker writes PHI access events to a D1 `access_logs` table and runs a weekly Cron Trigger to move old events to R2 before deleting them from D1. The original archive code selected thousands of rows, wrote an NDJSON file, and deleted rows with a placeholder list built from every id. D1 rejected the delete when the archive exceeded the parameter limit, leaving some archives written without corresponding deletions and no record of which rows were archived.

The platform needs an append-oriented D1 event table, a Cron archival job that takes a lease to avoid overlapping runs, deterministic NDJSON archives keyed by sequence range, archive metadata recorded before deletion, bounded D1 batches and evidence queries showing recent events, archive coverage, failed runs and oldest unarchived rows.

## Context

Key requirements in force on 26 December 2026:

- **45 CFR 164.312(b)**: mechanisms that record and examine activity in systems containing or using ePHI.
- **45 CFR 164.312(c)(1)-(2)**: protect ePHI from improper alteration or destruction; addressable mechanism to authenticate ePHI.
- **45 CFR 164.308(a)(1)(ii)(D)**: regular review of information system activity such as audit logs, access reports and incident tracking reports.
- **45 CFR 164.316(b)(2)(i)**: six-year retention of Subpart C required documentation from creation or last in effect.
- **45 CFR 160.103**: logs containing patient identifiers are ePHI.
- **Cloudflare platform**: D1 maximum 100 bound parameters and 30-second SQL query, 100 KB statement and database size limits; D1 `batch()` transactions; R2 object lifecycle rules and bucket lock rules; Workers Cron 15-minute wall-time limit and plan-dependent CPU limits; local Cron testing endpoint `/cdn-cgi/local/scheduled`; Enterprise-level BAA and in-scope services.

## 1. Schema — Access Logs, Archive Runs, Archive Objects and Lease

```sql
-- migrations/0001_workers_hipaa_audit_log.sql
PRAGMA foreign_keys = ON;

CREATE TABLE IF NOT EXISTS access_logs (
  seq            INTEGER PRIMARY KEY AUTOINCREMENT,
  id             TEXT NOT NULL UNIQUE CHECK (length(trim(id)) > 0),
  occurred_at    INTEGER NOT NULL CHECK (occurred_at > 0),
  actor_ref      TEXT NOT NULL CHECK (length(trim(actor_ref)) > 0),
  resource_type  TEXT NOT NULL CHECK (length(trim(resource_type)) > 0),
  resource_ref   TEXT NOT NULL CHECK (length(trim(resource_ref)) > 0),
  action         TEXT NOT NULL CHECK (action IN (
                   'read',
                   'create',
                   'update',
                   'delete',
                   'export',
                   'admin_action',
                   'access_denied'
                 )),
  outcome        TEXT NOT NULL CHECK (outcome IN ('success', 'failure', 'denied')),
  phi_accessed   INTEGER NOT NULL CHECK (phi_accessed IN (0, 1)),
  source_ref     TEXT,
  correlation_id TEXT NOT NULL CHECK (length(trim(correlation_id)) > 0),
  created_at     INTEGER NOT NULL DEFAULT (unixepoch())
);
CREATE INDEX IF NOT EXISTS idx_access_logs_occurred
  ON access_logs(occurred_at);
CREATE INDEX IF NOT EXISTS idx_access_logs_actor
  ON access_logs(actor_ref, occurred_at DESC);
CREATE INDEX IF NOT EXISTS idx_access_logs_resource
  ON access_logs(resource_type, resource_ref, occurred_at DESC);

CREATE TABLE IF NOT EXISTS audit_archive_runs (
  id               TEXT PRIMARY KEY,
  started_at       INTEGER NOT NULL CHECK (started_at > 0),
  finished_at      INTEGER,
  lease_expires_at INTEGER NOT NULL CHECK (lease_expires_at >= started_at),
  status           TEXT NOT NULL DEFAULT 'running'
                   CHECK (status IN ('running', 'complete', 'failed')),
  rows_archived    INTEGER NOT NULL DEFAULT 0 CHECK (rows_archived >= 0),
  last_seq         INTEGER CHECK (last_seq IS NULL OR last_seq > 0),
  error_summary    TEXT,
  created_at       INTEGER NOT NULL DEFAULT (unixepoch()),
  CHECK ((status = 'running' AND finished_at IS NULL)
      OR (status != 'running' AND finished_at IS NOT NULL)),
  CHECK (status != 'complete' OR last_seq IS NOT NULL OR rows_archived = 0),
  CHECK (status != 'failed' OR length(trim(COALESCE(error_summary, ''))) > 0)
);
CREATE INDEX IF NOT EXISTS idx_audit_archive_runs_started
  ON audit_archive_runs(started_at DESC);

CREATE TABLE IF NOT EXISTS audit_archive_objects (
  object_key        TEXT PRIMARY KEY CHECK (length(trim(object_key)) > 0),
  first_seq         INTEGER NOT NULL CHECK (first_seq > 0),
  last_seq          INTEGER NOT NULL,
  row_count         INTEGER NOT NULL CHECK (row_count > 0),
  content_sha256    TEXT NOT NULL CHECK (length(content_sha256) = 64),
  first_occurred_at INTEGER NOT NULL CHECK (first_occurred_at > 0),
  last_occurred_at  INTEGER NOT NULL CHECK (last_occurred_at > 0),
  archived_at       INTEGER NOT NULL CHECK (archived_at > 0),
  verified_at       INTEGER,
  created_at        INTEGER NOT NULL DEFAULT (unixepoch()),
  CHECK (last_seq >= first_seq),
  CHECK (last_occurred_at >= first_occurred_at)
);
CREATE INDEX IF NOT EXISTS idx_audit_archive_objects_seq
  ON audit_archive_objects(last_seq DESC);

CREATE TABLE IF NOT EXISTS audit_archive_lock (
  lock_name        TEXT PRIMARY KEY CHECK (lock_name = 'archive'),
  holder_ref       TEXT NOT NULL CHECK (length(trim(holder_ref)) > 0),
  lease_expires_at INTEGER NOT NULL,
  updated_at       INTEGER NOT NULL DEFAULT (unixepoch())
);
```

`access_logs` is the active log; archive rows are moved to R2 and recorded in `audit_archive_objects`. `audit_archive_lock` provides a single-row lease acquired with an upsert so concurrent Cron runs do not archive and delete the same rows. `audit_archive_runs` records each attempt, including a failed run with a short non-PHI error summary.

## 2. TypeScript — Access Logging and Lease-Protected Archival

```typescript
export interface Env {
  DB: D1Database;
  AUDIT_ARCHIVE: R2Bucket;
}

export type AccessAction =
  | 'read'
  | 'create'
  | 'update'
  | 'delete'
  | 'export'
  | 'admin_action'
  | 'access_denied';

export type AccessOutcome = 'success' | 'failure' | 'denied';

export interface AccessLogInput {
  occurredAt?: number;
  actorRef: string;
  resourceType: string;
  resourceRef: string;
  action: AccessAction;
  outcome: AccessOutcome;
  phiAccessed: boolean;
  sourceRef?: string | null;
  correlationId: string;
}

interface AccessLogRow {
  seq: number;
  id: string;
  occurred_at: number;
  actor_ref: string;
  resource_type: string;
  resource_ref: string;
  action: AccessAction;
  outcome: AccessOutcome;
  phi_accessed: number;
  source_ref: string | null;
  correlation_id: string;
}

function requireText(value: string, field: string, maxLength = 300): string {
  const trimmed = value.trim();
  if (!trimmed || trimmed.length > maxLength) {
    throw new Error(`${field} must be between 1 and ${maxLength} characters`);
  }
  return trimmed;
}

export async function sha256Hex(value: string): Promise<string> {
  const digest = await crypto.subtle.digest('SHA-256', new TextEncoder().encode(value));
  return Array.from(new Uint8Array(digest), (byte) => byte.toString(16).padStart(2, '0')).join('');
}

export async function recordAuditLog(
  env: Env,
  input: AccessLogInput,
  now = Math.floor(Date.now() / 1000),
): Promise<string> {
  const occurredAt = input.occurredAt ?? now;
  if (!Number.isInteger(occurredAt) || occurredAt <= 0) {
    throw new Error('occurredAt must be a positive Unix timestamp');
  }
  const actions: AccessAction[] = [
    'read',
    'create',
    'update',
    'delete',
    'export',
    'admin_action',
    'access_denied',
  ];
  const outcomes: AccessOutcome[] = ['success', 'failure', 'denied'];
  if (!actions.includes(input.action)) throw new Error('invalid access action');
  if (!outcomes.includes(input.outcome)) throw new Error('invalid access outcome');
  const id = crypto.randomUUID();
  await env.DB.prepare(
    `INSERT INTO access_logs
       (id, occurred_at, actor_ref, resource_type, resource_ref,
        action, outcome, phi_accessed, source_ref, correlation_id)
     VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)`,
  )
    .bind(
      id,
      occurredAt,
      requireText(input.actorRef, 'actorRef'),
      requireText(input.resourceType, 'resourceType', 120),
      requireText(input.resourceRef, 'resourceRef'),
      input.action,
      input.outcome,
      input.phiAccessed ? 1 : 0,
      input.sourceRef ? input.sourceRef.trim().slice(0, 200) : null,
      requireText(input.correlationId, 'correlationId', 120),
    )
    .run();
  return id;
}

export async function archiveBefore(
  env: Env,
  cutoffEpochSeconds: number,
  now = Math.floor(Date.now() / 1000),
  batchSize = 100,
  leaseSeconds = 600,
): Promise<{ skipped: boolean; rowsArchived: number; lastSeq: number | null }> {
  if (!Number.isInteger(cutoffEpochSeconds) || cutoffEpochSeconds <= 0) {
    throw new Error('cutoffEpochSeconds must be a positive Unix timestamp');
  }
  if (!Number.isInteger(batchSize) || batchSize < 1 || batchSize > 100) {
    throw new Error('batchSize must be between 1 and 100');
  }
  const holderRef = crypto.randomUUID();
  const leaseExpiresAt = now + leaseSeconds;
  const acquired = await env.DB.prepare(
    `INSERT INTO audit_archive_lock (lock_name, holder_ref, lease_expires_at, updated_at)
     VALUES ('archive', ?, ?, ?)
     ON CONFLICT(lock_name) DO UPDATE SET
       holder_ref = excluded.holder_ref,
       lease_expires_at = excluded.lease_expires_at,
       updated_at = excluded.updated_at
     WHERE audit_archive_lock.lease_expires_at <= ?
     RETURNING lock_name`,
  )
    .bind(holderRef, leaseExpiresAt, now, now)
    .first<{ lock_name: string }>();
  if (!acquired) return { skipped: true, rowsArchived: 0, lastSeq: null };

  const runId = crypto.randomUUID();
  let totalArchived = 0;
  let lastArchivedSeq: number | null = null;
  try {
    await env.DB.prepare(
      `INSERT INTO audit_archive_runs
         (id, started_at, lease_expires_at, status, rows_archived)
       VALUES (?, ?, ?, 'running', 0)`,
    )
      .bind(runId, now, leaseExpiresAt)
      .run();

    let afterSeq = 0;
    while (true) {
      const { results } = await env.DB.prepare(
        `SELECT seq, id, occurred_at, actor_ref, resource_type, resource_ref,
                action, outcome, phi_accessed, source_ref, correlation_id
           FROM access_logs
          WHERE occurred_at < ?
            AND seq > ?
          ORDER BY seq ASC
          LIMIT ?`,
      )
        .bind(cutoffEpochSeconds, afterSeq, batchSize)
        .all<AccessLogRow>();
      if (results.length === 0) break;

      const rows = results.map((row) => ({
        seq: row.seq,
        id: row.id,
        occurred_at: row.occurred_at,
        actor_ref: row.actor_ref,
        resource_type: row.resource_type,
        resource_ref: row.resource_ref,
        action: row.action,
        outcome: row.outcome,
        phi_accessed: row.phi_accessed,
        source_ref: row.source_ref,
        correlation_id: row.correlation_id,
      }));
      const body = rows.map((row) => JSON.stringify(row)).join('\n') + '\n';
      const firstSeq = rows[0].seq;
      const lastSeq = rows[rows.length - 1].seq;
      const objectKey = `hipaa-audit/archive/${firstSeq}-${lastSeq}.ndjson`;
      const contentSha256 = await sha256Hex(body);
      const putResult = await env.AUDIT_ARCHIVE.put(objectKey, body, {
        httpMetadata: { contentType: 'application/x-ndjson' },
        customMetadata: { sha256: contentSha256 },
      });
      if (putResult.size !== new TextEncoder().encode(body).byteLength) {
        throw new Error('archive object size mismatch');
      }
      const batchResult = await env.DB.batch([
        env.DB.prepare(
          `INSERT INTO audit_archive_objects
             (object_key, first_seq, last_seq, row_count, content_sha256,
              first_occurred_at, last_occurred_at, archived_at)
           VALUES (?, ?, ?, ?, ?, ?, ?, ?)
           ON CONFLICT(object_key) DO NOTHING`,
        ).bind(
          objectKey,
          firstSeq,
          lastSeq,
          rows.length,
          contentSha256,
          rows[0].occurred_at,
          rows[rows.length - 1].occurred_at,
          Math.floor(Date.now() / 1000),
        ),
        env.DB.prepare(
          `DELETE FROM access_logs WHERE seq >= ? AND seq <= ?`,
        ).bind(firstSeq, lastSeq),
        env.DB.prepare(
          `UPDATE audit_archive_runs
              SET rows_archived = rows_archived + ?, last_seq = ?, lease_expires_at = ?
            WHERE id = ?`,
        ).bind(rows.length, lastSeq, Math.floor(Date.now() / 1000) + leaseSeconds, runId),
        env.DB.prepare(
          `UPDATE audit_archive_lock
              SET lease_expires_at = ?, updated_at = ?
            WHERE holder_ref = ?`,
        ).bind(
          Math.floor(Date.now() / 1000) + leaseSeconds,
          Math.floor(Date.now() / 1000),
          holderRef,
        ),
      ]);
      if (batchResult.some((result) => !result.success)) {
        throw new Error('D1 archive batch failed');
      }
      totalArchived += rows.length;
      lastArchivedSeq = lastSeq;
      afterSeq = lastSeq;
      if (rows.length < batchSize) break;
    }

    await env.DB.prepare(
      `UPDATE audit_archive_runs
          SET status = 'complete', finished_at = ?, rows_archived = ?, last_seq = ?
        WHERE id = ?`,
    )
      .bind(Math.floor(Date.now() / 1000), totalArchived, lastArchivedSeq, runId)
      .run();
    return { skipped: false, rowsArchived: totalArchived, lastSeq: lastArchivedSeq };
  } catch {
    await env.DB.prepare(
      `UPDATE audit_archive_runs
          SET status = 'failed', finished_at = ?, error_summary = ?
        WHERE id = ?`,
    )
      .bind(Math.floor(Date.now() / 1000), 'archive batch failed', runId)
      .run();
    throw new Error('archive run failed');
  } finally {
    await env.DB.prepare(`DELETE FROM audit_archive_lock WHERE holder_ref = ?`)
      .bind(holderRef)
      .run();
  }
}
```

`recordAuditLog` is awaited by the request path; if it throws, return an error instead of returning ePHI, because an access that was not logged should not silently succeed. `archiveBefore` receives the cutoff from the entity's documented retention policy rather than hardcoding a legal period. Each batch writes a deterministic NDJSON object keyed by sequence range, records its digest, deletes exactly that sequence range and updates the run row in one D1 `batch()`; `ON CONFLICT DO NOTHING` makes retries after a crash idempotent. The lease prevents overlapping Cron runs; a stale lease expires after 600 seconds and is visible in the runs query.

## 3. Verification

```sql
-- 1. Access events recorded in the last 24 hours.
SELECT datetime(occurred_at, 'unixepoch') AS occurred_utc,
       actor_ref, resource_type, resource_ref, action, outcome, phi_accessed
  FROM access_logs
 WHERE occurred_at >= unixepoch('now') - 86400
 ORDER BY seq DESC
 LIMIT 100;

-- 2. Oldest unarchived events.
SELECT seq, datetime(occurred_at, 'unixepoch') AS occurred_utc,
       actor_ref, resource_type, action, outcome, phi_accessed
  FROM access_logs
 ORDER BY occurred_at ASC, seq ASC
 LIMIT 20;

-- 3. Archive runs and stale or failed runs.
SELECT id, status, rows_archived, last_seq,
       datetime(started_at, 'unixepoch') AS started_utc,
       datetime(finished_at, 'unixepoch') AS finished_utc,
       datetime(lease_expires_at, 'unixepoch') AS lease_expires_utc,
       error_summary
  FROM audit_archive_runs
 WHERE status IN ('running', 'failed')
 ORDER BY started_at DESC
 LIMIT 50;

-- 4. Archive objects not yet verified.
SELECT object_key, first_seq, last_seq, row_count, content_sha256,
       datetime(first_occurred_at, 'unixepoch') AS first_occurred_utc,
       datetime(last_occurred_at, 'unixepoch') AS last_occurred_utc,
       datetime(archived_at, 'unixepoch') AS archived_utc
  FROM audit_archive_objects
 WHERE verified_at IS NULL
 ORDER BY last_seq DESC
 LIMIT 50;

-- 5. Archive coverage summary by run status.
SELECT status, COUNT(*) AS runs, SUM(rows_archived) AS rows_archived
  FROM audit_archive_runs
 GROUP BY status
 ORDER BY status;

-- 6. Total active vs archived rows.
SELECT (SELECT COUNT(*) FROM access_logs) AS active_rows,
       (SELECT COUNT(*) FROM audit_archive_objects) AS archive_objects,
       (SELECT COALESCE(SUM(row_count), 0) FROM audit_archive_objects) AS archived_rows;
```

Review the oldest unarchived rows and failed or long-running runs after each Cron invocation. The archive object digest can be re-computed by an offline verifier that lists the R2 prefix and compares `content_sha256`; R2 object lifecycle rules should not delete those objects until the documented retention period and legal-hold review allow it.

## Anti-patterns

- **Building a `DELETE ... WHERE id IN (?, ?, ...)` list from a large archive batch** — D1 limits queries to 100 bound parameters. Delete by the two-parameter sequence range after writing and recording the archive object, and keep batches within the row and query limits.
- **Using application policy alone as the immutability control** — D1 triggers and access separation help, but application convention and dropped triggers do not stop an administrator from changing rows. Match integrity controls to the risk analysis and retain independent evidence where needed.
- **Writing to R2 and deleting from D1 without recording object metadata first** — if D1 deletion commits before the object metadata exists, the audit trail loses evidence. Write the R2 object, insert archive metadata and delete the rows in the correct order with idempotent keys.
- **Overlapping Cron runs** — a Singleton Cron schedule can still overlap with manual invocations or retries. Use a lease and check it before archiving.
- **Calling R2 lifecycle or bucket locks "WORM"** — lifecycle rules expire objects, and bucket lock rules can be removed. Document the retention schedule and test legal-hold controls.
- **Mixing milliseconds and seconds** — use Unix seconds in schema, queries and TypeScript; `datetime(..., 'unixepoch')` expects seconds unless the `'unixepoch'` modifier is paired with the right units.
- **Logging PHI content or request bodies** — record actor, resource reference, action, outcome and correlation ID, not patient names, diagnoses, payloads, credentials or tokens.

## Gotchas

- **D1 batch statements are individually bounded** — `batch()` runs in a transaction, but each statement still obeys the 100-bound-parameter and 30-second query limits; do not put an unbounded archive operation into one statement.
- **`ON CONFLICT DO NOTHING` hides key collisions** — deterministic keys are `firstSeq-lastSeq`; if the same key exists with different content, the archive object metadata may not match the stored bytes. Verify the R2 object digest as part of periodic review.
- **R2 `put` and D1 `batch()` are not one transaction** — the code writes R2 first, records metadata and deletes rows in D1 next. A crash after R2 write and before D1 batch leaves rows in place; the next run overwrites the same key and retries. A crash after the D1 batch leaves metadata and rows deleted; the next run continues with later rows.
- **Workers Cron limits vary by plan and interval** — Workers Free has 10 ms CPU; Workers Paid defaults to 30 seconds and can raise HTTP and Cron-under-one-hour CPU to 5 minutes; one-hour-or-longer Cron Triggers have a 15-minute CPU limit; wall time is capped at 15 minutes. Keep each invocation bounded and let the next scheduled run continue.
- **Local Cron testing uses `/cdn-cgi/local/scheduled`** — start local development with scheduled testing enabled and request that path, optionally passing a `cron` query parameter; do not rely on the removed `__scheduled` path.
- **D1 read replication is opt-in** — without the Sessions API, D1 routes queries to the primary database; if you opt into Sessions API for latency, use `first-primary` or a suitable bookmark for compliance reads so reports see committed writes. Writes go to the primary database.
- **Retention cutoff must be documented** — pass a cutoff derived from the entity's retention policy, legal holds and investigation needs; do not encode six years as an automatic per-row TTL based on a misreading of 164.316(b)(2)(i).
- **BAA and service scope** — Cloudflare's current HIPAA page states BAA availability is for Enterprise-level customers and lists in-scope services. Confirm the signed BAA, account plan and any external archive destination before writing ePHI or PHI-bearing logs.

## Related

- [HIPAA Audit Controls](hipaa-audit-controls.md)
- [HIPAA Compliance](hipaa-compliance.md)
- [HIPAA PHI Handling](hipaa-phi-handling.md)
- [HIPAA Technical Safeguards](hipaa-technical-safeguards.md)
- [HIPAA Immutable PHI Access Log — D1 + Workers](hipaa-immutable-access-log-d1-workers.md)
- [HIPAA PHI Access Logging with Workers + D1](workers-hipaa-phi-access-logging-d1.md)
- [HIPAA Technical Safeguards for Web APIs](hipaa-technical-safeguards-web-api.md)
- [Immutable Audit Log with Cloudflare R2](workers-audit-log-immutable-r2.md)
- [Mandatory Audit Log](audit-log-mandatory.md)

## Sources

- 45 CFR Part 164 Subpart C, Security Standards: https://www.ecfr.gov/current/title-45/subtitle-A/subchapter-C/part-164/subpart-C
- 45 CFR Part 164, Security and Privacy: https://www.ecfr.gov/current/title-45/subtitle-A/subchapter-C/part-164
- 45 CFR Part 160, general administrative requirements: https://www.ecfr.gov/current/title-45/subtitle-A/subchapter-C/part-160
- HHS HIPAA Security Rule: https://www.hhs.gov/hipaa/for-professionals/security/index.html
- HHS HIPAA Security Rule guidance: https://www.hhs.gov/hipaa/for-professionals/security/guidance/index.html
- NIST SP 800-66 Rev. 2, Implementing the HIPAA Security Rule: https://csrc.nist.gov/pubs/sp/800/66/r2/final
- Cloudflare D1 documentation: https://developers.cloudflare.com/d1/
- Cloudflare D1 SQL statements and supported features: https://developers.cloudflare.com/d1/sql-api/sql-statements/
- Cloudflare D1 limits: https://developers.cloudflare.com/d1/platform/limits/
- Cloudflare D1 read replication: https://developers.cloudflare.com/d1/best-practices/read-replication/
- Cloudflare R2 object lifecycles: https://developers.cloudflare.com/r2/buckets/object-lifecycles/
- Cloudflare R2 bucket locks: https://developers.cloudflare.com/r2/buckets/bucket-locks/
- Cloudflare Workers Cron Triggers: https://developers.cloudflare.com/workers/configuration/cron-triggers/
- Cloudflare Workers limits: https://developers.cloudflare.com/workers/platform/limits/
- Cloudflare HIPAA FAQs and BAA information: https://www.cloudflare.com/trust-hub/compliance-resources/hipaa/
