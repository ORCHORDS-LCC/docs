# Immutable Audit Log Storage in R2 with Cloudflare Workers

Date: 2026-08-24 / Author: example.com / Status: production

## Status correction

Corrected on 2026-12-26 against the AICPA 2017 Trust Services Criteria (with revised points of focus 2022), Cloudflare R2 bucket locks, lifecycle, platform limits and Workers API documentation, Cloudflare Queues delivery and limits documentation, and Cloudflare D1 limits, SQL and retry documentation.

Earlier revisions described R2 Object Lock with a COMPLIANCE mode, an invented `wrangler r2 bucket create --object-lock-mode=COMPLIANCE --object-lock-days=2555` command, and a claim that the account root cannot delete locked objects; claimed audit writes must add no latency while the producer awaited `queue.send()`; had an unauthenticated query and retrieval API; used a pagination cursor ordered by `event_id` while the query ordered by `occurred_at`; stored user IDs in R2 metadata; used ISO text timestamps; and relied only on a D1 checksum without idempotent conflict handling or independently recorded roots. Corrected positions:

- **R2 has bucket lock rules, not S3 Object Lock**: bucket locks prevent deletion and overwriting of objects matching a prefix for a configured duration or indefinitely. Rules can be added or removed through the dashboard, CLI or API, and a bucket cannot be emptied while any rule exists. Single-object S3 API requests blocked by a bucket lock rule return HTTP `409` with `ObjectLockedByBucketPolicy`; multi-object deletes report the same code for each locked key. Bucket lock rules take precedence over lifecycle rules, and lifecycle rules cause objects to be removed typically within 24 hours of their expiration. These are retention controls managed by the account, not an immutable WORM store.
- **Queue delivery is at least once**: Cloudflare Queues guarantees at-least-once delivery and may deliver a message more than once, so the consumer uses the producer-generated `event_id` as the idempotency key. A replay with the same body is acknowledged without a second write; a replay with the same `event_id` but a different checksum is recorded in `audit_quarantine` instead of silently overwriting the original object. Queue messages are limited to 128 KB, retention is 24 hours on Free and configurable up to 14 days on Paid, and the maximum batch size is 100 messages.
- **Latency and durability tradeoff**: `queue.send()` is async and awaiting it adds request latency; `ctx.waitUntil()` can defer work for at most 30 seconds after the response and is not a guarantee that the send succeeded. For privileged actions, await the enqueue and fail the action if the audit event cannot be enqueued. For lower-criticality telemetry, a bounded best-effort send or Tail Worker may be acceptable; document the choice.
- **Authentication and pagination**: every query and retrieval route authenticates a bearer token against SHA-256 hashes in `AUDIT_READERS` and records the read in `audit_reads`. The list route validates a bounded time range and limit, orders by `(occurred_at, event_id)`, and encodes both values in the cursor. The retrieval route verifies the stored checksum against the actual R2 object bytes and rejects a mismatched event body.
- **Roots, not a single checksum**: the D1 SHA-256 identifies the stored body, but an administrator who can rewrite both R2 and D1 can rewrite both. A daily root over sorted event checksums is written to R2 and recorded in `audit_roots`; copy the root digest to a destination under separate administrative control when the risk assessment requires independent evidence. Do not treat a D1-side checksum alone as proof against a privileged rewrite.
- **Timestamps and limits**: use Unix seconds in D1 and `datetime(..., 'unixepoch')` only for display. D1 limits include 100 bound parameters per query, 100 KB per statement, 30 seconds per query, 2 MB per row, a 50 MB query result limit effective 4 November 2026, and 10 GB paid or 500 MB free per database. R2 keys are limited to 1,024 bytes, object metadata to 8,192 bytes, and concurrent writes to one key are limited to one per second; the object key and metadata contain identifiers and checksums, not user IDs or event metadata.
- **Retention is policy-driven**: neither SOC 2 nor ISO/IEC 27001 sets a universal seven-year retention for application audit logs. R2 bucket lock rules implement the retention period chosen in the documented retention schedule; 17 CFR 210.2-06's seven-year period applies to accountants' audit and review workpapers, not every application event log.
- **Code and evidence**: replaced the Object Lock setup, unauthenticated Hono routes and cursor bug with `audit_index`, `audit_roots`, `audit_quarantine`, `audit_reads` and `audit_verifications`, a validated Queue producer and idempotent consumer, authenticated list and retrieval handlers, a daily root builder, a verification batch and six Verification SQL queries.

## Symptom / Use-case

A compliance team requires a tamper-evident audit trail of privileged actions such as logins, data exports, permission changes and billing events. The design needs:

- Append-oriented object naming where existing entries are not overwritten during normal operation.
- Queryability by time range, actor and event type without reading every object.
- Per-event SHA-256 checksums, a daily root and recorded verification runs.
- A clear statement of what Cloudflare R2 bucket lock rules do and do not guarantee.
- Audit logging of access to the audit trail itself.

## Context

R2 is S3-compatible object storage. It supports bucket lock rules that block deletion and overwriting of matching objects for a configured period or indefinitely, and object lifecycle rules that transition or expire objects. R2 does not provide an S3 Object Lock compliance mode; lock rules are managed account configuration that can be removed. Bucket locks protect existing and new objects once applied, block overwrites and deletes with `ObjectLockedByBucketPolicy`, take precedence over lifecycle rules, and prevent emptying a bucket while configured.

Cloudflare Queues decouples event production from R2 and D1 writes. Delivery is at least once, with configurable retries and a maximum 100-message consumer batch. D1 provides the queryable index; D1 is mutable by principals with account access, so the index is an index, not the immutability boundary. The retention period for audit events comes from the organization's documented retention schedule and applicable law; bucket lock rules and lifecycle rules should match it.

## 1. Schema — Event Index, Daily Roots, Quarantine, Read Log and Verification Runs

```sql
CREATE TABLE IF NOT EXISTS audit_index (
  event_id    TEXT    PRIMARY KEY,
  event_type  TEXT    NOT NULL CHECK (length(event_type) BETWEEN 1 AND 80),
  actor_ref   TEXT    NOT NULL,
  resource    TEXT    NOT NULL,
  outcome     TEXT    NOT NULL CHECK (outcome IN ('success', 'failure')),
  occurred_at INTEGER NOT NULL CHECK (occurred_at > 0),
  r2_key      TEXT    NOT NULL UNIQUE,
  sha256      TEXT    NOT NULL CHECK (length(sha256) = 64),
  ingested_at INTEGER NOT NULL CHECK (ingested_at > 0)
);

CREATE INDEX IF NOT EXISTS idx_audit_index_time
  ON audit_index (occurred_at, event_id);
CREATE INDEX IF NOT EXISTS idx_audit_index_actor
  ON audit_index (actor_ref, occurred_at);
CREATE INDEX IF NOT EXISTS idx_audit_index_type
  ON audit_index (event_type, occurred_at);

CREATE TABLE IF NOT EXISTS audit_roots (
  day_start    INTEGER PRIMARY KEY,
  event_count  INTEGER NOT NULL CHECK (event_count > 0),
  root_sha256  TEXT    NOT NULL CHECK (length(root_sha256) = 64),
  anchor_key   TEXT    NOT NULL UNIQUE,
  recorded_at  INTEGER NOT NULL CHECK (recorded_at > 0)
);

CREATE TABLE IF NOT EXISTS audit_quarantine (
  event_id       TEXT    PRIMARY KEY,
  reason         TEXT    NOT NULL,
  raw_sha256     TEXT    NOT NULL CHECK (length(raw_sha256) = 64),
  occurred_at    INTEGER NOT NULL,
  quarantined_at INTEGER NOT NULL CHECK (quarantined_at > 0)
);

CREATE TABLE IF NOT EXISTS audit_reads (
  read_id        TEXT    PRIMARY KEY,
  reader_ref     TEXT    NOT NULL,
  route          TEXT    NOT NULL CHECK (route IN ('list', 'get')),
  queried_from   INTEGER NOT NULL,
  queried_to     INTEGER NOT NULL,
  returned_count INTEGER NOT NULL CHECK (returned_count >= 0),
  occurred_at    INTEGER NOT NULL CHECK (occurred_at > 0)
);

CREATE TABLE IF NOT EXISTS audit_verifications (
  run_id        TEXT    PRIMARY KEY,
  day_start     INTEGER NOT NULL,
  checked_count INTEGER NOT NULL CHECK (checked_count >= 0),
  failure_count INTEGER NOT NULL CHECK (failure_count >= 0),
  verified_at   INTEGER NOT NULL CHECK (verified_at > 0)
);
```

## 2. TypeScript — Validated Producer, Idempotent Consumer, Root Builder and Authenticated Query API

```typescript
export interface Env {
  DB: D1Database;
  AUDIT_BUCKET: R2Bucket;
  AUDIT_QUEUE: Queue<AuditEvent>;
  AUDIT_READERS: string;
}

export interface AuditEvent {
  eventId: string;
  eventType: string;
  actorRef: string;
  resource: string;
  outcome: 'success' | 'failure';
  metadata: Record<string, unknown>;
  occurredAt: number;
  requestId: string;
}

interface AuditIndexRow {
  event_id: string;
  event_type: string;
  actor_ref: string;
  resource: string;
  outcome: string;
  occurred_at: number;
  r2_key: string;
  sha256: string;
  ingested_at: number;
}

const EVENT_ID_PATTERN = /^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$/i;
const EVENT_TYPE_PATTERN = /^[a-z0-9][a-z0-9_.-]{0,79}$/;
const ACTOR_PATTERN = /^[A-Za-z0-9_.:@| -]{1,128}$/;
const RESOURCE_PATTERN = /^[A-Za-z0-9_.:@/ -]{1,256}$/;
const MAX_EVENT_BYTES = 65_536;

class InvalidAuditEventError extends Error {}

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

function validateEvent(event: AuditEvent): void {
  if (!EVENT_ID_PATTERN.test(event.eventId)) throw new InvalidAuditEventError('invalid event id');
  if (!EVENT_TYPE_PATTERN.test(event.eventType)) throw new InvalidAuditEventError('invalid event type');
  if (!ACTOR_PATTERN.test(event.actorRef)) throw new InvalidAuditEventError('invalid actor reference');
  if (!RESOURCE_PATTERN.test(event.resource)) throw new InvalidAuditEventError('invalid resource');
  if (event.outcome !== 'success' && event.outcome !== 'failure') throw new InvalidAuditEventError('invalid outcome');
  if (!Number.isInteger(event.occurredAt) || event.occurredAt <= 0) throw new InvalidAuditEventError('invalid occurred_at');
  if (typeof event.requestId !== 'string' || event.requestId.length === 0 || event.requestId.length > 128) {
    throw new InvalidAuditEventError('invalid request id');
  }
  if (event.metadata === null || typeof event.metadata !== 'object' || Array.isArray(event.metadata)) {
    throw new InvalidAuditEventError('invalid metadata');
  }
  let encodedSize: number;
  try {
    encodedSize = new TextEncoder().encode(JSON.stringify(event)).byteLength;
  } catch {
    throw new InvalidAuditEventError('event is not serializable');
  }
  if (encodedSize > MAX_EVENT_BYTES) {
    throw new InvalidAuditEventError('event exceeds 64 KiB local limit');
  }
}

export async function emitAuditEvent(
  env: Env,
  input: Omit<AuditEvent, 'eventId' | 'occurredAt'> & { occurredAt?: number },
): Promise<string> {
  const event: AuditEvent = {
    ...input,
    eventId: crypto.randomUUID(),
    occurredAt: input.occurredAt ?? Math.floor(Date.now() / 1000),
  };
  validateEvent(event);
  await env.AUDIT_QUEUE.send(event);
  return event.eventId;
}

function auditObjectKey(event: AuditEvent): string {
  const date = new Date(event.occurredAt * 1000);
  const year = String(date.getUTCFullYear());
  const month = String(date.getUTCMonth() + 1).padStart(2, '0');
  const day = String(date.getUTCDate()).padStart(2, '0');
  const hour = String(date.getUTCHours()).padStart(2, '0');
  return `audit/${year}/${month}/${day}/${hour}/${event.eventType}/${event.eventId}.json`;
}

async function persistAuditEvent(
  env: Env,
  raw: unknown,
): Promise<'stored' | 'duplicate' | 'conflict'> {
  if (!raw || typeof raw !== 'object' || Array.isArray(raw)) {
    throw new InvalidAuditEventError('event must be an object');
  }
  const event = raw as AuditEvent;
  validateEvent(event);
  const body = JSON.stringify(event);
  const checksum = await sha256Hex(body);
  const key = auditObjectKey(event);
  const now = Math.floor(Date.now() / 1000);

  const existing = await env.DB.prepare(
    'SELECT sha256, r2_key FROM audit_index WHERE event_id = ?',
  ).bind(event.eventId).first<{ sha256: string; r2_key: string }>();
  if (existing) {
    if (existing.sha256 === checksum && existing.r2_key === key) return 'duplicate';
    await env.DB.prepare(
      `INSERT INTO audit_quarantine (event_id, reason, raw_sha256, occurred_at, quarantined_at)
       VALUES (?, ?, ?, ?, ?)
       ON CONFLICT(event_id) DO NOTHING`,
    ).bind(event.eventId, 'event_id_conflict', checksum, event.occurredAt, now).run();
    return 'conflict';
  }

  const stored = await env.AUDIT_BUCKET.put(key, body, {
    httpMetadata: { contentType: 'application/json' },
    customMetadata: {
      eventId: event.eventId,
      eventType: event.eventType,
      sha256: checksum,
    },
    onlyIf: new Headers({ 'If-None-Match': '*' }),
  });

  if (!stored) {
    const existingObject = await env.AUDIT_BUCKET.get(key);
    if (!existingObject) throw new Error('R2 object exists but could not be read');
    const existingBody = await existingObject.text();
    const existingChecksum = await sha256Hex(existingBody);
    if (existingChecksum !== checksum) {
      await env.DB.prepare(
        `INSERT INTO audit_quarantine (event_id, reason, raw_sha256, occurred_at, quarantined_at)
         VALUES (?, ?, ?, ?, ?)
         ON CONFLICT(event_id) DO NOTHING`,
      ).bind(event.eventId, 'r2_key_conflict', checksum, event.occurredAt, now).run();
      return 'conflict';
    }
  }

  const inserted = await env.DB.prepare(
    `INSERT INTO audit_index
       (event_id, event_type, actor_ref, resource, outcome, occurred_at, r2_key, sha256, ingested_at)
     VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
     ON CONFLICT(event_id) DO NOTHING
     RETURNING event_id`,
  ).bind(
    event.eventId,
    event.eventType,
    event.actorRef,
    event.resource,
    event.outcome,
    event.occurredAt,
    key,
    checksum,
    now,
  ).all<{ event_id: string }>();
  if (inserted.results.length > 0) return 'stored';

  const raced = await env.DB.prepare(
    'SELECT sha256, r2_key FROM audit_index WHERE event_id = ?',
  ).bind(event.eventId).first<{ sha256: string; r2_key: string }>();
  if (raced?.sha256 === checksum && raced.r2_key === key) return 'duplicate';
  await env.DB.prepare(
    `INSERT INTO audit_quarantine (event_id, reason, raw_sha256, occurred_at, quarantined_at)
     VALUES (?, ?, ?, ?, ?)
     ON CONFLICT(event_id) DO NOTHING`,
  ).bind(event.eventId, 'index_conflict', checksum, event.occurredAt, now).run();
  return 'conflict';
}

export async function buildDailyRoot(
  env: Env,
  dayStart: number,
): Promise<{ dayStart: number; eventCount: number; rootSha256: string; anchorKey: string } | null> {
  const dayEnd = dayStart + 86400;
  const { results } = await env.DB.prepare(
    `SELECT event_id, sha256
     FROM audit_index
     WHERE occurred_at >= ? AND occurred_at < ?
     ORDER BY event_id ASC`,
  ).bind(dayStart, dayEnd).all<{ event_id: string; sha256: string }>();
  if (results.length === 0) return null;

  const lines = results.map((row) => `${row.event_id}:${row.sha256}`).join('\n') + '\n';
  const rootSha256 = await sha256Hex(lines);
  const day = new Date(dayStart * 1000).toISOString().slice(0, 10);
  const anchorKey = `audit-roots/${day}.json`;
  const anchorBody = JSON.stringify({ dayStart, eventCount: results.length, rootSha256 });
  const put = await env.AUDIT_BUCKET.put(anchorKey, anchorBody, {
    httpMetadata: { contentType: 'application/json' },
    customMetadata: { dayStart: String(dayStart), rootSha256 },
    onlyIf: new Headers({ 'If-None-Match': '*' }),
  });
  if (!put) {
    const existingAnchor = await env.AUDIT_BUCKET.get(anchorKey);
    if (!existingAnchor) throw new Error('root anchor exists but could not be read');
    const existing = JSON.parse(await existingAnchor.text()) as { rootSha256?: string };
    if (existing.rootSha256 !== rootSha256) throw new Error('daily root conflicts with existing anchor');
  }

  const inserted = await env.DB.prepare(
    `INSERT INTO audit_roots (day_start, event_count, root_sha256, anchor_key, recorded_at)
     VALUES (?, ?, ?, ?, ?)
     ON CONFLICT(day_start) DO NOTHING
     RETURNING day_start`,
  ).bind(dayStart, results.length, rootSha256, anchorKey, Math.floor(Date.now() / 1000))
    .all<{ day_start: number }>();
  if (inserted.results.length === 0) {
    const existing = await env.DB.prepare(
      'SELECT root_sha256 FROM audit_roots WHERE day_start = ?',
    ).bind(dayStart).first<{ root_sha256: string }>();
    if (existing?.root_sha256 !== rootSha256) throw new Error('daily root conflicts with existing D1 row');
  }
  return { dayStart, eventCount: results.length, rootSha256, anchorKey };
}

export async function verifyDaySample(
  env: Env,
  dayStart: number,
  limit = 50,
): Promise<{ checked: number; failures: number }> {
  const dayEnd = dayStart + 86400;
  const { results } = await env.DB.prepare(
    `SELECT event_id, r2_key, sha256
     FROM audit_index
     WHERE occurred_at >= ? AND occurred_at < ?
     ORDER BY occurred_at ASC, event_id ASC
     LIMIT ?`,
  ).bind(dayStart, dayEnd, Math.min(Math.max(limit, 1), 100))
    .all<{ event_id: string; r2_key: string; sha256: string }>();
  let failures = 0;
  for (const row of results) {
    const object = await env.AUDIT_BUCKET.get(row.r2_key);
    if (!object) {
      failures += 1;
      continue;
    }
    const body = await object.text();
    if (await sha256Hex(body) !== row.sha256) failures += 1;
  }
  await env.DB.prepare(
    `INSERT INTO audit_verifications (run_id, day_start, checked_count, failure_count, verified_at)
     VALUES (?, ?, ?, ?, ?)`,
  ).bind(crypto.randomUUID(), dayStart, results.length, failures, Math.floor(Date.now() / 1000)).run();
  return { checked: results.length, failures };
}

async function authenticateReader(request: Request, env: Env): Promise<string | null> {
  const header = request.headers.get('Authorization');
  if (!header || !header.startsWith('Bearer ')) return null;
  const digest = await sha256Hex(header.slice(7).trim());
  for (const entry of env.AUDIT_READERS.split(',')) {
    const separator = entry.indexOf(':');
    if (separator <= 0) continue;
    const label = entry.slice(0, separator).trim();
    const expected = entry.slice(separator + 1).trim().toLowerCase();
    if (label && expected.length === 64 && timingSafeHexEqual(digest, expected)) return label;
  }
  return null;
}

function encodeCursor(occurredAt: number, eventId: string): string {
  return btoa(JSON.stringify([occurredAt, eventId]))
    .replace(/\+/g, '-')
    .replace(/\//g, '_')
    .replace(/=+$/, '');
}

function decodeCursor(value: string): [number, string] | null {
  try {
    const padded = value.replace(/-/g, '+').replace(/_/g, '/') + '='.repeat((4 - (value.length % 4)) % 4);
    const parsed = JSON.parse(atob(padded)) as unknown;
    if (Array.isArray(parsed) && Number.isInteger(parsed[0]) && typeof parsed[1] === 'string') {
      return [parsed[0] as number, parsed[1]];
    }
  } catch {
    return null;
  }
  return null;
}

async function recordRead(
  env: Env,
  reader: string,
  route: 'list' | 'get',
  from: number,
  to: number,
  returned: number,
): Promise<void> {
  await env.DB.prepare(
    `INSERT INTO audit_reads
       (read_id, reader_ref, route, queried_from, queried_to, returned_count, occurred_at)
     VALUES (?, ?, ?, ?, ?, ?, ?)`,
  ).bind(crypto.randomUUID(), reader, route, from, to, returned, Math.floor(Date.now() / 1000)).run();
}

async function handleListEvents(request: Request, env: Env, reader: string): Promise<Response> {
  const url = new URL(request.url);
  const now = Math.floor(Date.now() / 1000);
  const from = Number(url.searchParams.get('from') ?? String(now - 86400));
  const to = Number(url.searchParams.get('to') ?? String(now));
  const limit = Number(url.searchParams.get('limit') ?? '50');
  if (!Number.isInteger(from) || !Number.isInteger(to) || from <= 0 || to < from || to - from > 366 * 86400) {
    return Response.json({ error: 'invalid time range' }, { status: 400 });
  }
  if (!Number.isInteger(limit) || limit < 1 || limit > 100) {
    return Response.json({ error: 'limit must be between 1 and 100' }, { status: 400 });
  }

  let sql = `SELECT event_id, event_type, actor_ref, resource, outcome, occurred_at, r2_key, sha256
             FROM audit_index
             WHERE occurred_at >= ? AND occurred_at <= ?`;
  const bindings: (string | number)[] = [from, to];
  const actor = url.searchParams.get('actor');
  if (actor) {
    if (!ACTOR_PATTERN.test(actor)) return Response.json({ error: 'invalid actor' }, { status: 400 });
    sql += ' AND actor_ref = ?';
    bindings.push(actor);
  }
  const eventType = url.searchParams.get('eventType');
  if (eventType) {
    if (!EVENT_TYPE_PATTERN.test(eventType)) return Response.json({ error: 'invalid event type' }, { status: 400 });
    sql += ' AND event_type = ?';
    bindings.push(eventType);
  }
  const cursorParam = url.searchParams.get('cursor');
  if (cursorParam) {
    const cursor = decodeCursor(cursorParam);
    if (!cursor) return Response.json({ error: 'invalid cursor' }, { status: 400 });
    sql += ' AND (occurred_at > ? OR (occurred_at = ? AND event_id > ?))';
    bindings.push(cursor[0], cursor[0], cursor[1]);
  }
  sql += ' ORDER BY occurred_at ASC, event_id ASC LIMIT ?';
  bindings.push(limit + 1);

  const { results } = await env.DB.prepare(sql).bind(...bindings).all<AuditIndexRow>();
  const page = results.slice(0, limit);
  const last = page[page.length - 1];
  const nextCursor = results.length > limit && last
    ? encodeCursor(last.occurred_at, last.event_id)
    : null;
  await recordRead(env, reader, 'list', from, to, page.length);
  return Response.json({ events: page, nextCursor });
}

async function handleGetEvent(
  request: Request,
  env: Env,
  reader: string,
  eventId: string,
): Promise<Response> {
  const row = await env.DB.prepare(
    `SELECT event_id, event_type, actor_ref, resource, outcome, occurred_at, r2_key, sha256, ingested_at
     FROM audit_index
     WHERE event_id = ?`,
  ).bind(eventId).first<AuditIndexRow>();
  if (!row) return Response.json({ error: 'event not found' }, { status: 404 });

  const object = await env.AUDIT_BUCKET.get(row.r2_key);
  if (!object) {
    await recordRead(env, reader, 'get', row.occurred_at, row.occurred_at, 0);
    return Response.json({ error: 'stored object missing' }, { status: 500 });
  }
  const body = await object.text();
  const computedChecksum = await sha256Hex(body);
  const valid = computedChecksum === row.sha256;
  let event: AuditEvent | null = null;
  if (valid) {
    try {
      const parsed = JSON.parse(body) as AuditEvent;
      if (parsed.eventId === row.event_id) event = parsed;
    } catch {
      event = null;
    }
  }
  await recordRead(env, reader, 'get', row.occurred_at, row.occurred_at, valid ? 1 : 0);
  return Response.json({
    event,
    integrity: {
      storedChecksum: row.sha256,
      computedChecksum,
      valid: valid && event !== null,
    },
  });
}

export default {
  async fetch(request: Request, env: Env): Promise<Response> {
    const url = new URL(request.url);
    if (request.method !== 'GET') return new Response('Method Not Allowed', { status: 405 });
    const reader = await authenticateReader(request, env);
    if (!reader) return new Response('Unauthorized', { status: 401 });

    if (url.pathname === '/audit/events') return handleListEvents(request, env, reader);
    const match = url.pathname.match(/^\/audit\/events\/([0-9a-fA-F-]{8,64})$/);
    if (match) return handleGetEvent(request, env, reader, match[1]);
    return new Response('Not Found', { status: 404 });
  },

  async queue(batch: MessageBatch<AuditEvent>, env: Env): Promise<void> {
    for (const message of batch.messages) {
      try {
        const outcome = await persistAuditEvent(env, message.body);
        if (outcome === 'conflict') {
          console.error('[audit] quarantined conflicting event', message.body.eventId);
        }
        message.ack();
      } catch (error) {
        if (error instanceof InvalidAuditEventError) {
          console.error('[audit] rejected invalid event', error.message);
          message.ack();
        } else {
          console.error('[audit] persist failed, retrying', error);
          message.retry();
        }
      }
    }
  },
} satisfies ExportedHandler<Env>;
```

## 3. Verification

```sql
SELECT
  r.day_start,
  r.event_count AS recorded_count,
  COUNT(i.event_id) AS indexed_count
FROM audit_roots r
LEFT JOIN audit_index i
  ON i.occurred_at >= r.day_start
 AND i.occurred_at < r.day_start + 86400
GROUP BY r.day_start, r.event_count
HAVING COUNT(i.event_id) <> r.event_count
ORDER BY r.day_start DESC
LIMIT 50;
```

```sql
SELECT DISTINCT (i.occurred_at / 86400) * 86400 AS day_start
FROM audit_index i
WHERE NOT EXISTS (
  SELECT 1
  FROM audit_roots r
  WHERE r.day_start = (i.occurred_at / 86400) * 86400
)
ORDER BY day_start ASC
LIMIT 50;
```

```sql
SELECT event_id, reason, raw_sha256, occurred_at, quarantined_at
FROM audit_quarantine
ORDER BY quarantined_at DESC
LIMIT 50;
```

```sql
SELECT sha256, COUNT(*) AS copies
FROM audit_index
GROUP BY sha256
HAVING COUNT(*) > 1
LIMIT 50;
```

```sql
SELECT run_id, day_start, checked_count, failure_count, verified_at
FROM audit_verifications
WHERE failure_count > 0
ORDER BY verified_at DESC
LIMIT 50;
```

```sql
SELECT reader_ref, COUNT(*) AS read_count, MAX(occurred_at) AS last_read_at
FROM audit_reads
GROUP BY reader_ref
ORDER BY read_count DESC
LIMIT 50;
```

## Anti-patterns

- Calling R2 bucket locks Object Lock, WORM or a guarantee that the account root cannot delete data. Bucket lock rules can be removed and are a retention control managed by the account.
- Storing user IDs, IP addresses or event metadata in R2 object keys or custom metadata. Keys and metadata are visible in listings; keep only opaque identifiers and checksums there.
- Fire-and-forget queue sends for privileged actions without `waitUntil` or a documented acceptance of dropped audits. `queue.send()` and `waitUntil` have distinct failure behavior.
- Blindly acknowledging or overwriting a conflicting `event_id`. Quarantine conflicting replays so evidence is not silently replaced.
- Returning event bodies with an unauthenticated route or logging only successful reads while silently omitting unauthorized attempts.
- Treating one D1-side SHA-256 as proof against a privileged rewrite of both R2 and D1. Record roots and, where the risk assessment requires, export the root to an independent destination.

## Gotchas

- Queue delivery is at least once; a consumer can see the same message twice. The `audit_index` primary key and R2 `If-None-Match: *` conditional put make the replay harmless when the body is identical.
- `If-None-Match: *` returns `null` from `R2Bucket.put()` when the key already exists. Treat that as a signal to compare the existing object body instead of assuming the write succeeded.
- Cloudflare Queues limits messages to 128 KB and batches to 100 messages; limit event bodies to 64 KiB so metadata and envelope overhead fit comfortably. Free-plan retention is 24 hours; paid retention is configurable up to 14 days.
- Pagination requires a stable total order. The index is ordered by `(occurred_at, event_id)` and the cursor carries both values; ordering only by `event_id` while sorting by `occurred_at` skips or repeats rows.
- Daily roots are computed over sorted event checksums. Verify the root only after all events for that UTC day are indexed; if a late retry arrives after the root is written, the count mismatch query flags the day for reconciliation.
- R2 lifecycle deletion happens typically within 24 hours of expiration, and bucket lock rules take precedence over lifecycle rules. A bucket with any lock rule cannot be emptied; plan retention changes and lock rule removal as reviewed administrative actions.

## Related

- [SOC 2 audit log immutability with Workers and D1](soc2-audit-log-immutability-workers-d1.md)
- [SOC 2 CC7 system operations](soc2-cc7-system-operations.md)
- [Access control audit logging in Workers](workers-access-control-audit.md)
- [Audit log mandatory](audit-log-mandatory.md)
- [Workers HIPAA audit log with D1](workers-hipaa-audit-log-d1.md)
- [ISO 27001 continuous monitoring automation with Workers and D1](iso-27001-continuous-monitoring-automation-workers-d1.md)
- [Document retention and legal hold](document-retention-legal-hold.md)

## Sources

- AICPA 2017 Trust Services Criteria (with revised points of focus 2022): https://www.aicpa-cima.com/resources/download/2017-trust-services-criteria-with-revised-points-of-focus-2022
- Cloudflare R2 bucket locks: https://developers.cloudflare.com/r2/buckets/bucket-locks/
- Cloudflare R2 object lifecycles: https://developers.cloudflare.com/r2/buckets/object-lifecycles/
- Cloudflare R2 platform limits: https://developers.cloudflare.com/r2/platform/limits/
- Cloudflare R2 Workers API reference: https://developers.cloudflare.com/r2/api/workers/workers-api-reference/
- Cloudflare R2 Workers API usage: https://developers.cloudflare.com/r2/api/workers/workers-api-usage/
- Cloudflare Queues delivery guarantees: https://developers.cloudflare.com/queues/reference/delivery-guarantees/
- Cloudflare Queues platform limits: https://developers.cloudflare.com/queues/platform/limits/
- Cloudflare D1 platform limits: https://developers.cloudflare.com/d1/platform/limits/
- Cloudflare D1 SQL statements: https://developers.cloudflare.com/d1/sql-api/sql-statements/
- Cloudflare Workers limits: https://developers.cloudflare.com/workers/platform/limits/
- Cloudflare Workers Context API waitUntil: https://developers.cloudflare.com/workers/runtime-apis/context/
- 17 CFR 210.2-06 (Cornell LII): https://www.law.cornell.edu/cfr/text/17/210.2-06
