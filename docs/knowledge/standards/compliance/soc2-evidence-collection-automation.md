# soc2-evidence-collection-automation

**Issue:** Automating SOC 2 evidence collection to reduce audit preparation burden
**Date:** 2026-08-11
**Status:** documented

## Status correction

Corrected on 2026-12-26 against the AICPA 2017 Trust Services Criteria with revised points of focus (2022), the AICPA SOC 2 guidance pages and Cloudflare D1 documentation.

Earlier revisions were a vendor-oriented tooling list rather than a claim-checked article. They stated that compliance automation platforms reduce effort "from weeks to hours", listed Vanta, Drata, Secureframe and Tugboat Logic with integration claims and a "continuous monitoring posture dashboard", gave AWS IAM and GitHub CLI scripts with unresolved placeholder paths, prescribed an evidence filename convention, an S3 versioned bucket with an auditor read-only IAM role, a weekly Lambda or cron snapshot, and asserted that bare CSV exports may be rejected, auditor access takes 2-4 weeks to provision and previous-period evidence can be used when a control operates continuously. None of those product names, cloud services, snapshot intervals, file naming rules or lead times is an AICPA TSC requirement. The TSC defines criteria and points of focus; the service auditor determines testing procedures and evidence sufficiency, and management designs controls and retains evidence that the described controls operated during the specified examination period. Prior-period evidence may inform understanding of design or trend but does not substitute for evidence of operation during the current Type 2 period. The card now separates TSC expectations from local automation choices and replaces the tooling catalog with an evidence source, request, collection, artifact, auditor access grant and access log schema with SHA-256 artifact digests, append-only evidence and access records, guarded fulfillment and six Verification SQL queries.

- **No platform mandate:** the TSC does not require a commercial compliance platform, a named cloud provider, S3 versioning, Lambda, a weekly snapshot schedule, a specific file naming pattern or a fixed auditor access lead time. Automated collection is a local control design that should map to criteria and be described in the system description.
- **Period specificity:** Type 2 evidence must support the controls' operation during the specified examination period. Evidence from a previous period does not cover the current period even when a control is long-running; preserve collection timestamps, covered period and request linkage.
- **Evidence integrity and provenance:** artifacts are stored with a lowercase 64-character SHA-256 digest, byte size, filename, source reference, collection row and covered period; evidence artifacts, collections and access log rows are append-only.
- **Access controls:** auditor access is time-bound read-only grants with expiry and revocation, one active grant per artifact and grantee, and an access log constrained by trigger to valid unexpired, unrevoked grants.
- **Automation is still a control under test:** scheduled or scripted collection needs failure handling, review findings for failed or partial collections and unfulfilled requests, and not just a success dashboard.

## Symptom / Use-case

A SOC 2 Type 2 examination covers a specified period. The team has a folder of screenshots, CSV exports and configuration dumps collected inconsistently, some with no dates or collector, some from before the period started, and no link to the control or criterion they support. An engineer wants to automate collection with a scheduled Worker and a small script set, but the team needs to know what actually counts as useful evidence, how to preserve provenance, how to give the auditor scoped read-only access and how to prove collection covered the period. You need:

- Evidence sources and requests tied to controls, criteria and covered periods.
- Collection runs that record success, failure or partial status with error context.
- Artifact records storing digest, size, source and period bounds, with append-only history.
- Time-bound auditor access grants and an access log for chain of custody.
- Verification queries for overdue requests, failed or empty collections, out-of-period evidence, access anomalies and coverage by control.

## Context

SOC 2 is an examination by an independent CPA firm on a service organization's system description and controls against selected AICPA Trust Services Criteria. Under the AICPA 2017 Trust Services Criteria with revised points of focus (2022), a Type 2 engagement reports on the suitability of design and operating effectiveness of controls included in management's description of a service organization's system relevant to one or more trust services criteria over security, availability, processing integrity, confidentiality or privacy throughout a specified period. It includes an opinion on operating effectiveness and the service auditor's detailed description of tests of controls and results. A Type 1 engagement addresses the same subject matter but does not include an opinion on operating effectiveness or detailed tests and results. The TSC does not prescribe the examination period length or a fixed evidence checklist.

Criteria relevant to evidence collection include CC4.1 (ongoing and/or separate evaluations to ascertain whether components of internal control are present and functioning), CC4.2 (evaluating and communicating deficiencies in a timely manner and monitoring corrective action), CC6.1-CC6.8 (access controls), CC7.1-CC7.5 (monitoring, security events and incident response), CC8.1 (change management) and CC9.2 (vendor and business partner risk). The auditor samples and tests controls across the period; management's evidence should let the auditor verify that the described control operated as stated: who performed it, when, on what scope, what result followed and how exceptions were handled. Automated collection can reduce manual effort and improve consistency, but the tool itself is not the control. A collection job that fails silently, omits a period or overwrites old files is worse than a simpler manual process with clear ownership.

Local automation choices include the frequency of collection (daily, weekly, per event or continuous), the storage system (Cloudflare R2, S3 or another controlled store), file naming and manifest formats, and whether a compliance platform is used. This card uses D1 for evidence metadata and control state, with `source_ref` pointing to the artifact in a controlled repository. Artifact content is not stored inline in D1; the digest in `evidence_artifacts` should match the stored object. For auditor access, grant the smallest scope needed for the fieldwork, set an expiry, revoke when no longer needed and log access. These are local control practices; the TSC does not specify an IAM role name, an access provisioning lead time or a bucket policy shape.

Evidence from a prior examination period can help explain control design, historical exceptions or trends, but it does not prove operation in the current specified period. For a control that operates continuously across periods, the current period still needs contemporaneous evidence such as logs, tickets, review sign-offs or snapshots covering the current period. A bare CSV export is not automatically unacceptable; it can be valid evidence when its source, scope, timestamp, completeness and integrity are verifiable and it maps to a control. Screenshots and dashboards need enough context (system, environment, timestamp, scope) to be verifiable.

## 1. Schema — Sources, Requests, Collections, Artifacts, Grants and Access Log

```sql
-- migrations/0013_soc2_evidence.sql
CREATE TABLE IF NOT EXISTS evidence_sources (
  id          TEXT PRIMARY KEY,
  name        TEXT NOT NULL UNIQUE CHECK (length(trim(name)) > 0),
  source_type TEXT NOT NULL CHECK (
    source_type IN ('API','DATABASE','REPOSITORY','TICKETING','HRIS','MANUAL')
  ),
  owner       TEXT NOT NULL CHECK (length(trim(owner)) > 0),
  active      INTEGER NOT NULL CHECK (active IN (0,1)),
  created_at  INTEGER NOT NULL
);

CREATE TABLE IF NOT EXISTS evidence_requests (
  id             TEXT PRIMARY KEY,
  control_code   TEXT NOT NULL CHECK (length(trim(control_code)) > 0),
  criterion_code TEXT NOT NULL CHECK (length(trim(criterion_code)) > 0),
  description    TEXT NOT NULL CHECK (length(trim(description)) > 0),
  period_start   INTEGER NOT NULL,
  period_end     INTEGER NOT NULL,
  requested_by   TEXT NOT NULL CHECK (length(trim(requested_by)) > 0),
  requested_at   INTEGER NOT NULL,
  due_at         INTEGER,
  status         TEXT NOT NULL CHECK (status IN ('OPEN','FULFILLED','WAIVED','CANCELLED')),
  fulfilled_at   INTEGER,
  CHECK (period_end >= period_start),
  CHECK (
    (status = 'FULFILLED' AND fulfilled_at IS NOT NULL)
    OR (status != 'FULFILLED' AND fulfilled_at IS NULL)
  ),
  CHECK (fulfilled_at IS NULL OR fulfilled_at >= requested_at),
  CHECK (due_at IS NULL OR due_at >= requested_at)
);

CREATE TABLE IF NOT EXISTS evidence_collections (
  id           TEXT PRIMARY KEY,
  request_id   TEXT NOT NULL REFERENCES evidence_requests(id),
  source_id    TEXT NOT NULL REFERENCES evidence_sources(id),
  collected_at INTEGER NOT NULL,
  method       TEXT NOT NULL CHECK (method IN ('AUTOMATED','MANUAL')),
  status       TEXT NOT NULL CHECK (status IN ('SUCCEEDED','FAILED','PARTIAL')),
  collector    TEXT NOT NULL CHECK (length(trim(collector)) > 0),
  error_text   TEXT,
  CHECK (
    (status = 'SUCCEEDED' AND error_text IS NULL)
    OR (status IN ('FAILED','PARTIAL') AND error_text IS NOT NULL
        AND length(trim(error_text)) > 0)
  )
);

CREATE TRIGGER IF NOT EXISTS trg_evidence_collections_no_update
BEFORE UPDATE ON evidence_collections
BEGIN
  SELECT RAISE(ABORT, 'evidence_collections is append-only');
END;

CREATE TRIGGER IF NOT EXISTS trg_evidence_collections_no_delete
BEFORE DELETE ON evidence_collections
BEGIN
  SELECT RAISE(ABORT, 'evidence_collections is append-only');
END;

CREATE TABLE IF NOT EXISTS evidence_artifacts (
  id            TEXT PRIMARY KEY,
  collection_id TEXT NOT NULL REFERENCES evidence_collections(id),
  filename      TEXT NOT NULL CHECK (length(trim(filename)) > 0),
  content_type  TEXT NOT NULL CHECK (length(trim(content_type)) > 0),
  byte_size     INTEGER NOT NULL CHECK (byte_size >= 0),
  sha256        TEXT NOT NULL CHECK (
    length(sha256) = 64 AND sha256 NOT GLOB '*[^0-9a-f]*'
  ),
  source_ref    TEXT NOT NULL CHECK (length(trim(source_ref)) > 0),
  period_start  INTEGER NOT NULL,
  period_end    INTEGER NOT NULL,
  collected_at  INTEGER NOT NULL,
  CHECK (period_end >= period_start),
  UNIQUE (collection_id, filename, sha256)
);

CREATE TRIGGER IF NOT EXISTS trg_evidence_artifact_matches_request
BEFORE INSERT ON evidence_artifacts
BEGIN
  SELECT CASE
    WHEN NOT EXISTS (
      SELECT 1
      FROM evidence_collections c
      JOIN evidence_requests r ON r.id = c.request_id
      WHERE c.id = NEW.collection_id
        AND c.status IN ('SUCCEEDED','PARTIAL')
        AND NEW.period_start >= r.period_start
        AND NEW.period_end <= r.period_end
    )
    THEN RAISE(ABORT, 'artifact must match a non-failed collection and request period')
  END;
END;

CREATE TRIGGER IF NOT EXISTS trg_evidence_artifacts_no_update
BEFORE UPDATE ON evidence_artifacts
BEGIN
  SELECT RAISE(ABORT, 'evidence_artifacts is append-only');
END;

CREATE TRIGGER IF NOT EXISTS trg_evidence_artifacts_no_delete
BEFORE DELETE ON evidence_artifacts
BEGIN
  SELECT RAISE(ABORT, 'evidence_artifacts is append-only');
END;

CREATE TABLE IF NOT EXISTS auditor_access_grants (
  id            TEXT PRIMARY KEY,
  artifact_id   TEXT NOT NULL REFERENCES evidence_artifacts(id),
  grantee       TEXT NOT NULL CHECK (length(trim(grantee)) > 0),
  role          TEXT NOT NULL CHECK (role IN ('READ_ONLY')),
  granted_by    TEXT NOT NULL CHECK (length(trim(granted_by)) > 0),
  granted_at    INTEGER NOT NULL,
  expires_at    INTEGER NOT NULL,
  revoked_at    INTEGER,
  revoked_by    TEXT,
  revoke_reason TEXT,
  CHECK (expires_at > granted_at),
  CHECK (
    (revoked_at IS NULL AND revoked_by IS NULL AND revoke_reason IS NULL)
    OR (revoked_at IS NOT NULL AND revoked_by IS NOT NULL
        AND length(trim(revoked_by)) > 0 AND revoke_reason IS NOT NULL
        AND length(trim(revoke_reason)) > 0 AND revoked_at >= granted_at)
  )
);

CREATE UNIQUE INDEX IF NOT EXISTS idx_auditor_grant_active
  ON auditor_access_grants(artifact_id, grantee)
  WHERE revoked_at IS NULL;

CREATE TABLE IF NOT EXISTS evidence_access_log (
  id          INTEGER PRIMARY KEY AUTOINCREMENT,
  artifact_id TEXT NOT NULL REFERENCES evidence_artifacts(id),
  grant_id    TEXT NOT NULL REFERENCES auditor_access_grants(id),
  actor       TEXT NOT NULL CHECK (length(trim(actor)) > 0),
  action      TEXT NOT NULL CHECK (action IN ('METADATA','DOWNLOAD')),
  accessed_at INTEGER NOT NULL
);

CREATE TRIGGER IF NOT EXISTS trg_evidence_access_valid_grant
BEFORE INSERT ON evidence_access_log
BEGIN
  SELECT CASE
    WHEN NOT EXISTS (
      SELECT 1
      FROM auditor_access_grants g
      WHERE g.id = NEW.grant_id
        AND g.artifact_id = NEW.artifact_id
        AND g.grantee = NEW.actor
        AND NEW.accessed_at >= g.granted_at
        AND NEW.accessed_at <= g.expires_at
        AND (g.revoked_at IS NULL OR NEW.accessed_at < g.revoked_at)
    )
    THEN RAISE(ABORT, 'evidence access requires a valid unexpired grant')
  END;
END;

CREATE TRIGGER IF NOT EXISTS trg_evidence_access_log_no_update
BEFORE UPDATE ON evidence_access_log
BEGIN
  SELECT RAISE(ABORT, 'evidence_access_log is append-only');
END;

CREATE TRIGGER IF NOT EXISTS trg_evidence_access_log_no_delete
BEFORE DELETE ON evidence_access_log
BEGIN
  SELECT RAISE(ABORT, 'evidence_access_log is append-only');
END;

CREATE INDEX IF NOT EXISTS idx_evidence_collections_request
  ON evidence_collections(request_id, collected_at);
CREATE INDEX IF NOT EXISTS idx_evidence_artifacts_collection
  ON evidence_artifacts(collection_id, collected_at);
CREATE INDEX IF NOT EXISTS idx_evidence_grants_artifact
  ON auditor_access_grants(artifact_id, revoked_at, expires_at);
CREATE INDEX IF NOT EXISTS idx_evidence_access_artifact
  ON evidence_access_log(artifact_id, accessed_at);
```

A collection with `FAILED` status cannot receive artifact rows, and artifact period bounds must sit within the request period. Collections, artifacts and access log rows are append-only; a re-collection is a new collection row. Grants can be revoked by setting `revoked_at`, `revoked_by` and `revoke_reason`, and only one unrevoked grant per artifact and grantee is allowed. The access log trigger enforces that the grant belongs to the artifact, matches the actor, has not expired and was not revoked before the access timestamp.

## 2. TypeScript — Sources, Requests, Collections, Artifacts, Grants and Fulfillment

The helpers record provenance metadata and compute the SHA-256 digest from the exact artifact content passed by the caller; the caller is responsible for storing the same bytes in the controlled repository referenced by `source_ref` and for passing the exact stored content when hashing. The helpers do not call a compliance platform, cloud provider or storage API; they expose the D1 state transitions that a Worker, scheduled collector or internal tool can call after authenticating the actor.

```typescript
export {};

type SourceType = 'API' | 'DATABASE' | 'REPOSITORY' | 'TICKETING' | 'HRIS' | 'MANUAL';
type CollectionMethod = 'AUTOMATED' | 'MANUAL';
type CollectionStatus = 'SUCCEEDED' | 'FAILED' | 'PARTIAL';
type AccessAction = 'METADATA' | 'DOWNLOAD';

interface DbResult<T> {
  results: T[];
  success: boolean;
  meta: { changes: number };
}

interface PreparedStatement {
  bind(...values: unknown[]): PreparedStatement;
  first<T = Record<string, unknown>(): Promise<T | null>;
  all<T = Record<string, unknown>(): Promise<{ results: T[] }>;
  run<T = Record<string, unknown>(): Promise<DbResult<T>>;
}

interface Database {
  prepare(sql: string): PreparedStatement;
  batch<T = Record<string, unknown>>(statements: PreparedStatement[]): Promise<DbResult<T>[]>;
}

interface Env {
  DB: Database;
}

function requireText(value: string, field: string): string {
  const trimmed = value.trim();
  if (trimmed.length === 0) {
    throw new Error(`${field} is required`);
  }
  return trimmed;
}

function epochSeconds(): number {
  return Math.floor(Date.now() / 1000);
}

async function sha256Hex(content: string): Promise<string> {
  const bytes = new TextEncoder().encode(content);
  const hash = await crypto.subtle.digest('SHA-256', bytes);
  return Array.from(new Uint8Array(hash), (byte) =>
    byte.toString(16).padStart(2, '0'),
  ).join('');
}

export async function registerEvidenceSource(
  env: Env,
  input: {
    name: string;
    sourceType: SourceType;
    owner: string;
    active?: boolean;
    createdAt?: number;
  },
): Promise<string> {
  const id = crypto.randomUUID();
  await env.DB.prepare(
    `INSERT INTO evidence_sources (id, name, source_type, owner, active, created_at)
     VALUES (?, ?, ?, ?, ?, ?)`,
  ).bind(
    id,
    requireText(input.name, 'name'),
    input.sourceType,
    requireText(input.owner, 'owner'),
    input.active === false ? 0 : 1,
    input.createdAt ?? epochSeconds(),
  ).run();
  return id;
}

export async function createEvidenceRequest(
  env: Env,
  input: {
    controlCode: string;
    criterionCode: string;
    description: string;
    periodStart: number;
    periodEnd: number;
    requestedBy: string;
    dueAt?: number | null;
    requestedAt?: number;
  },
): Promise<string> {
  if (input.periodEnd < input.periodStart) {
    throw new Error('periodEnd must not be earlier than periodStart');
  }
  const requestedAt = input.requestedAt ?? epochSeconds();
  if (input.dueAt !== undefined && input.dueAt !== null && input.dueAt < requestedAt) {
    throw new Error('dueAt must not be earlier than requestedAt');
  }
  const id = crypto.randomUUID();
  await env.DB.prepare(
    `INSERT INTO evidence_requests
       (id, control_code, criterion_code, description, period_start, period_end,
        requested_by, requested_at, due_at, status)
     VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, 'OPEN')`,
  ).bind(
    id,
    requireText(input.controlCode, 'controlCode'),
    requireText(input.criterionCode, 'criterionCode'),
    requireText(input.description, 'description'),
    input.periodStart,
    input.periodEnd,
    requireText(input.requestedBy, 'requestedBy'),
    requestedAt,
    input.dueAt ?? null,
  ).run();
  return id;
}

export async function recordEvidenceCollection(
  env: Env,
  input: {
    requestId: string;
    sourceId: string;
    collector: string;
    method: CollectionMethod;
    status: CollectionStatus;
    errorText?: string | null;
    collectedAt?: number;
  },
): Promise<string> {
  const collector = requireText(input.collector, 'collector');
  const collectedAt = input.collectedAt ?? epochSeconds();
  const request = await env.DB.prepare(
    `SELECT id, status FROM evidence_requests WHERE id = ?`,
  ).bind(input.requestId).first<{ id: string; status: string }>();
  if (!request) {
    throw new Error('evidence request not found');
  }
  if (request.status !== 'OPEN') {
    throw new Error('evidence request is not open');
  }
  const source = await env.DB.prepare(
    `SELECT id, active FROM evidence_sources WHERE id = ?`,
  ).bind(input.sourceId).first<{ id: string; active: number }>();
  if (!source || source.active !== 1) {
    throw new Error('evidence source not found or inactive');
  }

  const errorText = input.status === 'SUCCEEDED' ? null : requireText(input.errorText ?? '', 'errorText');
  const id = crypto.randomUUID();
  await env.DB.prepare(
    `INSERT INTO evidence_collections
       (id, request_id, source_id, collected_at, method, status, collector, error_text)
     VALUES (?, ?, ?, ?, ?, ?, ?, ?)`,
  ).bind(
    id,
    request.id,
    source.id,
    collectedAt,
    input.method,
    input.status,
    collector,
    errorText,
  ).run();
  return id;
}

export async function storeEvidenceArtifact(
  env: Env,
  input: {
    collectionId: string;
    filename: string;
    contentType: string;
    content: string;
    sourceRef: string;
    periodStart: number;
    periodEnd: number;
    collectedAt?: number;
  },
): Promise<{ artifactId: string; sha256: string; byteSize: number }> {
  if (input.periodEnd < input.periodStart) {
    throw new Error('periodEnd must not be earlier than periodStart');
  }
  const collection = await env.DB.prepare(
    `SELECT c.id, c.status, r.period_start, r.period_end
     FROM evidence_collections c
     JOIN evidence_requests r ON r.id = c.request_id
     WHERE c.id = ?`,
  ).bind(input.collectionId).first<{
    id: string;
    status: CollectionStatus;
    period_start: number;
    period_end: number;
  }>();
  if (!collection) {
    throw new Error('evidence collection not found');
  }
  if (collection.status === 'FAILED') {
    throw new Error('cannot attach artifacts to a failed collection');
  }
  if (input.periodStart < collection.period_start || input.periodEnd > collection.period_end) {
    throw new Error('artifact period must sit inside the request period');
  }

  const bytes = new TextEncoder().encode(input.content);
  const digest = await sha256Hex(input.content);
  if (!/^[0-9a-f]{64}$/.test(digest)) {
    throw new Error('SHA-256 digest is malformed');
  }
  const artifactId = crypto.randomUUID();
  await env.DB.prepare(
    `INSERT INTO evidence_artifacts
       (id, collection_id, filename, content_type, byte_size, sha256,
        source_ref, period_start, period_end, collected_at)
     VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)`,
  ).bind(
    artifactId,
    collection.id,
    requireText(input.filename, 'filename'),
    requireText(input.contentType, 'contentType'),
    bytes.length,
    digest,
    requireText(input.sourceRef, 'sourceRef'),
    input.periodStart,
    input.periodEnd,
    input.collectedAt ?? epochSeconds(),
  ).run();

  return { artifactId, sha256: digest, byteSize: bytes.length };
}

export async function fulfillEvidenceRequest(
  env: Env,
  input: { requestId: string; fulfilledAt?: number },
): Promise<void> {
  const fulfilledAt = input.fulfilledAt ?? epochSeconds();
  const result = await env.DB.prepare(
    `UPDATE evidence_requests
     SET status = 'FULFILLED', fulfilled_at = ?
     WHERE id = ?
       AND status = 'OPEN'
       AND EXISTS (
         SELECT 1
         FROM evidence_collections c
         JOIN evidence_artifacts a ON a.collection_id = c.id
         WHERE c.request_id = evidence_requests.id
       )
     RETURNING id`,
  ).bind(fulfilledAt, input.requestId).run<{ id: string }>();
  if (result.meta.changes !== 1) {
    throw new Error('evidence request not open or has no artifacts');
  }
}

export async function grantAuditorAccess(
  env: Env,
  input: {
    artifactId: string;
    grantee: string;
    grantedBy: string;
    expiresAt: number;
    grantedAt?: number;
  },
): Promise<string> {
  const grantedAt = input.grantedAt ?? epochSeconds();
  if (input.expiresAt <= grantedAt) {
    throw new Error('expiresAt must be later than grantedAt');
  }
  const artifact = await env.DB.prepare(
    `SELECT id FROM evidence_artifacts WHERE id = ?`,
  ).bind(input.artifactId).first<{ id: string }>();
  if (!artifact) {
    throw new Error('evidence artifact not found');
  }
  const id = crypto.randomUUID();
  await env.DB.prepare(
    `INSERT INTO auditor_access_grants
       (id, artifact_id, grantee, role, granted_by, granted_at, expires_at)
     VALUES (?, ?, ?, 'READ_ONLY', ?, ?, ?)`,
  ).bind(
    id,
    artifact.id,
    requireText(input.grantee, 'grantee'),
    requireText(input.grantedBy, 'grantedBy'),
    grantedAt,
    input.expiresAt,
  ).run();
  return id;
}

export async function revokeAuditorAccess(
  env: Env,
  input: { grantId: string; revokedBy: string; reason: string; revokedAt?: number },
): Promise<void> {
  const revokedAt = input.revokedAt ?? epochSeconds();
  const result = await env.DB.prepare(
    `UPDATE auditor_access_grants
     SET revoked_at = ?, revoked_by = ?, revoke_reason = ?
     WHERE id = ? AND revoked_at IS NULL
     RETURNING id`,
  ).bind(
    revokedAt,
    requireText(input.revokedBy, 'revokedBy'),
    requireText(input.reason, 'reason'),
    input.grantId,
  ).run<{ id: string }>();
  if (result.meta.changes !== 1) {
    throw new Error('access grant not found or already revoked');
  }
}

export async function recordEvidenceAccess(
  env: Env,
  input: {
    artifactId: string;
    grantId: string;
    actor: string;
    action: AccessAction;
    accessedAt?: number;
  },
): Promise<number> {
  const actor = requireText(input.actor, 'actor');
  const accessedAt = input.accessedAt ?? epochSeconds();
  const grant = await env.DB.prepare(
    `SELECT id, artifact_id, grantee, granted_at, expires_at, revoked_at
     FROM auditor_access_grants
     WHERE id = ?`,
  ).bind(input.grantId).first<{
    id: string;
    artifact_id: string;
    grantee: string;
    granted_at: number;
    expires_at: number;
    revoked_at: number | null;
  }>();
  if (!grant) {
    throw new Error('access grant not found');
  }
  if (
    grant.artifact_id !== input.artifactId
    || grant.grantee !== actor
    || accessedAt < grant.granted_at
    || accessedAt > grant.expires_at
    || (grant.revoked_at !== null && accessedAt >= grant.revoked_at)
  ) {
    throw new Error('access is outside the grant scope, window or active state');
  }

  const result = await env.DB.prepare(
    `INSERT INTO evidence_access_log (artifact_id, grant_id, actor, action, accessed_at)
     VALUES (?, ?, ?, ?, ?)
     RETURNING id`,
  ).bind(input.artifactId, grant.id, actor, input.action, accessedAt).run<{ id: number }>();
  const id = result.results[0]?.id;
  if (id === undefined) {
    throw new Error('access log entry was not recorded');
  }
  return id;
}
```

The access helper checks the grant before inserting, and the schema trigger independently rejects any invalid grant window, artifact mismatch or revoked grant. `storeEvidenceArtifact` hashes the exact string passed by the caller via Web Crypto SHA-256 and uses `TextEncoder` for byte size; if the artifact is binary, the caller should pass the base64 or decoded text consistently or compute the digest and size in the collector and adapt the helper to accept the precomputed values, provided the stored object's digest is verified. The source reference identifies where the original artifact lives; D1 stores metadata and digest, not the sensitive content itself.

## 3. Verification

```sql
SELECT r.id, r.control_code, r.criterion_code, r.period_start, r.period_end,
       r.status, r.due_at,
       (SELECT COUNT(*)
        FROM evidence_collections c
        JOIN evidence_artifacts a ON a.collection_id = c.id
        WHERE c.request_id = r.id) AS artifacts,
       CASE
         WHEN r.due_at IS NOT NULL AND r.due_at < CAST(strftime('%s','now') AS INTEGER)
           THEN 'OVERDUE'
         ELSE 'OPEN'
       END AS request_flag
FROM evidence_requests r
WHERE r.status = 'OPEN'
ORDER BY r.due_at, r.id;
```

```sql
SELECT c.id, c.request_id, c.source_id, c.collected_at, c.method, c.status, c.error_text,
       (SELECT COUNT(*) FROM evidence_artifacts a WHERE a.collection_id = c.id) AS artifacts
FROM evidence_collections c
WHERE c.status != 'SUCCEEDED'
   OR NOT EXISTS (
     SELECT 1 FROM evidence_artifacts a WHERE a.collection_id = c.id
   )
ORDER BY c.collected_at;
```

```sql
SELECT r.id, r.control_code, r.status, r.fulfilled_at,
       COUNT(a.id) AS artifacts,
       SUM(CASE
             WHEN a.id IS NOT NULL
              AND (a.period_start < r.period_start OR a.period_end > r.period_end)
             THEN 1 ELSE 0
           END) AS out_of_period_artifacts
FROM evidence_requests r
LEFT JOIN evidence_collections c ON c.request_id = r.id
LEFT JOIN evidence_artifacts a ON a.collection_id = c.id
WHERE r.status = 'FULFILLED'
GROUP BY r.id, r.control_code, r.status, r.fulfilled_at
HAVING COUNT(a.id) = 0
    OR SUM(CASE
             WHEN a.id IS NOT NULL
              AND (a.period_start < r.period_start OR a.period_end > r.period_end)
             THEN 1 ELSE 0
           END) > 0;
```

```sql
SELECT a.id, a.collection_id, a.filename, a.byte_size, a.sha256,
       a.period_start, a.period_end, r.id AS request_id,
       r.period_start AS request_start, r.period_end AS request_end,
       CASE
         WHEN length(a.sha256) != 64 OR a.sha256 GLOB '*[^0-9a-f]*' THEN 'BAD_DIGEST'
         WHEN a.period_end < a.period_start THEN 'BAD_PERIOD'
         WHEN a.period_start < r.period_start OR a.period_end > r.period_end
           THEN 'OUTSIDE_REQUEST_PERIOD'
         WHEN a.byte_size < 0 THEN 'BAD_SIZE'
         ELSE NULL
       END AS issue
FROM evidence_artifacts a
JOIN evidence_collections c ON c.id = a.collection_id
JOIN evidence_requests r ON r.id = c.request_id
WHERE length(a.sha256) != 64
   OR a.sha256 GLOB '*[^0-9a-f]*'
   OR a.period_end < a.period_start
   OR a.period_start < r.period_start
   OR a.period_end > r.period_end
   OR a.byte_size < 0
ORDER BY a.id;
```

```sql
SELECT g.id AS grant_id, g.artifact_id, g.grantee, g.role,
       g.granted_at, g.expires_at, g.revoked_at,
       CASE
         WHEN g.revoked_at IS NOT NULL THEN 'REVOKED'
         WHEN g.expires_at < CAST(strftime('%s','now') AS INTEGER) THEN 'EXPIRED'
         ELSE 'ACTIVE'
       END AS grant_state,
       (SELECT COUNT(*)
        FROM evidence_access_log l
        WHERE l.grant_id = g.id
          AND (
            l.accessed_at < g.granted_at
            OR l.accessed_at > g.expires_at
            OR (g.revoked_at IS NOT NULL AND l.accessed_at >= g.revoked_at)
          )) AS invalid_access_events
FROM auditor_access_grants g
ORDER BY g.expires_at;
```

```sql
SELECT r.control_code,
       COUNT(DISTINCT r.id) AS requests,
       SUM(CASE WHEN r.status = 'FULFILLED' THEN 1 ELSE 0 END) AS fulfilled_requests,
       COUNT(DISTINCT c.id) AS collections,
       COUNT(DISTINCT a.id) AS artifacts,
       COUNT(DISTINCT a.sha256) AS distinct_digests
FROM evidence_requests r
LEFT JOIN evidence_collections c ON c.request_id = r.id
LEFT JOIN evidence_artifacts a ON a.collection_id = c.id
GROUP BY r.control_code
ORDER BY r.control_code;
```

## Anti-patterns

- Selecting a compliance platform or cloud provider because a blog lists it as the SOC 2 stack. The TSC does not mandate Vanta, Drata, Secureframe, Tugboat Logic, AWS, S3, Lambda or any other product; describe the actual controls and how the chosen tooling produces reliable evidence.
- Assuming evidence from the prior period covers the current Type 2 period because the control is long-running. The examination period is specified in the engagement; current-period evidence must show operation during that period.
- Collecting evidence only at audit time. Retroactive screenshots or reconstructed exports are not contemporaneous evidence; schedule collection and preserve timestamps, scope and failures during the period.
- Treating a successful collection job as proof the control operated. A script that copied a file does not show a human or automated control reviewed it; link evidence to the control, reviewer, exceptions and remediation.
- Leaving evidence artifacts, collections or access logs mutable or deleting failed collection attempts. Append-only records preserve provenance and make missing or out-of-period evidence visible.
- Granting the auditor broad or permanent access to the evidence store, using shared credentials, or skipping access logging. Use time-bound read-only grants, revoke when done and log access; do not claim a fixed 2-4 week provisioning lead time as a TSC rule.
- Storing raw secrets, credentials or unnecessary personal data in evidence metadata or exports; keep only what the control requires, redact sensitive fields and restrict access to the evidence repository.

## Gotchas

- The TSC does not prescribe an evidence platform, cloud service, storage bucket configuration, weekly snapshot cadence, filename pattern or auditor access lead time. Those are local design choices; align them with management's system description and the auditor's testing plan.
- Acknowledged criteria relevant to evidence include CC4.1 ongoing and/or separate evaluations, CC4.2 deficiency evaluation and corrective action, CC6.1-CC6.8 access controls, CC7.1-CC7.5 monitoring and incident response, CC8.1 change management and CC9.2 vendor risk. Map each evidence request to the specific control and criterion rather than a generic "compliance" label.
- A bare CSV export is not automatically rejected by auditors; what matters is whether its source, scope, period, completeness and integrity can be verified and whether it demonstrates the control operated. Screenshots should include system, environment, date and scope context.
- The schema enforces the local rule that an artifact's covered period must sit inside its evidence request period; make request periods match the engagement period and the control operation window, otherwise valid evidence may be rejected by the trigger.
- `evidence_artifacts.sha256` accepts lowercase hexadecimal SHA-256 only; digest verification must compare against the stored object bytes, not a re-encoded or reserialized version. If the collector transforms content (for example JSON formatting or line endings), the stored object and the hashed content must match.
- The SHA-256 helper operates on a JavaScript string; binary evidence requires a collector that hashes raw bytes and verifies byte size. Do not use string length for `byte_size` on multibyte UTF-8 content; the helper uses `TextEncoder` bytes.
- Grants require `expires_at` greater than `granted_at`, and only one unrevoked grant per artifact and grantee exists. Revoke access after fieldwork; the access log trigger rejects inserts outside the grant window or after revocation, and the verification query reports grant state and invalid access counts.
- D1 limits include 100 bound parameters per statement, 100 KB SQL text, 2 MB per row and 30-second query duration; `storeEvidenceArtifact` binds ten values and artifact metadata stays small because content is stored externally with a `source_ref` and digest. D1 rejects transaction-control statements through bindings; use `batch()` only for multi-statement atomic writes.
- Evidence collection failures must be visible: `FAILED` and `PARTIAL` collections require error text, cannot receive artifacts when failed, and appear in verification query 2. A scheduled collector that catches errors and records `SUCCEEDED` with no artifacts defeats the purpose of the control.

## Related

- [SOC 2 compliance overview](soc2-compliance.md)
- [SOC 2 continuous compliance](soc2-continuous-compliance.md)
- [SOC 2 Type II audit preparation](soc2-type-ii-audit-preparation.md)
- [SOC 2 Type 2 controls engineering](soc2-type2-controls-engineering.md)
- [SOC 2 Type 2 controls mapping](soc2-type2-controls-mapping.md)
- [SOC 2 availability monitoring with Workers and D1](soc2-availability-monitoring-workers-d1.md)

## Sources

- AICPA 2017 Trust Services Criteria (with revised points of focus 2022): https://www.aicpa-cima.com/resources/download/2017-trust-services-criteria-with-revised-points-of-focus-2022
- AICPA Trust Services Criteria resource page: https://www.aicpa-cima.com/resources/article/2017-trust-services-criteria-with-revised-points-of-focus-2022
- AICPA SOC 2 audit and assurance topic: https://www.aicpa-cima.com/topic/audit-assurance/audit-and-assurance-greater-than-soc-2/
- AICPA SOC suite of services: https://www.aicpa-cima.com/resources/landing/system-and-organization-controls-soc-suite-of-services
- Cloudflare D1 SQL statements: https://developers.cloudflare.com/d1/sql-api/sql-statements/
- Cloudflare D1 platform limits: https://developers.cloudflare.com/d1/platform/limits/
- Cloudflare Workers Cron Triggers: https://developers.cloudflare.com/workers/configuration/cron-triggers/
