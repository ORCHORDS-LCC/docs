# GDPR Pseudonymization vs Anonymization — Technical Controls in Workers + D1

Date: 2026-08-23 / Author: example.com / Status: production

## Status correction

Corrected on 2026-12-26 against Regulation (EU) 2016/679 (GDPR) Articles 4(1), 4(2), 4(5), 5(1)(b)–(c), 5(1)(e), 25(1), 32(1)(a) and 89(1), Recitals 26 and 28, EDPB Guidelines 01/2025 on Pseudonymisation (v1, adopted 16 January 2025), WP29 Opinion 05/2014 on Anonymisation Techniques (WP216), and Cloudflare Workers Web Crypto and D1 documentation.

Earlier revisions described pseudonymisation as a reversible token that qualifies for "reduced-risk treatment under Art. 89 and Recital 28", placed the pseudonym-to-plaintext mapping table in the same D1 database as the analytics rows while its own anti-patterns said physical separation was required, shipped a placeholder `encrypt()` function that returned base64 rather than encryption, logged the first eight characters of deleted tokens in a deletion log, treated a single record-level generalization as anonymisation without any group-size or re-identification assessment, stated that "GDPR Art. 89 exemptions apply only to pseudonymized data", claimed IP addresses are always personal data and that truncating to /24 or /48 makes them anonymous, and cited EDPB Guidelines 01/2022 on the right of access as a source for anonymisation. Corrected positions:

- **Pseudonymisation (§ 4(5))**: pseudonymisation means that personal data can no longer be attributed to a specific data subject without the use of additional information, provided that the additional information is kept separately and is subject to technical and organisational measures ensuring it is not attributed to an identified or identifiable natural person. Pseudonymised data remain personal data; GDPR obligations still apply, and data subject rights must still be fulfilled. Pseudonymisation is a safeguard under Article 25(1), Article 32(1)(a) and, where appropriate, Article 89(1), not a change of legal status.
- **Anonymisation (Recital 26)**: information that does not relate to an identified or identifiable natural person, or personal data rendered anonymous in such a manner that the data subject is not or is no longer identifiable, falls outside the GDPR. The test considers all means reasonably likely to be used, such as singling out, by the controller or another person, taking account of available technology and technological developments. Anonymisation is a contextual, risk-based outcome, not a single transformation or a permanent guarantee; WP29 Opinion 05/2014 identifies singling-out, linkability and inference risks, and EDPB Guidelines 01/2025 emphasise safeguards and the pseudonymisation domain.
- **No placeholder encryption**: a mapping table must not store plaintext or base64-encoded plaintext. Use authenticated encryption such as AES-GCM with a key held in a Workers secret or key service, a fresh random 96-bit IV per encryption, a key version and access controls. `Buffer` is not guaranteed in the Workers runtime; use `Uint8Array`, `btoa`/`atob` helpers and Web Crypto.
- **Isolate the mapping**: the pseudonym-to-plaintext mapping is the re-identification key. Storing it in the same database, with the same query path and credentials as analytics, defeats the separation. GDPR does not prescribe a particular physical topology, but use a separate D1 binding (or a separate secure store) for identity mappings, restrict which Workers can access it, encrypt values, and avoid keeping a mapping at all unless re-identification is genuinely needed for a data subject request, legal hold or contract.
- **Deletion logs must not carry linkable fragments**: logging an eight-character token prefix creates a new stable identifier and can assist linkage across logs. Record deletion runs as counts, cutoff and reason; do not retain token prefixes, ciphertext or plaintext in logs.
- **Record-level generalization is not automatically anonymisation**: replacing an email with an age band, three-character postcode, profession category and purchase band can still single out one person or link to auxiliary data. The earlier `anonymizeRecord` function emitted one record per person and never checked group size. Use aggregation with a policy minimum group size, suppress small cells and complementary cells, avoid releasing record-level outputs, and document a re-identification risk assessment before treating any output as anonymous.
- **Article 89 is not limited to pseudonymised data**: Article 89(1) applies to processing for archiving in the public interest, scientific or historical research or statistical purposes, subject to appropriate safeguards; pseudonymisation is one possible safeguard where the purposes can be fulfilled that way. Anonymised data falls outside the GDPR entirely; pseudonymised data remains in scope.
- **IP addresses are contextual**: an IP address is personal data where the controller has means reasonably likely to be used to identify the person, and it can be personal data in other hands too (CJEU Breyer C-582/14). Truncating to /24 or /48 reduces precision but does not guarantee anonymity; do not store raw IP addresses in analytics, and if an IP-derived value is needed for a different purpose, document the basis and use a keyed HMAC with rotation and short retention.
- **Key rotation and key versions**: HMAC tokens change when the secret changes, breaking deterministic linkage. Include a key version in the token, keep old keys only as long as a documented transition requires, and plan whether breakage of linkage is desirable for privacy or harmful for data subject requests. Never store HMAC or encryption keys in D1.
- **Data subject rights**: if a mapping exists, a subject access or erasure request can be fulfilled through the controlled mapping lookup; if the mapping is deleted while tokenised event rows remain, those rows may still be personal data if another identifier or auxiliary dataset can re-identify them. Erase or anonymise all copies, and reassess whether remaining aggregates are truly anonymous.
- **Code and links**: replaced the placeholder encryption, single-database mapping, prefix deletion log and single-record generalization with separate identity and analytics D1 schemas, working Web Crypto HMAC and AES-GCM helpers, AES-GCM key-version storage, no-fragment deletion runs, a minimum-group-size aggregate builder and relative links to existing cards and official sources.

## Symptom / Use-case

A product team wants to keep analytics useful while reducing GDPR exposure. A developer hashes email addresses with SHA-256 and calls the result anonymised; a second developer replaces user IDs in analytics rows with an HMAC token and stores the plaintext-to-token map in the same D1 database as the analytics table. Another experiment generalises each user record to age band, postcode prefix and profession category and publishes it as an "anonymous" dataset. A security review finds a deletion log containing eight-character token prefixes and an encryption helper that returns base64, not ciphertext. A data subject asks for access and erasure, and the team cannot tell which of its three datasets are still personal data. The team needs an accurate pseudonymisation/anonymisation distinction, working keyed pseudonyms and encryption, isolated mapping access, an aggregation pipeline with suppression and evidenced risk assessment, and a deletion and key-rotation plan.

## Context

Key requirements in force on 26 December 2026:

- **Article 4(1) and 4(5)**: personal data definition and pseudonymisation definition; pseudonymised data remain personal data unless the additional information is kept separately and protected.
- **Recital 26 and WP216**: anonymisation must consider all means reasonably likely to be used; singling-out, linkability and inference risks; technology and auxiliary data evolve.
- **EDPB Guidelines 01/2025 on Pseudonymisation**: clarify pseudonymisation as a safeguard, the pseudonymisation domain, additional information, key management, re-identification risk and data subject rights.
- **Articles 25, 32, 89**: data protection by design, security measures including pseudonymisation and encryption, and safeguards for archiving/research/statistics.
- **Storage limitation and accountability**: Article 5(1)(e) and 5(2); retention for mappings and analytics events; documented assessments.
- **Data subject rights**: access, erasure, rectification and objection still apply to pseudonymised data; maintain a lawful path to locate and erase, or demonstrate that data is anonymous.

## 1. Separate Identity and Analytics D1 Schemas

```sql
-- migrations/0001_identity.sql (bind to IDENTITY_DB)
CREATE TABLE IF NOT EXISTS pseudonym_mappings (
  mapping_id    TEXT PRIMARY KEY,
  subject_token TEXT NOT NULL UNIQUE,
  ciphertext    TEXT NOT NULL,
  iv            TEXT NOT NULL,
  key_version   TEXT NOT NULL,
  purpose_id    TEXT NOT NULL,
  retain_until  INTEGER NOT NULL,
  created_at    INTEGER NOT NULL
);
CREATE INDEX IF NOT EXISTS idx_mapping_retain ON pseudonym_mappings(retain_until);
CREATE INDEX IF NOT EXISTS idx_mapping_purpose ON pseudonym_mappings(purpose_id, created_at);

CREATE TABLE IF NOT EXISTS pseudonym_deletion_runs (
  id            TEXT PRIMARY KEY,
  run_at        INTEGER NOT NULL,
  cutoff        INTEGER NOT NULL,
  deleted_count INTEGER NOT NULL CHECK (deleted_count >= 0),
  reason        TEXT NOT NULL
);
CREATE INDEX IF NOT EXISTS idx_deletion_runs_time ON pseudonym_deletion_runs(run_at DESC);
```

```sql
-- migrations/0002_analytics.sql (bind to ANALYTICS_DB)
CREATE TABLE IF NOT EXISTS page_views_analytics (
  id            TEXT PRIMARY KEY,
  subject_token TEXT NOT NULL,
  route_group   TEXT NOT NULL,
  country_code  TEXT NOT NULL CHECK (length(country_code) = 2),
  device_class  TEXT NOT NULL CHECK (device_class IN ('mobile', 'desktop', 'tablet', 'bot', 'other')),
  occurred_at   INTEGER NOT NULL
);
CREATE INDEX IF NOT EXISTS idx_page_views_token ON page_views_analytics(subject_token, occurred_at);
CREATE INDEX IF NOT EXISTS idx_page_views_time ON page_views_analytics(occurred_at);

-- Aggregated output only; no subject_token column.
CREATE TABLE IF NOT EXISTS page_view_metrics (
  metric_date  TEXT NOT NULL,
  route_group  TEXT NOT NULL,
  country_code TEXT NOT NULL,
  device_class TEXT NOT NULL,
  view_count   INTEGER NOT NULL CHECK (view_count > 0),
  computed_at  INTEGER NOT NULL,
  PRIMARY KEY (metric_date, route_group, country_code, device_class)
);
```

`IDENTITY_DB` is a separate binding with access limited to the pseudonymisation service and the data subject request process; the analytics write path must not bind it. A mapping row is optional and should be created only when a specific obligation or legal hold requires re-identification. The analytics table remains pseudonymised personal data subject to retention, access and erasure duties; the aggregate table contains no subject token, but its groups must still pass a suppression and risk check before release.

## 2. Web Crypto Pseudonym and Mapping Helpers

```typescript
// src/pseudonym/crypto.ts
const encoder = new TextEncoder();

export function toBase64Url(bytes: Uint8Array): string {
  let binary = '';
  for (let i = 0; i < bytes.length; i += 1) binary += String.fromCharCode(bytes[i]);
  return btoa(binary).replace(/\+/g, '-').replace(/\//g, '_').replace(/=+$/, '');
}

export function fromBase64Url(value: string): Uint8Array {
  const padded = value.replace(/-/g, '+').replace(/_/g, '/') + '==='.slice((value.length + 3) % 4);
  const binary = atob(padded);
  const bytes = new Uint8Array(binary.length);
  for (let i = 0; i < binary.length; i += 1) bytes[i] = binary.charCodeAt(i);
  return bytes;
}

async function hmacKey(secret: string): Promise<CryptoKey> {
  return crypto.subtle.importKey(
    'raw',
    encoder.encode(secret),
    { name: 'HMAC', hash: 'SHA-256' },
    false,
    ['sign'],
  );
}

// Deterministic per-purpose pseudonym with a visible key version.
export async function pseudonymize(
  value: string,
  secret: string,
  keyVersion: string,
): Promise<string> {
  if (!/^[a-zA-Z0-9_-]{1,16}$/.test(keyVersion)) throw new Error('invalid key version');
  const key = await hmacKey(secret);
  const signature = await crypto.subtle.sign('HMAC', key, encoder.encode(value));
  return `v${keyVersion}.${toBase64Url(new Uint8Array(signature))}`;
}

async function aesKey(secret: string): Promise<CryptoKey> {
  // Hash the configured secret to a fixed 256-bit key; store the real secret
  // in Workers secrets or a key service, never in D1 or source control.
  const digest = await crypto.subtle.digest('SHA-256', encoder.encode(secret));
  return crypto.subtle.importKey('raw', digest, { name: 'AES-GCM' }, false, ['encrypt', 'decrypt']);
}

export interface EncryptedMapping {
  ciphertext: string;
  iv: string;
  keyVersion: string;
}

export async function encryptMapping(
  plaintext: string,
  secret: string,
  keyVersion: string,
): Promise<EncryptedMapping> {
  const key = await aesKey(secret);
  const iv = crypto.getRandomValues(new Uint8Array(12)); // fresh 96-bit IV per encryption
  const ciphertext = await crypto.subtle.encrypt(
    { name: 'AES-GCM', iv },
    key,
    encoder.encode(plaintext),
  );
  return {
    ciphertext: toBase64Url(new Uint8Array(ciphertext)),
    iv: toBase64Url(iv),
    keyVersion,
  };
}

export async function decryptMapping(
  mapping: EncryptedMapping,
  secret: string,
): Promise<string> {
  const key = await aesKey(secret);
  const plaintext = await crypto.subtle.decrypt(
    { name: 'AES-GCM', iv: fromBase64Url(mapping.iv) },
    key,
    fromBase64Url(mapping.ciphertext),
  );
  return new TextDecoder().decode(plaintext);
}
```

```typescript
// src/pseudonym/service.ts
import { encryptMapping, pseudonymize } from './crypto';

export interface Env {
  ANALYTICS_DB: D1Database;
  IDENTITY_DB: D1Database;
  ANALYTICS_HMAC_SECRET: string;
  ANALYTICS_HMAC_VERSION: string;
  MAPPING_ENCRYPTION_SECRET: string;
  MAPPING_KEY_VERSION: string;
}

const ROUTE_GROUP = /^[a-z0-9:_-]{1,64}$/;
const DEVICE_CLASSES = new Set(['mobile', 'desktop', 'tablet', 'bot', 'other']);

export async function writeAnalyticsEvent(
  env: Env,
  input: {
    subjectRef: string;
    routeGroup: string;
    countryCode: string;
    deviceClass: string;
  },
  now = Math.floor(Date.now() / 1000),
): Promise<void> {
  if (!ROUTE_GROUP.test(input.routeGroup)) throw new Error('invalid route group');
  if (!DEVICE_CLASSES.has(input.deviceClass)) throw new Error('invalid device class');
  const countryCode = input.countryCode.toUpperCase();
  if (!/^[A-Z]{2}$/.test(countryCode)) throw new Error('invalid country code');

  // Derive the token in the Worker; never accept a client-supplied token or
  // store a raw user identifier or IP address in analytics.
  const subjectToken = await pseudonymize(
    input.subjectRef,
    env.ANALYTICS_HMAC_SECRET,
    env.ANALYTICS_HMAC_VERSION,
  );

  await env.ANALYTICS_DB.prepare(
    `INSERT INTO page_views_analytics
       (id, subject_token, route_group, country_code, device_class, occurred_at)
     VALUES (?, ?, ?, ?, ?, ?)`,
  ).bind(
    crypto.randomUUID(),
    subjectToken,
    input.routeGroup,
    countryCode,
    input.deviceClass,
    now,
  ).run();
}

export async function storePseudonymMapping(
  env: Env,
  input: {
    subjectRef: string;
    purposeId: string;
    retainUntil: number;
  },
  now = Math.floor(Date.now() / 1000),
): Promise<{ token: string }> {
  if (!Number.isSafeInteger(input.retainUntil) || input.retainUntil <= now) {
    throw new Error('retainUntil must be a future Unix timestamp in seconds');
  }
  if (!ROUTE_GROUP.test(input.purposeId)) throw new Error('invalid purpose id');

  const token = await pseudonymize(
    input.subjectRef,
    env.ANALYTICS_HMAC_SECRET,
    env.ANALYTICS_HMAC_VERSION,
  );
  const encrypted = await encryptMapping(
    input.subjectRef,
    env.MAPPING_ENCRYPTION_SECRET,
    env.MAPPING_KEY_VERSION,
  );

  await env.IDENTITY_DB.prepare(
    `INSERT INTO pseudonym_mappings
       (mapping_id, subject_token, ciphertext, iv, key_version, purpose_id, retain_until, created_at)
     VALUES (?, ?, ?, ?, ?, ?, ?, ?)
     ON CONFLICT(subject_token) DO UPDATE SET
       ciphertext = excluded.ciphertext,
       iv = excluded.iv,
       key_version = excluded.key_version,
       purpose_id = excluded.purpose_id,
       retain_until = excluded.retain_until`,
  ).bind(
    crypto.randomUUID(),
    token,
    encrypted.ciphertext,
    encrypted.iv,
    encrypted.keyVersion,
    input.purposeId,
    input.retainUntil,
    now,
  ).run();

  return { token };
}

export async function deleteExpiredMappings(
  env: Env,
  now = Math.floor(Date.now() / 1000),
  batchSize = 200,
): Promise<number> {
  let total = 0;
  for (;;) {
    const { results } = await env.IDENTITY_DB.prepare(
      `SELECT mapping_id FROM pseudonym_mappings
        WHERE retain_until <= ?
        ORDER BY retain_until ASC
        LIMIT ?`,
    ).bind(now, batchSize).all<{ mapping_id: string }>();

    if (results.length === 0) break;

    const statements: D1PreparedStatement[] = results.map((row) =>
      env.IDENTITY_DB.prepare(`DELETE FROM pseudonym_mappings WHERE mapping_id = ?`).bind(row.mapping_id),
    );
    statements.push(
      env.IDENTITY_DB.prepare(
        `INSERT INTO pseudonym_deletion_runs (id, run_at, cutoff, deleted_count, reason)
         VALUES (?, ?, ?, ?, 'retain_until_expired')`,
      ).bind(crypto.randomUUID(), now, now, results.length),
    );
    await env.IDENTITY_DB.batch(statements);
    total += results.length;
    if (results.length < batchSize) break;
  }
  return total;
}

// Policy threshold; not a legal guarantee of anonymity.
export async function buildAggregateMetrics(
  env: Env,
  minGroupSize = 10,
  now = Math.floor(Date.now() / 1000),
): Promise<void> {
  if (!Number.isInteger(minGroupSize) || minGroupSize < 2) {
    throw new Error('minGroupSize must be an integer of at least 2');
  }
  await env.ANALYTICS_DB.prepare(
    `INSERT OR REPLACE INTO page_view_metrics
       (metric_date, route_group, country_code, device_class, view_count, computed_at)
     SELECT date(occurred_at, 'unixepoch') AS metric_date,
            route_group,
            country_code,
            device_class,
            COUNT(*) AS view_count,
            ? AS computed_at
       FROM page_views_analytics
      WHERE occurred_at < ?
      GROUP BY metric_date, route_group, country_code, device_class
     HAVING COUNT(*) >= ?`,
  ).bind(now, now, minGroupSize).run();
}
```

The aggregate builder removes subject tokens and small groups, but it does not by itself prove anonymisation. Before publishing metrics, assess singling-out, linkability and inference risks with the actual dimensions, time granularity and any external datasets, and consider complementary suppression where a single suppressed cell can be derived from totals. Keep the risk assessment, the chosen group-size threshold and its review date in the DPIA or LIA record; re-run it when dimensions or sources change.

## 3. Key Rotation, Retention and Data Subject Requests

- **Key versions**: tokens include the HMAC key version. During rotation, keep the old secret only in a limited transition path for requests that must recognise legacy tokens; never store either secret in D1, logs or source code. If re-identification is not required, losing linkage after rotation may reduce risk; document the choice per purpose.
- **Encryption key versions**: `key_version` in `pseudonym_mappings` identifies which mapping key encrypted the row. Rotate by decrypting with the old key and re-encrypting with a fresh IV and new key version in a controlled batch; delete the old key only after verified migration.
- **Retention**: `retain_until` is a policy deadline derived from the purpose and legal obligation, not a statutory period. Run `deleteExpiredMappings` on a schedule, monitor failures, and also enforce retention on `page_views_analytics` and `page_view_metrics`; deleting a mapping does not delete the analytics rows and vice versa.
- **Erasure**: on a valid erasure request, delete or irreversibly anonymise matching rows in `page_views_analytics` and delete the matching `pseudonym_mappings` row and encrypted plaintext. If analytics rows are retained only as aggregates, verify the group counts did not make the subject re-identifiable after deletion; a rare route or country cell can become a small group once other users are removed, so recompute or suppress affected metrics.
- **Access**: the analytics Worker should not have the `IDENTITY_DB` binding or encryption secret. A separate trusted service or administrative path should handle mapping lookup for data subject requests, with per-access audit records and least privilege. Do not expose a public decrypt endpoint.

## Anti-patterns

- Hashing an email, phone number or national ID with unsalted SHA-256 and calling it anonymised. Low-entropy values are brute-forceable; an unkeyed hash is at best pseudonymisation and can be re-identified with a rainbow table.
- Confusing pseudonymisation with anonymisation in a privacy notice or DPIA. Pseudonymised analytics remains personal data and needs a lawful basis, retention and data subject rights handling.
- Using the same HMAC secret across unrelated purposes or tenants. A compromise or key holder can link datasets; use separate secrets and key versions per purpose or domain.
- Storing the mapping table with the analytics data or in a database binding available to the analytics write path. Separate bindings, encryption and least privilege are the point.
- Publishing record-level "anonymised" rows from generalization alone. A single record with age band, postcode prefix, profession and purchase band can still single out a person.
- Logging token prefixes, ciphertext, IVs, plaintext identifiers or encryption keys. Deletion logs should contain counts, cutoff and reason only.
- Treating `/24` or `/48` IP truncation as automatic anonymisation, or keeping raw IP addresses in analytics "for a short time" without a documented basis and retention.
- Writing a home-grown encryption placeholder or reusing a fixed IV. Use authenticated encryption with a fresh random IV per encryption and a reviewed key management process.

## Gotchas

- Deterministic HMAC tokens link all events for one subject, which is useful for analytics but means the secret is a re-identification key. Protect it like a credential and limit who can call the pseudonymisation function.
- A random per-event token breaks linkability but also breaks per-user analytics and data subject lookup; if you need random tokens, provide a separate encrypted per-subject correlation mechanism with strict access controls.
- `JSON.stringify` of ciphertext or IV is not needed; store base64url strings. Validate lengths and catch decryption failures without logging plaintext or key material.
- D1 does not enforce foreign keys between distinct databases; the identity and analytics databases cannot reference each other by foreign key. Use application-level consistency and the data subject request procedure, not a cross-database join.
- Aggregate metrics can still disclose personal data through small groups, differencing attacks or rare combinations. Enforce the minimum group size at query time as well as in precomputed tables; review thresholds after any data-source change.
- Normalise the route before grouping: strip query strings, fragments, email addresses, tokens and user-supplied path segments so a URL containing an identifier does not become an analytics dimension.
- A deletion run that crashes after deleting rows but before inserting the run record loses accounting evidence. Reconcile counts from backup or metrics logs and keep the run log independent of the deleted rows.
- Data subject requests may arrive after a mapping expired and was deleted; you may be unable to identify the subject's tokenised rows. Document that limitation and ensure retention of the mapping matches the period in which you must respond to rights requests, or maintain another lawful lookup path.

## Verification

```sql
-- Identity database: expired mappings awaiting deletion and deletion run history.
SELECT COUNT(*) AS expired_mappings
  FROM pseudonym_mappings
 WHERE retain_until <= unixepoch('now');

SELECT run_at, cutoff, deleted_count, reason
  FROM pseudonym_deletion_runs
 ORDER BY run_at DESC
 LIMIT 10;

SELECT key_version, COUNT(*) AS mappings
  FROM pseudonym_mappings
 GROUP BY key_version;
```

```sql
-- Analytics database: confirm rows are token-only and review aggregate group sizes.
SELECT id, subject_token, route_group, country_code, device_class, occurred_at
  FROM page_views_analytics
 ORDER BY occurred_at DESC
 LIMIT 5;

SELECT MIN(view_count) AS smallest_group, MAX(view_count) AS largest_group,
       COUNT(*) AS group_count, SUM(view_count) AS views
  FROM page_view_metrics;

SELECT metric_date, route_group, country_code, device_class, view_count
  FROM page_view_metrics
 ORDER BY view_count ASC
 LIMIT 10;
```

## Related

- [Data Minimization — Workers D1 PII Redaction](data-minimization-workers-d1-pii-redaction.md)
- [GDPR Right to Erasure — Cascade Deletion Pipeline Across D1 and R2](gdpr-right-to-erasure-d1-r2-pipeline.md)
- [GDPR Article 17 Right to Erasure](gdpr-article-17-erasure.md)
- [GDPR Data Retention Policy](gdpr-data-retention-policy.md)
- [Privacy-Enhancing Technologies — PETs](privacy-enhancing-technologies-pets.md)
- [GDPR Article 30 RoPA Automation](gdpr-article-30-ropa-automation.md)
- [Workers GDPR Data Deletion Pipeline](workers-gdpr-data-deletion-pipeline.md)

## Sources

- Regulation (EU) 2016/679 (GDPR), official consolidated text: https://eur-lex.europa.eu/eli/reg/2016/679/oj
- EDPB Guidelines 01/2025 on Pseudonymisation (v1, 17 January 2025): https://www.edpb.europa.eu/documents/guidelines/guidelines-012025-on-pseudonymisation_en
- EDPB Guidelines 01/2025 on Pseudonymisation, PDF: https://www.edpb.europa.eu/system/files/2025-01/edpb_guidelines_202501_pseudonymisation_en.pdf
- Article 29 Working Party Opinion 05/2014 on Anonymisation Techniques (WP216): https://ec.europa.eu/justice/article-29/documentation/opinion-recommendation/files/2014/wp216_en.pdf
- Cloudflare Workers Web Crypto API: https://developers.cloudflare.com/workers/runtime-apis/web-crypto/
- Cloudflare D1 documentation: https://developers.cloudflare.com/d1/
