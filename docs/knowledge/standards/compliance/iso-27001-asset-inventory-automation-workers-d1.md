# ISO 27001 Asset Inventory Automation with Cloudflare Workers and D1

Date: 2026-08-23 / Author: example.com / Status: production

## Status correction

Corrected on 2026-12-26 against ISO/IEC 27001:2022 Annex A control 5.9 and related controls, ISO/IEC 27002:2022, and Cloudflare Workers, Cron Triggers, API rate limits, Workers list, D1 list, R2 bucket list, KV namespace list, KV and D1 SQL documentation.

Earlier revisions stated that a compliant asset register must capture a fixed list of fields including environment and processing purpose and must use Public / Internal / Confidential / Restricted labels, and that ISO 27001 Annex A 5.9 requires the processing purpose. ISO/IEC 27001:2022 control 5.9 requires that an inventory of information and other associated assets, including owners, be developed and maintained; it does not prescribe a tool, a fixed schema, a four-level label set, an environment field or a processing-purpose field. Classification is governed by control 5.12 (information shall be classified according to information security needs based on confidentiality, integrity, availability and relevant interested party requirements), labelling by 5.13, acceptable use by 5.10, and return of assets by 5.11; 8.8 is titled Management of technical vulnerabilities rather than Vulnerability management. The old schema had no uniqueness or status constraints, mixed ISO text timestamps with SQLite datetime comparisons, declared an unused KV binding and an undefined `ALERT_WEBHOOK`, lacked pagination and rate-limit handling for the Cloudflare API, ignored HTTP error responses and API success flags, exposed owner update and CSV export endpoints without authentication, kept no ownership or lifecycle history, stored CSV export without a digest, and auto-retired assets based solely on a 48-hour absence. The rewritten card states the 5.9 requirement accurately, separates local inventory design choices from ISO requirements, limits automated discovery to Cloudflare account resources with a review workflow for non-Cloudflare assets, adds paginated API discovery with 429 and response checks, stores prior ownership and lifecycle changes with append-only history, flags missing owners, classifications and unobserved assets as review findings, and logs authorized exports with SHA-256 digests.

- **Control 5.9:** inventory of information and other associated assets, including owners, shall be developed and maintained. Owners are the explicit 5.9 attribute; classification, labelling, purpose and environment are local design choices aligned with 5.12 and 5.13 where applicable.
- **Scope:** Cloudflare discovery covers Workers, D1 databases, R2 buckets and KV namespaces in one account; information assets such as documents, datasets, endpoints, SaaS systems and people-related assets require other discovery sources and manual registration, and all assets in the ISMS scope must be inventoried.
- **Reliable discovery:** each run records status, pages, counts and error text; API calls are paginated according to the endpoint (page-based for Workers, D1 and KV; cursor-based for R2), check HTTP status and the API success flag, respect `retry-after` on HTTP 429, and only mark unobserved active assets as `MISSING` after a fully successful run.
- **Evidence integrity:** ownership, classification and purpose changes and explicit lifecycle status changes are written to an append-only history table with actor and reason; authorized exports record row count, filter summary and SHA-256 digest of the exact CSV bytes.

## Symptom / Use-case

An organization pursuing ISO/IEC 27001:2022 certification maintains its asset register in a spreadsheet. Workers are deployed, D1 databases are created and R2 buckets appear without updating the register, and the internal audit finds that owners are missing for active resources, some retired resources still exist, and there is no history of who changed an owner or classification. You need an automated Cloudflare resource discovery workflow that feeds a D1 authoritative register, flags gaps for review, preserves an audit trail of ownership and status changes, and produces a verifiable export for the internal auditor.

## Context

ISO/IEC 27001:2022 Annex A Table A.1 states control 5.9 as follows:

> An inventory of information and other associated assets, including owners, shall be developed and maintained.

The standard does not prescribe a specific inventory format, database, discovery tool or complete attribute list. Related Annex A controls provide context:

- **5.10 Acceptable use of information and other associated assets:** rules for acceptable use and procedures for handling information and other associated assets shall be identified, documented and implemented.
- **5.11 Return of assets:** personnel and other interested parties as appropriate shall return all the organization's assets in their possession upon change or termination of their employment, contract or agreement.
- **5.12 Classification of information:** information shall be classified according to the information security needs of the organization based on confidentiality, integrity, availability and relevant interested party requirements.
- **5.13 Labelling of information:** an appropriate set of procedures for information labelling shall be developed and implemented in accordance with the information classification scheme adopted by the organization.
- **8.8 Management of technical vulnerabilities:** information about technical vulnerabilities of information systems in use shall be obtained, the organization's exposure to such vulnerabilities shall be evaluated and appropriate measures shall be taken.

An inventory entry should identify the asset and its owner; common additional attributes such as classification, purpose, account, environment, location and lifecycle status are local design choices. An organization can set a local classification scheme (for example Public, Internal, Confidential, Restricted) and local status rules, but those labels are not dictated by 5.9. The ISMS scope under Clause 4.3 determines which assets are included; inventory records are part of the documented information controlled under Clause 7.5, and owners are required by 5.9. Automated Cloudflare discovery covers only Cloudflare resources in an account; it does not discover information assets stored in SaaS tools, endpoint devices, physical media, people or third-party services unless additional sources are built. The register should therefore be treated as one source feeding a broader asset inventory.

Cloudflare API rate limits apply globally: 1,200 requests per five minute period per user across dashboard, API key and API token use; calls per IP are limited to 200 per second; exceeding the limit blocks API calls for the next five minutes with HTTP 429 and a `retry-after` header. List endpoints differ in pagination: `GET /accounts/{account_id}/workers/workers` uses `page` and `per_page` with maximum 100 per page; `GET /accounts/{account_id}/d1/database` uses `page` and `per_page` with minimum 10, maximum 10,000 and default 1,000; `GET /accounts/{account_id}/storage/kv/namespaces` uses `page` and `per_page` with maximum 1,000; and `GET /accounts/{account_id}/r2/buckets` is cursor-based, returns buckets under `result.buckets`, and returns `result_info.cursor` for the next page. All endpoints return a `success` boolean and an errors array. Workers Cron Triggers run on UTC; trigger changes propagate in up to 15 minutes and missed invocations are not replayed. D1 is the authoritative store; Workers KV is eventually consistent with changes visible in other locations after up to 60 seconds or more and is not suitable for atomic operations or as audit evidence.

## 1. Schema — Discovery Runs, Assets, History, Findings and Exports

```sql
-- migrations/0012_asset_inventory.sql
CREATE TABLE IF NOT EXISTS discovery_runs (
  id               TEXT PRIMARY KEY,
  trigger_name     TEXT NOT NULL CHECK (length(trim(trigger_name)) > 0),
  scheduled_at     INTEGER NOT NULL,
  started_at       INTEGER NOT NULL,
  completed_at     INTEGER,
  status           TEXT NOT NULL CHECK (status IN ('RUNNING','COMPLETED','FAILED')),
  pages_fetched    INTEGER NOT NULL DEFAULT 0 CHECK (pages_fetched >= 0),
  discovered_count INTEGER NOT NULL DEFAULT 0 CHECK (discovered_count >= 0),
  missing_count    INTEGER NOT NULL DEFAULT 0 CHECK (missing_count >= 0),
  error_text       TEXT,
  CHECK ((status = 'RUNNING' AND completed_at IS NULL)
      OR (status IN ('COMPLETED','FAILED') AND completed_at IS NOT NULL)),
  CHECK (completed_at IS NULL OR completed_at >= started_at),
  CHECK ((status = 'FAILED' AND error_text IS NOT NULL AND length(trim(error_text)) > 0)
      OR status != 'FAILED'),
  UNIQUE (trigger_name, scheduled_at)
);

CREATE TABLE IF NOT EXISTS assets (
  id                    TEXT PRIMARY KEY,
  account_id            TEXT NOT NULL CHECK (length(trim(account_id)) > 0),
  resource_id           TEXT NOT NULL CHECK (length(trim(resource_id)) > 0),
  asset_type            TEXT NOT NULL CHECK (asset_type IN ('WORKER','D1','R2','KV_NAMESPACE')),
  name                  TEXT NOT NULL CHECK (length(trim(name)) > 0),
  owner_ref             TEXT,
  classification        TEXT,
  purpose               TEXT,
  status                TEXT NOT NULL CHECK (status IN ('ACTIVE','MISSING','RETIRED')),
  first_seen_at         INTEGER NOT NULL,
  last_seen_at          INTEGER NOT NULL,
  retired_at            INTEGER,
  last_discovery_run_id TEXT REFERENCES discovery_runs(id),
  metadata_json         TEXT NOT NULL DEFAULT '{}',
  CHECK (last_seen_at >= first_seen_at),
  CHECK ((status = 'RETIRED' AND retired_at IS NOT NULL)
      OR (status != 'RETIRED' AND retired_at IS NULL)),
  CHECK (owner_ref IS NULL OR length(trim(owner_ref)) > 0),
  CHECK (classification IS NULL OR length(trim(classification)) > 0),
  CHECK (purpose IS NULL OR length(trim(purpose)) > 0),
  UNIQUE (account_id, asset_type, resource_id)
);

CREATE TABLE IF NOT EXISTS asset_history (
  id                       INTEGER PRIMARY KEY AUTOINCREMENT,
  asset_id                 TEXT NOT NULL REFERENCES assets(id),
  changed_at               INTEGER NOT NULL,
  changed_by               TEXT NOT NULL CHECK (length(trim(changed_by)) > 0),
  change_kind              TEXT NOT NULL CHECK (change_kind IN ('ATTRIBUTES','STATUS')),
  previous_owner           TEXT,
  new_owner                TEXT,
  previous_classification  TEXT,
  new_classification       TEXT,
  previous_purpose         TEXT,
  new_purpose              TEXT,
  previous_status          TEXT,
  new_status               TEXT,
  reason                   TEXT NOT NULL CHECK (length(trim(reason)) > 0),
  CHECK (change_kind = 'ATTRIBUTES' OR previous_status IS NOT NULL OR new_status IS NOT NULL)
);

CREATE TRIGGER IF NOT EXISTS trg_asset_history_no_update
BEFORE UPDATE ON asset_history
BEGIN
  SELECT RAISE(ABORT, 'asset_history is append-only');
END;

CREATE TRIGGER IF NOT EXISTS trg_asset_history_no_delete
BEFORE DELETE ON asset_history
BEGIN
  SELECT RAISE(ABORT, 'asset_history is append-only');
END;

CREATE TABLE IF NOT EXISTS asset_review_findings (
  id           TEXT PRIMARY KEY,
  asset_id     TEXT NOT NULL REFERENCES assets(id),
  finding_type TEXT NOT NULL CHECK (finding_type IN ('UNOWNED','UNCLASSIFIED','MISSING','RETIRED_STILL_DISCOVERED')),
  opened_at    INTEGER NOT NULL,
  status       TEXT NOT NULL CHECK (status IN ('OPEN','RESOLVED')),
  resolved_at  INTEGER,
  resolved_by  TEXT,
  resolution   TEXT,
  CHECK ((status = 'OPEN' AND resolved_at IS NULL AND resolved_by IS NULL AND resolution IS NULL)
      OR (status = 'RESOLVED' AND resolved_at IS NOT NULL AND resolved_by IS NOT NULL
          AND length(trim(resolved_by)) > 0 AND resolution IS NOT NULL
          AND length(trim(resolution)) > 0 AND resolved_at >= opened_at))
);

CREATE UNIQUE INDEX IF NOT EXISTS idx_asset_finding_open
  ON asset_review_findings(asset_id, finding_type)
  WHERE status = 'OPEN';

CREATE TABLE IF NOT EXISTS asset_exports (
  id             TEXT PRIMARY KEY,
  exported_at    INTEGER NOT NULL,
  exported_by    TEXT NOT NULL CHECK (length(trim(exported_by)) > 0),
  authorized_role TEXT NOT NULL CHECK (authorized_role IN ('AUDITOR','ISMS_ADMIN')),
  row_count      INTEGER NOT NULL CHECK (row_count >= 0),
  sha256         TEXT NOT NULL CHECK (length(sha256) = 64 AND sha256 NOT GLOB '*[^0-9a-f]*'),
  filter_summary TEXT NOT NULL CHECK (length(trim(filter_summary)) > 0)
);

CREATE TRIGGER IF NOT EXISTS trg_asset_exports_no_update
BEFORE UPDATE ON asset_exports
BEGIN
  SELECT RAISE(ABORT, 'asset_exports is append-only');
END;

CREATE TRIGGER IF NOT EXISTS trg_asset_exports_no_delete
BEFORE DELETE ON asset_exports
BEGIN
  SELECT RAISE(ABORT, 'asset_exports is append-only');
END;

CREATE INDEX IF NOT EXISTS idx_assets_status_type ON assets(status, asset_type);
CREATE INDEX IF NOT EXISTS idx_assets_last_discovery ON assets(last_discovery_run_id);
CREATE INDEX IF NOT EXISTS idx_asset_history_asset ON asset_history(asset_id, changed_at);
CREATE INDEX IF NOT EXISTS idx_discovery_runs_scheduled ON discovery_runs(scheduled_at);
```

`assets` uniqueness is `(account_id, asset_type, resource_id)` and the primary key is a stable composite identifier, so resources from different accounts cannot collide even if a service name repeats. `asset_history` and `asset_exports` are append-only. A single open finding per asset and finding type is enforced by a partial unique index, preserving resolved findings as audit history. Status `MISSING` is derived from successful discovery runs, while `RETIRED` is an explicit reviewed state with `retired_at`.

## 2. TypeScript — Paginated Discovery, Ownership Assignment, Lifecycle and Authorized Export

The discovery worker fetches all pages for each configured Cloudflare resource type before writing any asset rows, so a rate limit or API error fails the run without falsely marking unseen assets as missing. Each endpoint uses its documented pagination mode: page-based for Workers, D1 and KV namespaces; cursor-based with `result.buckets` for R2. The scheduled handler awaits discovery and never passes required evidence work to `ctx.waitUntil()`. The API token is read from the Worker secret binding and never stored in D1; the code parses only error codes from API error responses and never logs the token.

```typescript
export {};

const MAX_PAGES = 200;
const API_BATCH_SIZE = 100;

interface DbResult<T> {
  results: T[];
  success: boolean;
  meta: { changes: number };
}

interface PreparedStatement {
  bind(...values: unknown[]): PreparedStatement;
  first<T = Record<string, unknown>>(): Promise<T | null>;
  all<T = Record<string, unknown>(): Promise<{ results: T[] }>;
  run<T = Record<string, unknown>(): Promise<DbResult<T>>;
}

interface Database {
  prepare(sql: string): PreparedStatement;
  batch<T = Record<string, unknown>>(statements: PreparedStatement[]): Promise<DbResult<T>[]>;
}

interface Env {
  ASSET_DB: Database;
  CF_API_TOKEN: string;
  CF_ACCOUNT_ID: string;
}

interface ApiEnvelope<T> {
  success: boolean;
  errors?: { code: number; message: string }[];
  result?: T;
  result_info?: {
    page?: number;
    per_page?: number;
    total_pages?: number;
    cursor?: string;
  };
}

interface WorkerResource {
  id: string;
  name: string;
  created_on?: string;
  updated_on?: string;
  deployed_on?: string;
}

interface D1Resource {
  uuid: string;
  name: string;
  created_at?: string;
  version?: string;
  num_tables?: number;
  jurisdiction?: string;
}

interface R2BucketResource {
  name: string;
  creation_date?: string;
  location?: string;
  jurisdiction?: string;
  storage_class?: string;
}

interface KvNamespaceResource {
  id: string;
  title: string;
}

interface DiscoveredAsset {
  id: string;
  accountId: string;
  resourceId: string;
  assetType: 'WORKER' | 'D1' | 'R2' | 'KV_NAMESPACE';
  name: string;
  metadata: Record<string, unknown>;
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

function sleep(ms: number): Promise<void> {
  return new Promise((resolve) => setTimeout(resolve, ms));
}

function assetId(accountId: string, assetType: string, resourceId: string): string {
  return `${accountId}:${assetType}:${resourceId}`;
}

async function sha256Hex(content: string): Promise<string> {
  const bytes = new TextEncoder().encode(content);
  const hash = await crypto.subtle.digest('SHA-256', bytes);
  return Array.from(new Uint8Array(hash), (byte) =>
    byte.toString(16).padStart(2, '0'),
  ).join('');
}

async function cfGet<T>(
  env: Env,
  path: string,
  params: Record<string, string>,
  attempt = 0,
): Promise<ApiEnvelope<T>> {
  const url = new URL(
    `https://api.cloudflare.com/client/v4/accounts/${encodeURIComponent(env.CF_ACCOUNT_ID)}/${path}`,
  );
  for (const [key, value] of Object.entries(params)) {
    url.searchParams.set(key, value);
  }
  const response = await fetch(url.toString(), {
    method: 'GET',
    headers: {
      Authorization: `Bearer ${env.CF_API_TOKEN}`,
      Accept: 'application/json',
    },
  });

  if (response.status === 429) {
    const retryAfter = Number(response.headers.get('retry-after') ?? '0');
    if (attempt < 2 && Number.isFinite(retryAfter) && retryAfter > 0 && retryAfter <= 30) {
      await sleep(retryAfter * 1000);
      return cfGet<T>(env, path, params, attempt + 1);
    }
    const seconds = Number.isFinite(retryAfter) ? retryAfter : 'unknown';
    throw new Error(`Cloudflare API rate limited on ${path}; retry-after=${seconds}s`);
  }

  if (!response.ok) {
    throw new Error(`Cloudflare API HTTP ${response.status} on ${path}`);
  }

  const envelope = await response.json() as ApiEnvelope<T>;
  if (!envelope.success) {
    const codes = (envelope.errors ?? []).map((error) => error.code).join(',');
    throw new Error(`Cloudflare API reported failure on ${path}; codes=${codes}`);
  }
  return envelope;
}

async function listPageBased<T>(
  env: Env,
  path: string,
  perPage: number,
): Promise<{ items: T[]; pages: number }> {
  const items: T[] = [];
  let page = 1;
  let totalPages = 1;
  let pages = 0;

  do {
    if (pages >= MAX_PAGES) {
      throw new Error(`pagination limit exceeded for ${path}`);
    }
    const envelope = await cfGet<T[]>(env, path, {
      page: String(page),
      per_page: String(perPage),
    });
    if (!Array.isArray(envelope.result)) {
      throw new Error(`unexpected result shape for ${path}`);
    }
    items.push(...envelope.result);
    totalPages = envelope.result_info?.total_pages ?? 1;
    pages += 1;
    page += 1;
  } while (page <= totalPages);

  return { items, pages };
}

async function listR2Buckets(
  env: Env,
): Promise<{ items: R2BucketResource[]; pages: number }> {
  const items: R2BucketResource[] = [];
  let cursor: string | undefined;
  let pages = 0;

  do {
    if (pages >= MAX_PAGES) {
      throw new Error('pagination limit exceeded for r2/buckets');
    }
    const params: Record<string, string> = {};
    if (cursor) {
      params.cursor = cursor;
    }
    const envelope = await cfGet<{ buckets?: R2BucketResource[] }>(
      env,
      'r2/buckets',
      params,
    );
    const buckets = envelope.result?.buckets ?? [];
    items.push(...buckets);
    cursor = envelope.result_info?.cursor;
    pages += 1;
  } while (cursor);

  return { items, pages };
}

function chunk<T>(items: T[], size: number): T[][] {
  const chunks: T[][] = [];
  for (let index = 0; index < items.length; index += size) {
    chunks.push(items.slice(index, index + size));
  }
  return chunks;
}

async function startDiscoveryRun(
  env: Env,
  triggerName: string,
  scheduledAt: number,
): Promise<{ runId: string; skipped: boolean }> {
  const startedAt = epochSeconds();
  const candidateId = crypto.randomUUID();
  const inserted = await env.ASSET_DB.prepare(
    `INSERT INTO discovery_runs (id, trigger_name, scheduled_at, started_at, status)
     VALUES (?, ?, ?, ?, 'RUNNING')
     ON CONFLICT(trigger_name, scheduled_at) DO NOTHING
     RETURNING id`,
  ).bind(candidateId, triggerName, scheduledAt, startedAt).run<{ id: string }>();

  if (inserted.results.length === 1) {
    return { runId: inserted.results[0].id, skipped: false };
  }
  const existing = await env.ASSET_DB.prepare(
    `SELECT id FROM discovery_runs WHERE trigger_name = ? AND scheduled_at = ?`,
  ).bind(triggerName, scheduledAt).first<{ id: string }>();
  if (!existing) {
    throw new Error('discovery run could not be created');
  }
  return { runId: existing.id, skipped: true };
}

async function collectCloudflareAssets(
  env: Env,
): Promise<{ assets: DiscoveredAsset[]; pages: number }> {
  const accountId = requireText(env.CF_ACCOUNT_ID, 'CF_ACCOUNT_ID');
  const workers = await listPageBased<WorkerResource>(env, 'workers/workers', 100);
  const databases = await listPageBased<D1Resource>(env, 'd1/database', 100);
  const kvNamespaces = await listPageBased<KvNamespaceResource>(
    env,
    'storage/kv/namespaces',
    100,
  );
  const buckets = await listR2Buckets(env);

  const assets: DiscoveredAsset[] = [];

  for (const worker of workers.items) {
    assets.push({
      id: assetId(accountId, 'WORKER', worker.id),
      accountId,
      resourceId: worker.id,
      assetType: 'WORKER',
      name: worker.name,
      metadata: {
        created_on: worker.created_on ?? null,
        updated_on: worker.updated_on ?? null,
        deployed_on: worker.deployed_on ?? null,
      },
    });
  }

  for (const database of databases.items) {
    assets.push({
      id: assetId(accountId, 'D1', database.uuid),
      accountId,
      resourceId: database.uuid,
      assetType: 'D1',
      name: database.name,
      metadata: {
        created_at: database.created_at ?? null,
        version: database.version ?? null,
        num_tables: database.num_tables ?? null,
        jurisdiction: database.jurisdiction ?? null,
      },
    });
  }

  for (const bucket of buckets.items) {
    assets.push({
      id: assetId(accountId, 'R2', bucket.name),
      accountId,
      resourceId: bucket.name,
      assetType: 'R2',
      name: bucket.name,
      metadata: {
        creation_date: bucket.creation_date ?? null,
        location: bucket.location ?? null,
        jurisdiction: bucket.jurisdiction ?? null,
        storage_class: bucket.storage_class ?? null,
      },
    });
  }

  for (const namespace of kvNamespaces.items) {
    assets.push({
      id: assetId(accountId, 'KV_NAMESPACE', namespace.id),
      accountId,
      resourceId: namespace.id,
      assetType: 'KV_NAMESPACE',
      name: namespace.title,
      metadata: { namespace_id: namespace.id },
    });
  }

  return {
    assets,
    pages: workers.pages + databases.pages + buckets.pages + kvNamespaces.pages,
  };
}

async function syncReviewFindings(env: Env, now: number): Promise<void> {
  const gaps = await env.ASSET_DB.prepare(
    `SELECT id, status, owner_ref, classification
     FROM assets
     WHERE status IN ('ACTIVE','MISSING','RETIRED')`,
  ).all<{
    id: string;
    status: string;
    owner_ref: string | null;
    classification: string | null;
  }>();

  for (const asset of gaps.results) {
    const findings: string[] = [];
    if (asset.status !== 'RETIRED' && asset.owner_ref === null) {
      findings.push('UNOWNED');
    }
    if (asset.status !== 'RETIRED' && asset.classification === null) {
      findings.push('UNCLASSIFIED');
    }
    if (asset.status === 'MISSING') {
      findings.push('MISSING');
    }
    for (const findingType of findings) {
      await env.ASSET_DB.prepare(
        `INSERT OR IGNORE INTO asset_review_findings
           (id, asset_id, finding_type, opened_at, status)
         VALUES (?, ?, ?, ?, 'OPEN')`,
      ).bind(crypto.randomUUID(), asset.id, findingType, now).run();
    }
  }
}

async function syncRetiredStillDiscovered(
  env: Env,
  runId: string,
  now: number,
): Promise<void> {
  const retired = await env.ASSET_DB.prepare(
    `SELECT id FROM assets
     WHERE status = 'RETIRED' AND last_discovery_run_id = ?`,
  ).bind(runId).all<{ id: string }>();

  for (const asset of retired.results) {
    await env.ASSET_DB.prepare(
      `INSERT OR IGNORE INTO asset_review_findings
         (id, asset_id, finding_type, opened_at, status)
       VALUES (?, ?, 'RETIRED_STILL_DISCOVERED', ?, 'OPEN')`,
    ).bind(crypto.randomUUID(), asset.id, now).run();
  }
}

export async function runDiscovery(
  env: Env,
  triggerName = 'cron',
  scheduledAt: number = epochSeconds(),
): Promise<{ runId: string; skipped: boolean; discovered: number; missing: number }> {
  const run = await startDiscoveryRun(env, requireText(triggerName, 'triggerName'), scheduledAt);
  if (run.skipped) {
    return { runId: run.runId, skipped: true, discovered: 0, missing: 0 };
  }

  const startedAt = epochSeconds();
  try {
    const collected = await collectCloudflareAssets(env);
    const unique = new Map<string, DiscoveredAsset>();
    for (const asset of collected.assets) {
      unique.set(asset.id, asset);
    }
    const assets = Array.from(unique.values());

    for (const batch of chunk(assets, API_BATCH_SIZE)) {
      const statements = batch.map((asset) =>
        env.ASSET_DB.prepare(
          `INSERT INTO assets
             (id, account_id, resource_id, asset_type, name, status,
              first_seen_at, last_seen_at, last_discovery_run_id, metadata_json)
           VALUES (?, ?, ?, ?, ?, 'ACTIVE', ?, ?, ?, ?)
           ON CONFLICT(id) DO UPDATE SET
             name = excluded.name,
             last_seen_at = excluded.last_seen_at,
             last_discovery_run_id = excluded.last_discovery_run_id,
             metadata_json = excluded.metadata_json`,
        ).bind(
          asset.id,
          asset.accountId,
          asset.resourceId,
          asset.assetType,
          requireText(asset.name, 'asset.name'),
          startedAt,
          startedAt,
          run.runId,
          JSON.stringify(asset.metadata),
        ),
      );
      await env.ASSET_DB.batch(statements);
    }

    const missingResult = await env.ASSET_DB.prepare(
      `UPDATE assets
       SET status = 'MISSING'
       WHERE status = 'ACTIVE'
         AND (last_discovery_run_id IS NULL OR last_discovery_run_id != ?)
       RETURNING id`,
    ).bind(run.runId).run<{ id: string }>();

    const missing = missingResult.results.length;
    const completedAt = epochSeconds();
    await syncRetiredStillDiscovered(env, run.runId, completedAt);
    await syncReviewFindings(env, completedAt);

    await env.ASSET_DB.prepare(
      `UPDATE discovery_runs
       SET status = 'COMPLETED', completed_at = ?, pages_fetched = ?,
           discovered_count = ?, missing_count = ?, error_text = NULL
       WHERE id = ? AND status = 'RUNNING'`,
    ).bind(completedAt, collected.pages, assets.length, missing, run.runId).run();

    return { runId: run.runId, skipped: false, discovered: assets.length, missing };
  } catch (error) {
    const message = error instanceof Error ? error.message : String(error);
    await env.ASSET_DB.prepare(
      `UPDATE discovery_runs
       SET status = 'FAILED', completed_at = ?, error_text = ?
       WHERE id = ? AND status = 'RUNNING'`,
    ).bind(epochSeconds(), message.slice(0, 500), run.runId).run();
    throw error;
  }
}

export async function assignAssetOwnership(
  env: Env,
  input: {
    assetId: string;
    ownerRef: string;
    classification: string;
    purpose?: string | null;
    actor: string;
    reason: string;
    changedAt?: number;
  },
): Promise<void> {
  const ownerRef = requireText(input.ownerRef, 'ownerRef');
  const classification = requireText(input.classification, 'classification');
  const purpose = input.purpose === null || input.purpose === undefined
    ? null
    : requireText(input.purpose, 'purpose');
  const actor = requireText(input.actor, 'actor');
  const reason = requireText(input.reason, 'reason');
  const changedAt = input.changedAt ?? epochSeconds();

  const asset = await env.ASSET_DB.prepare(
    `SELECT id, owner_ref, classification, purpose FROM assets WHERE id = ?`,
  ).bind(input.assetId).first<{
    id: string;
    owner_ref: string | null;
    classification: string | null;
    purpose: string | null;
  }>();
  if (!asset) {
    throw new Error('asset not found');
  }

  const results = await env.ASSET_DB.batch<{ id: string }>([
    env.ASSET_DB.prepare(
      `INSERT INTO asset_history
         (asset_id, changed_at, changed_by, change_kind,
          previous_owner, new_owner, previous_classification, new_classification,
          previous_purpose, new_purpose, reason)
       VALUES (?, ?, ?, 'ATTRIBUTES', ?, ?, ?, ?, ?, ?, ?)`,
    ).bind(
      asset.id,
      changedAt,
      actor,
      asset.owner_ref,
      ownerRef,
      asset.classification,
      classification,
      asset.purpose,
      purpose,
      reason,
    ),
    env.ASSET_DB.prepare(
      `UPDATE assets
       SET owner_ref = ?, classification = ?, purpose = ?
       WHERE id = ?
       RETURNING id`,
    ).bind(ownerRef, classification, purpose, asset.id),
  ]);

  if (results[1].meta.changes !== 1) {
    throw new Error('asset changed concurrently');
  }
}

export async function setAssetStatus(
  env: Env,
  input: {
    assetId: string;
    status: 'ACTIVE' | 'MISSING' | 'RETIRED';
    actor: string;
    reason: string;
    changedAt?: number;
  },
): Promise<void> {
  const actor = requireText(input.actor, 'actor');
  const reason = requireText(input.reason, 'reason');
  const changedAt = input.changedAt ?? epochSeconds();
  const asset = await env.ASSET_DB.prepare(
    `SELECT id, status FROM assets WHERE id = ?`,
  ).bind(input.assetId).first<{ id: string; status: string }>();
  if (!asset) {
    throw new Error('asset not found');
  }
  if (asset.status === input.status) {
    throw new Error('asset is already in that status');
  }
  const retiredAt = input.status === 'RETIRED' ? changedAt : null;
  const results = await env.ASSET_DB.batch<{ id: string }>([
    env.ASSET_DB.prepare(
      `INSERT INTO asset_history
         (asset_id, changed_at, changed_by, change_kind,
          previous_status, new_status, reason)
       VALUES (?, ?, ?, 'STATUS', ?, ?, ?)`,
    ).bind(asset.id, changedAt, actor, asset.status, input.status, reason),
    env.ASSET_DB.prepare(
      `UPDATE assets
       SET status = ?, retired_at = ?
       WHERE id = ?
       RETURNING id`,
    ).bind(input.status, retiredAt, asset.id),
  ]);
  if (results[1].meta.changes !== 1) {
    throw new Error('asset changed concurrently');
  }
}

export async function resolveReviewFinding(
  env: Env,
  input: {
    findingId: string;
    resolvedBy: string;
    resolution: string;
    resolvedAt?: number;
  },
): Promise<void> {
  const resolvedAt = input.resolvedAt ?? epochSeconds();
  const result = await env.ASSET_DB.prepare(
    `UPDATE asset_review_findings
     SET status = 'RESOLVED', resolved_at = ?, resolved_by = ?, resolution = ?
     WHERE id = ? AND status = 'OPEN'
     RETURNING id`,
  ).bind(
    resolvedAt,
    requireText(input.resolvedBy, 'resolvedBy'),
    requireText(input.resolution, 'resolution'),
    input.findingId,
  ).run<{ id: string }>();
  if (result.meta.changes !== 1) {
    throw new Error('finding not found or already resolved');
  }
}

function csvCell(value: string | number | null): string {
  const raw = value === null ? '' : String(value);
  const safe = /^[=+\-@]/.test(raw) ? `'${raw}` : raw;
  return `"${safe.replace(/"/g, '""')}"`;
}

export async function exportAssetRegister(
  env: Env,
  input: {
    exportedBy: string;
    role: 'AUDITOR' | 'ISMS_ADMIN';
    statusFilter?: 'ACTIVE' | 'MISSING' | 'RETIRED';
  },
): Promise<{ csv: string; sha256: string; rowCount: number }> {
  const exportedBy = requireText(input.exportedBy, 'exportedBy');
  if (input.role !== 'AUDITOR' && input.role !== 'ISMS_ADMIN') {
    throw new Error('role is not authorized to export the asset register');
  }
  const statusFilter = input.statusFilter ?? null;

  const rows = await env.ASSET_DB.prepare(
    `SELECT id, account_id, resource_id, asset_type, name, owner_ref,
            classification, purpose, status, first_seen_at, last_seen_at, retired_at
     FROM assets
     WHERE (? IS NULL OR status = ?)
     ORDER BY asset_type, account_id, name`,
  ).bind(statusFilter, statusFilter).all<{
    id: string;
    account_id: string;
    resource_id: string;
    asset_type: string;
    name: string;
    owner_ref: string | null;
    classification: string | null;
    purpose: string | null;
    status: string;
    first_seen_at: number;
    last_seen_at: number;
    retired_at: number | null;
  }>();

  const header = [
    'asset_id',
    'account_id',
    'resource_id',
    'asset_type',
    'name',
    'owner_ref',
    'classification',
    'purpose',
    'status',
    'first_seen_at',
    'last_seen_at',
    'retired_at',
  ];
  const lines = [header.join(',')];
  for (const row of rows.results) {
    lines.push([
      csvCell(row.id),
      csvCell(row.account_id),
      csvCell(row.resource_id),
      csvCell(row.asset_type),
      csvCell(row.name),
      csvCell(row.owner_ref),
      csvCell(row.classification),
      csvCell(row.purpose),
      csvCell(row.status),
      csvCell(row.first_seen_at),
      csvCell(row.last_seen_at),
      csvCell(row.retired_at),
    ].join(','));
  }
  const csv = `${lines.join('\n')}\n`;
  const digest = await sha256Hex(csv);
  const exportId = crypto.randomUUID();
  const filterSummary = statusFilter ? `status=${statusFilter}` : 'status=all';

  await env.ASSET_DB.prepare(
    `INSERT INTO asset_exports
       (id, exported_at, exported_by, authorized_role, row_count, sha256, filter_summary)
     VALUES (?, ?, ?, ?, ?, ?, ?)`,
  ).bind(
    exportId,
    epochSeconds(),
    exportedBy,
    input.role,
    rows.results.length,
    digest,
    filterSummary,
  ).run();

  return { csv, sha256: digest, rowCount: rows.results.length };
}

export default {
  async scheduled(
    controller: { scheduledTime: number },
    env: Env,
    _ctx: unknown,
  ): Promise<void> {
    await runDiscovery(env, 'cron', Math.floor(controller.scheduledTime / 1000));
  },
};
```

The scheduled handler awaits `runDiscovery` and does not use `ctx.waitUntil()`. A run that already exists for the same trigger name and scheduled timestamp is skipped, and a failed run is marked `FAILED` with a truncated error message; the next scheduled run or a manual run with a distinct trigger name and timestamp reconciles. The `INSERT ... ON CONFLICT(id) DO UPDATE` clause intentionally omits `first_seen_at` so the original discovery time is preserved, and status is not overwritten by discovery for an existing retired asset; instead `syncRetiredStillDiscovered` opens a review finding when a retired asset is seen in a completed run. API calls store only selected metadata fields and error codes; the API token is read from the secret binding and never written to D1 or returned in responses. The ownership, lifecycle and export helpers do not implement authentication themselves; they assume the caller has already authenticated the actor and enforced the declared role at the Worker HTTP boundary, and the export helper rejects any role other than `AUDITOR` or `ISMS_ADMIN` as defense in depth.

## 3. Verification

```sql
SELECT id, account_id, asset_type, name, status, owner_ref, classification, last_seen_at
FROM assets
WHERE status IN ('ACTIVE','MISSING')
  AND (
    owner_ref IS NULL OR length(trim(owner_ref)) = 0
    OR classification IS NULL OR length(trim(classification)) = 0
  )
ORDER BY asset_type, name;
```

```sql
WITH latest AS (
  SELECT id, completed_at
  FROM discovery_runs
  WHERE status = 'COMPLETED'
  ORDER BY completed_at DESC
  LIMIT 1
)
SELECT a.id, a.asset_type, a.name, a.status, a.last_seen_at,
       l.id AS latest_run_id, l.completed_at AS latest_completed_at,
       CASE
         WHEN a.status = 'RETIRED' AND l.id IS NOT NULL
              AND a.last_discovery_run_id = l.id THEN 'RETIRED_BUT_DISCOVERED'
         WHEN a.status = 'MISSING' THEN 'MISSING'
         WHEN l.id IS NULL THEN 'NO_COMPLETED_RUN'
         WHEN a.last_discovery_run_id IS NULL OR a.last_discovery_run_id != l.id
           THEN 'NOT_IN_LATEST_RUN'
         ELSE 'OK'
       END AS issue
FROM assets a
LEFT JOIN latest l ON 1 = 1
WHERE (a.status = 'RETIRED' AND l.id IS NOT NULL AND a.last_discovery_run_id = l.id)
   OR (a.status != 'RETIRED'
       AND (a.status = 'MISSING' OR l.id IS NULL
            OR a.last_discovery_run_id IS NULL OR a.last_discovery_run_id != l.id))
ORDER BY issue, a.asset_type, a.name;
```

```sql
SELECT id, trigger_name, scheduled_at, started_at, completed_at, status,
       pages_fetched, discovered_count, missing_count, error_text
FROM discovery_runs
ORDER BY scheduled_at DESC
LIMIT 20;
```

```sql
SELECT a.id, a.asset_type, a.name, a.owner_ref, a.classification, a.purpose,
       (SELECT COUNT(*) FROM asset_history h WHERE h.asset_id = a.id) AS history_rows
FROM assets a
WHERE (a.owner_ref IS NOT NULL OR a.classification IS NOT NULL OR a.purpose IS NOT NULL)
  AND NOT EXISTS (
    SELECT 1 FROM asset_history h WHERE h.asset_id = a.id
  )
ORDER BY a.id;
```

```sql
SELECT f.id, f.asset_id, a.asset_type, a.name, f.finding_type, f.opened_at,
       CAST(strftime('%s','now') AS INTEGER) - f.opened_at AS age_seconds
FROM asset_review_findings f
JOIN assets a ON a.id = f.asset_id
WHERE f.status = 'OPEN'
ORDER BY f.opened_at, f.finding_type;
```

```sql
SELECT a.asset_type, a.status, COUNT(*) AS asset_count,
       SUM(CASE WHEN a.owner_ref IS NULL THEN 1 ELSE 0 END) AS unowned,
       SUM(CASE WHEN a.classification IS NULL THEN 1 ELSE 0 END) AS unclassified,
       (SELECT COUNT(*) FROM asset_exports) AS export_records,
       (SELECT sha256 FROM asset_exports ORDER BY exported_at DESC LIMIT 1) AS latest_export_sha256
FROM assets a
GROUP BY a.asset_type, a.status
ORDER BY a.asset_type, a.status;
```

## Anti-patterns

- Treating the Public / Internal / Confidential / Restricted scheme, an environment field or a processing-purpose field as ISO 27001 5.9 mandates. Control 5.9 requires the inventory of information and other associated assets including owners; classification and labelling follow 5.12 and 5.13 and are defined by the organization.
- Claiming automated Cloudflare discovery satisfies the entire asset inventory requirement. It discovers only Workers, D1 databases, R2 buckets and KV namespaces in the configured account; information assets, endpoints, SaaS subscriptions, third-party services and physical assets need other sources or manual registration.
- Storing the authoritative register in Workers KV or a dashboard cache. KV is eventually consistent and not transactional; D1 is the authoritative evidence store and KV must not be used for ownership or status decisions.
- Marking every asset that was not returned by one API call as retired or deleting rows. A partial failure, pagination miss or rate limit can hide valid assets; only a fully successful run should mark unobserved active assets as `MISSING`, and retirement should be an explicit reviewed action with history.
- Running discovery on every HTTP request or hammering the API from multiple Workers. Schedule discovery on a low-frequency Cron Trigger, respect the global 1,200 requests per five minutes per user limit, handle HTTP 429 with `retry-after`, and bound per-page size and page count.
- Exposing owner assignment or CSV export endpoints without authentication, or accepting arbitrary roles and asset IDs. Authenticate the caller at the Worker boundary, authorize the export role and record who exported which rows with a SHA-256 digest.
- Overwriting the ownership and classification fields without history or mutating `asset_history` rows to correct records. Append-only history with actor, reason and before/after values is what supports an internal audit trail.

## Gotchas

- Control 5.9 requires an inventory of information and other associated assets, including owners, to be developed and maintained; it does not prescribe a tool, an asset schema or classification label names. Document local attributes and classification criteria in the ISMS documentation and align them with Clause 4.3 scope, 5.12 classification, 5.13 labelling and 7.5 documented information.
- Control 8.8 is titled Management of technical vulnerabilities in ISO/IEC 27001:2022; do not cite it as Vulnerability management. Controls 5.10 (Acceptable use), 5.11 (Return of assets), 5.12 (Classification) and 5.13 (Labelling) are related but distinct requirements.
- Cloudflare API rate limits are global across dashboard, API key and API token usage: 1,200 requests per five minutes per user and 200 requests per second per IP; an HTTP 429 blocks API calls for the next five minutes and includes a `retry-after` header with seconds until capacity. Failing fast when the retry delay is long avoids wasting scheduled wall time and hammering the API; the next scheduled run retries.
- Pagination differs by endpoint: Workers list uses `GET /accounts/{account_id}/workers/workers` with `page` and `per_page` up to 100; D1 list uses `GET /accounts/{account_id}/d1/database` with `page` and `per_page` 10 to 10,000 (default 1,000); KV namespaces list uses `GET /accounts/{account_id}/storage/kv/namespaces` with `page` and `per_page` up to 1,000; R2 buckets list uses cursor pagination with `result.buckets` and `result_info.cursor`. Do not assume the old "1,000 scripts per page" behavior for the Workers list endpoint; check the current API reference for each endpoint.
- R2 bucket names are addressed under an account-scoped API path; include `account_id` in the asset key and metadata so a multi-account register cannot collide on a repeated resource name or ID. Do not assert global bucket-name uniqueness without a current official source.
- The `ON CONFLICT(id) DO UPDATE` clause must exclude `first_seen_at`; if included, the original discovery timestamp would be overwritten on every run. The clause also preserves `owner_ref`, `classification` and `purpose` so discovery does not erase human assignments.
- A retired asset that is still returned by discovery is not silently reactivated; the worker opens a `RETIRED_STILL_DISCOVERED` finding and an operator must decide whether to restore it with `setAssetStatus` or correct the decommissioning. Similarly, a `MISSING` asset needs review before retirement.
- `insert or ignore` for review findings depends on the partial unique index on `(asset_id, finding_type) WHERE status = 'OPEN'`; resolved findings are preserved, and reopening a gap inserts a new open row. Close findings with `resolveReviewFinding` after remediation and include the remediation evidence in the resolution text.
- The Worker scheduled handler runs on Cloudflare Cron Triggers in UTC; changes to triggers propagate in up to 15 minutes and missed invocations are not replayed. A nightly schedule is a local operational choice, not an ISO 27001 requirement, and the schedule should be recorded with the inventory control description.
- D1 limits include 100 bound parameters per statement, 100 KB SQL text, 2 MB per row, 30-second query duration, 10,000 queries per Worker invocation on Paid or 1,000 on Free, and 50 MB query results effective 2026-11-04; each asset upsert binds nine values and discovery writes in batches of at most 100 statements. D1 rejects transaction-control statements through bindings; `batch()` runs statements in one transaction and rolls back on constraint failure.
- The API token must have only the read permissions needed for the listed resources and be stored as a Worker secret; it should not be written to D1, CSV exports or logs. The discovery worker stores only selected non-secret metadata fields and error codes, not full API responses.

## Related

- [ISO 27001 Annex A controls](iso-27001-annex-a-controls.md)
- [ISO 27001 ISMS scope definition](iso-27001-isms-scope-definition.md)
- [ISO 27001 risk assessment methodology](iso-27001-risk-assessment-methodology.md)
- [ISO 27001 continuous monitoring automation with Workers and D1](iso-27001-continuous-monitoring-automation-workers-d1.md)
- [ISO 27001 internal audit process](iso-27001-internal-audit-process.md)
- [Workers ISO 27001 access log with D1](workers-iso-27001-access-log-d1.md)

## Sources

- ISO/IEC 27001:2022: https://www.iso.org/standard/27001
- ISO/IEC 27002:2022: https://www.iso.org/standard/27002
- Cloudflare API rate limits: https://developers.cloudflare.com/fundamentals/api/reference/limits/
- Cloudflare API List Workers: https://developers.cloudflare.com/api/workers/methods/list/
- Cloudflare API List D1 Databases: https://developers.cloudflare.com/api/d1/methods/list/
- Cloudflare API List R2 Buckets: https://developers.cloudflare.com/api/r2/buckets/methods/list/
- Cloudflare API List KV Namespaces: https://developers.cloudflare.com/api/kv/namespaces/methods/list/
- Cloudflare Workers Cron Triggers: https://developers.cloudflare.com/workers/configuration/cron-triggers/
- Cloudflare Workers KV how KV works: https://developers.cloudflare.com/kv/concepts/how-kv-works/
- Cloudflare D1 SQL statements: https://developers.cloudflare.com/d1/sql-api/sql-statements/
