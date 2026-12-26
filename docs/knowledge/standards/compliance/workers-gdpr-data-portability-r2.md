# GDPR Article 20 Data Portability Export in Cloudflare Workers with R2

Date: 2026-08-24 / Author: example.com / Status: production

## Status correction

Corrected on 2026-12-26 against Regulation (EU) 2016/679 (GDPR) Articles 6(1)(a)–(b), 9(2)(a), 12(2)–(6), 17, 20 and 32, Article 29 Working Party Guidelines on the right to data portability (WP242 rev.01, endorsed by the EDPB), EDPB Guidelines 01/2022 on data subject rights — right of access (version 2.1, adopted 28 March 2023, minor corrections 30 May 2024), and Cloudflare Workers, D1, R2 and Queues documentation.

Earlier revisions called `R2Bucket.createPresignedUrl()` from a Worker, stored the resulting `presigned_url` in D1, promised a "7-day TTL presigned URL" and a 30-day response clock, exported `SELECT *` from profile, sessions and orders including session IP addresses and user agents, asserted that an upload metadata list alone satisfies portability, sent download links through the discontinued MailChannels Workers path with a placeholder sender address, used a hardcoded identity stub and example domains, ran the whole build in the request handler, and never deleted export objects. Corrected positions:

- **Article 20 scope is narrower than Article 15 access**: Article 20(1) applies to personal data provided by the data subject — actively provided data and observed data — processed by automated means on the basis of consent under Article 6(1)(a) or 9(2)(a), or a contract under Article 6(1)(b). Inferred or derived data, controller-created analysis, security logs processed on another basis, and data about other people are outside the right (Article 20(4) protects others' rights). A broader access export may be offered separately under Article 15; do not call every table a portability export.
- **One calendar month, not 30 days**: Article 12(3) requires action without undue delay and at the latest within one calendar month of receipt, extendable by up to two further months for complexity or number of requests; the extension and reasons must be notified within one month of receipt. Use UTC calendar-month arithmetic with end-of-month clamping. Article 12(4) requires reasons and remedies where the controller refuses or does not act; Article 12(5) makes the right free save manifestly unfounded or excessive requests; Article 12(6) permits proportionate identity verification only where there are reasonable doubts. EDPB Guidelines 01/2022 paragraph 159 recognises a possible suspension while awaiting identity information where the controller asked without undue delay.
- **No `R2Bucket.createPresignedUrl()`**: the Workers R2 binding exposes object operations such as `get`, `put`, `delete` and `list`; it does not generate presigned URLs. Presigned URLs are generated server-side with R2 API credentials (access key ID and secret access key) and SigV4, for example with the `aws4fetch` `AwsClient` or an AWS SDK, using the S3 API endpoint. Expiry must be 1 second to 7 days (604,800 seconds); a presigned URL is a bearer token; it works on the S3 API domain and not custom domains; it supports `GET`, `HEAD`, `PUT` and `DELETE`, not `POST`.
- **Do not store download credentials in D1**: `presigned_url` was a bearer credential persisted in a database row and returned to every status listing. Store only the export prefix, object metadata, expiry and non-sensitive status in D1; mint a short-lived presigned URL on demand or, preferably for this card, stream the private object through an authenticated Worker download route using the R2 binding. Never log a presigned URL.
- **Stream uploaded files, not just metadata**: an upload listing is not the uploaded personal data. The build copies each object under the user's R2 prefix into the temporary export prefix using a known-length stream (`FixedLengthStream`) and records it in the export manifest, alongside a JSON document of allowlisted structured data. No `SELECT *`; column lists are explicit and exclude credentials, tokens, internal risk fields, other users' data and inferred scores. The export includes an `exclusions` list explaining what was omitted and why.
- **Sessions and observed data**: session IP addresses and user agents in the old export were included indiscriminately even when the processing was security logging on a different legal basis. Determine scope per processing activity: include observed data that is processed by automated means on a consent or contract basis, and exclude security, fraud, legal-obligation and legitimate-interest logs from the Article 20 export while documenting their availability under Article 15 if applicable.
- **Background build and cleanup**: building the export in the request handler risks Worker CPU and memory limits for large accounts. Intake commits the request in D1 and enqueues `{ requestId }`; a Queue consumer builds the export and writes `export.json` plus `files/` into a private `EXPORT_BUCKET` under `exports/${requestId}/`. A scheduled cleanup deletes that prefix and clears `export_prefix` and `subject_ref` when the bounded export retention period ends (the schema uses 7 days as a temporary-copy policy, not a statutory period). R2 `list()` returns at most 1000 keys with `truncated`/`cursor`; `delete()` accepts up to 1000 keys per call and is strongly consistent. KV and D1 remain unaffected except for the request and event rows.
- **Delivery and notifications**: the user authenticated session can poll status and download the manifest and files through the Worker, which streams the private R2 objects with `content-disposition: attachment` and `cache-control: no-store`. Do not depend on the MailChannels Workers Send API or a placeholder sender; if an email notification is added, use the platform's current transactional email provider and never put a bearer URL in logs or analytics. Download events record category only, not the filename or object key.
- **Code and links**: replaced the non-existent presign binding, stored bearer URL, `SELECT *` export, unbounded request-time build, MailChannels call and placeholder commands with a complete schema, calendar-month intake, Queue-driven build with allowlisted datasets and streamed upload copy, authenticated download, expiry cleanup, optional correct S3 presign helper, relative links and official sources.

## Symptom / Use-case

A user asks for a copy of their data "in a portable format". The Worker calls a non-existent `createPresignedUrl` method on the R2 binding, stores a signed URL in D1 and returns it in every status response, exports `SELECT *` from every table including security sessions and internal order risk fields, lists upload keys without the files, runs the build synchronously until the Worker hits CPU limits, and never removes the temporary export. A data subject receives another user's data from a shared table, or receives only a JSON list of filenames instead of their uploaded content. Support cannot say which categories were in scope under Article 20 or when the temporary copy was deleted.

The platform needs an authenticated intake with a one-month clock, an explicit Article 20 scope allowlist, a Queue-driven build that streams uploads into a private export prefix, authenticated streaming downloads without stored bearer URLs, bounded export retention with cleanup, and evidence that does not contain the raw identifier after expiry.

## Context

Key requirements in force on 26 December 2026:

- **Article 20(1)–(4)**: provided data (actively provided and observed), consent or contract basis, automated processing, structured commonly used machine-readable format, direct transmission where technically feasible, no prejudice to Article 17, not for public-interest tasks or official authority, and protection of others' rights.
- **Article 12(2)–(6)**: facilitation, one-month deadline with two-month extension notice within one month of receipt and reasons, refusal reasons and remedies, free of charge except manifestly unfounded or excessive requests, proportionate identity verification.
- **WP242 rev.01**: clarifies provided versus inferred data, interoperable formats (JSON, CSV, XML), direct transmission feasibility, and the relation with Article 15 access.
- **Cloudflare R2**: Workers binding can stream objects; `R2Bucket.list()` max 1000 per page with `truncated`/`cursor`; `delete()` accepts up to 1000 keys; R2 presigned URLs are generated with S3 credentials/SigV4, expire from 1 second to 7 days, are bearer tokens and work only on the S3 API domain for `GET`, `HEAD`, `PUT` and `DELETE`.
- **Cloudflare Queues and D1**: at-least-once delivery, Queue messages carry only the request identifier; D1 `batch()` is one transaction and rejects `BEGIN`/`COMMIT`; conditional `UPDATE ... RETURNING` claims builds and updates state atomically.

## 1. Schema — Product Tables and Portability Requests

```sql
-- migrations/0001_portability_r2.sql
PRAGMA foreign_keys = ON;

CREATE TABLE IF NOT EXISTS users (
  id           TEXT PRIMARY KEY,
  email        TEXT NOT NULL,
  display_name TEXT,
  created_at   INTEGER NOT NULL
);

CREATE TABLE IF NOT EXISTS user_profiles (
  user_id  TEXT PRIMARY KEY REFERENCES users(id) ON DELETE CASCADE,
  bio      TEXT,
  locale   TEXT,
  timezone TEXT
);

CREATE TABLE IF NOT EXISTS user_posts (
  id         TEXT PRIMARY KEY,
  user_id    TEXT NOT NULL REFERENCES users(id) ON DELETE CASCADE,
  body       TEXT NOT NULL,
  created_at INTEGER NOT NULL
);
CREATE INDEX IF NOT EXISTS idx_user_posts_user
  ON user_posts(user_id, created_at);

CREATE TABLE IF NOT EXISTS user_orders (
  id          TEXT PRIMARY KEY,
  user_id     TEXT NOT NULL REFERENCES users(id) ON DELETE CASCADE,
  total_cents INTEGER NOT NULL,
  currency    TEXT NOT NULL,
  created_at  INTEGER NOT NULL
);
CREATE INDEX IF NOT EXISTS idx_user_orders_user
  ON user_orders(user_id, created_at);

CREATE TABLE IF NOT EXISTS user_uploads (
  object_key  TEXT PRIMARY KEY CHECK (object_key LIKE 'uploads/%'),
  user_id     TEXT NOT NULL REFERENCES users(id) ON DELETE CASCADE,
  uploaded_at INTEGER NOT NULL
);
CREATE INDEX IF NOT EXISTS idx_user_uploads_user
  ON user_uploads(user_id);

CREATE TABLE IF NOT EXISTS portability_requests (
  id                    TEXT PRIMARY KEY,
  reference             TEXT NOT NULL UNIQUE,
  subject_ref           TEXT,
  request_source        TEXT NOT NULL CHECK (request_source IN ('web', 'ios', 'android', 'api', 'admin')),
  received_at           INTEGER NOT NULL CHECK (received_at > 0),
  due_at                INTEGER NOT NULL,
  extended_due_at       INTEGER,
  extension_notified_at INTEGER,
  status                TEXT NOT NULL DEFAULT 'queued' CHECK (status IN ('queued', 'building', 'ready', 'failed', 'expired', 'refused')),
  build_lease_until     INTEGER,
  export_prefix         TEXT,
  export_expires_at     INTEGER,
  completed_at          INTEGER,
  last_error            TEXT,
  refusal_reason        TEXT,
  created_at            INTEGER NOT NULL DEFAULT (unixepoch()),
  updated_at            INTEGER NOT NULL DEFAULT (unixepoch()),
  CHECK (due_at > received_at),
  CHECK (extended_due_at IS NULL OR extended_due_at > due_at),
  CHECK (extended_due_at IS NULL OR extension_notified_at IS NOT NULL),
  CHECK (status != 'ready' OR (export_prefix IS NOT NULL AND export_expires_at IS NOT NULL AND completed_at IS NOT NULL)),
  CHECK (status != 'expired' OR (export_prefix IS NULL AND subject_ref IS NULL)),
  CHECK (status != 'refused' OR (subject_ref IS NULL AND refusal_reason IS NOT NULL AND length(refusal_reason) > 0))
);
CREATE INDEX IF NOT EXISTS idx_portability_requests_subject
  ON portability_requests(subject_ref, status);
CREATE INDEX IF NOT EXISTS idx_portability_requests_due
  ON portability_requests(status, due_at);
CREATE INDEX IF NOT EXISTS idx_portability_requests_expiry
  ON portability_requests(status, export_expires_at);

CREATE TABLE IF NOT EXISTS portability_events (
  id          TEXT PRIMARY KEY,
  request_id  TEXT NOT NULL REFERENCES portability_requests(id),
  event_type  TEXT NOT NULL CHECK (event_type IN (
                'request_received', 'queue_send_failed', 'deadline_extended',
                'build_started', 'export_ready', 'export_failed',
                'export_downloaded', 'export_expired'
              )),
  occurred_at INTEGER NOT NULL,
  actor       TEXT NOT NULL CHECK (length(actor) > 0),
  detail_ref  TEXT
);
CREATE INDEX IF NOT EXISTS idx_portability_events_request
  ON portability_events(request_id, occurred_at ASC);
```

`subject_ref` links the request to the authenticated account only while the request is queued, building or ready; it is cleared when the temporary export expires. `export_prefix` is the R2 prefix under the private export bucket; no presigned URL or object content is stored in D1.

## 2. Intake and Calendar-Month Deadlines

```typescript
// src/portability/intake.ts
export interface Env {
  DB: D1Database;
  USER_DATA: R2Bucket;
  EXPORT_BUCKET: R2Bucket;
  EXPORT_QUEUE: Queue<{ requestId: string }>;
}

export type RequestSource = 'web' | 'ios' | 'android' | 'api' | 'admin';

export function addMonths(epochSeconds: number, months: number): number {
  const date = new Date(epochSeconds * 1000);
  const day = date.getUTCDate();
  const firstOfTarget = new Date(Date.UTC(
    date.getUTCFullYear(),
    date.getUTCMonth() + months,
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

export interface CreatedExportRequest {
  requestId: string;
  reference: string;
  dueAt: number;
  existing: boolean;
}

export async function createPortabilityRequest(
  env: Env,
  actor: string,
  subjectId: string,
  source: RequestSource,
  now = Math.floor(Date.now() / 1000),
): Promise<CreatedExportRequest> {
  // subjectId and actor come from the authenticated session at the route
  // boundary. Never accept an account identifier or email from the body.
  if (!subjectId || !actor) throw new Error('authenticated subject required');

  const existing = await env.DB.prepare(
    `SELECT id, reference, due_at
       FROM portability_requests
      WHERE subject_ref = ?
        AND (status IN ('queued', 'building')
             OR (status = 'ready' AND export_expires_at > ?))
      ORDER BY created_at DESC
      LIMIT 1`,
  )
    .bind(subjectId, now)
    .first<{ id: string; reference: string; due_at: number }>();

  if (existing) {
    return {
      requestId: existing.id,
      reference: existing.reference,
      dueAt: existing.due_at,
      existing: true,
    };
  }

  const user = await env.DB.prepare('SELECT id FROM users WHERE id = ?')
    .bind(subjectId)
    .first<{ id: string }>();
  if (!user) throw new Error('user not found');

  const requestId = crypto.randomUUID();
  const reference = crypto.randomUUID();
  const dueAt = addMonths(now, 1);

  await env.DB.batch([
    env.DB.prepare(
      `INSERT INTO portability_requests
         (id, reference, subject_ref, request_source, received_at, due_at,
          status, created_at, updated_at)
       VALUES (?, ?, ?, ?, ?, ?, 'queued', ?, ?)`,
    ).bind(requestId, reference, subjectId, source, now, dueAt, now, now),
    env.DB.prepare(
      `INSERT INTO portability_events
         (id, request_id, event_type, occurred_at, actor, detail_ref)
       VALUES (?, ?, 'request_received', ?, ?, ?)`,
    ).bind(crypto.randomUUID(), requestId, now, actor, source),
  ]);

  try {
    // Queue only the request identifier; no email address or subject ID.
    await env.EXPORT_QUEUE.send({ requestId });
  } catch (error) {
    await env.DB.prepare(
      `INSERT INTO portability_events
         (id, request_id, event_type, occurred_at, actor, detail_ref)
       VALUES (?, ?, 'queue_send_failed', ?, 'system', ?)`,
    )
      .bind(
        crypto.randomUUID(),
        requestId,
        now,
        error instanceof Error ? error.message.slice(0, 200) : 'enqueue failed',
      )
      .run();
  }

  return { requestId, reference, dueAt, existing: false };
}

export async function extendPortabilityDeadline(
  env: Env,
  actor: string,
  requestId: string,
  reason: string,
  now = Math.floor(Date.now() / 1000),
): Promise<{ extendedDueAt: number }> {
  if (!reason.trim()) throw new Error('extension reason is required');
  const request = await env.DB.prepare(
    `SELECT received_at, due_at, extended_due_at
       FROM portability_requests WHERE id = ?`,
  )
    .bind(requestId)
    .first<{ received_at: number; due_at: number; extended_due_at: number | null }>();
  if (!request) throw new Error('request not found');
  if (request.extended_due_at != null) throw new Error('deadline already extended');
  if (now > request.due_at) throw new Error('extension notice is late');

  const extendedDueAt = addMonths(request.received_at, 3);
  await env.DB.batch([
    env.DB.prepare(
      `UPDATE portability_requests
          SET extended_due_at = ?, extension_notified_at = ?, updated_at = ?
        WHERE id = ? AND extended_due_at IS NULL`,
    ).bind(extendedDueAt, now, now, requestId),
    env.DB.prepare(
      `INSERT INTO portability_events
         (id, request_id, event_type, occurred_at, actor, detail_ref)
       VALUES (?, ?, 'deadline_extended', ?, ?, ?)`,
    ).bind(crypto.randomUUID(), requestId, now, actor, reason.trim().slice(0, 240)),
  ]);

  return { extendedDueAt };
}
```

The extension notice is recorded within the original one-month period; the caller delivers the notice with reasons. A duplicate request while a build is active returns the existing reference instead of creating parallel exports or an arbitrary 24-hour block that could delay the statutory deadline.

## 3. Queue Build — Allowlisted Structured Data and Streamed Uploads

```typescript
// src/portability/build.ts
import type { Env } from './intake';

export const EXPORT_TTL_SECONDS = 7 * 24 * 60 * 60;
const BUILD_LEASE_SECONDS = 900;

const EXPORT_DATASETS = [
  {
    key: 'account',
    origin: 'actively_provided',
    sql: 'SELECT id, email, display_name, created_at FROM users WHERE id = ?',
  },
  {
    key: 'profile',
    origin: 'actively_provided',
    sql: 'SELECT user_id, bio, locale, timezone FROM user_profiles WHERE user_id = ?',
  },
  {
    key: 'posts',
    origin: 'actively_provided',
    sql: 'SELECT id, body, created_at FROM user_posts WHERE user_id = ? ORDER BY created_at',
  },
  {
    key: 'orders',
    origin: 'actively_provided',
    sql: 'SELECT id, total_cents, currency, created_at FROM user_orders WHERE user_id = ? ORDER BY created_at',
  },
] as const;

const EXCLUSIONS = [
  {
    category: 'inferred_and_derived_data',
    reason: 'Inferred or derived data is not provided data under Article 20 and WP242 rev.01',
  },
  {
    category: 'security_and_fraud_logs',
    reason: 'Processed for security or legal obligations on another basis; available under Article 15 where applicable',
  },
  {
    category: 'other_users_data',
    reason: 'Article 20(4) requires that portability not adversely affect the rights of others',
  },
  {
    category: 'credentials_and_tokens',
    reason: 'Password hashes, MFA secrets, session tokens and OAuth tokens are never exported',
  },
];

export async function deleteR2Prefix(bucket: R2Bucket, prefix: string): Promise<void> {
  for (let page = 0; page < 10000; page += 1) {
    const listed = await bucket.list({ prefix, limit: 1000 });
    if (listed.objects.length === 0) return;
    const keys = listed.objects.map((object) => object.key);
    for (let index = 0; index < keys.length; index += 1000) {
      await bucket.delete(keys.slice(index, index + 1000));
    }
  }
  throw new Error('R2 prefix cleanup exceeded page safety limit');
}

async function copyUploadObject(
  env: Env,
  sourceKey: string,
  targetKey: string,
): Promise<{ size: number; contentType: string } | null> {
  const source = await env.USER_DATA.get(sourceKey);
  if (!source) return null;
  const { readable, writable } = new FixedLengthStream(source.size);
  const pipe = source.body.pipeTo(writable);
  try {
    // R2 put accepts a known-length stream; FixedLengthStream supplies it.
    await env.EXPORT_BUCKET.put(targetKey, readable, {
      httpMetadata: source.httpMetadata,
    });
    await pipe;
  } catch (error) {
    await pipe.catch(() => undefined);
    throw error;
  }
  return {
    size: source.size,
    contentType: source.httpMetadata?.contentType ?? 'application/octet-stream',
  };
}

async function collectStructuredData(
  env: Env,
  subjectId: string,
): Promise<Record<string, unknown>> {
  const data: Record<string, unknown> = {};
  for (const dataset of EXPORT_DATASETS) {
    const { results } = await env.DB.prepare(dataset.sql)
      .bind(subjectId)
      .all();
    data[dataset.key] = {
      origin: dataset.origin,
      rows: results,
    };
  }
  return data;
}

export async function buildExport(
  env: Env,
  requestId: string,
  now = Math.floor(Date.now() / 1000),
): Promise<void> {
  const claimed = await env.DB.prepare(
    `UPDATE portability_requests
        SET status = 'building', build_lease_until = ?, updated_at = ?
      WHERE id = ?
        AND (status IN ('queued', 'failed')
             OR (status = 'building' AND build_lease_until IS NOT NULL AND build_lease_until <= ?))
      RETURNING id, reference, subject_ref`,
  )
    .bind(now + BUILD_LEASE_SECONDS, now, requestId, now)
    .first<{ id: string; reference: string; subject_ref: string | null }>();

  if (!claimed) return;
  if (!claimed.subject_ref) throw new Error('request subject is unavailable');
  const subjectId = claimed.subject_ref;
  const exportPrefix = `exports/${requestId}/`;

  try {
    await env.DB.prepare(
      `INSERT INTO portability_events
         (id, request_id, event_type, occurred_at, actor)
       VALUES (?, ?, 'build_started', ?, 'system')`,
    )
      .bind(crypto.randomUUID(), requestId, now)
      .run();

    // Clean any partial output left by an earlier failed attempt.
    await deleteR2Prefix(env.EXPORT_BUCKET, exportPrefix);

    const structured = await collectStructuredData(env, subjectId);

    const files: Array<{
      export_path: string;
      file_name: string;
      size_bytes: number;
      content_type: string;
    }> = [];

    const uploadPrefix = `uploads/${subjectId}/`;
    let cursor: string | undefined;
    do {
      const listed = await env.USER_DATA.list({
        prefix: uploadPrefix,
        cursor,
        limit: 500,
      });
      for (const object of listed.objects) {
        const fileName = object.key.slice(uploadPrefix.length);
        const exportPath = `files/${encodeURIComponent(fileName)}`;
        const copied = await copyUploadObject(
          env,
          object.key,
          `${exportPrefix}${exportPath}`,
        );
        if (copied) {
          files.push({
            export_path: exportPath,
            file_name: fileName,
            size_bytes: copied.size,
            content_type: copied.contentType,
          });
        }
      }
      cursor = listed.truncated ? listed.cursor : undefined;
    } while (cursor);

    const document = JSON.stringify({
      export_version: '2.0',
      scope: 'article_20_portability',
      generated_at: new Date(now * 1000).toISOString(),
      request_reference: claimed.reference,
      data_basis: 'consent_or_contract_automated',
      structured_data: structured,
      uploads: { count: files.length, files },
      exclusions: EXCLUSIONS,
    });

    await env.EXPORT_BUCKET.put(`${exportPrefix}export.json`, document, {
      httpMetadata: { contentType: 'application/json' },
      customMetadata: { export_version: '2.0' },
    });

    const expiresAt = now + EXPORT_TTL_SECONDS;
    await env.DB.batch([
      env.DB.prepare(
        `UPDATE portability_requests
            SET status = 'ready', build_lease_until = NULL, export_prefix = ?,
                export_expires_at = ?, completed_at = ?, last_error = NULL, updated_at = ?
          WHERE id = ? AND status = 'building'`,
      ).bind(exportPrefix, expiresAt, now, now, requestId),
      env.DB.prepare(
        `INSERT INTO portability_events
           (id, request_id, event_type, occurred_at, actor, detail_ref)
         VALUES (?, ?, 'export_ready', ?, 'system', ?)`,
      ).bind(crypto.randomUUID(), requestId, now, `files:${files.length}`),
    ]);
  } catch (error) {
    const message = error instanceof Error ? error.message : String(error);
    await env.DB.batch([
      env.DB.prepare(
        `UPDATE portability_requests
            SET status = 'failed', build_lease_until = NULL, last_error = ?, updated_at = ?
          WHERE id = ? AND status = 'building'`,
      ).bind(message.slice(0, 500), now, requestId),
      env.DB.prepare(
        `INSERT INTO portability_events
           (id, request_id, event_type, occurred_at, actor, detail_ref)
         VALUES (?, ?, 'export_failed', ?, 'system', ?)`,
      ).bind(crypto.randomUUID(), requestId, now, message.slice(0, 200)),
    ]);
    throw error;
  }
}

export default {
  async queue(
    batch: MessageBatch<{ requestId: string }>,
    env: Env,
  ): Promise<void> {
    for (const message of batch.messages) {
      const requestId = message.body?.requestId;
      if (!requestId || typeof requestId !== 'string') {
        console.error('[portability] malformed queue message');
        message.ack();
        continue;
      }
      try {
        await buildExport(env, requestId);
        message.ack();
      } catch (error) {
        console.error('[portability] export build failed', {
          requestId,
          attempt: message.attempts,
          error: error instanceof Error ? error.message : 'unknown error',
        });
        message.retry({ delaySeconds: Math.min(300, 60 * message.attempts) });
      }
    }
  },
} satisfies ExportedHandler<Env>;
```

The JSON contains only explicit columns, provided data categories and a manifest of copied uploads. Uploaded objects are copied into the private export bucket, not merely listed. If a large account approaches Worker memory or D1 response limits, split structured datasets into per-table files or paginate rows; each copied object is streamed with a known length rather than buffered as a single base64 string. Configure a dead-letter queue for the export consumer so exhausted builds are preserved for inspection.

## 4. Authenticated Download, Promised Expiry Cleanup and Optional S3 Presigning

```typescript
// src/portability/download.ts
import type { Env } from './intake';
import { deleteR2Prefix } from './build';

export async function getPortabilityStatus(
  env: Env,
  subjectId: string,
  reference: string,
) {
  const row = await env.DB.prepare(
    `SELECT reference, status, received_at, due_at, extended_due_at,
            export_expires_at, completed_at, refusal_reason, last_error
       FROM portability_requests
      WHERE reference = ? AND subject_ref = ?`,
  )
    .bind(reference, subjectId)
    .first();
  if (!row) return { status: 404 as const, body: { error: 'not_found' } };
  return { status: 200 as const, body: row };
}

export async function downloadExportFile(
  env: Env,
  subjectId: string,
  reference: string,
  filePath: string,
  now = Math.floor(Date.now() / 1000),
): Promise<Response> {
  const allowedPath = filePath === 'export.json' || /^files\/[A-Za-z0-9._%-]+$/.test(filePath);
  if (!allowedPath || filePath.includes('..')) {
    return Response.json({ error: 'invalid_file_path' }, { status: 400 });
  }

  const request = await env.DB.prepare(
    `SELECT export_prefix, export_expires_at, status
       FROM portability_requests
      WHERE reference = ? AND subject_ref = ?`,
  )
    .bind(reference, subjectId)
    .first<{
      export_prefix: string | null;
      export_expires_at: number | null;
      status: string;
    }>();

  if (!request || request.status !== 'ready' || !request.export_prefix) {
    return Response.json({ error: 'export_not_ready' }, { status: 404 });
  }
  if (request.export_expires_at == null || request.export_expires_at <= now) {
    return Response.json({ error: 'export_expired' }, { status: 410 });
  }

  const object = await env.EXPORT_BUCKET.get(`${request.export_prefix}${filePath}`);
  if (!object) return Response.json({ error: 'file_not_found' }, { status: 404 });

  const requestRow = await env.DB.prepare(
    `SELECT id FROM portability_requests WHERE reference = ? AND subject_ref = ?`,
  )
    .bind(reference, subjectId)
    .first<{ id: string }>();

  if (requestRow) {
    await env.DB.prepare(
      `INSERT INTO portability_events
         (id, request_id, event_type, occurred_at, actor, detail_ref)
       VALUES (?, ?, 'export_downloaded', ?, 'subject', ?)`,
    )
      .bind(
        crypto.randomUUID(),
        requestRow.id,
        now,
        filePath === 'export.json' ? 'manifest' : 'attachment',
      )
      .run();
  }

  return new Response(object.body, {
    status: 200,
    headers: {
      'content-type': object.httpMetadata?.contentType ?? 'application/octet-stream',
      'content-disposition': `attachment; filename="export-${reference}-${filePath === 'export.json' ? 'manifest.json' : 'file'}"; filename*=UTF-8''${encodeURIComponent(filePath)}`,
      'cache-control': 'no-store',
    },
  });
}

export async function expireExports(
  env: Env,
  now = Math.floor(Date.now() / 1000),
  limit = 20,
): Promise<{ expired: number }> {
  const { results } = await env.DB.prepare(
    `SELECT id, export_prefix
       FROM portability_requests
      WHERE status = 'ready' AND export_expires_at <= ?
      ORDER BY export_expires_at ASC
      LIMIT ?`,
  )
    .bind(now, limit)
    .all<{ id: string; export_prefix: string }>();

  let expired = 0;
  for (const row of results) {
    if (row.export_prefix) {
      await deleteR2Prefix(env.EXPORT_BUCKET, row.export_prefix);
    }
    const changed = await env.DB.prepare(
      `UPDATE portability_requests
          SET status = 'expired', export_prefix = NULL, subject_ref = NULL,
              updated_at = ?
        WHERE id = ? AND status = 'ready'
        RETURNING id`,
    )
      .bind(now, row.id)
      .first<{ id: string }>();
    if (changed) {
      await env.DB.prepare(
        `INSERT INTO portability_events
           (id, request_id, event_type, occurred_at, actor, detail_ref)
         VALUES (?, ?, 'export_expired', ?, 'system', 'temporary-export-deleted')`,
      )
        .bind(crypto.randomUUID(), row.id, now)
        .run();
      expired += 1;
    }
  }
  return { expired };
}
```

If the platform prefers short-lived S3 presigned URLs instead of streaming through the Worker, generate them on demand with `aws4fetch` using R2 API credentials. The following helper replaces the non-existent binding method; it does not call R2 to sign, does not store the URL, and restricts expiry to the documented 1–604,800 second range:

```typescript
// src/portability/presign.ts
import { AwsClient } from 'aws4fetch';

export interface PresignEnv {
  R2_ACCOUNT_ID: string;
  R2_ACCESS_KEY_ID: string;
  R2_SECRET_ACCESS_KEY: string;
  EXPORT_BUCKET_NAME: string;
}

export async function signExportDownloadUrl(
  env: PresignEnv,
  exportKey: string,
  expiresInSeconds: number,
): Promise<string> {
  if (!Number.isInteger(expiresInSeconds) || expiresInSeconds < 1 || expiresInSeconds > 604800) {
    throw new Error('R2 presigned URL expiry must be 1 to 604800 seconds');
  }
  if (!/^exports\/[A-Za-z0-9-]+\/(export\.json|files\/[A-Za-z0-9._%-]+)$/.test(exportKey)) {
    throw new Error('invalid export key');
  }
  const client = new AwsClient({
    accessKeyId: env.R2_ACCESS_KEY_ID,
    secretAccessKey: env.R2_SECRET_ACCESS_KEY,
  });
  const url = new URL(
    `https://${env.R2_ACCOUNT_ID}.r2.cloudflarestorage.com/${env.EXPORT_BUCKET_NAME}/${exportKey}`,
  );
  url.searchParams.set('X-Amz-Expires', String(expiresInSeconds));
  const signed = await client.sign(new Request(url, { method: 'GET' }), {
    aws: { signQuery: true },
  });
  return signed.url;
}
```

Presigned URLs are bearer tokens that anyone holding the URL can use until expiry; use short expiries, never log them, never return them in a list response, and remember they work only on the S3 API domain for `GET`, `HEAD`, `PUT` and `DELETE` (not `POST`). The Worker streaming route is simpler when the authenticated session is available and avoids placing a bearer credential in email or browser history.

## Anti-patterns

- **Calling `createPresignedUrl` on the R2 binding** — the binding does not expose presigning; use `aws4fetch`/SigV4 with R2 API credentials on the S3 API endpoint or stream through an authenticated Worker route.
- **Storing a presigned URL in D1** — it is a credential; store only the private prefix and expiry and mint URLs on demand.
- **Exporting with `SELECT *`** — explicit columns prevent password hashes, MFA secrets, OAuth tokens, internal risk scores, other users' data and inferred fields from leaking into a portability export.
- **Listing uploads without the files** — Article 20 provided data includes uploaded content; stream the objects into the export or provide authenticated per-file downloads with the manifest.
- **Building huge exports in the request handler** — use a Queue consumer and private R2 prefix; keep the HTTP path fast and retryable.
- **Promising 24-hour rate limits or 30-day statutory SLAs** — the deadline is one calendar month with a two-month extension notice; use active-request deduplication and the manifestly-unfounded-or-excessive test under Article 12(5).
- **Keeping temporary exports forever** — delete the export prefix and scrub `subject_ref` and `export_prefix` on expiry; log only category, not filenames or object keys.
- **Emailing a long-lived download link through a placeholder provider** — use the platform's current email provider or authenticated download; never hardcode sender addresses or bearer links.

## Gotchas

- R2 Workers binding `list()` returns up to 1000 objects, may return fewer, and uses `truncated` and `cursor`; `delete()` takes a single key or an array of up to 1000 keys and is strongly consistent. A prefix needs repeated listing/deletion until empty, because deleting one page changes what the next page returns.
- `FixedLengthStream` is required when calling `R2Bucket.put()` with a `ReadableStream` whose length would otherwise be unknown; use the source object's size. Do not `await object.arrayBuffer()` for large uploads inside a Worker with a 128 MB memory limit.
- Workers memory per isolate is 128 MB and default paid CPU is 30 seconds (configurable up to 5 minutes); a Queue build still has CPU/wall-time limits, so paginate D1 rows and copy files one at a time.
- `R2Bucket.get()` returns a stream; returning `object.body` in a `Response` streams the object without buffering. Set `cache-control: no-store` and `content-disposition: attachment` so exported personal data is not cached or rendered inline.
- Presigned URL expiry: R2 accepts 1 second to 604,800 seconds (7 days), rejects `POST`, works on the S3 API domain only, and treats the URL as a bearer token. `aws4fetch` signs locally; no R2 call is made at signing time.
- D1 `batch()` commits its statements in one SQLite transaction and rejects `BEGIN`/`COMMIT`; conditional `UPDATE ... RETURNING` claims a build exactly once even when Queue delivers duplicates.
- Queue is at-least-once; keep `buildExport` idempotent by clearing the export prefix before writing and overwriting `export.json` and file keys. Without a dead-letter queue, messages reaching `max_retries` are deleted permanently.
- The 7-day export retention in `EXPORT_TTL_SECONDS` is an operational policy for the temporary copy, not a statutory rule. Shorten it where possible and run `expireExports` on a Cron trigger; a failed R2 deletion leaves the request `ready` so the next run retries instead of orphaning objects.
- Do not include session IP addresses, user agents, fraud scores or derived segments in the Article 20 export unless the processing activity is automated and based on consent or contract and the data is provided or observed; document the exclusion and offer Article 15 access separately.

## Verification

```sql
-- 1. Open portability requests and the effective calendar-month deadline.
SELECT reference, status,
       datetime(received_at, 'unixepoch') AS received_utc,
       datetime(due_at, 'unixepoch') AS due_utc,
       datetime(COALESCE(extended_due_at, due_at), 'unixepoch') AS effective_due_utc,
       CASE WHEN COALESCE(extended_due_at, due_at) <= unixepoch('now') THEN 'overdue' ELSE 'open' END AS deadline_state
  FROM portability_requests
 WHERE status NOT IN ('ready', 'expired', 'refused')
 ORDER BY COALESCE(extended_due_at, due_at) ASC;

-- 2. Ready exports, their expiry dates and cleanup candidates.
SELECT reference, datetime(completed_at, 'unixepoch') AS completed_utc,
       datetime(export_expires_at, 'unixepoch') AS expires_utc,
       CASE WHEN export_expires_at <= unixepoch('now') THEN 'expired-pending-cleanup' ELSE 'available' END AS state
  FROM portability_requests
 WHERE status = 'ready'
 ORDER BY export_expires_at ASC
 LIMIT 50;

-- 3. Extension notices recorded after the original one-month period.
SELECT reference, datetime(received_at, 'unixepoch') AS received_utc,
       datetime(extension_notified_at, 'unixepoch') AS notified_utc,
       datetime(due_at, 'unixepoch') AS original_due_utc
  FROM portability_requests
 WHERE extended_due_at IS NOT NULL
   AND extension_notified_at > due_at;

-- 4. Failed builds with the last error (no subject or email is shown).
SELECT reference, datetime(received_at, 'unixepoch') AS received_utc,
       datetime(updated_at, 'unixepoch') AS updated_utc, last_error
  FROM portability_requests
 WHERE status = 'failed'
 ORDER BY updated_at DESC;

-- 5. Ready, expired or refused rows retaining a subject reference or export prefix.
SELECT reference, status, export_prefix, subject_ref
  FROM portability_requests
 WHERE (status = 'expired' AND (subject_ref IS NOT NULL OR export_prefix IS NOT NULL))
    OR (status = 'refused' AND subject_ref IS NOT NULL)
    OR (status = 'ready' AND (export_prefix IS NULL OR export_expires_at IS NULL OR completed_at IS NULL));

-- 6. Build, ready and cleanup event history for recent requests.
SELECT r.reference, e.event_type,
       datetime(e.occurred_at, 'unixepoch') AS occurred_utc,
       e.detail_ref
  FROM portability_events e
  JOIN portability_requests r ON r.id = e.request_id
 WHERE e.occurred_at >= unixepoch('now') - 604800
 ORDER BY r.received_at DESC, e.occurred_at ASC
 LIMIT 100;
```

## Related

- [GDPR Data Portability Export](gdpr-data-portability-export.md)
- [GDPR Data Subject Rights API](gdpr-data-subject-rights-api.md)
- [Workers GDPR Data Subject Rights API](workers-gdpr-data-subject-rights-api.md)
- [GDPR Right to Erasure — Implementation Guide](gdpr-right-to-erasure-implementation.md)
- [Workers GDPR Right to Erasure D1](workers-gdpr-right-to-erasure-d1.md)
- [Workers CCPA Opt-Out GPC Header](workers-ccpa-opt-out-gpc-header.md)
- [Workers HIPAA Audit Log D1](workers-hipaa-audit-log-d1.md)
- [Audit Log Mandatory](audit-log-mandatory.md)

## Sources

- Regulation (EU) 2016/679 (GDPR), official consolidated text: https://eur-lex.europa.eu/eli/reg/2016/679/oj
- Article 29 Working Party Guidelines on the right to data portability (WP242 rev.01): https://www.edpb.europa.eu/documents/guideline/guidelines-on-the-right-to-data-portability-under-regulation-2016679-wp242_en
- EDPB Guidelines 01/2022 on data subject rights — right of access: https://www.edpb.europa.eu/documents/guideline/guidelines-012022-data-subject-rights-right-access_en
- Cloudflare R2 — Presigned URLs: https://developers.cloudflare.com/r2/api/s3/presigned-urls/
- Cloudflare R2 — Upload objects (Workers presign with aws4fetch): https://developers.cloudflare.com/r2/objects/upload-objects/
- Cloudflare R2 — Workers API reference: https://developers.cloudflare.com/r2/api/workers/workers-api-reference/
- Cloudflare D1 documentation: https://developers.cloudflare.com/d1/
- Cloudflare Queues — JavaScript APIs: https://developers.cloudflare.com/queues/configuration/javascript-apis/
- Cloudflare Queues — Dead letter queues: https://developers.cloudflare.com/queues/configuration/dead-letter-queues/
- Cloudflare Workers — Limits: https://developers.cloudflare.com/workers/platform/limits/
