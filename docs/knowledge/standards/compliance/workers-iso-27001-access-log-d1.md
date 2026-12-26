# ISO 27001 A.9 Access Control: API Access Logging to D1

Date: 2026-08-24 / Author: example.com / Status: production

## Status correction

Corrected on 2026-12-26 against ISO/IEC 27001:2022 Clauses 7.5.3, 9.1, 9.2, 9.3 and Annex A controls 5.15 through 5.18, 8.2, 8.5, 8.15 through 8.17, and Cloudflare D1, Workers, Cron Triggers and Context API documentation.

Earlier revisions said ISO 27001 Annex A.9 requires organisations to log every access to information assets, retain logs for the audit period and export evidence on demand; called A.9.4.2 and A.9.2.1 ISO 27001:2022 controls; read the user identity from an untrusted `X-User-Id` header; defaulted a missing client IP to `0.0.0.0`; used `ctx.waitUntil` for required access logging; stored ISO text timestamps while comparing them against a space-separated cutoff string; asserted a one-year retention requirement; exported unbounded, unescaped CSV without checking authorisation in the handler; and deleted old rows in one unbounded statement. Corrected positions:

- **Current ISO/IEC 27001:2022 control set**: the 2013 Annex A.9 numbering was replaced in the 2022 edition. Relevant 2022 Annex A controls are 5.15 Access control, 5.16 Identity management, 5.17 Authentication information, 5.18 Access rights, 8.2 Privileged access rights, 8.5 Secure authentication, 8.15 Logging, 8.16 Monitoring activities and 8.17 Clock synchronization. Control 8.15 requires that logs recording activities, exceptions, faults and other relevant events be produced, stored, protected and analysed; it does not say log every access. Control 5.18 requires access rights to be provisioned, reviewed, modified and removed in accordance with the organization's topic-specific access control policy. The old A.9.4.2 and A.9.2.1 titles belong to the withdrawn 2013 edition.
- **No fixed log retention period**: ISO/IEC 27001:2022 does not prescribe one-year or any other fixed log retention. Clause 7.5.3 requires documented information to be controlled for availability, protection, storage, preservation, retention and disposition as applicable, and the organization determines retention from legal, contractual, operational and investigation requirements. The example sweep uses a configurable 365-day policy in the application; it is a local choice, not a quoted ISO requirement.
- **Authentication and logging failure behavior**: `X-User-Id` is client-controlled and cannot establish identity. The rewrite verifies an HMAC-SHA-256 signed session token from the `Authorization` header with Web Crypto, derives `user_id` from the validated `sub` claim, and stores `NULL` for unauthenticated requests. `CF-Connecting-IP` is an edge-populated request attribute rather than proof of identity, is nullable, and is never defaulted to `0.0.0.0`. Access logging is awaited before the response; if the log insert fails, the Worker returns 503 instead of returning protected data without an audit record. `ctx.waitUntil()` has a 30-second post-response limit and can cancel or lose work, so it is not used for required access evidence.
- **Timestamps and retention execution**: all timestamps are Unix seconds, avoiding the text comparison mismatch between ISO timestamps with `T` and a space-separated cutoff. The sweep selects at most 50 eligible IDs per batch, excludes rows covered by an active hold, deletes by ID with at most 50 bound parameters, and runs at most ten batches per invocation. A lease in `access_log_job_leases` prevents overlapping Cron sweeps, and every attempt is recorded in `access_log_purge_runs`. D1 limits include 100 bound parameters per query, 30 seconds per query, 100 KB per statement and 2 MB per row.
- **Export controls**: the export handler requires an authenticated session with an `admin` or `auditor` role, validates an explicit integer date range of at most 366 days, caps the export at 500 rows, counts omitted rows, escapes CSV fields, neutralizes spreadsheet formula prefixes, uses a fixed filename, records the export SHA-256 in `access_log_exports`, and is itself recorded by the access log wrapper. The old default start date of 2000 and unbounded `BETWEEN` text query are removed.
- **D1 error handling**: the old claim that D1 `run()` does not throw on constraint violations was incorrect. D1 statement failures reject with an error and a failed constraint inside `batch()` rolls back the batch; code must handle rejections instead of assuming a silent failure. The rewrite checks inserts with `RETURNING`, handles failures, and does not recommend a KV buffer for audit logs.
- **Code and evidence**: replaced the header-trusting middleware, unbounded retention delete and unescaped export with `api_access_log`, `access_log_holds`, `access_log_purge_runs`, `access_log_job_leases` and `access_log_exports`, signed-session verification, fail-closed logging, a leased batched purge, a protected CSV export and six Verification SQL queries.

## Symptom / Use-case

An API running on Cloudflare Workers needs durable access logging in D1 for ISO/IEC 27001 evidence. Security and audit teams need to record who accessed which API route and when, protect logs from casual alteration, apply a documented retention schedule with legal holds, prevent concurrent retention sweeps, and export a bounded, auditable CSV sample without exposing an unauthenticated admin endpoint.

## Context

ISO/IEC 27001:2022 is an information security management system standard. The organization selects controls through its risk treatment process (6.1.3), records them in the Statement of Applicability with justification and implementation status, and operates them under the ISMS. Annex A controls are not a standalone checklist:

- 5.15 Access control: rules for physical and logical access established from business and information security requirements.
- 5.18 Access rights: provision, review, modification and removal according to topic-specific policy.
- 8.15 Logging: logs recording activities, exceptions, faults and other relevant events are produced, stored, protected and analysed.
- 8.16 Monitoring activities: monitor networks, systems and applications for anomalous behaviour and evaluate potential incidents.
- 8.17 Clock synchronization: synchronize clocks to approved time sources.
- 9.1 Monitoring and measurement: determine what is measured, how, when, by whom, and when results are analysed; retain documented information as evidence.
- 9.2 Internal audit and 9.3 Management review: audit results and monitoring results feed management review inputs.

D1 is SQLite-compatible storage with a mutable table model; triggers, constraints and separate database administration support integrity but are not row-level access control. Retention and disposition are policy decisions recorded under 7.5.3; this card demonstrates an example local 365-day schedule with legal holds and a leased sweep. Where the API processes personal data or ePHI, separate GDPR and HIPAA requirements may impose additional minimisation, access, breach or retention obligations.

## 1. Schema — Access Log, Holds, Purge Runs, Lease and Export Evidence

```sql
CREATE TABLE IF NOT EXISTS api_access_log (
  id          INTEGER PRIMARY KEY AUTOINCREMENT,
  event_id    TEXT    NOT NULL UNIQUE,
  occurred_at INTEGER NOT NULL CHECK (occurred_at > 0),
  user_id     TEXT,
  method      TEXT    NOT NULL CHECK (length(method) BETWEEN 3 AND 10),
  resource    TEXT    NOT NULL CHECK (length(resource) BETWEEN 1 AND 512),
  action      TEXT    NOT NULL CHECK (action IN ('READ', 'WRITE', 'DELETE', 'ADMIN', 'AUTH')),
  status_code INTEGER NOT NULL CHECK (status_code BETWEEN 100 AND 599),
  client_ip   TEXT,
  user_agent  TEXT,
  request_id  TEXT    NOT NULL CHECK (length(request_id) BETWEEN 1 AND 128),
  duration_ms INTEGER CHECK (duration_ms IS NULL OR duration_ms >= 0)
);

CREATE INDEX IF NOT EXISTS idx_api_access_log_time
  ON api_access_log (occurred_at, id);
CREATE INDEX IF NOT EXISTS idx_api_access_log_user
  ON api_access_log (user_id, occurred_at);
CREATE INDEX IF NOT EXISTS idx_api_access_log_action
  ON api_access_log (action, occurred_at);

CREATE TRIGGER IF NOT EXISTS api_access_log_no_update
BEFORE UPDATE ON api_access_log
BEGIN
  SELECT RAISE(ABORT, 'api_access_log rows are not updated');
END;

CREATE TABLE IF NOT EXISTS access_log_holds (
  hold_id        TEXT    PRIMARY KEY,
  scope_user_id  TEXT,
  reason         TEXT    NOT NULL,
  created_by     TEXT    NOT NULL,
  created_at     INTEGER NOT NULL CHECK (created_at > 0),
  released_at    INTEGER,
  released_by    TEXT,
  CHECK (released_at IS NULL OR released_at >= created_at)
);

CREATE INDEX IF NOT EXISTS idx_access_log_holds_active
  ON access_log_holds (scope_user_id, released_at);

CREATE TABLE IF NOT EXISTS access_log_purge_runs (
  run_id       TEXT    PRIMARY KEY,
  started_at   INTEGER NOT NULL CHECK (started_at > 0),
  finished_at  INTEGER,
  cutoff_at    INTEGER NOT NULL CHECK (cutoff_at > 0),
  deleted_rows INTEGER NOT NULL DEFAULT 0 CHECK (deleted_rows >= 0),
  status       TEXT    NOT NULL CHECK (status IN ('running', 'completed', 'failed', 'skipped_locked')),
  error_code   TEXT,
  CHECK (finished_at IS NULL OR finished_at >= started_at)
);

CREATE TABLE IF NOT EXISTS access_log_job_leases (
  job_name   TEXT    PRIMARY KEY,
  holder     TEXT    NOT NULL,
  expires_at INTEGER NOT NULL CHECK (expires_at > 0)
);

CREATE TABLE IF NOT EXISTS access_log_exports (
  export_id      TEXT    PRIMARY KEY,
  requested_by   TEXT    NOT NULL,
  from_time      INTEGER NOT NULL CHECK (from_time > 0),
  to_time        INTEGER NOT NULL CHECK (to_time >= from_time),
  row_count      INTEGER NOT NULL CHECK (row_count >= 0),
  rows_omitted   INTEGER NOT NULL DEFAULT 0 CHECK (rows_omitted >= 0),
  export_sha256  TEXT    NOT NULL CHECK (length(export_sha256) = 64),
  exported_at    INTEGER NOT NULL CHECK (exported_at > 0)
);
```

## 2. TypeScript — Session Verification, Fail-Closed Logging, Protected Export and Leased Retention Sweep

```typescript
export interface Env {
  ACCESS_LOG_DB: D1Database;
  SESSION_HMAC_KEY: string;
}

export interface SessionIdentity {
  userId: string;
  role: 'member' | 'auditor' | 'admin';
  expiresAt: number;
}

export interface AccessLogEntry {
  userId: string | null;
  method: string;
  resource: string;
  action: 'READ' | 'WRITE' | 'DELETE' | 'ADMIN' | 'AUTH';
  statusCode: number;
  clientIp: string | null;
  userAgent: string | null;
  requestId: string;
  durationMs: number;
}

export type AuthenticatedHandler = (
  request: Request,
  env: Env,
  identity: SessionIdentity | null,
) => Promise<Response>;

const encoder = new TextEncoder();
const DEFAULT_RETENTION_DAYS = 365;

function nowSeconds(): number {
  return Math.floor(Date.now() / 1000);
}

function base64UrlToBytes(value: string): Uint8Array {
  const normalized = value.replace(/-/g, '+').replace(/_/g, '/');
  const padded = normalized + '='.repeat((4 - (normalized.length % 4)) % 4);
  const binary = atob(padded);
  const bytes = new Uint8Array(binary.length);
  for (let index = 0; index < binary.length; index += 1) bytes[index] = binary.charCodeAt(index);
  return bytes;
}

export async function sha256Hex(value: string): Promise<string> {
  const digest = await crypto.subtle.digest('SHA-256', encoder.encode(value));
  return Array.from(new Uint8Array(digest))
    .map((byte) => byte.toString(16).padStart(2, '0'))
    .join('');
}

export async function verifySession(request: Request, env: Env): Promise<SessionIdentity | null> {
  const header = request.headers.get('Authorization');
  if (!header || !header.startsWith('Bearer ')) return null;
  const token = header.slice(7).trim();
  const parts = token.split('.');
  if (parts.length !== 3 || parts[0] !== 'v1') return null;

  let claims: Record<string, unknown>;
  let payloadBytes: Uint8Array;
  let signatureBytes: Uint8Array;
  try {
    payloadBytes = base64UrlToBytes(parts[1]);
    signatureBytes = base64UrlToBytes(parts[2]);
    const parsed = JSON.parse(new TextDecoder().decode(payloadBytes)) as unknown;
    if (!parsed || typeof parsed !== 'object' || Array.isArray(parsed)) return null;
    claims = parsed as Record<string, unknown>;
  } catch {
    return null;
  }

  const sub = claims.sub;
  const role = claims.role;
  const exp = claims.exp;
  if (typeof sub !== 'string' || sub.length < 1 || sub.length > 128) return null;
  if (role !== 'member' && role !== 'auditor' && role !== 'admin') return null;
  if (typeof exp !== 'number' || !Number.isInteger(exp) || exp <= nowSeconds()) return null;

  const key = await crypto.subtle.importKey(
    'raw',
    encoder.encode(env.SESSION_HMAC_KEY),
    { name: 'HMAC', hash: 'SHA-256' },
    false,
    ['verify'],
  );
  const valid = await crypto.subtle.verify(
    'HMAC',
    key,
    signatureBytes,
    encoder.encode(`v1.${parts[1]}`),
  );
  return valid ? { userId: sub, role, expiresAt: exp } : null;
}

function deriveAction(method: string, pathname: string): 'READ' | 'WRITE' | 'DELETE' | 'ADMIN' | 'AUTH' {
  const upper = method.toUpperCase();
  if (pathname.startsWith('/auth/')) return 'AUTH';
  if (pathname.startsWith('/admin/')) return 'ADMIN';
  if (upper === 'GET' || upper === 'HEAD') return 'READ';
  if (upper === 'DELETE') return 'DELETE';
  return 'WRITE';
}

export async function writeAccessLog(db: D1Database, entry: AccessLogEntry): Promise<void> {
  const userAgent = entry.userAgent ? entry.userAgent.slice(0, 256) : null;
  const clientIp = entry.clientIp ? entry.clientIp.slice(0, 64) : null;
  const resource = entry.resource.slice(0, 512) || '/';
  const inserted = await db.prepare(
    `INSERT INTO api_access_log
       (event_id, occurred_at, user_id, method, resource, action, status_code,
        client_ip, user_agent, request_id, duration_ms)
     VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
     RETURNING event_id`,
  ).bind(
    crypto.randomUUID(),
    nowSeconds(),
    entry.userId,
    entry.method.toUpperCase(),
    resource,
    entry.action,
    entry.statusCode,
    clientIp,
    userAgent,
    entry.requestId,
    entry.durationMs,
  ).all<{ event_id: string }>();
  if (inserted.results.length === 0) throw new Error('access log insert returned no row');
}

export function withAccessLog(handler: AuthenticatedHandler) {
  return async (request: Request, env: Env, _ctx: ExecutionContext): Promise<Response> => {
    const identity = await verifySession(request, env);
    const startedAt = Date.now();
    let response: Response;
    try {
      response = await handler(request, env, identity);
    } catch (error) {
      console.error('[api] handler failed', error);
      response = new Response('Internal Server Error', { status: 500 });
    }

    const url = new URL(request.url);
    const entry: AccessLogEntry = {
      userId: identity?.userId ?? null,
      method: request.method,
      resource: url.pathname,
      action: deriveAction(request.method, url.pathname),
      statusCode: response.status,
      clientIp: request.headers.get('CF-Connecting-IP'),
      userAgent: request.headers.get('User-Agent'),
      requestId: request.headers.get('CF-Ray') ?? crypto.randomUUID(),
      durationMs: Math.max(0, Date.now() - startedAt),
    };

    try {
      await writeAccessLog(env.ACCESS_LOG_DB, entry);
    } catch (error) {
      console.error('[api] access log write failed', error);
      return new Response('Audit logging unavailable', { status: 503 });
    }
    return response;
  };
}

function csvCell(value: string | number | null): string {
  let text = value === null ? '' : String(value);
  if (/^[=+\-@\t\r]/.test(text)) text = `'${text}`;
  return `"${text.replace(/"/g, '""')}"`;
}

function buildCsv(rows: Array<Record<string, string | number | null>>, columns: string[]): string {
  const lines = [columns.join(',')];
  for (const row of rows) {
    lines.push(columns.map((column) => csvCell(row[column] ?? null)).join(','));
  }
  return `${lines.join('\r\n')}\r\n`;
}

export async function handleAuditExport(
  request: Request,
  env: Env,
  identity: SessionIdentity | null,
): Promise<Response> {
  if (!identity) return new Response('Unauthorized', { status: 401 });
  if (identity.role !== 'admin' && identity.role !== 'auditor') {
    return new Response('Forbidden', { status: 403 });
  }
  const url = new URL(request.url);
  const rawFrom = url.searchParams.get('from');
  const rawTo = url.searchParams.get('to');
  const from = rawFrom === null ? Number.NaN : Number(rawFrom);
  const to = rawTo === null ? Number.NaN : Number(rawTo);
  if (!Number.isInteger(from) || !Number.isInteger(to) || from <= 0 || to < from || to - from > 366 * 86400) {
    return Response.json({ error: 'from and to must be Unix seconds within a 366-day range' }, { status: 400 });
  }

  const totalRow = await env.ACCESS_LOG_DB.prepare(
    'SELECT COUNT(*) AS total FROM api_access_log WHERE occurred_at >= ? AND occurred_at <= ?',
  ).bind(from, to).first<{ total: number }>();
  const { results } = await env.ACCESS_LOG_DB.prepare(
    `SELECT id, occurred_at, user_id, method, resource, action, status_code, request_id
     FROM api_access_log
     WHERE occurred_at >= ? AND occurred_at <= ?
     ORDER BY occurred_at ASC, id ASC
     LIMIT 500`,
  ).bind(from, to).all<{
    id: number;
    occurred_at: number;
    user_id: string | null;
    method: string;
    resource: string;
    action: string;
    status_code: number;
    request_id: string;
  }>();
  const total = totalRow?.total ?? 0;
  const omitted = Math.max(0, total - results.length);
  const csv = buildCsv(
    results as unknown as Array<Record<string, string | number | null>>,
    ['id', 'occurred_at', 'user_id', 'method', 'resource', 'action', 'status_code', 'request_id'],
  );
  const digest = await sha256Hex(csv);
  await env.ACCESS_LOG_DB.prepare(
    `INSERT INTO access_log_exports
       (export_id, requested_by, from_time, to_time, row_count, rows_omitted, export_sha256, exported_at)
     VALUES (?, ?, ?, ?, ?, ?, ?, ?)`,
  ).bind(
    crypto.randomUUID(),
    identity.userId,
    from,
    to,
    results.length,
    omitted,
    digest,
    nowSeconds(),
  ).run();

  return new Response(csv, {
    status: 200,
    headers: {
      'Content-Type': 'text/csv; charset=utf-8',
      'Content-Disposition': 'attachment; filename="api-access-log-export.csv"',
      'X-Export-Rows': String(results.length),
      'X-Export-Omitted': String(omitted),
      'X-Export-Sha256': digest,
    },
  });
}

async function acquireLease(
  db: D1Database,
  jobName: string,
  holder: string,
  ttlSeconds: number,
  now: number,
): Promise<boolean> {
  const acquired = await db.prepare(
    `INSERT INTO access_log_job_leases (job_name, holder, expires_at)
     VALUES (?, ?, ?)
     ON CONFLICT(job_name) DO UPDATE SET
       holder = excluded.holder,
       expires_at = excluded.expires_at
     WHERE access_log_job_leases.expires_at < ?
     RETURNING job_name`,
  ).bind(jobName, holder, now + ttlSeconds, now).all<{ job_name: string }>();
  return acquired.results.length > 0;
}

export async function runRetentionSweep(
  env: Env,
  retentionDays = DEFAULT_RETENTION_DAYS,
  now = nowSeconds(),
): Promise<{ runId: string; deleted: number; status: string }> {
  const db = env.ACCESS_LOG_DB;
  const holder = crypto.randomUUID();
  const runId = crypto.randomUUID();
  const cutoffAt = now - retentionDays * 86400;
  const leased = await acquireLease(db, 'access_log_purge', holder, 300, now);
  if (!leased) {
    await db.prepare(
      `INSERT INTO access_log_purge_runs
         (run_id, started_at, finished_at, cutoff_at, deleted_rows, status)
       VALUES (?, ?, ?, ?, 0, 'skipped_locked')`,
    ).bind(runId, now, now, cutoffAt).run();
    return { runId, deleted: 0, status: 'skipped_locked' };
  }

  await db.prepare(
    `INSERT INTO access_log_purge_runs (run_id, started_at, cutoff_at, deleted_rows, status)
     VALUES (?, ?, ?, 0, 'running')`,
  ).bind(runId, now, cutoffAt).run();

  let deleted = 0;
  let status = 'completed';
  let errorCode: string | null = null;
  try {
    for (let batch = 0; batch < 10; batch += 1) {
      const { results: ids } = await db.prepare(
        `SELECT l.id
         FROM api_access_log l
         WHERE l.occurred_at < ?
           AND NOT EXISTS (
             SELECT 1
             FROM access_log_holds h
             WHERE h.released_at IS NULL
               AND (h.scope_user_id IS NULL OR h.scope_user_id = l.user_id)
           )
         ORDER BY l.id ASC
         LIMIT 50`,
      ).bind(cutoffAt).all<{ id: number }>();
      if (ids.length === 0) break;
      const placeholders = ids.map(() => '?').join(', ');
      await db.prepare(`DELETE FROM api_access_log WHERE id IN (${placeholders})`)
        .bind(...ids.map((row) => row.id))
        .run();
      deleted += ids.length;
      if (ids.length < 50) break;
    }
  } catch (error) {
    status = 'failed';
    errorCode = error instanceof Error ? error.name.slice(0, 80) : 'unknown_error';
    console.error('[api] retention sweep failed', error);
  }

  await db.prepare(
    `UPDATE access_log_purge_runs
     SET finished_at = ?, deleted_rows = ?, status = ?, error_code = ?
     WHERE run_id = ?`,
  ).bind(nowSeconds(), deleted, status, errorCode, runId).run();
  await db.prepare(
    `DELETE FROM access_log_job_leases WHERE job_name = 'access_log_purge' AND holder = ?`,
  ).bind(holder).run();
  return { runId, deleted, status };
}

async function route(
  request: Request,
  env: Env,
  identity: SessionIdentity | null,
): Promise<Response> {
  const url = new URL(request.url);
  if (request.method === 'GET' && url.pathname === '/admin/audit-export') {
    return handleAuditExport(request, env, identity);
  }
  return new Response('Not Found', { status: 404 });
}

export default {
  async fetch(request: Request, env: Env, ctx: ExecutionContext): Promise<Response> {
    return withAccessLog(route)(request, env, ctx);
  },
  async scheduled(_event: ScheduledEvent, env: Env): Promise<void> {
    await runRetentionSweep(env);
  },
} satisfies ExportedHandler<Env>;
```

## 3. Verification

```sql
SELECT COUNT(*) AS overdue_rows
FROM api_access_log l
WHERE l.occurred_at < unixepoch() - 31536000
  AND NOT EXISTS (
    SELECT 1
    FROM access_log_holds h
    WHERE h.released_at IS NULL
      AND (h.scope_user_id IS NULL OR h.scope_user_id = l.user_id)
  );
```

```sql
SELECT hold_id, scope_user_id, reason, created_by, created_at
FROM access_log_holds
WHERE released_at IS NULL
ORDER BY created_at ASC
LIMIT 50;
```

```sql
SELECT run_id, started_at, finished_at, cutoff_at, deleted_rows, status, error_code
FROM access_log_purge_runs
WHERE status IN ('failed', 'running', 'skipped_locked')
ORDER BY started_at DESC
LIMIT 50;
```

```sql
SELECT job_name, holder, expires_at
FROM access_log_job_leases
WHERE expires_at < unixepoch()
ORDER BY expires_at ASC;
```

```sql
SELECT export_id, requested_by, from_time, to_time, row_count, rows_omitted, exported_at
FROM access_log_exports
WHERE rows_omitted > 0 OR to_time - from_time > 31536000
ORDER BY exported_at DESC
LIMIT 50;
```

```sql
SELECT
  date(occurred_at, 'unixepoch') AS day,
  CASE WHEN user_id IS NULL THEN 'anonymous' ELSE 'authenticated' END AS auth_state,
  action,
  COUNT(*) AS request_count
FROM api_access_log
GROUP BY day, auth_state, action
ORDER BY day DESC, request_count DESC
LIMIT 100;
```

## Anti-patterns

- Trusting `X-User-Id` or another client-supplied identity header. Verify a signed session or token and derive the user ID from the validated claim.
- Writing required access evidence with `ctx.waitUntil()` and returning protected data even when the write failed. Await the write and fail closed, or enqueue durably with failure alerting.
- Storing ISO text timestamps with a `T` separator while comparing against a space-separated cutoff string; use Unix seconds or a single consistent canonical format.
- Claiming a fixed one-year retention from ISO/IEC 27001. Set retention from the documented schedule, legal holds and disposition requirements under Clause 7.5.3.
- Deleting old rows in one unbounded statement or ignoring active legal holds. Select a bounded batch, exclude held users, delete by primary key and record the purge run.
- Exporting unbounded CSV without authentication, CSV escaping, formula neutralization or export records. Protect the route, cap the range and rows, and record the digest.

## Gotchas

- `CF-Connecting-IP` is set by Cloudflare when a request is proxied through Cloudflare and can be absent in local testing; it is request metadata, not proof of identity. Store it as nullable and minimize personal data in logs.
- The example session token has three dot-separated parts: the literal `v1`, a base64url JSON payload, and a base64url HMAC-SHA-256 signature over the literal `v1`, a dot and the encoded payload. Verify the signature before trusting `sub`, `role` or `exp`; never decode the payload and skip verification.
- D1 rejects SQL transaction control statements through bindings, and a constraint failure in `batch()` rolls back the batch. Do not depend on partial batch success or ignore rejected statements.
- `DELETE ... WHERE id IN (?, ?, ...)` must stay below D1's 100-parameter limit. Fifty IDs per batch leaves headroom for the other bindings and keeps each statement short.
- The lease expiry is five minutes; a crashed Worker can leave the lease until expiry, so the sweep skips the next invocation rather than running concurrently. Alert on stale leases and failed purge runs.
- CSV cells beginning with `=`, `+`, `-` or `@` can execute as formulas in spreadsheet software. The exporter prefixes them with an apostrophe and quotes every cell; keep the transform when changing the export columns.

## Related

- [Access control audit logging in Workers](workers-access-control-audit.md)
- [Immutable audit log storage in R2 with Workers](workers-audit-log-immutable-r2.md)
- [ISO 27001 Annex A controls](iso-27001-annex-a-controls.md)
- [ISO 27001 compliance](iso-27001-compliance.md)
- [ISO 27001 continuous monitoring automation with Workers and D1](iso-27001-continuous-monitoring-automation-workers-d1.md)
- [ISO 27001 internal audit process](iso-27001-internal-audit-process.md)
- [SOC 2 CC7 system operations](soc2-cc7-system-operations.md)

## Sources

- ISO/IEC 27001:2022: https://www.iso.org/standard/27001
- Cloudflare D1 platform limits: https://developers.cloudflare.com/d1/platform/limits/
- Cloudflare D1 SQL statements: https://developers.cloudflare.com/d1/sql-api/sql-statements/
- Cloudflare D1 data security: https://developers.cloudflare.com/d1/reference/data-security/
- Cloudflare Workers limits: https://developers.cloudflare.com/workers/platform/limits/
- Cloudflare Workers Cron Triggers: https://developers.cloudflare.com/workers/configuration/cron-triggers/
- Cloudflare Workers Context API waitUntil: https://developers.cloudflare.com/workers/runtime-apis/context/
- Cloudflare Workers Web Crypto API: https://developers.cloudflare.com/workers/runtime-apis/web-crypto/
