# HIPAA Immutable PHI Access Log — D1 + Workers

Date: 2026-08-23 / Author: example.com / Status: production

## Status correction

Corrected on 2026-12-26 against 45 CFR 160.103 and 164.308(a)(1)(ii)(D), 164.312(b), 164.312(c) and 164.316(b)(2)(i), HHS OCR guidance, NIST SP 800-66 Rev. 2, and Cloudflare D1, Durable Objects, R2 and Workers limits documentation.

Earlier revisions said D1 has no row-level immutability or trigger support, claimed a separate read-only D1 binding with no INSERT or DELETE could be exposed to the API layer, asserted that a mutable audit log fails an OCR audit, stored the last hash in Durable Object memory and then wrote it to D1 and Durable Object storage without atomicity, read actor and patient identifiers directly from untrusted request headers, and described R2 Object Lock or six-year log retention as a universal HIPAA requirement. Corrected positions:

- **D1 supports SQLite triggers**: D1's documentation shows `CREATE TRIGGER` examples, so `BEFORE UPDATE` and `BEFORE DELETE` abort triggers are valid SQLite schema objects. They are a useful defense against accidental application changes, not an immutable ledger: anyone with schema or admin access can drop a trigger or edit rows. D1 itself does not guarantee per-row WORM storage or prevent a privileged principal from rewriting history.
- **Read-only bindings are not a D1 binding feature**: D1's Workers Binding API exposes database queries through a `D1Database` binding; it does not document a read-only binding mode that removes INSERT, UPDATE or DELETE. D1 HTTP API tokens distinguish read and edit scopes, and API/UI permissions are enforced at the account layer, but a Worker binding still exposes SQL execution. Use schema constraints and triggers, separate databases or accounts for stronger separation, least-privilege account administration, exports, anchoring and review rather than assuming a checkbox binding prevents writes.
- **Tamper evidence is a risk-based control, not a quoted rule**: 164.312(b) requires hardware, software and/or procedural mechanisms that record and examine activity in systems containing or using ePHI, and 164.312(c) requires policies and procedures protecting ePHI from improper alteration or destruction with an addressable mechanism to corroborate integrity. Hash chaining, anchors and independent review support those outcomes. The rule does not use the phrase "OCR audit fails" for mutable logs, and 164.316(b)(2)(i) requires retaining Subpart C documentation for six years, not every application log line for a fixed period.
- **A local hash chain needs an independent anchor**: hashing each row with the previous row's hash detects an inconsistent edit only if the verifier has a trusted reference. An attacker or administrator who can rewrite the entire table and recompute hashes from the genesis value can produce a self-consistent forged chain. Periodically export the latest sequence and row hash to an independent, access-controlled destination, obtain a signed or independently stored digest, and record that anchor reference in `audit_chain_anchors`. Even then, protect the anchor and the database under different administrative control where the risk analysis requires it.
- **Do not rely on in-memory chain state**: `blockConcurrencyWhile` blocks other events to one Durable Object while the callback runs and has a 30-second timeout; if the callback throws, the object is reset. Reading the previous hash from D1 inside the serialized block and computing the next hash before insert avoids a split write between D1 and Durable Object storage. A single Durable Object serializes one chain; sharding across objects creates separate chains that each need their own ordering and anchors.
- **Authenticate before logging identity**: do not take `actor_ref` or `patient_ref` from arbitrary `X-User-Id` or `X-Patient-Id` request headers. Derive the actor from a validated session or signed identity token and the patient reference from an internal pseudonymous mapping; log sufficient context to reconstruct access without copying clinical content.
- **Timestamps and retention**: store Unix seconds generated from a trusted clock; use `datetime(..., 'unixepoch')` only for display. A six-year documentation retention schedule may include audit evidence, but log retention must be set by a documented policy that considers Subpart C documentation, ePHI retention, legal holds, state law and investigation needs. D1 has no native TTL; archived exports to R2 can use object lifecycle rules, while R2 bucket lock rules are retention rules that can be removed, not immutable WORM storage.
- **Cloudflare governance**: the current Cloudflare HIPAA page states that Cloudflare enters a BAA with Enterprise-level customers before PHI is processed and lists Workers, D1, Durable Objects, R2 and Logs among in-scope services. Confirm the executed BAA, account configuration and destination BAAs before routing ePHI.
- **Code and evidence**: replaced the Durable Object memory pattern and string pseudo-verification with `phi_access_log`, `audit_chain_anchors` and `audit_chain_verifications`, a serialized Durable Object append path using D1 as the chain source, a Node-compatible verification function, six Verification SQL queries, relative Related links and official sources.

## Symptom / Use-case

A healthcare Worker needs an audit record of every ePHI access that can survive accidental edits and give an auditor repeatable evidence that the log has not been silently altered. The previous example relied on a Durable Object field for the previous hash and on the application never issuing UPDATE or DELETE. After a deployment restart, the chain head did not match D1, and no one could show whether rows had been deleted or the in-memory value had simply been lost.

The platform needs append-only D1 events for PHI reads, writes, exports and denials; a single serialized append path that reads the prior hash from D1 inside the concurrency guard; and a verification routine that recomputes the chain and records results, with periodic anchors kept outside the mutable database.

## Context

Key requirements in force on 26 December 2026:

- **45 CFR 164.312(b)**: audit controls require mechanisms that record and examine activity in information systems that contain or use ePHI.
- **45 CFR 164.308(a)(1)(ii)(D)**: regularly review records of information system activity such as audit logs, access reports and incident tracking reports.
- **45 CFR 164.312(c)(1)-(2)**: integrity policies protecting ePHI from improper alteration or destruction, with an addressable mechanism to corroborate integrity.
- **45 CFR 164.316(b)(2)(i)**: retain Subpart C required documentation for six years from creation or the date last in effect, whichever is later.
- **45 CFR 160.103**: audit records that identify patients are ePHI and need appropriate safeguards.
- **Cloudflare platform**: D1 executes SQLite-compatible SQL including `CREATE TRIGGER` and `RETURNING`, rejects transaction-control statements through bindings, limits each query to 100 bound parameters and 30 seconds, and supports Durable Objects with `blockConcurrencyWhile`. R2 bucket lock rules prevent deletion or overwriting for a configured period but can be removed; R2 object lifecycle rules can expire objects.

## 1. Schema — Append-Only Access Log, Anchors and Verification Runs

```sql
-- migrations/0001_phi_access_chain.sql
PRAGMA foreign_keys = ON;

CREATE TABLE IF NOT EXISTS phi_access_log (
  seq            INTEGER PRIMARY KEY AUTOINCREMENT,
  event_id       TEXT NOT NULL UNIQUE CHECK (length(trim(event_id)) > 0),
  occurred_at    INTEGER NOT NULL CHECK (occurred_at > 0),
  recorded_at    INTEGER NOT NULL DEFAULT (unixepoch()),
  actor_ref      TEXT NOT NULL CHECK (length(trim(actor_ref)) > 0),
  actor_role     TEXT NOT NULL CHECK (length(trim(actor_role)) > 0),
  patient_ref    TEXT NOT NULL CHECK (length(trim(patient_ref)) > 0),
  resource_ref   TEXT NOT NULL CHECK (length(trim(resource_ref)) > 0),
  action         TEXT NOT NULL CHECK (action IN ('read', 'create', 'update', 'delete', 'export')),
  outcome        TEXT NOT NULL CHECK (outcome IN ('success', 'denied', 'error')),
  source_ref     TEXT,
  correlation_id TEXT NOT NULL CHECK (length(trim(correlation_id)) > 0),
  prev_hash      TEXT NOT NULL CHECK (prev_hash = 'GENESIS' OR length(prev_hash) = 64),
  row_hash       TEXT NOT NULL CHECK (length(row_hash) = 64),
  hash_version   INTEGER NOT NULL DEFAULT 1 CHECK (hash_version = 1)
);
CREATE INDEX IF NOT EXISTS idx_phi_access_log_occurred
  ON phi_access_log(occurred_at DESC);
CREATE INDEX IF NOT EXISTS idx_phi_access_log_actor
  ON phi_access_log(actor_ref, occurred_at DESC);
CREATE INDEX IF NOT EXISTS idx_phi_access_log_resource
  ON phi_access_log(resource_ref, occurred_at DESC);

CREATE TRIGGER IF NOT EXISTS phi_access_log_no_update
  BEFORE UPDATE ON phi_access_log
BEGIN
  SELECT RAISE(ABORT, 'phi_access_log rows are append-only');
END;

CREATE TRIGGER IF NOT EXISTS phi_access_log_no_delete
  BEFORE DELETE ON phi_access_log
BEGIN
  SELECT RAISE(ABORT, 'phi_access_log rows are append-only');
END;

CREATE TABLE IF NOT EXISTS audit_chain_anchors (
  id                TEXT PRIMARY KEY,
  anchored_seq      INTEGER NOT NULL REFERENCES phi_access_log(seq),
  anchored_row_hash TEXT NOT NULL CHECK (length(anchored_row_hash) = 64),
  external_ref      TEXT NOT NULL CHECK (length(trim(external_ref)) > 0),
  anchor_digest     TEXT NOT NULL CHECK (length(anchor_digest) = 64),
  signer_ref        TEXT NOT NULL CHECK (length(trim(signer_ref)) > 0),
  anchored_at       INTEGER NOT NULL CHECK (anchored_at > 0),
  created_at        INTEGER NOT NULL DEFAULT (unixepoch()),
  UNIQUE (anchored_seq, external_ref)
);
CREATE INDEX IF NOT EXISTS idx_audit_chain_anchors_time
  ON audit_chain_anchors(anchored_at DESC);

CREATE TABLE IF NOT EXISTS audit_chain_verifications (
  id            TEXT PRIMARY KEY,
  verified_at   INTEGER NOT NULL CHECK (verified_at > 0),
  from_seq      INTEGER NOT NULL CHECK (from_seq >= 0),
  to_seq        INTEGER NOT NULL CHECK (to_seq >= from_seq),
  rows_checked  INTEGER NOT NULL CHECK (rows_checked >= 0),
  result        TEXT NOT NULL CHECK (result IN ('ok', 'mismatch')),
  mismatch_seq  INTEGER,
  anchor_id     TEXT REFERENCES audit_chain_anchors(id),
  notes         TEXT,
  created_at    INTEGER NOT NULL DEFAULT (unixepoch()),
  CHECK ((result = 'ok' AND mismatch_seq IS NULL)
      OR (result = 'mismatch' AND mismatch_seq IS NOT NULL))
);
CREATE INDEX IF NOT EXISTS idx_audit_chain_verifications_time
  ON audit_chain_verifications(verified_at DESC);
```

The triggers stop accidental UPDATE and DELETE statements from the application, including a misconfigured migration, but they can be dropped by a principal with schema privileges. `audit_chain_anchors.external_ref` identifies where the exported sequence and row hash were stored outside this database, and `anchor_digest` is the SHA-256 digest of the exported anchor manifest. `audit_chain_verifications` records each examination so the review required by 164.308(a)(1)(ii)(D) has evidence.

## 2. TypeScript — Serialized Append, Anchor Recording and Chain Verification

```typescript
import { DurableObject } from 'cloudflare:workers';

export interface Env {
  DB: D1Database;
  PHI_AUDIT_LOG: DurableObjectNamespace;
}

export type PhiAction = 'read' | 'create' | 'update' | 'delete' | 'export';
export type PhiOutcome = 'success' | 'denied' | 'error';

export interface PhiAccessInput {
  occurredAt: number;
  actorRef: string;
  actorRole: string;
  patientRef: string;
  resourceRef: string;
  action: PhiAction;
  outcome: PhiOutcome;
  sourceRef: string | null;
  correlationId: string;
}

export interface PhiAccessRow {
  seq: number;
  event_id: string;
  occurred_at: number;
  actor_ref: string;
  actor_role: string;
  patient_ref: string;
  resource_ref: string;
  action: PhiAction;
  outcome: PhiOutcome;
  source_ref: string | null;
  correlation_id: string;
  prev_hash: string;
  row_hash: string;
}

const GENESIS = 'GENESIS';

function requireText(value: string, field: string, maxLength = 300): string {
  const trimmed = value.trim();
  if (!trimmed || trimmed.length > maxLength) {
    throw new Error(`${field} must be between 1 and ${maxLength} characters`);
  }
  return trimmed;
}

function normalizeInput(input: PhiAccessInput): PhiAccessInput {
  if (!Number.isInteger(input.occurredAt) || input.occurredAt <= 0) {
    throw new Error('occurredAt must be a positive Unix timestamp');
  }
  const actions: PhiAction[] = ['read', 'create', 'update', 'delete', 'export'];
  const outcomes: PhiOutcome[] = ['success', 'denied', 'error'];
  if (!actions.includes(input.action)) throw new Error('invalid action');
  if (!outcomes.includes(input.outcome)) throw new Error('invalid outcome');
  return {
    occurredAt: input.occurredAt,
    actorRef: requireText(input.actorRef, 'actorRef'),
    actorRole: requireText(input.actorRole, 'actorRole', 120),
    patientRef: requireText(input.patientRef, 'patientRef'),
    resourceRef: requireText(input.resourceRef, 'resourceRef'),
    action: input.action,
    outcome: input.outcome,
    sourceRef: input.sourceRef ? input.sourceRef.trim().slice(0, 200) : null,
    correlationId: requireText(input.correlationId, 'correlationId', 120),
  };
}

export function serializeForHash(input: PhiAccessInput, prevHash: string): string {
  return JSON.stringify([
    input.occurredAt,
    input.actorRef,
    input.actorRole,
    input.patientRef,
    input.resourceRef,
    input.action,
    input.outcome,
    input.sourceRef,
    input.correlationId,
    prevHash,
  ]);
}

export async function sha256Hex(value: string): Promise<string> {
  const bytes = new TextEncoder().encode(value);
  const digest = await crypto.subtle.digest('SHA-256', bytes);
  return Array.from(new Uint8Array(digest), (byte) => byte.toString(16).padStart(2, '0')).join('');
}

export class PhiAccessLogDO extends DurableObject {
  private readonly env: Env;

  constructor(ctx: DurableObjectState, env: Env) {
    super(ctx, env);
    this.env = env;
  }

  async fetch(request: Request): Promise<Response> {
    if (request.method !== 'POST') {
      return new Response('Method Not Allowed', { status: 405 });
    }
    let input: PhiAccessInput;
    try {
      input = normalizeInput((await request.json()) as PhiAccessInput);
    } catch {
      return Response.json({ ok: false, error: 'invalid audit event' }, { status: 400 });
    }
    return this.ctx.blockConcurrencyWhile(async () => {
      try {
        const previous = await this.env.DB.prepare(
          `SELECT row_hash FROM phi_access_log ORDER BY seq DESC LIMIT 1`,
        ).first<{ row_hash: string }>();
        const prevHash = previous?.row_hash ?? GENESIS;
        const rowHash = await sha256Hex(serializeForHash(input, prevHash));
        const eventId = crypto.randomUUID();
        const inserted = await this.env.DB.prepare(
          `INSERT INTO phi_access_log
             (event_id, occurred_at, actor_ref, actor_role, patient_ref,
              resource_ref, action, outcome, source_ref, correlation_id,
              prev_hash, row_hash)
           VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
           RETURNING seq`,
        )
          .bind(
            eventId,
            input.occurredAt,
            input.actorRef,
            input.actorRole,
            input.patientRef,
            input.resourceRef,
            input.action,
            input.outcome,
            input.sourceRef,
            input.correlationId,
            prevHash,
            rowHash,
          )
          .first<{ seq: number }>();
        if (!inserted) throw new Error('insert returned no sequence');
        return Response.json({ ok: true, seq: inserted.seq, eventId, rowHash }, { status: 201 });
      } catch {
        return Response.json({ ok: false, error: 'audit append failed' }, { status: 500 });
      }
    });
  }
}

export async function appendPhiAccess(
  env: Env,
  input: PhiAccessInput,
): Promise<{ seq: number; eventId: string; rowHash: string }> {
  const stub = env.PHI_AUDIT_LOG.get(env.PHI_AUDIT_LOG.idFromName('global'));
  const response = await stub.fetch('https://audit-log/append', {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify(input),
  });
  if (!response.ok) throw new Error('audit append failed');
  return response.json() as Promise<{ seq: number; eventId: string; rowHash: string }>;
}

export async function recordChainAnchor(
  env: Env,
  input: { externalRef: string; anchorDigest: string; signerRef: string },
): Promise<string> {
  const externalRef = requireText(input.externalRef, 'externalRef', 500);
  const signerRef = requireText(input.signerRef, 'signerRef', 200);
  const anchorDigest = input.anchorDigest.trim().toLowerCase();
  if (!/^[0-9a-f]{64}$/.test(anchorDigest)) {
    throw new Error('anchorDigest must be a 64-character SHA-256 hex digest');
  }
  const latest = await env.DB.prepare(
    `SELECT seq, row_hash FROM phi_access_log ORDER BY seq DESC LIMIT 1`,
  ).first<{ seq: number; row_hash: string }>();
  if (!latest) throw new Error('cannot anchor an empty log');
  const id = crypto.randomUUID();
  await env.DB.prepare(
    `INSERT INTO audit_chain_anchors
       (id, anchored_seq, anchored_row_hash, external_ref, anchor_digest, signer_ref, anchored_at)
     VALUES (?, ?, ?, ?, ?, ?, ?)`,
  )
    .bind(id, latest.seq, latest.row_hash, externalRef, anchorDigest, signerRef, Math.floor(Date.now() / 1000))
    .run();
  return id;
}

export async function verifyChainAndRecord(
  env: Env,
  pageSize = 500,
): Promise<{ rowsChecked: number; result: 'ok' | 'mismatch'; mismatchSeq: number | null }> {
  let afterSeq = 0;
  let prevHash = GENESIS;
  let rowsChecked = 0;
  let mismatchSeq: number | null = null;
  while (true) {
    const { results } = await env.DB.prepare(
      `SELECT seq, event_id, occurred_at, actor_ref, actor_role, patient_ref,
              resource_ref, action, outcome, source_ref, correlation_id,
              prev_hash, row_hash
         FROM phi_access_log
        WHERE seq > ?
        ORDER BY seq ASC
        LIMIT ?`,
    )
      .bind(afterSeq, pageSize)
      .all<PhiAccessRow>();
    if (results.length === 0) break;
    for (const row of results) {
      rowsChecked += 1;
      if (row.prev_hash !== prevHash && mismatchSeq === null) mismatchSeq = row.seq;
      const recomputed = await sha256Hex(
        serializeForHash(
          {
            occurredAt: row.occurred_at,
            actorRef: row.actor_ref,
            actorRole: row.actor_role,
            patientRef: row.patient_ref,
            resourceRef: row.resource_ref,
            action: row.action,
            outcome: row.outcome,
            sourceRef: row.source_ref,
            correlationId: row.correlation_id,
          },
          row.prev_hash,
        ),
      );
      if (recomputed !== row.row_hash && mismatchSeq === null) mismatchSeq = row.seq;
      prevHash = row.row_hash;
      afterSeq = row.seq;
    }
    if (results.length < pageSize) break;
  }
  const result: 'ok' | 'mismatch' = mismatchSeq === null ? 'ok' : 'mismatch';
  await env.DB.prepare(
    `INSERT INTO audit_chain_verifications
       (id, verified_at, from_seq, to_seq, rows_checked, result, mismatch_seq, anchor_id, notes)
     VALUES (?, ?, 0, ?, ?, ?, ?, NULL, ?)`,
  )
    .bind(
      crypto.randomUUID(),
      Math.floor(Date.now() / 1000),
      afterSeq,
      rowsChecked,
      result,
      mismatchSeq,
      result === 'ok' ? 'full chain verification' : 'hash or linkage mismatch detected',
    )
    .run();
  return { rowsChecked, result, mismatchSeq };
}
```

The append handler reads the prior hash from D1 after entering `blockConcurrencyWhile`, computes the new hash and inserts with `RETURNING seq` while the block is held; it catches its own errors so an exception does not leave the Durable Object stuck in a reset loop. The verifier recomputes every row from the stored fields and previous hash; a deletion in the middle breaks the next row's `prev_hash`, while deletion of the newest rows is detected only when compared with a later anchor. Keep the export and anchor in a separate controlled account or storage location with its own retention and access policy, and verify after deployment changes.

## 3. Verification

```sql
-- 1. Recent PHI access events.
SELECT seq, datetime(occurred_at, 'unixepoch') AS occurred_utc,
       actor_ref, actor_role, action, outcome, resource_ref, correlation_id
  FROM phi_access_log
 ORDER BY seq DESC
 LIMIT 100;

-- 2. Denied or failed access outcomes in the last 7 days.
SELECT seq, datetime(occurred_at, 'unixepoch') AS occurred_utc,
       actor_ref, actor_role, patient_ref, resource_ref, action, outcome
  FROM phi_access_log
 WHERE outcome IN ('denied', 'error')
   AND occurred_at >= unixepoch('now') - 604800
 ORDER BY seq DESC
 LIMIT 100;

-- 3. Chain link breaks using the previous row's hash.
WITH ordered AS (
  SELECT seq, prev_hash, row_hash,
         LAG(row_hash) OVER (ORDER BY seq) AS prior_row_hash
    FROM phi_access_log
)
SELECT seq AS link_break_seq, prev_hash, prior_row_hash
  FROM ordered
 WHERE (prior_row_hash IS NULL AND prev_hash != 'GENESIS')
    OR (prior_row_hash IS NOT NULL AND prev_hash != prior_row_hash)
 ORDER BY seq ASC
 LIMIT 100;

-- 4. Anchors whose recorded row hash does not match the current log.
SELECT anchors.id, anchors.anchored_seq, anchors.external_ref,
       anchors.anchored_row_hash AS expected_row_hash,
       log.row_hash AS actual_row_hash
  FROM audit_chain_anchors AS anchors
  LEFT JOIN phi_access_log AS log ON log.seq = anchors.anchored_seq
 WHERE log.row_hash IS NULL OR log.row_hash != anchors.anchored_row_hash
 ORDER BY anchors.anchored_at DESC;

-- 5. Latest verification runs and mismatch locations.
SELECT id, datetime(verified_at, 'unixepoch') AS verified_utc,
       from_seq, to_seq, rows_checked, result, mismatch_seq, notes
  FROM audit_chain_verifications
 ORDER BY verified_at DESC
 LIMIT 20;

-- 6. Access counts by role and outcome in the last 30 days.
SELECT actor_role, outcome, COUNT(*) AS events
  FROM phi_access_log
 WHERE occurred_at >= unixepoch('now') - 2592000
 GROUP BY actor_role, outcome
 ORDER BY events DESC;
```

The SQL link-break query catches gaps and predecessor mismatches already stored in D1; the TypeScript verifier additionally recomputes each row hash so an edit that also rewrites `prev_hash` is detected. Run both after any migration or restore and record the result in `audit_chain_verifications`.

## Anti-patterns

- **Using `UPDATE phi_access_log` or `DELETE FROM phi_access_log` from application code** — the triggers reject these statements, but do not treat a trigger as proof that a privileged user cannot alter the database. Keep administration and backups under separate controls.
- **Trusting `X-User-Id` or `X-Patient-Id` headers directly** — headers are client-controlled unless a trusted gateway strips and re-signs them. Derive identity from a validated session or signed token before calling `appendPhiAccess`.
- **Storing the chain head only in Durable Object memory or only in Durable Object storage** — a restart or a crash between D1 and storage writes desynchronizes the chain. Read the prior row from D1 inside the serialized block.
- **Claiming R2 bucket locks or Object Lock make a D1 table immutable** — R2 bucket lock rules protect R2 objects for a period and can be removed; they do not protect D1 rows. Use a hash chain, anchors, access separation and review matched to the risk analysis.
- **Skipping verification after restore or schema change** — a backup restore or bulk migration can break linkage. Run `verifyChainAndRecord` and compare with the latest anchor.
- **Logging only successful reads** — record denials and errors too; they are often the earliest evidence of probing or misconfiguration.
- **Storing clinical content or full patient identifiers in free-text fields** — store pseudonymous patient and resource references, action, outcome and correlation ID; log content belongs in a separate access-controlled system.

## Gotchas

- **D1 trigger support exists, but triggers are droppable** — the schema documents supported SQLite DDL; a user with the ability to run DDL or access the account can remove triggers. Do not describe triggers alone as tamper-proof storage.
- **`blockConcurrencyWhile` has a 30-second timeout and reset behavior** — keep the callback limited to D1 work and hashing. Catch errors inside the callback so a transient failure returns an error response instead of resetting the object; monitor failures and retry from the calling Worker only with idempotency.
- **A singleton Durable Object is a throughput bottleneck** — one object serializes one chain. Sharding changes the trust model: each shard is a separate chain and must be anchored and verified independently, or use a separate durable ledger if the risk analysis requires one global order.
- **`AUTOINCREMENT` is not tamper evidence** — it provides monotonically increasing row identifiers within the database; it does not prevent deletion or rewriting, and gaps can occur after rolled-back writes. Rely on the hash chain and anchors, not sequence gaps alone.
- **The verifier must use the exact same canonical serialization** — do not change the order, null handling or normalization in `serializeForHash` without a `hash_version` migration; otherwise every historical row appears mismatched.
- **D1 query and Worker limits shape verification** — D1 allows at most 100 bound parameters per query and 30 seconds per query, and Workers isolate memory is 128 MB. Paginate the verifier with a bounded `LIMIT`; do not load the entire log into memory.
- **R2 lifecycle is not retention compliance by itself** — lifecycle rules can expire archived objects after a configured period; set archival and deletion from a documented retention schedule and legal-hold check, and remember R2 bucket lock rules can be removed.
- **Cloudflare BAA boundaries** — the current HIPAA page states BAA availability is for Enterprise-level customers and lists in-scope services. Confirm the executed BAA and service scope before placing ePHI in D1, Durable Objects, R2 or Logs.

## Related

- [HIPAA Audit Controls](hipaa-audit-controls.md)
- [HIPAA Compliance](hipaa-compliance.md)
- [HIPAA PHI Handling](hipaa-phi-handling.md)
- [HIPAA Technical Safeguards](hipaa-technical-safeguards.md)
- [HIPAA Technical Safeguards for Web APIs](hipaa-technical-safeguards-web-api.md)
- [HIPAA-Compliant Audit Logging in Cloudflare Workers with D1](workers-hipaa-audit-log-d1.md)
- [HIPAA PHI Access Logging with Workers + D1](workers-hipaa-phi-access-logging-d1.md)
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
- Cloudflare D1 retry and trigger guidance: https://developers.cloudflare.com/d1/best-practices/retry-queries/
- Cloudflare D1 limits: https://developers.cloudflare.com/d1/platform/limits/
- Cloudflare Durable Objects State API: https://developers.cloudflare.com/durable-objects/api/state/
- Cloudflare R2 bucket locks: https://developers.cloudflare.com/r2/buckets/bucket-locks/
- Cloudflare R2 object lifecycles: https://developers.cloudflare.com/r2/buckets/object-lifecycles/
- Cloudflare Workers limits: https://developers.cloudflare.com/workers/platform/limits/
- Cloudflare HIPAA FAQs and BAA information: https://www.cloudflare.com/trust-hub/compliance-resources/hipaa/
