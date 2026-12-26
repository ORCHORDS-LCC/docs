# HIPAA PHI Access Logging with Workers + D1

Date: 2026-08-24
Author: example.com
Status: production

## Status correction

Corrected on 2026-12-26 against 45 CFR 160.103 and 164.308(a)(1)(ii)(D), 164.312(b), 164.312(c), 164.316(b)(2)(i) and 164.514(d), HHS OCR guidance, NIST SP 800-66 Rev. 2, and Cloudflare Workers and D1 documentation.

Earlier revisions described a tamper-evident immutable audit trail with six-year log retention as a direct HIPAA requirement, used a hand-rolled UUIDv7 generator based on `Math.random`, stored ISO-8601 text event times and a hardcoded `retain_until`, installed `BEFORE UPDATE` and `BEFORE DELETE` triggers while a Cron job tried to `UPDATE` audit rows to add a legal-hold marker, returned whole rows with `SELECT *`, accepted a query-string purpose with `as any`, and exposed an admin report endpoint without auditing report access. Corrected positions:

- **Records, examination and retention are separate requirements**: 164.312(b) requires hardware, software and/or procedural mechanisms that record and examine activity in information systems that contain or use ePHI; 164.308(a)(1)(ii)(D) requires regular review of records of information system activity such as audit logs, access reports and incident tracking reports; 164.312(c)(1) requires protecting ePHI from improper alteration or destruction with an addressable authentication mechanism in 164.312(c)(2). The six-year requirement in 164.316(b)(2)(i) applies to documentation required by Subpart C, not automatically to every application log line. Set log retention from a documented schedule that considers ePHI retention, legal holds, state law and investigation needs.
- **Audit logs containing identifiers are PHI**: under 160.103, a row that links a patient reference or patient-identifying resource to an actor, time and action is ePHI. Use opaque patient and resource references, do not log clinical values, and protect audit tables with the same access, integrity and retention discipline as the underlying PHI.
- **D1 triggers work but are not absolute immutability**: D1 supports SQLite `CREATE TRIGGER` statements. A `BEFORE UPDATE` abort trigger and a `BEFORE DELETE` abort trigger prevent ordinary accidental mutations, but any principal with schema privileges can drop them. Do not use a retention job that updates audit rows to mark legal holds; store holds in a separate `phi_audit_holds` table and keep the audit log append-only during normal operations. A documented retention purge requires a reviewed privileged procedure outside the application path (and coordinated trigger/audit handling); triggers alone are not a security boundary.
- **Identifiers and timestamps**: use `crypto.randomUUID()` for event identifiers instead of a custom DateTime-plus-random generator; use Unix seconds for all timestamps and convert to UTC with `datetime(..., 'unixepoch')` for display. Do not claim a custom UUID is time-sortable or use `Math.random` for identifiers.
- **Authentication and access control**: do not trust `X-User-Id` or `X-Patient-Id` headers from arbitrary clients; derive actor identity from a validated session or signed token at the Worker edge. Validate `purpose` against an allowlist rather than casting a query parameter, require a reason for research or emergency access in the application and schema where applicable, and log only opaque references. The `CF-Connecting-IP` header is set by Cloudflare when a request is proxied through Cloudflare; it is not proof of client identity and should not be the sole source of security decisions.
- **Minimum necessary and explicit columns**: replace `SELECT *` from the observations table and from the audit log with explicit column allowlists. The report endpoint must validate filters, bind values as parameters, clamp pagination and record every report request in `phi_audit_reports` so access to the audit trail is itself audited.
- **Fail closed on audit failure**: write the audit row synchronously before returning PHI; if the insert fails, return an error rather than returning ePHI without a log. `ctx.waitUntil` may extend Worker lifetime but it does not make the log write part of the response decision and can hide failures.
- **Cloudflare platform facts**: Workers Free has 10 ms CPU per invocation; Workers Paid defaults to 30 seconds CPU and can raise HTTP requests to 5 minutes, with 128 MB memory per isolate. D1 enforces 100 bound parameters per query, 30-second SQL queries and plan-based database size limits. D1 read replication is opt-in via the Sessions API; without a session, queries go to the primary database, and writes always go to the primary. The current Cloudflare HIPAA page states that BAA availability is for Enterprise-level customers and lists Workers, D1, R2, KV, Durable Objects, Queues and Logs in scope; confirm the signed BAA and service scope before storing ePHI.
- **Code and evidence**: replaced the self-contradictory trigger/retention code and string schema with `observations`, `phi_audit_log`, `phi_audit_holds` and `phi_audit_reports`, TypeScript logging, explicit-column read, report and hold helpers, six Verification SQL queries, relative Related links and official sources.

## Symptom / Use-case

A Workers API serves observation records to clinicians and billing staff and needs to answer an auditor's question: who accessed which patient record, when, for what purpose, and did the attempt succeed? The previous code logged access after a `SELECT *`, trusted identity headers, updated audit rows from a retention Cron job, and exposed an admin report that queried arbitrary filters with `SELECT *`. The audit log therefore contained PHI in fields that could not be safely exported, the retention job could not update rows because its own trigger rejected the change, and there was no record of who ran compliance reports.

The platform needs explicit access events with opaque references, purpose and reason validation, synchronous fail-closed logging, separate legal-hold records without mutating audit rows, and an audited admin report path with allowlisted columns and parameterized filters.

## Context

Key requirements in force on 26 December 2026:

- **45 CFR 164.312(b)**: mechanisms that record and examine activity in systems containing or using ePHI.
- **45 CFR 164.308(a)(1)(ii)(D)**: regular review of information system activity such as audit logs, access reports and incident tracking reports.
- **45 CFR 164.312(c)(1)-(2)**: protect ePHI from improper alteration or destruction; addressable mechanism to authenticate ePHI.
- **45 CFR 164.316(b)(2)(i)**: retain Subpart C required documentation for six years from creation or last in effect.
- **45 CFR 160.103** and **164.514(d)**: PHI definition and minimum necessary for uses, disclosures and workforce access.
- **Cloudflare platform**: D1 SQL triggers, 100-parameter and 30-second query limits, transaction batching, opt-in read replication via Sessions API; Workers CPU and memory limits; Enterprise-level BAA and in-scope service list.

## 1. Schema — Observations, Append-Only Audit Log, Holds and Report Audit

```sql
-- migrations/0001_workers_hipaa_phi_access.sql
PRAGMA foreign_keys = ON;

CREATE TABLE IF NOT EXISTS observations (
  id             TEXT PRIMARY KEY CHECK (length(trim(id)) > 0),
  patient_ref    TEXT NOT NULL CHECK (length(trim(patient_ref)) > 0),
  status         TEXT NOT NULL CHECK (length(trim(status)) > 0),
  code           TEXT NOT NULL CHECK (length(trim(code)) > 0),
  value_quantity TEXT,
  effective_at   INTEGER NOT NULL CHECK (effective_at > 0),
  updated_at     INTEGER NOT NULL DEFAULT (unixepoch())
);
CREATE INDEX IF NOT EXISTS idx_observations_patient
  ON observations(patient_ref, effective_at DESC);

CREATE TABLE IF NOT EXISTS phi_audit_log (
  seq                 INTEGER PRIMARY KEY AUTOINCREMENT,
  event_id            TEXT NOT NULL UNIQUE CHECK (length(trim(event_id)) > 0),
  occurred_at         INTEGER NOT NULL CHECK (occurred_at > 0),
  recorded_at         INTEGER NOT NULL DEFAULT (unixepoch()),
  actor_ref           TEXT NOT NULL CHECK (length(trim(actor_ref)) > 0),
  actor_role          TEXT NOT NULL CHECK (length(trim(actor_role)) > 0),
  patient_ref         TEXT,
  resource_type       TEXT NOT NULL CHECK (length(trim(resource_type)) > 0),
  resource_ref        TEXT NOT NULL CHECK (length(trim(resource_ref)) > 0),
  action              TEXT NOT NULL CHECK (action IN ('read', 'create', 'update', 'delete', 'export')),
  purpose             TEXT NOT NULL CHECK (purpose IN ('treatment', 'payment', 'operations', 'research', 'emergency')),
  outcome             TEXT NOT NULL CHECK (outcome IN ('success', 'denied', 'error')),
  source_ref          TEXT,
  user_agent          TEXT,
  session_ref         TEXT,
  data_elements_json  TEXT CHECK (data_elements_json IS NULL OR json_valid(data_elements_json)),
  reason              TEXT,
  correlation_id      TEXT NOT NULL CHECK (length(trim(correlation_id)) > 0),
  CHECK (outcome != 'success' OR patient_ref IS NOT NULL),
  CHECK (purpose NOT IN ('research', 'emergency')
         OR length(trim(COALESCE(reason, ''))) > 0)
);
CREATE INDEX IF NOT EXISTS idx_phi_audit_log_time
  ON phi_audit_log(occurred_at DESC);
CREATE INDEX IF NOT EXISTS idx_phi_audit_log_patient
  ON phi_audit_log(patient_ref, occurred_at DESC);
CREATE INDEX IF NOT EXISTS idx_phi_audit_log_actor
  ON phi_audit_log(actor_ref, occurred_at DESC);
CREATE INDEX IF NOT EXISTS idx_phi_audit_log_outcome
  ON phi_audit_log(outcome, occurred_at DESC);

CREATE TRIGGER IF NOT EXISTS phi_audit_log_no_update
  BEFORE UPDATE ON phi_audit_log
BEGIN
  SELECT RAISE(ABORT, 'phi_audit_log rows are append-only');
END;

CREATE TRIGGER IF NOT EXISTS phi_audit_log_no_delete
  BEFORE DELETE ON phi_audit_log
BEGIN
  SELECT RAISE(ABORT, 'phi_audit_log rows are append-only during normal operation');
END;

CREATE TABLE IF NOT EXISTS phi_audit_holds (
  id            TEXT PRIMARY KEY,
  hold_ref      TEXT NOT NULL UNIQUE CHECK (length(trim(hold_ref)) > 0),
  scope_type    TEXT NOT NULL CHECK (scope_type IN ('patient', 'resource_type', 'global')),
  scope_ref     TEXT,
  reason        TEXT NOT NULL CHECK (length(trim(reason)) > 0),
  authority_ref TEXT NOT NULL CHECK (length(trim(authority_ref)) > 0),
  started_at    INTEGER NOT NULL CHECK (started_at > 0),
  released_at   INTEGER,
  created_at    INTEGER NOT NULL DEFAULT (unixepoch()),
  CHECK (scope_type = 'global' OR length(trim(COALESCE(scope_ref, ''))) > 0),
  CHECK (released_at IS NULL OR released_at >= started_at)
);
CREATE INDEX IF NOT EXISTS idx_phi_audit_holds_active
  ON phi_audit_holds(released_at, scope_type);

CREATE TABLE IF NOT EXISTS phi_audit_reports (
  id                     TEXT PRIMARY KEY,
  requester_ref          TEXT NOT NULL CHECK (length(trim(requester_ref)) > 0),
  requester_role         TEXT NOT NULL CHECK (requester_role IN ('compliance_officer', 'auditor')),
  filter_digest          TEXT NOT NULL CHECK (length(filter_digest) = 64),
  columns_returned_json  TEXT NOT NULL CHECK (json_valid(columns_returned_json)),
  result_count           INTEGER NOT NULL CHECK (result_count >= 0),
  generated_at           INTEGER NOT NULL CHECK (generated_at > 0),
  correlation_id         TEXT NOT NULL CHECK (length(trim(correlation_id)) > 0),
  created_at             INTEGER NOT NULL DEFAULT (unixepoch())
);
CREATE INDEX IF NOT EXISTS idx_phi_audit_reports_time
  ON phi_audit_reports(generated_at DESC);
```

`phi_audit_log.patient_ref` is nullable only so a denied or failed attempt before record lookup can be logged without inventing a patient identifier; a successful access requires a non-null reference. `data_elements_json` stores field names, not values, and `reason` is mandatory for research and emergency purposes. Trigger errors intentionally stop the Retention Cron job from mutating rows; `phi_audit_holds` records legal holds separately. Any retention purge must be a reviewed, privileged operation outside the application path and must account for the triggers and archive evidence.

## 2. TypeScript — Fail-Closed Logging, Explicit-Column Read and Audited Report

```typescript
export interface Env {
  DB: D1Database;
}

export type PhiAction = 'read' | 'create' | 'update' | 'delete' | 'export';
export type PhiPurpose = 'treatment' | 'payment' | 'operations' | 'research' | 'emergency';
export type PhiOutcome = 'success' | 'denied' | 'error';

const ACTIONS: readonly PhiAction[] = ['read', 'create', 'update', 'delete', 'export'];
const PURPOSES: readonly PhiPurpose[] = ['treatment', 'payment', 'operations', 'research', 'emergency'];
const READ_ROLES: ReadonlySet<string> = new Set(['clinician', 'billing', 'auditor', 'compliance_officer']);
const REPORT_ROLES: ReadonlySet<string> = new Set(['compliance_officer', 'auditor']);
const REPORT_COLUMNS = [
  'seq',
  'event_id',
  'occurred_at',
  'actor_ref',
  'actor_role',
  'patient_ref',
  'resource_type',
  'resource_ref',
  'action',
  'purpose',
  'outcome',
  'correlation_id',
] as const;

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

export interface PhiAuditInput {
  occurredAt?: number;
  actorRef: string;
  actorRole: string;
  patientRef: string | null;
  resourceType: string;
  resourceRef: string;
  action: PhiAction;
  purpose: PhiPurpose;
  outcome: PhiOutcome;
  sourceRef?: string | null;
  userAgent?: string | null;
  sessionRef?: string | null;
  dataElements?: string[] | null;
  reason?: string | null;
  correlationId: string;
}

export async function logPhiAccess(
  env: Env,
  input: PhiAuditInput,
  now = Math.floor(Date.now() / 1000),
): Promise<string> {
  const occurredAt = input.occurredAt ?? now;
  if (!Number.isInteger(occurredAt) || occurredAt <= 0) {
    throw new Error('occurredAt must be a positive Unix timestamp');
  }
  if (!ACTIONS.includes(input.action)) throw new Error('invalid action');
  if (!PURPOSES.includes(input.purpose)) throw new Error('invalid purpose');
  if (!['success', 'denied', 'error'].includes(input.outcome)) throw new Error('invalid outcome');
  const actorRef = requireText(input.actorRef, 'actorRef');
  const actorRole = requireText(input.actorRole, 'actorRole', 120);
  const resourceType = requireText(input.resourceType, 'resourceType', 120);
  const resourceRef = requireText(input.resourceRef, 'resourceRef');
  const correlationId = requireText(input.correlationId, 'correlationId', 120);
  const patientRef = input.patientRef ? requireText(input.patientRef, 'patientRef') : null;
  if (input.outcome === 'success' && !patientRef) {
    throw new Error('successful access requires patientRef');
  }
  const reason = input.reason?.trim() ? input.reason.trim().slice(0, 2000) : null;
  if ((input.purpose === 'research' || input.purpose === 'emergency') && !reason) {
    throw new Error('reason is required for research or emergency access');
  }
  let dataElementsJson: string | null = null;
  if (input.dataElements && input.dataElements.length > 0) {
    if (input.dataElements.length > 50) throw new Error('too many data elements');
    const names = input.dataElements.map((name) => {
      if (!/^[a-zA-Z][a-zA-Z0-9_.-]{0,63}$/.test(name)) {
        throw new Error('dataElements must contain field names only');
      }
      return name;
    });
    dataElementsJson = JSON.stringify(names);
  }
  const eventId = crypto.randomUUID();
  await env.DB.prepare(
    `INSERT INTO phi_audit_log
       (event_id, occurred_at, actor_ref, actor_role, patient_ref,
        resource_type, resource_ref, action, purpose, outcome,
        source_ref, user_agent, session_ref, data_elements_json,
        reason, correlation_id)
     VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)`,
  )
    .bind(
      eventId,
      occurredAt,
      actorRef,
      actorRole,
      patientRef,
      resourceType,
      resourceRef,
      input.action,
      input.purpose,
      input.outcome,
      input.sourceRef ? input.sourceRef.trim().slice(0, 200) : null,
      input.userAgent ? input.userAgent.trim().slice(0, 300) : null,
      input.sessionRef ? input.sessionRef.trim().slice(0, 200) : null,
      dataElementsJson,
      reason,
      correlationId,
    )
    .run();
  return eventId;
}

export interface ObservationRow {
  id: string;
  patient_ref: string;
  status: string;
  code: string;
  value_quantity: string | null;
  effective_at: number;
  updated_at: number;
}

export async function getObservationForActor(
  env: Env,
  input: {
    actorRef: string;
    actorRole: string;
    sessionRef: string | null;
    observationId: string;
    purpose: PhiPurpose;
    reason: string | null;
    correlationId: string;
    sourceRef?: string | null;
    userAgent?: string | null;
  },
  now = Math.floor(Date.now() / 1000),
): Promise<
  | { allowed: true; observation: ObservationRow }
  | { allowed: false; reason: 'denied' | 'not_found' }
> {
  const observationId = requireText(input.observationId, 'observationId', 200);
  if (!PURPOSES.includes(input.purpose)) throw new Error('invalid purpose');
  const reason = input.reason?.trim() ? input.reason.trim().slice(0, 2000) : null;
  if ((input.purpose === 'research' || input.purpose === 'emergency') && !reason) {
    throw new Error('reason is required for research or emergency access');
  }
  const base = {
    actorRef: input.actorRef,
    actorRole: input.actorRole,
    resourceType: 'Observation',
    resourceRef: observationId,
    action: 'read' as PhiAction,
    purpose: input.purpose,
    sourceRef: input.sourceRef ?? null,
    userAgent: input.userAgent ?? null,
    sessionRef: input.sessionRef,
    reason,
    correlationId: input.correlationId,
    occurredAt: now,
  };
  if (!READ_ROLES.has(input.actorRole)) {
    await logPhiAccess(env, { ...base, patientRef: null, outcome: 'denied' });
    return { allowed: false, reason: 'denied' };
  }
  let observation: ObservationRow | null;
  try {
    observation = await env.DB.prepare(
      `SELECT id, patient_ref, status, code, value_quantity, effective_at, updated_at
         FROM observations
        WHERE id = ?`,
    )
      .bind(observationId)
      .first<ObservationRow>();
  } catch {
    await logPhiAccess(env, { ...base, patientRef: null, outcome: 'error' });
    throw new Error('observation read failed');
  }
  if (!observation) {
    await logPhiAccess(env, { ...base, patientRef: null, outcome: 'denied' });
    return { allowed: false, reason: 'not_found' };
  }
  await logPhiAccess(env, {
    ...base,
    patientRef: observation.patient_ref,
    outcome: 'success',
    dataElements: [
      'id',
      'patient_ref',
      'status',
      'code',
      'value_quantity',
      'effective_at',
      'updated_at',
    ],
  });
  return { allowed: true, observation };
}

export async function generateAuditReport(
  env: Env,
  input: {
    requesterRef: string;
    requesterRole: 'compliance_officer' | 'auditor';
    filters: {
      actorRef?: string;
      patientRef?: string;
      resourceRef?: string;
      action?: PhiAction;
      from?: number;
      to?: number;
      page?: number;
      pageSize?: number;
    };
    correlationId: string;
  },
  now = Math.floor(Date.now() / 1000),
): Promise<{
  reportId: string;
  rows: Array<Record<string, unknown>>;
  page: number;
  pageSize: number;
}> {
  if (!REPORT_ROLES.has(input.requesterRole)) {
    throw new Error('role is not authorized to run audit reports');
  }
  const requesterRef = requireText(input.requesterRef, 'requesterRef');
  const correlationId = requireText(input.correlationId, 'correlationId', 120);
  const page = input.filters.page ?? 1;
  const pageSize = input.filters.pageSize ?? 50;
  if (!Number.isInteger(page) || page < 1 || page > 1000) {
    throw new Error('page must be an integer between 1 and 1000');
  }
  if (!Number.isInteger(pageSize) || pageSize < 1 || pageSize > 100) {
    throw new Error('pageSize must be an integer between 1 and 100');
  }
  const clauses: string[] = [];
  const binds: Array<string | number> = [];
  if (input.filters.actorRef) {
    clauses.push('actor_ref = ?');
    binds.push(requireText(input.filters.actorRef, 'actorRef'));
  }
  if (input.filters.patientRef) {
    clauses.push('patient_ref = ?');
    binds.push(requireText(input.filters.patientRef, 'patientRef'));
  }
  if (input.filters.resourceRef) {
    clauses.push('resource_ref = ?');
    binds.push(requireText(input.filters.resourceRef, 'resourceRef'));
  }
  if (input.filters.action) {
    if (!ACTIONS.includes(input.filters.action)) throw new Error('invalid action filter');
    clauses.push('action = ?');
    binds.push(input.filters.action);
  }
  if (input.filters.from !== undefined) {
    if (!Number.isInteger(input.filters.from) || input.filters.from <= 0) {
      throw new Error('from must be a positive Unix timestamp');
    }
    clauses.push('occurred_at >= ?');
    binds.push(input.filters.from);
  }
  if (input.filters.to !== undefined) {
    if (!Number.isInteger(input.filters.to) || input.filters.to <= 0) {
      throw new Error('to must be a positive Unix timestamp');
    }
    clauses.push('occurred_at <= ?');
    binds.push(input.filters.to);
  }
  if (
    input.filters.from !== undefined &&
    input.filters.to !== undefined &&
    input.filters.from > input.filters.to
  ) {
    throw new Error('from must not be after to');
  }
  const where = clauses.length > 0 ? `WHERE ${clauses.join(' AND ')}` : '';
  const offset = (page - 1) * pageSize;
  const sql = `SELECT ${REPORT_COLUMNS.join(', ')}
                 FROM phi_audit_log
                 ${where}
                ORDER BY occurred_at DESC, seq DESC
                LIMIT ? OFFSET ?`;
  const { results } = await env.DB.prepare(sql)
    .bind(...binds, pageSize, offset)
    .all<Record<string, unknown>>();
  const filterDigest = await sha256Hex(
    JSON.stringify({
      actorRef: input.filters.actorRef ?? null,
      patientRef: input.filters.patientRef ?? null,
      resourceRef: input.filters.resourceRef ?? null,
      action: input.filters.action ?? null,
      from: input.filters.from ?? null,
      to: input.filters.to ?? null,
      page,
      pageSize,
    }),
  );
  const reportId = crypto.randomUUID();
  await env.DB.prepare(
    `INSERT INTO phi_audit_reports
       (id, requester_ref, requester_role, filter_digest,
        columns_returned_json, result_count, generated_at, correlation_id)
     VALUES (?, ?, ?, ?, ?, ?, ?, ?)`,
  )
    .bind(
      reportId,
      requesterRef,
      input.requesterRole,
      filterDigest,
      JSON.stringify(REPORT_COLUMNS),
      results.length,
      now,
      correlationId,
    )
    .run();
  return { reportId, rows: results, page, pageSize };
}
```

`getObservationForActor` looks up only explicit columns, logs the success before returning the row and logs denied or error outcomes without returning ePHI; if the audit insert fails, the exception stops the read. `generateAuditReport` permits only compliance-officer and auditor roles, validates and binds every filter, clamps pagination, returns an allowlisted column set and writes a `phi_audit_reports` row before returning results. Callers obtain `actorRef`, `actorRole` and `sessionRef` from the authenticated session, not from request headers; `sourceRef` and `userAgent` are optional contextual fields truncated to safe lengths.

## 3. Verification

```sql
-- 1. PHI audit events in the last 24 hours.
SELECT seq, datetime(occurred_at, 'unixepoch') AS occurred_utc,
       actor_ref, actor_role, action, purpose, outcome, resource_type, resource_ref
  FROM phi_audit_log
 WHERE occurred_at >= unixepoch('now') - 86400
 ORDER BY seq DESC
 LIMIT 100;

-- 2. Denied or failed access attempts in the last 7 days.
SELECT seq, datetime(occurred_at, 'unixepoch') AS occurred_utc,
       actor_ref, actor_role, resource_ref, action, purpose, outcome, reason
  FROM phi_audit_log
 WHERE outcome IN ('denied', 'error')
   AND occurred_at >= unixepoch('now') - 604800
 ORDER BY occurred_at DESC
 LIMIT 100;

-- 3. Recent access trail with explicit columns.
SELECT seq, event_id, datetime(occurred_at, 'unixepoch') AS occurred_utc,
       actor_ref, actor_role, patient_ref, resource_type, resource_ref,
       action, purpose, outcome, correlation_id
  FROM phi_audit_log
 ORDER BY occurred_at DESC, seq DESC
 LIMIT 100;

-- 4. Audit report requests in the last 30 days (audit the auditors).
SELECT id, datetime(generated_at, 'unixepoch') AS generated_utc,
       requester_ref, requester_role, filter_digest, result_count, correlation_id
  FROM phi_audit_reports
 WHERE generated_at >= unixepoch('now') - 2592000
 ORDER BY generated_at DESC
 LIMIT 100;

-- 5. Active legal holds.
SELECT id, hold_ref, scope_type, scope_ref, reason, authority_ref,
       datetime(started_at, 'unixepoch') AS started_utc
  FROM phi_audit_holds
 WHERE released_at IS NULL
 ORDER BY started_at ASC;

-- 6. Event volume by purpose, action and outcome in the last 30 days.
SELECT purpose, action, outcome, COUNT(*) AS events
  FROM phi_audit_log
 WHERE occurred_at >= unixepoch('now') - 2592000
 GROUP BY purpose, action, outcome
 ORDER BY events DESC
 LIMIT 100;
```

The review queries provide evidence for 164.308(a)(1)(ii)(D); they do not set a statutory review interval. Use report-request rows to verify that every access to the audit trail itself was authorized and reviewed, and keep legal-hold records separate from append-only audit rows.

## Anti-patterns

- **Updating audit rows to add retention or legal-hold markers** — that mutates the evidence and conflicts with append-only triggers. Record holds in `phi_audit_holds` and handle retention purges in a reviewed privileged procedure with archived evidence.
- **Relying on custom `Math.random` identifiers or fake UUIDv7** — use `crypto.randomUUID()` and the `seq` key for ordering. A non-cryptographic random identifier is not a security primitive.
- **Returning whole rows with `SELECT *`** — select an explicit minimum-necessary column list for the caller's role and exclude fields the caller does not need.
- **Trusting headers or query parameters for identity and purpose** — derive actor and role from an authenticated session or signed token, validate purpose against an allowlist, and require a reason for research and emergency access.
- **Exposing an unaudited admin report endpoint** — every report request is PHI access; enforce an allowed role, validate filters, bind parameters, clamp pagination and record the report request.
- **Logging after the response or through `ctx.waitUntil` only** — if logging is not awaited before returning ePHI, a failed audit insert can return data without a record. Fail closed instead.
- **Storing patient names, MRNs, diagnoses or field values in audit columns** — use opaque references and field names only; logs with identifiers are ePHI.
- **Calling D1 triggers or R2 bucket locks "immutable WORM"** — triggers can be dropped and bucket lock rules can be removed. Treat them as defense in depth within a broader access, backup and review program.

## Gotchas

- **Trigger errors are visible in application logs** — the `RAISE(ABORT, ...)` messages explain why an UPDATE or DELETE failed. Do not catch and ignore them in a way that silently drops a compliance purge; route privileged retention operations through change management.
- **A successful read requires `patient_ref`** — the schema CHECK rejects a success without a patient reference; a denied or error path can log with a null reference when the record was never resolved.
- **`json_valid` requires the JSON extension** — D1 supports JSON functions including `json_valid`; still validate field names in TypeScript before serializing because a CHECK error surfaces as a D1 exception.
- **D1 query and Workers limits** — D1 allows at most 100 bound parameters per query and 30 seconds per query; Workers memory is 128 MB and CPU limits vary by plan (10 ms Free; Paid default 30 seconds, up to 5 minutes for HTTP requests). Reports must be paginated and bounded.
- **D1 read replication is opt-in** — without the Sessions API, queries go to the primary database; if the Worker uses a session for latency, compliance reports should use `first-primary` or a bookmarked session so they see committed writes. Writes always go to the primary.
- **`CF-Connecting-IP` is contextual, not authentication** — when a request passes through Cloudflare's proxy, Cloudflare sets this header; direct or non-proxied access can supply it. Never use an IP header as the identity or authorization source.
- **`Cache-Control: no-store` belongs on PHI responses** — set it on observation and report responses, avoid logging query strings, and keep PHI out of URLs; edge caches must not retain ePHI responses.
- **BAA and service scope** — the Cloudflare HIPAA page states that BAA availability is for Enterprise-level customers and that Workers, D1, R2, KV, Durable Objects, Queues and Logs are in-scope services. Confirm the executed BAA and account eligibility before storing ePHI.

## Related

- [HIPAA Audit Controls](hipaa-audit-controls.md)
- [HIPAA PHI Handling](hipaa-phi-handling.md)
- [HIPAA Compliance](hipaa-compliance.md)
- [HIPAA Technical Safeguards](hipaa-technical-safeguards.md)
- [HIPAA Technical Safeguards for Web APIs](hipaa-technical-safeguards-web-api.md)
- [HIPAA Immutable PHI Access Log — D1 + Workers](hipaa-immutable-access-log-d1-workers.md)
- [HIPAA-Compliant Audit Logging in Cloudflare Workers with D1](workers-hipaa-audit-log-d1.md)
- [HIPAA Breach Notification Workflow on Cloudflare Workers](hipaa-breach-notification-workers.md)
- [Mandatory Audit Log](audit-log-mandatory.md)

## Sources

- 45 CFR Part 164 Subpart C, Security Standards: https://www.ecfr.gov/current/title-45/subtitle-A/subchapter-C/part-164/subpart-C
- 45 CFR Part 164, Security and Privacy: https://www.ecfr.gov/current/title-45/subtitle-A/subchapter-C/part-164
- 45 CFR Part 160, general administrative requirements: https://www.ecfr.gov/current/title-45/subtitle-A/subchapter-C/part-160
- HHS HIPAA Security Rule: https://www.hhs.gov/hipaa/for-professionals/security/index.html
- HHS HIPAA Security Rule guidance: https://www.hhs.gov/hipaa/for-professionals/security/guidance/index.html
- NIST SP 800-66 Rev. 2, Implementing the HIPAA Security Rule: https://csrc.nist.gov/pubs/sp/800/66/r2/final
- Cloudflare D1 documentation: https://developers.cloudflare.com/d1/
- Cloudflare D1 data security: https://developers.cloudflare.com/d1/reference/data-security/
- Cloudflare D1 limits: https://developers.cloudflare.com/d1/platform/limits/
- Cloudflare D1 read replication: https://developers.cloudflare.com/d1/best-practices/read-replication/
- Cloudflare Workers limits: https://developers.cloudflare.com/workers/platform/limits/
- Cloudflare HIPAA FAQs and BAA information: https://www.cloudflare.com/trust-hub/compliance-resources/hipaa/
