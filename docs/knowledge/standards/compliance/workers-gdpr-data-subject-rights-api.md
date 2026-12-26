# GDPR Data Subject Rights API with Workers + D1

Date: 2026-08-24
Author: example.com
Status: production

## Status correction

Corrected on 2026-12-26 against Regulation (EU) 2016/679 (GDPR) Articles 4(1), 4(5), 5(1)(e), 5(2), 6, 12(1)–(6), 15, 16, 17, 18, 20, 21, 28(3)(g) and 32, Recital 26, EDPB Guidelines 01/2022 on data subject rights — right of access (version 2.1, adopted 28 March 2023, minor corrections 30 May 2024), Article 29 Working Party Guidelines on the right to data portability (WP242 rev.01), EDPB Guidelines 01/2025 on Pseudonymisation (version 1, adopted 16 January 2025), Article 29 Working Party Opinion 05/2014 (WP216), and Cloudflare Workers and D1 documentation.

Earlier revisions described a "30 calendar days" deadline, set `deadline_at = submitted_at + 30 days` and an extension of "deadline_at + 60 days", stored `subject_email` and a plaintext `verification_token` in D1, accepted unauthenticated submissions for any email address, exported every row from every table including session IP addresses and user agents, sent exports in one synchronous handler, interpolated an erased email address derived from the user ID with a `.local` suffix as a sentinel, retained all orders as "tax law" without a specific legal basis, claimed that nulling fields is automatically anonymisation, stated in Gotchas that D1 `batch()` does not guarantee atomicity, omitted a role check on erasure, logged raw `user_id` in audit detail, and ended with placeholder commands and broken Related links. Corrected positions:

- **One calendar month, not 30 days**: Article 12(3) requires action without undue delay and at the latest within one calendar month of receipt, extendable by up to two further months for complexity or number of requests; the extension and reasons must be notified within one month of receipt. Compute the deadline with UTC calendar-month arithmetic including end-of-month clamping; the extended deadline is three calendar months from receipt, not the original deadline plus 60 days. Article 12(4) requires reasons and complaint and judicial remedy information where the controller refuses or does not act; Article 12(5) makes requests free of charge save manifestly unfounded or excessive requests; Article 12(6) permits additional identity information only where there are reasonable doubts and limited to what is necessary. EDPB Guidelines 01/2022 paragraph 159 recognises a possible suspension while awaiting identity information where the controller asked without undue delay; the clock runs from receipt through an official channel, not from an internal validation step.
- **Authenticated, re-authenticated API**: the primary API derives the subject from the authenticated session, never from an email address or user ID in the request body. For sensitive rights such as erasure, require a recent re-authentication timestamp supplied by the identity layer (`identity_verified_at` within a short freshness window) and record it, instead of storing a plaintext verification token or email address. If an unauthenticated email channel is added, store only a hash of a single-use token and an encrypted contact in a separate bounded table, delete the contact when the request closes, and never place a raw token in logs.
- **Rights covered**: the API accepts access (Article 15), rectification (Article 16), erasure (Article 17), restriction (Article 18), portability (Article 20) and objection (Article 21). This card implements the shared request lifecycle, the access/portability response builder with separate scope, and the erasure transaction; rectification, restriction and objection endpoints attach the corresponding events and apply their specific rules.
- **Access is broader than portability**: an access response includes personal data undergoing processing plus the Article 15(1) information (purposes, categories, recipients, transfers, retention, rights, complaint route, source, automated decision-making information), using explicit column lists rather than `SELECT *`. A portability response is limited to provided data (actively provided and observed) processed by automated means on consent or contract bases, excluding inferred data, security logs and other people's data. Session IP addresses and user agents are included in access where retained, but excluded from portability unless the processing activity qualifies and was assessed; credentials such as password hashes, MFA secrets and OAuth tokens are not returned in either copy.
- **Erase, do not fake anonymisation**: replacing an email with a deterministic address derived from the user ID is not anonymisation, uses the non-reserved `.local` suffix and can invite unsafe identifier interpolation into SQL. Delete rows across sessions, preferences, addresses, activity logs and users in one D1 `batch()` transaction; if a specific Union or Member State legal obligation requires retaining order records, de-link direct identifiers only for the specific fields and period, record the legal reference, authority, scope and retention end in `dsr_legal_retentions`, and restrict access until deletion. A blanket "orders are retained for tax law" claim is not sufficient, and de-linked order rows may still be pseudonymous personal data.
- **D1 transaction and foreign-key facts**: D1 rejects transaction control statements (`BEGIN`, `COMMIT`, `END`, `ROLLBACK`, `SAVEPOINT`, `RELEASE`, `ROLLBACK TO`) through the binding or REST API. `env.DB.batch([...])` runs all statements in order in one SQLite transaction and commits or rolls back together, so the Gotcha claiming otherwise was wrong. Foreign keys are enforced by default, equivalent to `PRAGMA foreign_keys = on` for every transaction; `PRAGMA defer_foreign_keys = on` does not disable `ON DELETE CASCADE`.
- **Role, ownership and minimal audit**: erasure requires an authorised DPO or admin role checked server-side; status and download require the owning authenticated subject; audit events store request-scoped event types, timestamps and non-sensitive references, never raw `user_id`, email addresses or `SELECT *` rows. Clear `subject_ref` when a request reaches a terminal state so the request register does not become a shadow profile.
- **Code and links**: replaced the placeholder schema, unauthenticated verification token flow, synchronous all-table export, unsafe sentinel interpolation and placeholder verification with complete product and DSR tables, calendar-month submission, extension and refusal functions, allowlisted access and portability builders, an atomic erasure transaction with specific legal-retention records, relative links and official sources.

## Symptom / Use-case

A user opens the privacy centre and asks for access, portability, erasure, rectification, restriction or objection. The existing API accepts an unauthenticated POST with an email address and a token, stores the email and plaintext token in `dsr_requests`, promises completion in "30 calendar days", exports every column from every table in one response, and deletes an account by overwriting its email with a synthetic address derived from the user ID while keeping all orders under a vague tax claim. The audit log contains the raw `user_id`, the status endpoint can be read by anyone with a reference, and the erasure endpoint has no role check. Support cannot say which processing was in scope for portability versus access, when the deadline extension was notified, or why specific order fields were retained.

The platform needs an authenticated request lifecycle with a one-calendar-month clock and explicit extension and refusal handling, separate access and portability scopes built from allowlisted columns, an atomic D1 erasure path with specific legal-retention records and no fake sentinels, and request-scoped minimal audit evidence.

## Context

Key requirements in force on 26 December 2026:

- **Articles 15–21**: access, rectification, erasure, restriction, portability and objection rights; Article 15(1)–(4) access content and copy; Article 20(1)–(4) provided-data scope and others' rights.
- **Article 12(1)–(6)**: plain language and facilitation; one calendar month from receipt with two-month extension notice within one month of receipt and reasons; refusal reasons and remedies; free of charge save manifestly unfounded or excessive requests; proportionate identity verification only where there are reasonable doubts.
- **Article 5(1)(e), 5(2), 32**: storage limitation and security for request records, legal-retention records and audit events; scrub identifiers at terminal states.
- **Article 4(5), Recital 26, EDPB Guidelines 01/2025 and WP216**: pseudonymised rows remain personal data; deletion, not a deterministic fake email, is required unless a specific retention rule applies.
- **Cloudflare D1**: `env.DB.batch()` is one SQLite transaction and rejects transaction control statements; foreign keys are enforced by default; conditional `UPDATE ... RETURNING` guards state transitions.

## 1. Schema — Product Tables, DSR Requests, Events and Legal Retentions

```sql
-- migrations/0001_dsr_api.sql
PRAGMA foreign_keys = ON;

CREATE TABLE IF NOT EXISTS users (
  id         TEXT PRIMARY KEY,
  email      TEXT NOT NULL,
  name       TEXT,
  phone      TEXT,
  created_at INTEGER NOT NULL
);

CREATE TABLE IF NOT EXISTS sessions (
  id         TEXT PRIMARY KEY,
  user_id    TEXT NOT NULL REFERENCES users(id) ON DELETE CASCADE,
  created_at INTEGER NOT NULL,
  ip         TEXT,
  user_agent TEXT
);
CREATE INDEX IF NOT EXISTS idx_sessions_user
  ON sessions(user_id, created_at);

CREATE TABLE IF NOT EXISTS preferences (
  user_id TEXT NOT NULL REFERENCES users(id) ON DELETE CASCADE,
  key     TEXT NOT NULL,
  value   TEXT NOT NULL,
  PRIMARY KEY (user_id, key)
);

CREATE TABLE IF NOT EXISTS addresses (
  id       TEXT PRIMARY KEY,
  user_id  TEXT NOT NULL REFERENCES users(id) ON DELETE CASCADE,
  street   TEXT,
  postcode TEXT,
  country  TEXT
);
CREATE INDEX IF NOT EXISTS idx_addresses_user
  ON addresses(user_id);

CREATE TABLE IF NOT EXISTS orders (
  id          TEXT PRIMARY KEY,
  user_id     TEXT REFERENCES users(id) ON DELETE SET NULL,
  total_cents INTEGER NOT NULL,
  currency    TEXT NOT NULL,
  created_at  INTEGER NOT NULL
);
CREATE INDEX IF NOT EXISTS idx_orders_user
  ON orders(user_id, created_at);

CREATE TABLE IF NOT EXISTS activity_log (
  id         TEXT PRIMARY KEY,
  user_id    TEXT NOT NULL REFERENCES users(id) ON DELETE CASCADE,
  event      TEXT NOT NULL,
  created_at INTEGER NOT NULL
);
CREATE INDEX IF NOT EXISTS idx_activity_user
  ON activity_log(user_id, created_at);

CREATE TABLE IF NOT EXISTS dsr_requests (
  id                    TEXT PRIMARY KEY,
  reference             TEXT NOT NULL UNIQUE,
  subject_ref           TEXT,
  request_type          TEXT NOT NULL CHECK (request_type IN ('access', 'rectification', 'erasure', 'restriction', 'portability', 'objection')),
  request_source        TEXT NOT NULL CHECK (request_source IN ('web', 'ios', 'android', 'api', 'admin', 'email')),
  status                TEXT NOT NULL DEFAULT 'received' CHECK (status IN ('received', 'processing', 'completed', 'refused', 'withdrawn')),
  received_at           INTEGER NOT NULL CHECK (received_at > 0),
  due_at                INTEGER NOT NULL,
  extended_due_at       INTEGER,
  extension_notified_at INTEGER,
  identity_verified_at  INTEGER,
  completed_at          INTEGER,
  refusal_reason        TEXT,
  created_at            INTEGER NOT NULL DEFAULT (unixepoch()),
  updated_at            INTEGER NOT NULL DEFAULT (unixepoch()),
  CHECK (due_at > received_at),
  CHECK (extended_due_at IS NULL OR extended_due_at > due_at),
  CHECK (extended_due_at IS NULL OR extension_notified_at IS NOT NULL),
  CHECK (status != 'completed' OR (subject_ref IS NULL AND completed_at IS NOT NULL)),
  CHECK (status != 'refused' OR (subject_ref IS NULL AND completed_at IS NOT NULL AND refusal_reason IS NOT NULL AND length(refusal_reason) > 0))
);
CREATE INDEX IF NOT EXISTS idx_dsr_requests_subject
  ON dsr_requests(subject_ref, status);
CREATE INDEX IF NOT EXISTS idx_dsr_requests_due
  ON dsr_requests(status, due_at);

CREATE TABLE IF NOT EXISTS dsr_events (
  id          TEXT PRIMARY KEY,
  request_id  TEXT NOT NULL REFERENCES dsr_requests(id),
  event_type  TEXT NOT NULL CHECK (event_type IN (
                'submitted', 'identity_reauthenticated', 'processing_started',
                'extension_notified', 'export_ready', 'erasure_applied',
                'retention_recorded', 'completed', 'refused', 'withdrawn'
              )),
  occurred_at INTEGER NOT NULL,
  actor       TEXT NOT NULL CHECK (length(actor) > 0),
  detail_ref  TEXT
);
CREATE INDEX IF NOT EXISTS idx_dsr_events_request
  ON dsr_events(request_id, occurred_at ASC);

CREATE TABLE IF NOT EXISTS dsr_legal_retentions (
  id                TEXT PRIMARY KEY,
  request_id        TEXT NOT NULL REFERENCES dsr_requests(id),
  data_category     TEXT NOT NULL CHECK (data_category IN ('orders')),
  legal_basis_ref   TEXT NOT NULL CHECK (length(legal_basis_ref) > 0),
  authority         TEXT NOT NULL CHECK (length(authority) > 0),
  scope_description TEXT NOT NULL CHECK (length(scope_description) > 0),
  retained_until    INTEGER NOT NULL,
  created_at        INTEGER NOT NULL DEFAULT (unixepoch()),
  UNIQUE (request_id, data_category),
  CHECK (retained_until > 0)
);
CREATE INDEX IF NOT EXISTS idx_dsr_retentions_request
  ON dsr_legal_retentions(request_id);
```

`subject_ref` is the internal account identifier while the request is open and is cleared when the request becomes terminal; from then on the request is referenced only by its random `reference` and request-scoped events. No email address, plaintext verification token or exported row is stored in `dsr_requests` or `dsr_events`.

## 2. Authenticated Request Lifecycle — Submission, Extension and Refusal

```typescript
// src/dsr/lifecycle.ts
export interface Env {
  DB: D1Database;
  DSR_PROCESSING_INFO: string;
}

export type DsrType = 'access' | 'rectification' | 'erasure' | 'restriction' | 'portability' | 'objection';
export type RequestSource = 'web' | 'ios' | 'android' | 'api' | 'admin' | 'email';

const REAUTH_FRESHNESS_SECONDS = 900;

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

export async function submitDsr(
  env: Env,
  actor: string,
  subjectId: string,
  requestType: DsrType,
  source: RequestSource,
  identityVerifiedAt: number | null,
  now = Math.floor(Date.now() / 1000),
): Promise<{ requestId: string; reference: string; dueAt: number; existing: boolean }> {
  // subjectId and actor come from the authenticated session; never from the body.
  if (!subjectId || !actor) throw new Error('authenticated subject required');

  const existing = await env.DB.prepare(
    `SELECT id, reference, due_at
       FROM dsr_requests
      WHERE subject_ref = ? AND request_type = ?
        AND status IN ('received', 'processing')
      ORDER BY created_at DESC
      LIMIT 1`,
  )
    .bind(subjectId, requestType)
    .first<{ id: string; reference: string; due_at: number }>();
  if (existing) {
    return { requestId: existing.id, reference: existing.reference, dueAt: existing.due_at, existing: true };
  }

  const user = await env.DB.prepare('SELECT id FROM users WHERE id = ?')
    .bind(subjectId)
    .first<{ id: string }>();
  if (!user) throw new Error('user not found');

  if (requestType === 'erasure') {
    // Step-up authentication is required for destructive erasure requests.
    if (identityVerifiedAt == null) throw new Error('re-authentication required for erasure');
    if (identityVerifiedAt > now || now - identityVerifiedAt > REAUTH_FRESHNESS_SECONDS) {
      throw new Error('re-authentication is stale');
    }
  }

  const requestId = crypto.randomUUID();
  const reference = crypto.randomUUID();
  const dueAt = addMonths(now, 1);

  await env.DB.batch([
    env.DB.prepare(
      `INSERT INTO dsr_requests
         (id, reference, subject_ref, request_type, request_source, status,
          received_at, due_at, identity_verified_at, created_at, updated_at)
       VALUES (?, ?, ?, ?, ?, 'received', ?, ?, ?, ?, ?)`,
    ).bind(
      requestId,
      reference,
      subjectId,
      requestType,
      source,
      now,
      dueAt,
      identityVerifiedAt,
      now,
      now,
    ),
    env.DB.prepare(
      `INSERT INTO dsr_events
         (id, request_id, event_type, occurred_at, actor, detail_ref)
       VALUES (?, ?, 'submitted', ?, ?, ?)`,
    ).bind(crypto.randomUUID(), requestId, now, actor, requestType),
  ]);

  return { requestId, reference, dueAt, existing: false };
}

export async function extendDsrDeadline(
  env: Env,
  actor: string,
  requestId: string,
  reason: string,
  now = Math.floor(Date.now() / 1000),
): Promise<{ extendedDueAt: number }> {
  if (!reason.trim()) throw new Error('extension reason is required');
  const request = await env.DB.prepare(
    `SELECT received_at, due_at, extended_due_at, status
       FROM dsr_requests WHERE id = ?`,
  )
    .bind(requestId)
    .first<{ received_at: number; due_at: number; extended_due_at: number | null; status: string }>();
  if (!request) throw new Error('request not found');
  if (request.status === 'completed' || request.status === 'refused' || request.status === 'withdrawn') {
    throw new Error('request is already terminal');
  }
  if (request.extended_due_at != null) throw new Error('deadline already extended');
  // The data subject must be told within one month of receipt, with reasons.
  if (now > request.due_at) throw new Error('extension notice is late');

  const extendedDueAt = addMonths(request.received_at, 3);
  await env.DB.batch([
    env.DB.prepare(
      `UPDATE dsr_requests
          SET extended_due_at = ?, extension_notified_at = ?, updated_at = ?
        WHERE id = ? AND extended_due_at IS NULL`,
    ).bind(extendedDueAt, now, now, requestId),
    env.DB.prepare(
      `INSERT INTO dsr_events
         (id, request_id, event_type, occurred_at, actor, detail_ref)
       VALUES (?, ?, 'extension_notified', ?, ?, ?)`,
    ).bind(crypto.randomUUID(), requestId, now, actor, reason.trim().slice(0, 240)),
  ]);

  return { extendedDueAt };
}

export async function refuseDsr(
  env: Env,
  actor: string,
  requestId: string,
  refusalReason: string,
  now = Math.floor(Date.now() / 1000),
): Promise<void> {
  if (!refusalReason.trim()) throw new Error('refusal reason is required');

  const refused = await env.DB.prepare(
    `UPDATE dsr_requests
        SET status = 'refused', refusal_reason = ?, subject_ref = NULL,
            completed_at = ?, updated_at = ?
      WHERE id = ? AND status IN ('received', 'processing')
      RETURNING id`,
  )
    .bind(refusalReason.trim().slice(0, 1000), now, now, requestId)
    .first<{ id: string }>();

  if (!refused) throw new Error('request not found or already terminal');

  await env.DB.prepare(
    `INSERT INTO dsr_events
       (id, request_id, event_type, occurred_at, actor, detail_ref)
     VALUES (?, ?, 'refused', ?, ?, ?)`,
  )
    .bind(crypto.randomUUID(), requestId, now, actor, 'article12_4_notice_required')
    .run();
}
```

The refusal record is not the response itself: Article 12(4) requires the controller to inform the data subject without delay and at the latest within one month of receipt of the reasons for not acting and of the right to lodge a complaint and seek a judicial remedy. `submitDsr` requires recent re-authentication only for erasure; ordinary access and portability requests use the existing authenticated session without demanding ID documents (Article 12(6) is limited to reasonable doubts and proportionality).

## 3. Access and Portability Responses and Atomic Erasure

```typescript
// src/dsr/handle.ts
import type { Env, DsrType } from './lifecycle';

const DSR_DATASETS = [
  {
    key: 'account',
    origin: 'actively_provided',
    access: true,
    portability: true,
    sql: 'SELECT id, email, name, phone, created_at FROM users WHERE id = ?',
  },
  {
    key: 'sessions',
    origin: 'observed_security_context',
    access: true,
    portability: false,
    sql: 'SELECT id, created_at, ip, user_agent FROM sessions WHERE user_id = ? ORDER BY created_at',
  },
  {
    key: 'preferences',
    origin: 'actively_provided',
    access: true,
    portability: true,
    sql: 'SELECT key, value FROM preferences WHERE user_id = ? ORDER BY key',
  },
  {
    key: 'addresses',
    origin: 'actively_provided',
    access: true,
    portability: true,
    sql: 'SELECT street, postcode, country FROM addresses WHERE user_id = ?',
  },
  {
    key: 'orders',
    origin: 'actively_provided',
    access: true,
    portability: true,
    sql: 'SELECT id, total_cents, currency, created_at FROM orders WHERE user_id = ? ORDER BY created_at',
  },
  {
    key: 'activity_log',
    origin: 'observed',
    access: true,
    portability: false,
    sql: 'SELECT event, created_at FROM activity_log WHERE user_id = ? ORDER BY created_at',
  },
] as const;

const RESPONSE_EXCLUSIONS = [
  { category: 'credentials_and_tokens', reason: 'Password hashes, MFA secrets, session tokens and OAuth tokens are not disclosed' },
  { category: 'other_users_data', reason: 'Third-party personal data is redacted under Article 15(4) and Article 20(4)' },
  { category: 'inferred_and_derived_data', reason: 'Not provided data for Article 20; excluded from portability (WP242 rev.01)' },
];

export async function buildDsrResponse(
  env: Env,
  actor: string,
  requestId: string,
  now = Math.floor(Date.now() / 1000),
) {
  const request = await env.DB.prepare(
    `SELECT id, reference, subject_ref, request_type, status, received_at, due_at, extended_due_at
       FROM dsr_requests WHERE id = ?`,
  )
    .bind(requestId)
    .first<{
      id: string;
      reference: string;
      subject_ref: string | null;
      request_type: DsrType;
      status: string;
      received_at: number;
      due_at: number;
      extended_due_at: number | null;
    }>();

  if (!request) throw new Error('request not found');
  if (request.request_type !== 'access' && request.request_type !== 'portability') {
    throw new Error('only access and portability requests build a data response');
  }
  if (request.status !== 'received' && request.status !== 'processing') {
    throw new Error('request is not open');
  }
  if (!request.subject_ref) throw new Error('request subject is unavailable');

  const portabilityOnly = request.request_type === 'portability';
  // Article 20 applies only to automated processing based on consent or contract;
  // the portability flag on each dataset records that scope decision, and the
  // excluded categories are listed in the response for privacy-team review.
  const subjectId = request.subject_ref;

  const data: Record<string, unknown> = {};
  for (const dataset of DSR_DATASETS) {
    if (portabilityOnly && !dataset.portability) continue;
    if (!dataset.access) continue;
    const { results } = await env.DB.prepare(dataset.sql)
      .bind(subjectId)
      .all();
    data[dataset.key] = {
      origin: dataset.origin,
      included_for: portabilityOnly ? 'article_20_provided_data' : 'article_15_personal_data',
      rows: results,
    };
  }

  let processingInfo: unknown = null;
  if (!portabilityOnly) {
    try {
      processingInfo = JSON.parse(env.DSR_PROCESSING_INFO);
    } catch {
      throw new Error('DSR_PROCESSING_INFO must contain valid JSON');
    }
    if (!processingInfo) throw new Error('DSR_PROCESSING_INFO is required for access responses');
  }

  const payload = {
    export_version: '2.0',
    scope: portabilityOnly ? 'article_20_portability' : 'article_15_access',
    generated_at: new Date(now * 1000).toISOString(),
    request_reference: request.reference,
    data,
    article_15_information: processingInfo,
    exclusions: RESPONSE_EXCLUSIONS,
  };

  const completed = await env.DB.prepare(
    `UPDATE dsr_requests
        SET status = 'completed', subject_ref = NULL, completed_at = ?, updated_at = ?
      WHERE id = ? AND status IN ('received', 'processing')
      RETURNING id`,
  )
    .bind(now, now, requestId)
    .first<{ id: string }>();

  if (!completed) throw new Error('request could not be completed atomically');

  await env.DB.prepare(
    `INSERT INTO dsr_events
       (id, request_id, event_type, occurred_at, actor, detail_ref)
     VALUES (?, ?, 'export_ready', ?, ?, ?)`,
  )
    .bind(
      crypto.randomUUID(),
      requestId,
      now,
      actor,
      `${Object.keys(data).length}_categories_${RESPONSE_EXCLUSIONS.length}_exclusions`,
    )
    .run();

  return payload;
}

export interface LegalRetentionInput {
  legalBasisRef: string;
  authority: string;
  scopeDescription: string;
  retainedUntil: number;
}

export async function applyDsrErasure(
  env: Env,
  actor: string,
  requestId: string,
  retainOrders: LegalRetentionInput | null,
  now = Math.floor(Date.now() / 1000),
): Promise<{ status: 'completed'; retention: boolean }> {
  const request = await env.DB.prepare(
    `SELECT id, subject_ref, request_type, status FROM dsr_requests WHERE id = ?`,
  )
    .bind(requestId)
    .first<{ id: string; subject_ref: string | null; request_type: DsrType; status: string }>();
  if (!request) throw new Error('request not found');
  if (request.request_type !== 'erasure') throw new Error('not an erasure request');
  if (!request.subject_ref) throw new Error('request subject is unavailable');

  if (retainOrders) {
    if (
      !retainOrders.legalBasisRef.trim() ||
      !retainOrders.authority.trim() ||
      !retainOrders.scopeDescription.trim()
    ) {
      throw new Error('a specific legal obligation reference, authority and scope are required');
    }
    if (!Number.isInteger(retainOrders.retainedUntil) || retainOrders.retainedUntil <= now) {
      throw new Error('retainedUntil must be a future Unix timestamp');
    }
  }

  // Call this function only after the route has verified a server-side DPO or
  // admin role; never trust a role or actor supplied in the request body.
  // Atomically claim the open request so two concurrent DPO actions cannot
  // apply the erasure twice.
  const claimed = await env.DB.prepare(
    `UPDATE dsr_requests
        SET status = 'processing', updated_at = ?
      WHERE id = ? AND request_type = 'erasure'
        AND status IN ('received', 'processing') AND subject_ref IS NOT NULL
      RETURNING id`,
  )
    .bind(now, requestId)
    .first<{ id: string }>();
  if (!claimed) throw new Error('erasure request not claimable');

  const subjectId = request.subject_ref;
  const statements: D1PreparedStatement[] = [
    env.DB.prepare('DELETE FROM sessions WHERE user_id = ?').bind(subjectId),
    env.DB.prepare('DELETE FROM preferences WHERE user_id = ?').bind(subjectId),
    env.DB.prepare('DELETE FROM addresses WHERE user_id = ?').bind(subjectId),
    env.DB.prepare('DELETE FROM activity_log WHERE user_id = ?').bind(subjectId),
  ];

  if (retainOrders) {
    // De-link direct identifiers only for the specific legally required order
    // records; this is retention under a legal obligation, not anonymisation.
    statements.push(
      env.DB.prepare('UPDATE orders SET user_id = NULL WHERE user_id = ?').bind(subjectId),
      env.DB.prepare(
        `INSERT INTO dsr_legal_retentions
           (id, request_id, data_category, legal_basis_ref, authority,
            scope_description, retained_until, created_at)
         VALUES (?, ?, 'orders', ?, ?, ?, ?, ?)
         ON CONFLICT (request_id, data_category) DO NOTHING`,
      ).bind(
        crypto.randomUUID(),
        requestId,
        retainOrders.legalBasisRef.trim().slice(0, 240),
        retainOrders.authority.trim().slice(0, 240),
        retainOrders.scopeDescription.trim().slice(0, 500),
        retainOrders.retainedUntil,
        now,
      ),
      env.DB.prepare(
        `INSERT INTO dsr_events
           (id, request_id, event_type, occurred_at, actor, detail_ref)
         VALUES (?, ?, 'retention_recorded', ?, ?, 'orders')`,
      ).bind(crypto.randomUUID(), requestId, now, actor),
    );
  } else {
    statements.push(env.DB.prepare('DELETE FROM orders WHERE user_id = ?').bind(subjectId));
  }

  statements.push(
    env.DB.prepare('DELETE FROM users WHERE id = ?').bind(subjectId),
    env.DB.prepare(
      `UPDATE dsr_requests
          SET status = 'completed', subject_ref = NULL, completed_at = ?, updated_at = ?
        WHERE id = ? AND status = 'processing'`,
    ).bind(now, now, requestId),
    env.DB.prepare(
      `INSERT INTO dsr_events
         (id, request_id, event_type, occurred_at, actor)
       VALUES (?, ?, 'erasure_applied', ?, ?)`,
    ).bind(crypto.randomUUID(), requestId, now, actor),
    env.DB.prepare(
      `INSERT INTO dsr_events
         (id, request_id, event_type, occurred_at, actor)
       VALUES (?, ?, 'completed', ?, ?)`,
    ).bind(crypto.randomUUID(), requestId, now, actor),
  );

  // One transaction: all deletes, retention record, request completion and
  // events commit together or none take effect. Do not add BEGIN or COMMIT.
  await env.DB.batch(statements);

  return { status: 'completed', retention: retainOrders != null };
}
```

If an erasure request is refused because a specific Article 17(3) exception or legal obligation applies to part of the data, use `refuseDsr` or a partial-completion path with a clear Article 12(4) explanation covering the complaint and judicial remedy route; do not silently retain the entire account. Retained order records are still personal data while the order identifier or other fields can link to a person; keep access restricted, record the legal reference and deletion date, and purge at `retained_until`. Access and portability responses can be large; for large datasets, call the same allowlisted builders from a Queue consumer and stream the result from the private export pipeline instead of buffering it in the request handler.

## Anti-patterns

- **Computing deadlines as 30 days or extending by 60 days** — use calendar-month arithmetic with day clamping and notify an extension within one month of receipt with reasons.
- **Storing plaintext verification tokens or email addresses** — use authenticated sessions with recent re-authentication for erasure; any email channel must store only a token hash and bounded encrypted contact, then delete it.
- **Accepting a subject email or user ID from an unauthenticated body** — derive the subject from the authenticated session; otherwise anyone can submit or query requests for another person.
- **Returning `SELECT *` for access or portability** — use explicit columns, separate access scope from Article 20 scope, exclude credentials and other people's data, and include the Article 15(1) information with access responses.
- **Writing a deterministic `.local` sentinel email into SQL** — `.local` is not a reserved test suffix and interpolation is unsafe; delete the account or retain specific legally required fields without fake identifiers.
- **Retaining all orders under a blanket tax claim** — identify the exact Union or Member State obligation, authority, scope and retention end, and document why de-linking is proportionate.
- **Assuming D1 `batch()` is not atomic** — D1 runs all batch statements in one SQLite transaction and rejects `BEGIN`/`COMMIT`; design erasure around that fact.
- **Logging raw identifiers in audit details** — keep request-scoped event types and non-sensitive references; scrub `subject_ref` at terminal states.
- **Authorising a status or export route by reference alone** — verify the authenticated session owns the request while it is open and issue a signed, expiring receipt for terminal-request status; a random reference is not an authorisation token.

## Gotchas

- One calendar month ends on the corresponding date in the next month, or on the last day of a shorter month when there is no corresponding date (for example a request received on 31 August is due by 30 September); the extension adds at most two further months, for a maximum of three months from receipt.
- EDPB Guidelines 01/2022 paragraph 159 recognises a possible suspension of the time limit while the controller awaits identity information it requested without undue delay; this is not a licence to delay routine requests or demand excessive ID.
- Article 15 access covers personal data undergoing processing and the Article 15(1) information; Article 20 portability is limited to provided data (actively provided and observed) processed by automated means on consent or contract bases. Do not label an access dump as a portability export.
- Session IP addresses and user agents may be personal data in an access response where retained, but they are excluded from portability unless the processing activity is automated and based on consent or contract; document the classification per processing activity.
- D1 `batch()` is one SQLite transaction and rejects transaction control statements (`BEGIN`, `COMMIT`, `ROLLBACK`, `SAVEPOINT`, `RELEASE`, `ROLLBACK TO`). Foreign keys are enforced by default; delete child rows before parents or rely on declared `ON DELETE CASCADE`, and remember `PRAGMA defer_foreign_keys = on` does not disable cascades.
- Clearing `subject_ref` at terminal state prevents the DSR register from becoming a shadow profile, but the random `reference` and audit events must still be protected because they reveal that a person exercised a right and when.
- Retained orders after `UPDATE orders SET user_id = NULL` are pseudonymous, not automatically anonymous: order numbers, amounts and dates can still combine with other records. Treat them as restricted personal data, keep the legal basis and `retained_until`, and delete them on schedule.
- Rectification, restriction and objection require their own downstream effects (for example Article 18 restriction flags in application tables and Article 21 objection stops for direct marketing); do not mark those request types completed merely by recording an event.

## Verification

```sql
-- 1. Open DSR requests with effective calendar-month deadlines.
SELECT reference, request_type, status,
       datetime(received_at, 'unixepoch') AS received_utc,
       datetime(due_at, 'unixepoch') AS due_utc,
       datetime(COALESCE(extended_due_at, due_at), 'unixepoch') AS effective_due_utc,
       CASE WHEN COALESCE(extended_due_at, due_at) <= unixepoch('now') THEN 'overdue' ELSE 'open' END AS deadline_state
  FROM dsr_requests
 WHERE status IN ('received', 'processing')
 ORDER BY COALESCE(extended_due_at, due_at) ASC;

-- 2. Extension notices recorded after the original one-month period.
SELECT reference, datetime(received_at, 'unixepoch') AS received_utc,
       datetime(extension_notified_at, 'unixepoch') AS notified_utc,
       datetime(due_at, 'unixepoch') AS original_due_utc
  FROM dsr_requests
 WHERE extended_due_at IS NOT NULL
   AND extension_notified_at > due_at;

-- 3. Terminal requests that still retain a subject reference or lack required fields.
SELECT reference, status, subject_ref, completed_at, refusal_reason
  FROM dsr_requests
 WHERE (status IN ('completed', 'refused') AND (subject_ref IS NOT NULL OR completed_at IS NULL))
    OR (status = 'refused' AND (refusal_reason IS NULL OR length(refusal_reason) = 0));

-- 4. Specific legal retentions recorded during erasure, with deletion dates.
SELECT r.reference, l.data_category, l.legal_basis_ref, l.authority,
       l.scope_description,
       datetime(l.retained_until, 'unixepoch') AS retained_until_utc,
       CASE WHEN l.retained_until <= unixepoch('now') THEN 'purge-due' ELSE 'retained' END AS state
  FROM dsr_legal_retentions l
  JOIN dsr_requests r ON r.id = l.request_id
 ORDER BY l.retained_until ASC;

-- 5. Event timeline per recent request (no raw subject identifiers).
SELECT r.reference, e.event_type,
       datetime(e.occurred_at, 'unixepoch') AS occurred_utc,
       e.actor, e.detail_ref
  FROM dsr_events e
  JOIN dsr_requests r ON r.id = e.request_id
 WHERE r.received_at >= unixepoch('now') - 2592000
 ORDER BY r.received_at DESC, e.occurred_at ASC
 LIMIT 100;

-- 6. Requests with an identity verification timestamp in the future or stale erasure verification.
SELECT reference, request_type,
       datetime(identity_verified_at, 'unixepoch') AS verified_utc,
       datetime(received_at, 'unixepoch') AS received_utc
  FROM dsr_requests
 WHERE identity_verified_at IS NOT NULL
   AND (identity_verified_at > received_at + 900 OR identity_verified_at > unixepoch('now'));
```

## Related

- [GDPR Data Subject Rights API](gdpr-data-subject-rights-api.md)
- [GDPR Data Portability Export](gdpr-data-portability-export.md)
- [Workers GDPR Data Portability R2](workers-gdpr-data-portability-r2.md)
- [Workers GDPR Right to Erasure D1](workers-gdpr-right-to-erasure-d1.md)
- [Workers GDPR Data Deletion Pipeline](workers-gdpr-data-deletion-pipeline.md)
- [GDPR Right to Erasure — Implementation Guide](gdpr-right-to-erasure-implementation.md)
- [Workers HIPAA PHI Access Logging D1](workers-hipaa-phi-access-logging-d1.md)
- [Workers Access Recertification Campaign D1](workers-access-recertification-campaign-d1.md)
- [Audit Log Mandatory](audit-log-mandatory.md)

## Sources

- Regulation (EU) 2016/679 (GDPR), official consolidated text: https://eur-lex.europa.eu/eli/reg/2016/679/oj
- EDPB Guidelines 01/2022 on data subject rights — right of access: https://www.edpb.europa.eu/documents/guideline/guidelines-012022-data-subject-rights-right-access_en
- Article 29 Working Party Guidelines on the right to data portability (WP242 rev.01): https://www.edpb.europa.eu/documents/guideline/guidelines-on-the-right-to-data-portability-under-regulation-2016679-wp242_en
- EDPB Guidelines 01/2025 on Pseudonymisation (version 1, adopted 16 January 2025): https://www.edpb.europa.eu/documents/guidelines/guidelines-012025-on-pseudonymisation_en
- Article 29 Working Party Opinion 05/2014 on Anonymisation Techniques (WP216): https://ec.europa.eu/justice/article-29/documentation/opinion-recommendation/files/2014/wp216_en.pdf
- Cloudflare D1 documentation: https://developers.cloudflare.com/d1/
- Cloudflare D1 — SQL statements and transactions: https://developers.cloudflare.com/d1/sql-api/sql-statements/
- Cloudflare D1 — Define foreign keys: https://developers.cloudflare.com/d1/sql-api/foreign-keys/
- Cloudflare D1 Database API: https://developers.cloudflare.com/d1/worker-api/d1-database/
- Cloudflare Workers documentation: https://developers.cloudflare.com/workers/
