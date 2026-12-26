# HIPAA Technical Safeguards for Web APIs

**Date:** 2026-08-17
**Author:** the platform team
**Status:** published

## Status correction

Corrected on 2026-12-26 against 45 CFR 160.103 and 164.306, 164.308(a)(4), 164.312, 164.316 and 164.514(d), HHS OCR guidance, and Cloudflare Workers, D1, Web Crypto, Logpush and HIPAA documentation.

Earlier revisions presented a table that labeled whole standards as "Required" or "Addressable", said MFA, a session duration of eight hours, 90-day service-token rotation, minimum TLS 1.2, HSTS max-age, AES-256 encryption and D1 page checksums were HIPAA mandates, claimed D1 and R2 encryption solved the addressable encryption specification without qualification, described Logpush as shipping logs within seconds, asserted a blanket six-year audit-log retention requirement, and called R2 Object Lock or an equivalent WORM store the retention mechanism. Corrected positions:

- **The standards are required; Required and Addressable describe implementation specifications**: 45 CFR 164.312(a)(1) is the Access Control standard; 164.312(a)(2)(i) Unique User Identification and (a)(2)(ii) Emergency Access Procedure are Required specifications, while (a)(2)(iii) Automatic Logoff and (a)(2)(iv) Encryption and Decryption are Addressable specifications. 164.312(b) Audit Controls is a standard with no separately lettered implementation specifications. 164.312(c)(1) Integrity is the standard and 164.312(c)(2) the addressable mechanism to authenticate ePHI. 164.312(d) Person or Entity Authentication is a standard without separately lettered implementation specifications. 164.312(e)(1) Transmission Security is the standard with addressable Integrity Controls (e)(2)(i) and Encryption (e)(2)(ii).
- **Addressable is not optional and is not optional documentation only**: 164.306(d)(3) requires assessing whether an addressable specification is reasonable and appropriate in the entity's environment, implementing it if so, or documenting why it is not reasonable and appropriate and implementing an equivalent alternative measure if reasonable and appropriate. 164.308(a)(4) access authorization and 164.514(d) minimum necessary inform role-based API authorization.
- **No named MFA, cipher, session duration or rotation rule**: 164.312(d) requires procedures verifying that the person or entity seeking access to ePHI is the one claimed; MFA, phishing-resistant factors and step-up authentication are risk-based implementations, not phrases in the current rule. 164.312(a)(2)(iii) makes automatic logoff addressable and sets no 15-minute or eight-hour number; 164.312(a)(2)(iv) and 164.312(e)(2)(ii) do not name AES-256 or TLS 1.2. HHS guidance on rendering PHI unusable, unreadable or indecipherable is relevant to the breach notification definition of unsecured PHI; document algorithm, key management, session and rotation choices in the risk analysis rather than attributing them to the regulation.
- **Cloudflare D1 encryption and integrity controls**: Cloudflare documents that D1 encrypts all stored data at rest with AES-256 in GCM mode using Cloudflare-managed keys and encrypts data in transit with TLS. That platform control can support an encryption decision, but the entity must still document its addressable-specification assessment, key-management risk and any field-level encryption needed for higher-risk data; it is not described in D1 documentation as a SQLite page-checksum mechanism. For 164.312(c)(2), use an HMAC or stored digest comparison with keys held outside the database and rotate keys under a documented procedure.
- **Logpush and logs are not automatically compliant**: Workers Logpush sends Workers Trace Event logs, including request metadata, `console.log()` messages and uncaught exceptions, to supported destinations; it is available on the Workers Paid plan and has no guarantee of delivery within seconds. `console.log()` content can contain PHI or secrets, so never log ePHI values, and remember that a destination outside Cloudflare needs its own BAA and access controls.
- **Retention and storage wording**: 164.316(b)(2)(i) requires retaining documentation required by Subpart C for six years from creation or the date last in effect, whichever is later; that is not automatically a six-year floor for every application log line. R2 bucket lock rules prevent deletion or overwriting for a configured period but can be removed, and R2 object lifecycle rules can expire objects; neither is immutable WORM storage. Choose retention, legal holds and deletion from a documented policy and evidence needs.
- **Cloudflare BAA boundary**: the current Cloudflare HIPAA page states that Cloudflare enters into a BAA with Enterprise-level customers whose use of services involves PHI and that the BAA must be formally executed by both parties before PHI is processed. Its in-scope services list includes Workers, D1, R2, KV, Durable Objects, Queues, Logs and Cloudflare One/Zero Trust. A Business-plan or free-plan assumption, or a service not confirmed in the signed agreement, is not a substitute for checking the account's executed BAA and scope.
- **Code and evidence**: replaced the Terraform, YAML and shell-control prose with `api_sessions`, `api_service_credentials`, `api_audit_events` and `api_integrity_records`, AES-GCM field encryption and HMAC verification helpers, fail-closed authorization and audit code, six Verification SQL queries, relative Related links and official sources.

## Symptom / Use-case

A platform team is adding HTTP API routes that read and write ePHI. The existing design note says "HIPAA requires MFA, eight-hour sessions, TLS 1.2, AES-256 and WORM logs", has a table marking some standards as optional, stores the session token in a wide audit event row, and returns whole database rows to the caller. A security reviewer asks which requirements are actually required versus addressable, what protects an API call against a revoked session, how ePHI fields are encrypted and integrity-checked, and where the BAA covers the services used.

The team needs explicit session and service-credential state, field-level encryption and HMAC integrity helpers, an allowlist role/action authorization function that writes an audit event before returning data, and evidence queries for active sessions, credential rotation, denied requests and integrity failures.

## Context

Key requirements in force on 26 December 2026:

- **45 CFR 164.312(a)**: Access Control standard; required Unique User Identification and Emergency Access Procedure; addressable Automatic Logoff and Encryption/Decryption.
- **45 CFR 164.312(b)**: Audit Controls; mechanisms that record and examine activity in systems containing or using ePHI.
- **45 CFR 164.312(c)**: Integrity standard and addressable mechanism to authenticate ePHI.
- **45 CFR 164.312(d)**: Person or Entity Authentication standard.
- **45 CFR 164.312(e)**: Transmission Security standard; addressable integrity controls and encryption.
- **45 CFR 164.306(d)(3)** and **164.308(a)(4)** and **164.514(d)**: addressable-specification assessment, access authorization and minimum necessary.
- **45 CFR 164.316(b)(2)(i)**: six-year retention of Subpart C required documentation.
- **Cloudflare platform**: D1 AES-256/GCM at-rest encryption with Cloudflare-managed keys and TLS in transit; D1 limit of 100 bound parameters and 30-second query duration; Workers 128 MB memory and CPU limits varying by plan; Workers Logpush availability and content; Enterprise-level BAA and in-scope service list.

## 1. Schema — Sessions, Service Credentials, Audit Events and Integrity Records

```sql
-- migrations/0001_hipaa_web_api.sql
PRAGMA foreign_keys = ON;

CREATE TABLE IF NOT EXISTS api_sessions (
  id                  TEXT PRIMARY KEY,
  subject_ref         TEXT NOT NULL CHECK (length(trim(subject_ref)) > 0),
  role_code           TEXT NOT NULL CHECK (length(trim(role_code)) > 0),
  auth_method         TEXT NOT NULL CHECK (auth_method IN ('sso', 'mfa', 'service_token', 'mtls')),
  issued_at           INTEGER NOT NULL CHECK (issued_at > 0),
  expires_at          INTEGER NOT NULL,
  last_seen_at        INTEGER NOT NULL,
  reauthenticated_at  INTEGER,
  revoked_at          INTEGER,
  revocation_reason   TEXT,
  created_at          INTEGER NOT NULL DEFAULT (unixepoch()),
  CHECK (expires_at > issued_at),
  CHECK (last_seen_at >= issued_at),
  CHECK (revoked_at IS NULL OR revoked_at >= issued_at),
  CHECK (revoked_at IS NULL OR length(trim(COALESCE(revocation_reason, ''))) > 0)
);
CREATE INDEX IF NOT EXISTS idx_api_sessions_subject
  ON api_sessions(subject_ref, expires_at);
CREATE INDEX IF NOT EXISTS idx_api_sessions_expiry
  ON api_sessions(expires_at);

CREATE TABLE IF NOT EXISTS api_service_credentials (
  id                TEXT PRIMARY KEY,
  service_ref       TEXT NOT NULL CHECK (length(trim(service_ref)) > 0),
  key_id            TEXT NOT NULL CHECK (length(trim(key_id)) > 0),
  credential_hash   TEXT NOT NULL UNIQUE CHECK (length(credential_hash) = 64),
  scopes_json       TEXT NOT NULL CHECK (json_valid(scopes_json)),
  issued_at         INTEGER NOT NULL CHECK (issued_at > 0),
  expires_at        INTEGER NOT NULL,
  rotated_at        INTEGER,
  revoked_at        INTEGER,
  revocation_reason TEXT,
  created_at        INTEGER NOT NULL DEFAULT (unixepoch()),
  CHECK (expires_at > issued_at),
  CHECK (rotated_at IS NULL OR rotated_at >= issued_at),
  CHECK (revoked_at IS NULL OR revoked_at >= issued_at),
  CHECK (revoked_at IS NULL OR length(trim(COALESCE(revocation_reason, ''))) > 0)
);
CREATE INDEX IF NOT EXISTS idx_api_service_credentials_service
  ON api_service_credentials(service_ref, expires_at);

CREATE TABLE IF NOT EXISTS api_audit_events (
  id             TEXT PRIMARY KEY,
  occurred_at    INTEGER NOT NULL CHECK (occurred_at > 0),
  actor_ref      TEXT NOT NULL CHECK (length(trim(actor_ref)) > 0),
  role_code      TEXT NOT NULL CHECK (length(trim(role_code)) > 0),
  action         TEXT NOT NULL CHECK (action IN (
                   'read',
                   'create',
                   'update',
                   'delete',
                   'export',
                   'login',
                   'login_failed',
                   'logout',
                   'credential_issued',
                   'credential_revoked'
                 )),
  outcome        TEXT NOT NULL CHECK (outcome IN ('allowed', 'denied', 'error')),
  auth_method    TEXT NOT NULL CHECK (auth_method IN ('sso', 'mfa', 'service_token', 'mtls', 'none')),
  resource_ref   TEXT NOT NULL CHECK (length(trim(resource_ref)) > 0),
  route_template TEXT NOT NULL CHECK (length(trim(route_template)) > 0),
  correlation_id TEXT NOT NULL CHECK (length(trim(correlation_id)) > 0),
  contains_phi   INTEGER NOT NULL DEFAULT 1 CHECK (contains_phi IN (0, 1)),
  created_at     INTEGER NOT NULL DEFAULT (unixepoch()),
  CHECK (instr(route_template, '?') = 0)
);
CREATE INDEX IF NOT EXISTS idx_api_audit_events_time
  ON api_audit_events(occurred_at DESC);
CREATE INDEX IF NOT EXISTS idx_api_audit_events_actor
  ON api_audit_events(actor_ref, occurred_at DESC);
CREATE INDEX IF NOT EXISTS idx_api_audit_events_outcome
  ON api_audit_events(outcome, occurred_at DESC);

CREATE TABLE IF NOT EXISTS api_integrity_records (
  id            TEXT PRIMARY KEY,
  resource_ref  TEXT NOT NULL CHECK (length(trim(resource_ref)) > 0),
  key_id        TEXT NOT NULL CHECK (length(trim(key_id)) > 0),
  algorithm     TEXT NOT NULL CHECK (algorithm = 'HMAC-SHA-256'),
  expected_hex  TEXT NOT NULL CHECK (length(expected_hex) = 64),
  computed_hex  TEXT NOT NULL CHECK (length(computed_hex) = 64),
  verified      INTEGER NOT NULL CHECK (verified IN (0, 1)),
  checked_at    INTEGER NOT NULL CHECK (checked_at > 0),
  created_at    INTEGER NOT NULL DEFAULT (unixepoch()),
  CHECK ((verified = 1 AND expected_hex = computed_hex)
      OR (verified = 0 AND expected_hex != computed_hex))
);
CREATE INDEX IF NOT EXISTS idx_api_integrity_records_resource
  ON api_integrity_records(resource_ref, checked_at DESC);
CREATE INDEX IF NOT EXISTS idx_api_integrity_records_failed
  ON api_integrity_records(verified, checked_at DESC);
```

The session and credential tables store references and hashes, not bearer secrets. `api_audit_events.route_template` rejects query strings so search terms and other URL parameters never enter the audit trail; `resource_ref` is an opaque reference. `api_integrity_records` records both the expected HMAC and the computed value so a mismatch is auditable without storing the payload.

## 2. TypeScript — Field Encryption, HMAC Integrity, Sessions and Authorization

```typescript
export interface Env {
  DB: D1Database;
}

export type ApiAction =
  | 'read'
  | 'create'
  | 'update'
  | 'delete'
  | 'export'
  | 'login'
  | 'login_failed'
  | 'logout'
  | 'credential_issued'
  | 'credential_revoked';

export type ApiAuthMethod = 'sso' | 'mfa' | 'service_token' | 'mtls' | 'none';

const ROLE_ACTIONS: Record<string, ReadonlySet<string>> = {
  clinician: new Set(['read', 'create', 'update']),
  billing: new Set(['read']),
  compliance_officer: new Set(['read', 'export']),
  service: new Set(['read', 'create', 'update']),
};

function requireText(value: string, field: string, maxLength = 300): string {
  const trimmed = value.trim();
  if (!trimmed || trimmed.length > maxLength) {
    throw new Error(`${field} must be between 1 and ${maxLength} characters`);
  }
  return trimmed;
}

function bytesToBase64(bytes: Uint8Array): string {
  let binary = '';
  for (const byte of bytes) binary += String.fromCharCode(byte);
  return btoa(binary);
}

function base64ToBytes(value: string): Uint8Array {
  const binary = atob(value);
  const bytes = new Uint8Array(binary.length);
  for (let i = 0; i < binary.length; i += 1) bytes[i] = binary.charCodeAt(i);
  return bytes;
}

function bytesToHex(bytes: Uint8Array): string {
  return Array.from(bytes, (byte) => byte.toString(16).padStart(2, '0')).join('');
}

export async function importAesGcmKey(rawKeyBase64: string): Promise<CryptoKey> {
  const bytes = base64ToBytes(rawKeyBase64);
  if (bytes.length !== 32) throw new Error('AES-GCM key must be 32 bytes');
  return crypto.subtle.importKey('raw', bytes, { name: 'AES-GCM' }, false, ['encrypt', 'decrypt']);
}

export async function encryptPhiField(
  plaintext: string,
  key: CryptoKey,
): Promise<{ iv: string; ciphertext: string }> {
  const iv = crypto.getRandomValues(new Uint8Array(12));
  const ciphertext = await crypto.subtle.encrypt(
    { name: 'AES-GCM', iv },
    key,
    new TextEncoder().encode(plaintext),
  );
  return {
    iv: bytesToBase64(iv),
    ciphertext: bytesToBase64(new Uint8Array(ciphertext)),
  };
}

export async function decryptPhiField(
  payload: { iv: string; ciphertext: string },
  key: CryptoKey,
): Promise<string> {
  const iv = base64ToBytes(payload.iv);
  if (iv.length !== 12) throw new Error('invalid AES-GCM IV');
  const plaintext = await crypto.subtle.decrypt(
    { name: 'AES-GCM', iv },
    key,
    base64ToBytes(payload.ciphertext),
  );
  return new TextDecoder().decode(plaintext);
}

export async function importHmacKey(rawKeyBase64: string): Promise<CryptoKey> {
  const bytes = base64ToBytes(rawKeyBase64);
  if (bytes.length < 32) throw new Error('HMAC key must be at least 32 bytes');
  return crypto.subtle.importKey(
    'raw',
    bytes,
    { name: 'HMAC', hash: 'SHA-256' },
    false,
    ['sign', 'verify'],
  );
}

export async function hmacSha256Hex(payload: string, key: CryptoKey): Promise<string> {
  const signature = await crypto.subtle.sign('HMAC', key, new TextEncoder().encode(payload));
  return bytesToHex(new Uint8Array(signature));
}

export async function recordIntegrityCheck(
  env: Env,
  input: {
    resourceRef: string;
    payload: string;
    expectedHex: string;
    key: CryptoKey;
    keyId: string;
  },
): Promise<{ verified: boolean; computedHex: string }> {
  const expected = input.expectedHex.trim().toLowerCase();
  const keyId = requireText(input.keyId, 'keyId', 120);
  if (!/^[0-9a-f]{64}$/.test(expected)) {
    throw new Error('expectedHex must be a 64-character hex digest');
  }
  const computedHex = await hmacSha256Hex(input.payload, input.key);
  const verified = computedHex === expected;
  await env.DB.prepare(
    `INSERT INTO api_integrity_records
       (id, resource_ref, key_id, algorithm, expected_hex, computed_hex, verified, checked_at)
     VALUES (?, ?, ?, 'HMAC-SHA-256', ?, ?, ?, ?)`,
  )
    .bind(
      crypto.randomUUID(),
      requireText(input.resourceRef, 'resourceRef'),
      keyId,
      expected,
      computedHex,
      verified ? 1 : 0,
      Math.floor(Date.now() / 1000),
    )
    .run();
  return { verified, computedHex };
}

export async function createApiSession(
  env: Env,
  input: {
    subjectRef: string;
    roleCode: string;
    authMethod: 'sso' | 'mfa' | 'service_token' | 'mtls';
    ttlSeconds: number;
    reauthenticatedAt?: number | null;
  },
  now = Math.floor(Date.now() / 1000),
): Promise<{ id: string; expiresAt: number }> {
  if (!Number.isInteger(input.ttlSeconds) || input.ttlSeconds <= 0) {
    throw new Error('ttlSeconds must be a positive integer');
  }
  if (
    input.reauthenticatedAt !== undefined &&
    input.reauthenticatedAt !== null &&
    (!Number.isInteger(input.reauthenticatedAt) || input.reauthenticatedAt <= 0)
  ) {
    throw new Error('reauthenticatedAt must be a positive Unix timestamp');
  }
  const id = crypto.randomUUID();
  const expiresAt = now + input.ttlSeconds;
  await env.DB.prepare(
    `INSERT INTO api_sessions
       (id, subject_ref, role_code, auth_method, issued_at, expires_at,
        last_seen_at, reauthenticated_at)
     VALUES (?, ?, ?, ?, ?, ?, ?, ?)`,
  )
    .bind(
      id,
      requireText(input.subjectRef, 'subjectRef'),
      requireText(input.roleCode, 'roleCode', 120),
      input.authMethod,
      now,
      expiresAt,
      now,
      input.reauthenticatedAt ?? null,
    )
    .run();
  return { id, expiresAt };
}

export interface ActiveSession {
  id: string;
  subject_ref: string;
  role_code: string;
  auth_method: 'sso' | 'mfa' | 'service_token' | 'mtls';
  expires_at: number;
}

export async function requireActiveSession(
  env: Env,
  sessionId: string,
  now = Math.floor(Date.now() / 1000),
): Promise<ActiveSession | null> {
  const row = await env.DB.prepare(
    `SELECT id, subject_ref, role_code, auth_method, expires_at
       FROM api_sessions
      WHERE id = ?
        AND revoked_at IS NULL
        AND expires_at > ?`,
  )
    .bind(sessionId, now)
    .first<ActiveSession>();
  return row ?? null;
}

export async function authorizeApiRequest(
  env: Env,
  input: {
    sessionId?: string;
    serviceCredentialId?: string;
    action: ApiAction;
    resourceRef: string;
    routeTemplate: string;
    correlationId: string;
    now?: number;
  },
): Promise<{ allowed: boolean; actorRef: string; roleCode: string }> {
  const now = input.now ?? Math.floor(Date.now() / 1000);
  const routeTemplate = requireText(input.routeTemplate, 'routeTemplate', 300);
  if (routeTemplate.includes('?')) throw new Error('routeTemplate must not contain a query string');
  const resourceRef = requireText(input.resourceRef, 'resourceRef');
  const correlationId = requireText(input.correlationId, 'correlationId', 120);
  let actorRef = 'unauthenticated';
  let roleCode = 'none';
  let authMethod: ApiAuthMethod = 'none';
  let allowed = false;

  if (input.sessionId) {
    const session = await requireActiveSession(env, input.sessionId, now);
    if (session) {
      actorRef = session.subject_ref;
      roleCode = session.role_code;
      authMethod = session.auth_method;
      allowed = ROLE_ACTIONS[roleCode]?.has(input.action) === true;
    }
  } else if (input.serviceCredentialId) {
    const credential = await env.DB.prepare(
      `SELECT service_ref, scopes_json
         FROM api_service_credentials
        WHERE id = ?
          AND revoked_at IS NULL
          AND expires_at > ?`,
    )
      .bind(input.serviceCredentialId, now)
      .first<{ service_ref: string; scopes_json: string }>();
    if (credential) {
      actorRef = credential.service_ref;
      roleCode = 'service';
      authMethod = 'service_token';
      let scopes: string[] = [];
      try {
        const parsed = JSON.parse(credential.scopes_json) as unknown;
        if (Array.isArray(parsed)) scopes = parsed.filter((item): item is string => typeof item === 'string');
      } catch {
        scopes = [];
      }
      allowed = scopes.includes(input.action);
    }
  }

  await env.DB.prepare(
    `INSERT INTO api_audit_events
       (id, occurred_at, actor_ref, role_code, action, outcome, auth_method,
        resource_ref, route_template, correlation_id, contains_phi)
     VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, 1)`,
  )
    .bind(
      crypto.randomUUID(),
      now,
      actorRef,
      roleCode,
      input.action,
      allowed ? 'allowed' : 'denied',
      authMethod,
      resourceRef,
      routeTemplate,
      correlationId,
    )
    .run();
  return { allowed, actorRef, roleCode };
}
```

The AES-GCM helpers use a fresh 12-byte IV per encryption and store only ciphertext and IV; obtain the 256-bit key and HMAC key from the platform secret store, never from a D1 table or source file, and version the key id. `authorizeApiRequest` defaults to denied when no valid session or service credential is supplied, logs the decision before returning and writes `route_template` without query strings; callers must check `allowed` and must not return ePHI when false. `recordIntegrityCheck` stores the expected and computed HMAC and a verified flag; a mismatch is evidence to investigate, not a value to overwrite.

## 3. Verification

```sql
-- 1. Active API sessions with expiry times.
SELECT id, subject_ref, role_code, auth_method,
       datetime(issued_at, 'unixepoch') AS issued_utc,
       datetime(expires_at, 'unixepoch') AS expires_utc,
       datetime(last_seen_at, 'unixepoch') AS last_seen_utc,
       datetime(reauthenticated_at, 'unixepoch') AS reauthenticated_utc
  FROM api_sessions
 WHERE revoked_at IS NULL
   AND expires_at > unixepoch('now')
 ORDER BY expires_at ASC
 LIMIT 100;

-- 2. Session counts by state and authentication method.
SELECT auth_method,
       CASE
         WHEN revoked_at IS NOT NULL THEN 'revoked'
         WHEN expires_at <= unixepoch('now') THEN 'expired'
         ELSE 'active'
       END AS session_state,
       COUNT(*) AS sessions
  FROM api_sessions
 GROUP BY auth_method, session_state
 ORDER BY auth_method, session_state;

-- 3. Active service credentials expiring within 7 days or already expired.
SELECT id, service_ref, key_id,
       datetime(issued_at, 'unixepoch') AS issued_utc,
       datetime(expires_at, 'unixepoch') AS expires_utc,
       datetime(rotated_at, 'unixepoch') AS rotated_utc
  FROM api_service_credentials
 WHERE revoked_at IS NULL
   AND expires_at <= unixepoch('now') + 604800
 ORDER BY expires_at ASC;

-- 4. Denied API requests in the last 7 days.
SELECT datetime(occurred_at, 'unixepoch') AS occurred_utc,
       actor_ref, role_code, action, auth_method,
       resource_ref, route_template, correlation_id
  FROM api_audit_events
 WHERE outcome = 'denied'
   AND occurred_at >= unixepoch('now') - 604800
 ORDER BY occurred_at DESC
 LIMIT 100;

-- 5. Audit event volume by role, action and outcome in the last 30 days.
SELECT role_code, action, outcome, COUNT(*) AS events
  FROM api_audit_events
 WHERE occurred_at >= unixepoch('now') - 2592000
 GROUP BY role_code, action, outcome
 ORDER BY events DESC
 LIMIT 100;

-- 6. Integrity verification failures.
SELECT id, resource_ref, key_id,
       datetime(checked_at, 'unixepoch') AS checked_utc,
       expected_hex, computed_hex
  FROM api_integrity_records
 WHERE verified = 0
 ORDER BY checked_at DESC
 LIMIT 100;
```

Review sessions and credentials against the entity's documented policy, not a fixed regulatory duration. The audit queries show whether denials and role assignments match the access model, and the integrity query surfaces every recorded HMAC mismatch for investigation.

## Anti-patterns

- **Marking whole HIPAA standards as addressable** — 164.312(a)-(e) are standards that apply; the Required and Addressable labels attach to specific implementation specifications. Do not use "addressable" as a synonym for optional or omitted.
- **Saying "HIPAA requires MFA, AES-256 and TLS 1.2"** — the current rule does not name those controls; it requires authentication procedures, an encryption decision and transmission safeguards. Document the risk-based choices and keep the still-proposed 2025 Security Rule update separate.
- **Putting PHI or access tokens in URLs, query strings or log messages** — path parameters, query strings and `console.log()` output can end up in access logs and Logpush trace events. Use POST bodies, opaque references, route templates without query strings and structured audit rows.
- **Storing bearer tokens or raw credential values in D1** — store a one-way hash for verification, keep raw secrets in a secret store, and rotate keys under a documented schedule; never log secrets.
- **Returning whole rows with `SELECT *`** — select explicit columns allowed for the caller's role and minimum-necessary purpose; a wide projection defeats access control and inflates the PHI exposed to logs or caches.
- **Treating D1 at-rest encryption as a complete encryption assessment** — Cloudflare-managed encryption is a platform control; evaluate key access, field-level encryption for high-risk data, backups and the addressable-specification rationale.
- **Calling R2 bucket locks "WORM"** — bucket lock rules prevent deletion or overwrite for a period and can be removed; use them as a retention control within a broader policy, not as an immutable legal guarantee.
- **Routing PHI through services outside the signed BAA** — Cloudflare's current HIPAA page limits BAA availability to Enterprise-level customers and lists specific in-scope services; external logging destinations and analytics vendors also need their own BAAs.

## Gotchas

- **Automatic logoff is addressable, not a fixed timer** — 164.312(a)(2)(iii) requires electronic procedures terminating a session after a predetermined period of inactivity if reasonable and appropriate; choose a session TTL from the risk analysis and document alternative measures for long-running clinical workflows.
- **AES-GCM IVs must be unique per key** — use `crypto.getRandomValues` with a 12-byte IV for every encryption and never reuse an IV; store the IV with the ciphertext and include an authentication tag produced by Web Crypto's GCM mode.
- **HMAC keys need separation from data** — a checksum stored beside the record without a secret key only detects accidental corruption; HMAC-SHA-256 with a key held in Workers secrets or a KMS supports the 164.312(c)(2) mechanism, and key rotation needs a key id on each record.
- **D1 `json_valid` depends on the JSON extension** — D1 supports JSON functions and `json_valid`; validate scope arrays in TypeScript before insert and treat a malformed scope list as no scopes rather than granting access.
- **D1 query parameters and duration are bounded** — a query can bind at most 100 parameters and run for at most 30 seconds; Worker memory is 128 MB and CPU limits depend on plan. Paginate report endpoints and avoid loading large ePHI result sets into memory.
- **Logpush is not a free compliance switch** — Workers Trace Events Logpush is available on Workers Paid and can include `console.log()` content and errors; do not log PHI, and remember that the destination provider needs a BAA if it receives PHI.
- **Workers CPU limits vary** — Workers Free has 10 ms CPU per invocation, Workers Paid defaults to 30 seconds for HTTP requests and can raise it to 5 minutes; Cron Triggers have separate CPU limits and a 15-minute wall-time cap. Choose request handlers and report queries that fit the limit.
- **R2 object lifecycle rules expire objects automatically** — lifecycle rules can delete objects after a configured period (typically within 24 hours of expiration) and bucket lock rules can be removed; configure retention only from a documented schedule and test legal-hold behavior.

## Related

- [HIPAA Technical Safeguards](hipaa-technical-safeguards.md)
- [HIPAA PHI Handling](hipaa-phi-handling.md)
- [HIPAA Compliance](hipaa-compliance.md)
- [HIPAA Audit Controls](hipaa-audit-controls.md)
- [HIPAA Administrative Safeguards](hipaa-administrative-safeguards.md)
- [HIPAA Breach Notification Workflow on Cloudflare Workers](hipaa-breach-notification-workers.md)
- [HIPAA Immutable PHI Access Log — D1 + Workers](hipaa-immutable-access-log-d1-workers.md)
- [HIPAA PHI Access Logging with Workers + D1](workers-hipaa-phi-access-logging-d1.md)

## Sources

- 45 CFR Part 164 Subpart C, Security Standards: https://www.ecfr.gov/current/title-45/subtitle-A/subchapter-C/part-164/subpart-C
- 45 CFR Part 164, Security and Privacy: https://www.ecfr.gov/current/title-45/subtitle-A/subchapter-C/part-164
- 45 CFR Part 160, general administrative requirements: https://www.ecfr.gov/current/title-45/subtitle-A/subchapter-C/part-160
- HHS HIPAA Security Rule: https://www.hhs.gov/hipaa/for-professionals/security/index.html
- HHS HIPAA Security Rule guidance: https://www.hhs.gov/hipaa/for-professionals/security/guidance/index.html
- Cloudflare HIPAA FAQs and BAA information: https://www.cloudflare.com/trust-hub/compliance-resources/hipaa/
- Cloudflare D1 data security: https://developers.cloudflare.com/d1/reference/data-security/
- Cloudflare D1 documentation: https://developers.cloudflare.com/d1/
- Cloudflare D1 limits: https://developers.cloudflare.com/d1/platform/limits/
- Cloudflare Workers Web Crypto documentation: https://developers.cloudflare.com/workers/runtime-apis/web-crypto/
- Cloudflare Workers Logpush: https://developers.cloudflare.com/workers/observability/logs/logpush/
- Cloudflare Workers limits: https://developers.cloudflare.com/workers/platform/limits/
- Cloudflare R2 bucket locks: https://developers.cloudflare.com/r2/buckets/bucket-locks/
- Cloudflare R2 object lifecycles: https://developers.cloudflare.com/r2/buckets/object-lifecycles/
