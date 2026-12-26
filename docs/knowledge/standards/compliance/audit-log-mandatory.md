# audit-log-mandatory

**Issue:** What events must be audit-logged for compliance
**Date:** 2026-08-09
**Status:** documented (compliance checklist)

## Status correction

Corrected on 2026-12-26 against Regulation (EU) 2016/679 (GDPR), AICPA's 2017 Trust Services Criteria with revised points of focus (2022), ISO/IEC 27001:2022, PCI DSS v4.0.1, 45 CFR Part 164 Subpart C and HHS OCR guidance.

Earlier revisions claimed most jurisdictions and standards require one specific minimum set of events, cited GDPR Article 30 as a source for event logging, cited the withdrawn ISO/IEC 27001:2013 control A.12.4.1, presented SOC 2 CC7.2 as a fixed checklist, treated PCI DSS Requirement 10 as applying to every consumer platform, listed payment, payout and CSAM events as mandatory across those frameworks, called an annual review and quarterly review statutory requirements, and described a Merkle chain as part of the audit log. Corrected positions:

- **No single universal event list**: GDPR, SOC 2, ISO/IEC 27001, PCI DSS and HIPAA each define different obligations and scope. None of them prescribes one universal list of application event names such as `user.login` or `payment.refunded`. The card now keeps a reviewed event catalogue tagged by basis type: a legal requirement, an audit control criterion, or an operational baseline. Do not label an event as "mandatory" without identifying the specific source and scope.
- **GDPR Article 30 is a record of processing activities**: Article 30 requires controllers and processors to maintain records of processing activities containing specified organisational and processing information; it is not an audit log event list. Articles 5(2), 24 and 32 require accountability and appropriate security, and Article 33 governs breach notification to supervisory authorities, but the Regulation does not enumerate application event names or universal review intervals.
- **SOC 2 CC7.2 is a monitoring criterion, not a checklist**: the 2017 Trust Services Criteria (with revised points of focus 2022) include CC7.1 detection and monitoring procedures, CC7.2 monitoring system components for anomalies and analyzing whether they represent security events, CC7.3 evaluating security events to determine incidents, and CC7.4 responding to incidents. SOC 2 is an attestation report about controls against the criteria; the evidence, event sources and review design depend on the system description and the service auditor's scoping.
- **ISO/IEC 27001:2022 control numbering**: ISO/IEC 27001:2022 Annex A includes 8.15 Logging (maintaining and analysing logs of information security relevant activity), 8.16 Monitoring activities, and 8.17 Clock synchronization. ISO/IEC 27001:2013 control A.12.4.1 Event logging belongs to the superseded 2013 edition; do not cite it as the current control. The 2022 standard requires an information security management system and risk-based controls, not a fixed list of application event names.
- **PCI DSS Requirement 10 is scoped by cardholder-data applicability**: PCI DSS v4.0.1 (June 2024) applies to entities that store, process or transmit cardholder data or sensitive authentication data, or can impact the security of the cardholder data environment. Requirement 10 requires audit logs for in-scope system components, including individual access to cardholder data and administrative actions, required log details, protection from destruction or unauthorized modification, review of critical-component logs at least once daily and other components periodically via a risk analysis, and retention of at least 12 months with at least the most recent three months immediately available. It does not require `payment.created`, `payout.initiated` or every consumer-platform event.
- **HIPAA has no statutory event list**: 45 CFR 164.312(b) requires hardware, software and/or procedural mechanisms that record and examine activity in information systems that contain or use ePHI; 164.308(a)(1)(ii)(D) requires regular review of information system activity such as audit logs, access reports and incident tracking reports. 164.316(b)(2)(i) requires retaining Subpart C documentation for six years from creation or last in effect, whichever is later, not every log line. Logs containing patient identifiers are ePHI under 45 CFR 160.103; NIST SP 800-66 Rev. 2 offers non-binding implementation examples.
- **Other legal regimes are separate**: CSAM detection and reporting obligations arise under separate laws for specific providers, not under the GDPR, SOC 2, ISO 27001, PCI DSS or HIPAA audit-log clauses. Payment authorization, payout and account-notification events are operational choices for the product unless a specific contract, law or standard requires them. Obtain separate legal advice and cite the governing source per regime.
- **Review cadence and tamper evidence are risk-based**: the old annual and quarterly review cadences were not sourced from these standards. Set review intervals in policy based on risk, system change, alert volume and the applicable framework; hash chaining, Merkle chains and Durable Object serialization are implementation options for integrity and ordering, not universal legal mandates.
- **Code and evidence**: replaced the unsourced checklist and test-file claims with `audit_event_catalog`, `audit_events` and `audit_event_reviews`, TypeScript event-catalogue and secret-safe metadata helpers, six Verification SQL queries, relative Related links and official sources.

## Symptom / Use-case

A regulator or auditor asks for every access to a customer's data in the last 12 months. The team discovers that its audit log records some login events but not administrative changes or data exports, because an old checklist called a different set of events "mandatory" and the team added events only when a customer asked. Nobody can say which event names came from GDPR, which from SOC 2 criteria, which from PCI DSS, and which were product preferences.

The platform needs a reviewed event catalogue that records the category, basis type, source reference, allowed metadata keys, retention policy reference and review date for every event type; an append-oriented event store with constrained metadata; and periodic catalogue reviews recorded with findings and change references.

## Context

Key requirements and criteria as of 26 December 2026:

- **GDPR**: Article 30 records of processing activities; Articles 5(2), 24 and 32 accountability and security of processing; Article 33 breach notification. No universal event-name list.
- **AICPA 2017 Trust Services Criteria (Revised Points of Focus 2022)**: CC7.1 detection and monitoring procedures; CC7.2 anomaly monitoring and analysis; CC7.3 evaluation of security events; CC7.4 incident response.
- **ISO/IEC 27001:2022**: Annex A 8.15 Logging, 8.16 Monitoring activities and 8.17 Clock synchronization; risk-based ISMS controls. ISO/IEC 27001:2013 A.12.4.1 is superseded numbering.
- **PCI DSS v4.0.1 (June 2024)**: Requirement 10 audit logs for in-scope system components and cardholder data; 10.2 log implementation; 10.3 protection from destruction and unauthorized modification; 10.4 review (daily for critical components, periodic risk-based for others) and exception handling; 10.5.1 retention of at least 12 months with at least three months immediately available; clock synchronization and failure handling.
- **HIPAA**: 45 CFR 164.312(b), 164.308(a)(1)(ii)(D) and 164.316(b)(2)(i); HHS OCR guidance and NIST SP 800-66 Rev. 2 (non-binding).
- **Design guidance**: record only the identifiers and metadata needed for investigation; never log passwords, tokens, secrets, full request bodies or clinical content; treat audit tables as sensitive data and protect them from tampering.

## 1. Schema — Event Catalogue, Events and Review Cycles

```sql
-- migrations/0001_audit_event_catalog.sql
PRAGMA foreign_keys = ON;

CREATE TABLE IF NOT EXISTS audit_event_catalog (
  event_type                   TEXT PRIMARY KEY CHECK (length(trim(event_type)) > 0),
  category                     TEXT NOT NULL CHECK (category IN (
                                 'authentication',
                                 'account',
                                 'authorization',
                                 'data_access',
                                 'administration',
                                 'compliance_request'
                               )),
  basis_type                   TEXT NOT NULL CHECK (basis_type IN (
                                 'legal_requirement',
                                 'control_criteria',
                                 'operational_baseline'
                               )),
  basis_ref                    TEXT NOT NULL CHECK (length(trim(basis_ref)) > 0),
  description                  TEXT NOT NULL CHECK (length(trim(description)) > 0),
  retention_policy_ref         TEXT NOT NULL CHECK (length(trim(retention_policy_ref)) > 0),
  allowed_metadata_keys_json   TEXT NOT NULL DEFAULT '[]' CHECK (json_valid(allowed_metadata_keys_json)),
  allows_personal_data         INTEGER NOT NULL DEFAULT 0 CHECK (allows_personal_data IN (0, 1)),
  reviewed_at                  INTEGER NOT NULL CHECK (reviewed_at > 0),
  next_review_at               INTEGER NOT NULL CHECK (next_review_at > reviewed_at),
  created_at                   INTEGER NOT NULL DEFAULT (unixepoch())
);
CREATE INDEX IF NOT EXISTS idx_audit_event_catalog_review
  ON audit_event_catalog(next_review_at);

CREATE TABLE IF NOT EXISTS audit_events (
  id                   TEXT PRIMARY KEY,
  event_type           TEXT NOT NULL REFERENCES audit_event_catalog(event_type),
  occurred_at          INTEGER NOT NULL CHECK (occurred_at > 0),
  actor_ref            TEXT NOT NULL CHECK (length(trim(actor_ref)) > 0),
  actor_type           TEXT NOT NULL CHECK (actor_type IN ('user', 'service', 'administrator', 'anonymous')),
  outcome              TEXT NOT NULL CHECK (outcome IN ('success', 'failure', 'denied', 'error')),
  resource_ref         TEXT,
  correlation_id       TEXT NOT NULL CHECK (length(trim(correlation_id)) > 0),
  metadata_json        TEXT NOT NULL DEFAULT '{}'
                       CHECK (json_valid(metadata_json) AND length(metadata_json) <= 4096),
  contains_personal_data INTEGER NOT NULL DEFAULT 0 CHECK (contains_personal_data IN (0, 1)),
  created_at           INTEGER NOT NULL DEFAULT (unixepoch())
);
CREATE INDEX IF NOT EXISTS idx_audit_events_time
  ON audit_events(occurred_at DESC);
CREATE INDEX IF NOT EXISTS idx_audit_events_type
  ON audit_events(event_type, occurred_at DESC);
CREATE INDEX IF NOT EXISTS idx_audit_events_actor
  ON audit_events(actor_ref, occurred_at DESC);

CREATE TABLE IF NOT EXISTS audit_event_reviews (
  id                   TEXT PRIMARY KEY,
  period_start         INTEGER NOT NULL CHECK (period_start > 0),
  period_end           INTEGER NOT NULL CHECK (period_end > period_start),
  reviewer_ref         TEXT NOT NULL CHECK (length(trim(reviewer_ref)) > 0),
  event_types_reviewed INTEGER NOT NULL CHECK (event_types_reviewed >= 0),
  findings_summary     TEXT NOT NULL CHECK (length(trim(findings_summary)) > 0),
  changes_required     INTEGER NOT NULL DEFAULT 0 CHECK (changes_required IN (0, 1)),
  change_ref           TEXT,
  reviewed_at          INTEGER NOT NULL CHECK (reviewed_at > 0),
  created_at           INTEGER NOT NULL DEFAULT (unixepoch()),
  CHECK (changes_required = 0 OR length(trim(COALESCE(change_ref, ''))) > 0)
);
CREATE INDEX IF NOT EXISTS idx_audit_event_reviews_period
  ON audit_event_reviews(period_end DESC);
```

`basis_type` forces an honest label: `legal_requirement` needs a specific statute or regulation in `basis_ref`; `control_criteria` points to an audit criterion such as CC7.2 or ISO/IEC 27001:2022 Annex A 8.15; `operational_baseline` is a product choice. `allowed_metadata_keys_json` limits metadata keys per event type, and `allows_personal_data` defaults to 0 so a catalog entry must explicitly permit personal data before an event can set `contains_personal_data = 1`.

## 2. TypeScript — Catalog Registration, Safe Metadata and Event Recording

```typescript
export interface Env {
  DB: D1Database;
}

export type EventCategory =
  | 'authentication'
  | 'account'
  | 'authorization'
  | 'data_access'
  | 'administration'
  | 'compliance_request';

export type EventBasis = 'legal_requirement' | 'control_criteria' | 'operational_baseline';
export type EventOutcome = 'success' | 'failure' | 'denied' | 'error';
export type EventActorType = 'user' | 'service' | 'administrator' | 'anonymous';

const CATEGORIES: readonly EventCategory[] = [
  'authentication',
  'account',
  'authorization',
  'data_access',
  'administration',
  'compliance_request',
];
const BASIS_TYPES: readonly EventBasis[] = ['legal_requirement', 'control_criteria', 'operational_baseline'];
const OUTCOMES: readonly EventOutcome[] = ['success', 'failure', 'denied', 'error'];
const ACTOR_TYPES: readonly EventActorType[] = ['user', 'service', 'administrator', 'anonymous'];
const FORBIDDEN_KEY_PATTERN = /password|passwd|secret|token|authorization|cookie|credential|ssn|social|email|phone|address|diagnosis|note|body|payload|dob/i;

function requireText(value: string, field: string, maxLength = 500): string {
  const trimmed = value.trim();
  if (!trimmed || trimmed.length > maxLength) {
    throw new Error(`${field} must be between 1 and ${maxLength} characters`);
  }
  return trimmed;
}

export function sanitizeMetadata(
  metadata: Record<string, unknown> | null | undefined,
  allowedKeys: readonly string[],
): string {
  if (!metadata) return '{}';
  const allowed = new Set(allowedKeys);
  const clean: Record<string, string | number | boolean | null> = {};
  for (const [key, value] of Object.entries(metadata)) {
    if (!/^[a-z][a-z0-9_]{0,39}$/.test(key)) throw new Error('metadata key format is invalid');
    if (!allowed.has(key)) throw new Error(`metadata key is not allowed: ${key}`);
    if (FORBIDDEN_KEY_PATTERN.test(key)) throw new Error(`sensitive metadata key is forbidden: ${key}`);
    if (value === null || typeof value === 'boolean') {
      clean[key] = value;
    } else if (typeof value === 'number' && Number.isFinite(value)) {
      clean[key] = value;
    } else if (typeof value === 'string') {
      const trimmed = value.trim();
      if (trimmed.length > 200) throw new Error(`metadata value is too long: ${key}`);
      clean[key] = trimmed;
    } else {
      throw new Error(`metadata value must be a scalar: ${key}`);
    }
  }
  const serialized = JSON.stringify(clean);
  if (new TextEncoder().encode(serialized).byteLength > 4096) {
    throw new Error('metadata exceeds 4096 bytes');
  }
  return serialized;
}

export async function registerEventType(
  env: Env,
  input: {
    eventType: string;
    category: EventCategory;
    basisType: EventBasis;
    basisRef: string;
    description: string;
    retentionPolicyRef: string;
    allowedMetadataKeys: string[];
    allowsPersonalData: boolean;
    reviewedAt: number;
    nextReviewAt: number;
  },
): Promise<string> {
  const eventType = requireText(input.eventType, 'eventType', 80).toLowerCase();
  if (!/^[a-z][a-z0-9_.-]{1,79}$/.test(eventType)) {
    throw new Error('eventType must match the allowed lowercase format');
  }
  if (!CATEGORIES.includes(input.category)) throw new Error('invalid category');
  if (!BASIS_TYPES.includes(input.basisType)) throw new Error('invalid basisType');
  if (!Number.isInteger(input.reviewedAt) || input.reviewedAt <= 0) {
    throw new Error('reviewedAt must be a positive Unix timestamp');
  }
  if (!Number.isInteger(input.nextReviewAt) || input.nextReviewAt <= input.reviewedAt) {
    throw new Error('nextReviewAt must be after reviewedAt');
  }
  if (input.allowedMetadataKeys.length > 20) throw new Error('too many metadata keys');
  for (const key of input.allowedMetadataKeys) {
    if (!/^[a-z][a-z0-9_]{0,39}$/.test(key) || FORBIDDEN_KEY_PATTERN.test(key)) {
      throw new Error('allowed metadata key is invalid or sensitive');
    }
  }
  await env.DB.prepare(
    `INSERT INTO audit_event_catalog
       (event_type, category, basis_type, basis_ref, description,
        retention_policy_ref, allowed_metadata_keys_json, allows_personal_data,
        reviewed_at, next_review_at)
     VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)`,
  )
    .bind(
      eventType,
      input.category,
      input.basisType,
      requireText(input.basisRef, 'basisRef', 500),
      requireText(input.description, 'description', 1000),
      requireText(input.retentionPolicyRef, 'retentionPolicyRef', 300),
      JSON.stringify(input.allowedMetadataKeys),
      input.allowsPersonalData ? 1 : 0,
      input.reviewedAt,
      input.nextReviewAt,
    )
    .run();
  return eventType;
}

export async function recordAuditEvent(
  env: Env,
  input: {
    eventType: string;
    occurredAt?: number;
    actorRef: string;
    actorType: EventActorType;
    outcome: EventOutcome;
    resourceRef?: string | null;
    correlationId: string;
    metadata?: Record<string, unknown> | null;
    containsPersonalData?: boolean;
  },
  now = Math.floor(Date.now() / 1000),
): Promise<string> {
  const eventType = requireText(input.eventType, 'eventType', 80).toLowerCase();
  const occurredAt = input.occurredAt ?? now;
  if (!Number.isInteger(occurredAt) || occurredAt <= 0) {
    throw new Error('occurredAt must be a positive Unix timestamp');
  }
  if (!ACTOR_TYPES.includes(input.actorType)) throw new Error('invalid actorType');
  if (!OUTCOMES.includes(input.outcome)) throw new Error('invalid outcome');
  const catalog = await env.DB.prepare(
    `SELECT allowed_metadata_keys_json, allows_personal_data
       FROM audit_event_catalog
      WHERE event_type = ?`,
  )
    .bind(eventType)
    .first<{ allowed_metadata_keys_json: string; allows_personal_data: number }>();
  if (!catalog) throw new Error('event type is not registered in the catalog');
  let allowedKeys: string[] = [];
  try {
    const parsed = JSON.parse(catalog.allowed_metadata_keys_json) as unknown;
    if (Array.isArray(parsed)) {
      allowedKeys = parsed.filter((item): item is string => typeof item === 'string');
    }
  } catch {
    allowedKeys = [];
  }
  const metadataJson = sanitizeMetadata(input.metadata ?? null, allowedKeys);
  const containsPersonalData = input.containsPersonalData === true;
  if (containsPersonalData && catalog.allows_personal_data !== 1) {
    throw new Error('catalog entry does not allow personal data in event metadata');
  }
  const id = crypto.randomUUID();
  await env.DB.prepare(
    `INSERT INTO audit_events
       (id, event_type, occurred_at, actor_ref, actor_type, outcome,
        resource_ref, correlation_id, metadata_json, contains_personal_data)
     VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)`,
  )
    .bind(
      id,
      eventType,
      occurredAt,
      requireText(input.actorRef, 'actorRef', 200),
      input.actorType,
      input.outcome,
      input.resourceRef ? requireText(input.resourceRef, 'resourceRef', 300) : null,
      requireText(input.correlationId, 'correlationId', 120),
      metadataJson,
      containsPersonalData ? 1 : 0,
    )
    .run();
  return id;
}

export async function recordCatalogReview(
  env: Env,
  input: {
    periodStart: number;
    periodEnd: number;
    reviewerRef: string;
    eventTypesReviewed: number;
    findingsSummary: string;
    changesRequired: boolean;
    changeRef?: string | null;
    reviewedAt?: number;
  },
  now = Math.floor(Date.now() / 1000),
): Promise<string> {
  if (!Number.isInteger(input.periodStart) || input.periodStart <= 0) {
    throw new Error('periodStart must be a positive Unix timestamp');
  }
  if (!Number.isInteger(input.periodEnd) || input.periodEnd <= input.periodStart) {
    throw new Error('periodEnd must be after periodStart');
  }
  if (!Number.isInteger(input.eventTypesReviewed) || input.eventTypesReviewed < 0) {
    throw new Error('eventTypesReviewed must be a non-negative integer');
  }
  const changeRef = input.changeRef?.trim() || null;
  if (input.changesRequired && !changeRef) {
    throw new Error('changeRef is required when changesRequired is true');
  }
  const reviewedAt = input.reviewedAt ?? now;
  if (!Number.isInteger(reviewedAt) || reviewedAt <= 0) {
    throw new Error('reviewedAt must be a positive Unix timestamp');
  }
  const id = crypto.randomUUID();
  await env.DB.prepare(
    `INSERT INTO audit_event_reviews
       (id, period_start, period_end, reviewer_ref, event_types_reviewed,
        findings_summary, changes_required, change_ref, reviewed_at)
     VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)`,
  )
    .bind(
      id,
      input.periodStart,
      input.periodEnd,
      requireText(input.reviewerRef, 'reviewerRef', 200),
      input.eventTypesReviewed,
      requireText(input.findingsSummary, 'findingsSummary', 2000),
      input.changesRequired ? 1 : 0,
      changeRef,
      reviewedAt,
    )
    .run();
  return id;
}
```

`registerEventType` requires an explicit basis type and source reference, so an event cannot be called mandatory without a citation. `recordAuditEvent` loads the catalog before insert, rejects unknown event types and disallowed or sensitive metadata keys, limits metadata to scalar values and 4096 bytes, and refuses personal data unless the catalog entry allows it. `recordCatalogReview` records the review period, findings and change reference; callers should await `recordAuditEvent` before completing the audited operation and must not pass passwords, tokens, request bodies or clinical content.

## 3. Verification

```sql
-- 1. Event volume by basis type, category and event type in the last 30 days.
SELECT catalog.basis_type, catalog.category, events.event_type, COUNT(*) AS events
  FROM audit_events AS events
  JOIN audit_event_catalog AS catalog ON catalog.event_type = events.event_type
 WHERE events.occurred_at >= unixepoch('now') - 2592000
 GROUP BY catalog.basis_type, catalog.category, events.event_type
 ORDER BY events DESC
 LIMIT 100;

-- 2. Catalogue entries overdue for review.
SELECT event_type, category, basis_type, basis_ref, retention_policy_ref,
       datetime(reviewed_at, 'unixepoch') AS reviewed_utc,
       datetime(next_review_at, 'unixepoch') AS next_review_utc
  FROM audit_event_catalog
 WHERE next_review_at <= unixepoch('now')
 ORDER BY next_review_at ASC;

-- 3. Events whose metadata contains personal data or non-empty metadata.
SELECT event_type,
       SUM(CASE WHEN contains_personal_data = 1 THEN 1 ELSE 0 END) AS personal_data_events,
       SUM(CASE WHEN metadata_json != '{}' THEN 1 ELSE 0 END) AS metadata_events,
       COUNT(*) AS total_events
  FROM audit_events
 WHERE occurred_at >= unixepoch('now') - 2592000
 GROUP BY event_type
 ORDER BY total_events DESC;

-- 4. Catalogue event types not observed in the last 90 days.
SELECT catalog.event_type, catalog.basis_type, catalog.category,
       (SELECT COUNT(*)
          FROM audit_events AS events
         WHERE events.event_type = catalog.event_type
           AND events.occurred_at >= unixepoch('now') - 7776000) AS recent_events
  FROM audit_event_catalog AS catalog
 ORDER BY recent_events ASC, catalog.event_type ASC
 LIMIT 100;

-- 5. Review cycles that required changes and their references.
SELECT id, datetime(period_start, 'unixepoch') AS period_start_utc,
       datetime(period_end, 'unixepoch') AS period_end_utc,
       reviewer_ref, changes_required, change_ref, findings_summary
  FROM audit_event_reviews
 WHERE changes_required = 1
 ORDER BY reviewed_at DESC
 LIMIT 50;

-- 6. Events recorded after the latest review period.
SELECT COUNT(*) AS events_since_review
  FROM audit_events
 WHERE occurred_at > (SELECT COALESCE(MAX(period_end), 0) FROM audit_event_reviews);
```

The queries support review of whether the catalogue matches actual activity, whether metadata is drifting toward personal data and whether review cycles are producing actionable changes. They do not establish a statutory review frequency; choose intervals in policy and document the rationale.

## Anti-patterns

- **Treating an event name as "mandatory" without a source** — every catalogue entry needs a basis type and reference. `user.login`, `payment.completed` and `admin.config_changed` are common operational events, not universal legal requirements.
- **Citing GDPR Article 30 as an audit-log event list** — Article 30 is the record of processing activities. Cite Article 30 only for processing records and analyze Articles 5(2), 24, 32 and 33 for security and breach obligations.
- **Using withdrawn ISO control numbers** — ISO/IEC 27001:2022 uses Annex A 8.15 Logging, 8.16 Monitoring activities and 8.17 Clock synchronization; A.12.4.1 belongs to the superseded 2013 edition.
- **Treating SOC 2 as a checklist** — CC7.2 is a criterion about monitoring and analyzing anomalies; controls, event sources and review procedures must fit the system description and be evidenced through the attestation engagement.
- **Applying PCI DSS Requirement 10 to every consumer app** — scope depends on cardholder data, sensitive authentication data and the cardholder data environment. Do not import `payment.*` or `payout.*` event names as universal requirements.
- **Importing CSAM or NCMEC reporting events into this checklist** — those obligations arise under separate legal regimes and specific provider definitions. Analyze them separately with counsel rather than presenting them as GDPR, SOC 2, ISO 27001, PCI DSS or HIPAA audit-log requirements.
- **Logging secrets, PII, clinical content or full request bodies** — audit metadata should contain identifiers, counts, status codes and references only; use the event catalogue's allowed metadata keys and sensitive-key filter.
- **Calling a Merkle chain or Durable Object mandatory** — integrity mechanisms are implementation choices. 45 CFR 164.312(c)(2), ISO logging controls and PCI DSS log protection require appropriate protection, but do not prescribe one hash-chain design.

## Gotchas

- **Review cadence is not supplied by the frameworks** — set review intervals from risk, change frequency, alert volume and contractual commitments; record the review period, scope, findings and changes in `audit_event_reviews`.
- **A catalogue without retirement is stale** — periodically compare catalogue entries with observed events; an event type with zero recent events may be unused, misconfigured or missing instrumentation, not automatically compliant.
- **Metadata is where PII leaks in** — `sanitizeMetadata` accepts only catalogued keys, rejects nested structures and forbidden key names, and caps value length; still review new catalogue entries because a permitted key can receive personal data if a caller misuses it.
- **Personal-data flags need review** — `allows_personal_data` defaults to 0; a catalogue entry that needs identifiers in metadata must state why, define retention and consider encryption or tokenization.
- **Audit writes should fail closed** — await the audit insert and fail the operation if it fails rather than returning success without an event; treat audit availability as part of the service control design.
- **Webhook and notification events can be replayed** — use stable idempotency keys and deduplicate event types that integrate with third-party delivery systems; do not let at-least-once delivery create duplicate audit entries that look like double actions.
- **External framework scope changes** — verify the current edition and effective date before citing a control; PCI DSS v4.0.1 is the June 2024 revision, ISO/IEC 27001:2022 is the current ISO/IEC 27001 edition, and AICPA's 2017 Trust Services Criteria have revised points of focus from 2022.
- **Storage and review limits** — D1 limits each query to 100 bound parameters and 30 seconds and each statement to 100 KB; Workers Free has 10 ms CPU, Workers Paid defaults to 30 seconds, and memory is 128 MB per isolate. Keep event writes small, index review queries and paginate reports.

## Related

- [HIPAA Audit Controls](hipaa-audit-controls.md)
- [HIPAA Compliance](hipaa-compliance.md)
- [HIPAA PHI Handling](hipaa-phi-handling.md)
- [HIPAA Immutable PHI Access Log — D1 + Workers](hipaa-immutable-access-log-d1-workers.md)
- [HIPAA-Compliant Audit Logging in Cloudflare Workers with D1](workers-hipaa-audit-log-d1.md)
- [HIPAA PHI Access Logging with Workers + D1](workers-hipaa-phi-access-logging-d1.md)
- [SOC 2 Audit Log Immutability with Workers + D1](soc2-audit-log-immutability-workers-d1.md)
- [PCI DSS 4](pci-dss-4.md)
- [Workers ISO 27001 Access Log with D1](workers-iso-27001-access-log-d1.md)
- [ISO 27001 Internal Audit Process](iso-27001-internal-audit-process.md)
- [GDPR Data Breach Notification](gdpr-data-breach-notification.md)

## Sources

- Regulation (EU) 2016/679, GDPR: https://eur-lex.europa.eu/eli/reg/2016/679/oj
- AICPA, 2017 Trust Services Criteria with Revised Points of Focus (2022): https://www.aicpa-cima.com/resources/download/2017-trust-services-criteria-with-revised-points-of-focus-2022
- ISO/IEC 27001:2022, Information security management systems requirements: https://www.iso.org/standard/27001
- PCI Security Standards Council, PCI DSS: https://www.pcisecuritystandards.org/standards/pci-dss/
- PCI Security Standards Council, Document Library: https://www.pcisecuritystandards.org/document_library/
- 45 CFR Part 164 Subpart C, Security Standards: https://www.ecfr.gov/current/title-45/subtitle-A/subchapter-C/part-164/subpart-C
- HHS HIPAA Security Rule: https://www.hhs.gov/hipaa/for-professionals/security/index.html
- HHS HIPAA Security Rule guidance: https://www.hhs.gov/hipaa/for-professionals/security/guidance/index.html
- NIST SP 800-66 Rev. 2, Implementing the HIPAA Security Rule: https://csrc.nist.gov/pubs/sp/800/66/r2/final
- Cloudflare D1 documentation: https://developers.cloudflare.com/d1/
- Cloudflare D1 limits: https://developers.cloudflare.com/d1/platform/limits/
- Cloudflare Durable Objects State API: https://developers.cloudflare.com/durable-objects/api/state/
