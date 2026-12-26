# soc2-type2-controls-mapping

**Issue:** Mapping SOC 2 Type II Trust Services Criteria to concrete engineering controls for audit evidence
**Date:** 2026-08-11
**Status:** documented

## Status correction

Corrected on 2026-12-26 against the AICPA 2017 Trust Services Criteria with revised points of focus (2022), the AICPA SOC 2 guidance pages and Cloudflare D1 documentation.

Earlier revisions described Type II as typically 6-12 months, mapped criteria inaccurately (CC6.2 as new access approval only, CC6.3 as access removed within 24 hours of termination, CC6.6 as TLS 1.2+ encryption in transit, CC6.7 as encryption at rest, CC7.2 as security incidents logged and managed), mapped availability A1.2 to a business continuity plan and DR test results and A1.3 to RTO/RPO targets, mapped confidentiality C1 to a classification policy and key rotation logs, processing integrity PI1 to input validation tests and error-rate monitoring, and privacy P1-P8 to consent, DSR and privacy notice records. The old card also prescribed an AWS IAM and Snyk CI snippet writing evidence into an "immutable S3 bucket", claimed automated controls are preferred over manual ones, assumed cloud providers such as AWS publish SOC 2 reports, and claimed management review needs reviewer sign-off rather than meeting minutes. None of those fixed periods, tool examples, storage products, RTO/RPO claims, automation preferences or provider assumptions is stated by the AICPA TSC. The TSC defines criteria and conditional points of focus; encryption at rest, encryption in transit, classification, key rotation, RTO/RPO, retention and disposal windows, cadence and evidence storage are local design choices or points of focus. The card now replaces the inaccurate table and CI snippet with a criteria catalog, control mappings, append-only evidence links, review cycles, review results and mapping gaps, with category and period triggers, supplementary guards, TypeScript helpers and six Verification SQL queries.

- **Criteria corrected:** CC6.2 covers registering and authorizing new users before issuing credentials and removing credentials when access is no longer authorized; CC6.3 covers authorizing, modifying or removing access based on roles, responsibilities or system design with consideration of least privilege and segregation of duties; CC6.6 covers logical access security measures against threats from outside system boundaries; CC6.7 covers restricting transmission, movement and removal of information and protecting it during those activities; CC7.1 covers detecting configuration changes that introduce vulnerabilities and susceptibilities to newly discovered vulnerabilities; CC7.2 covers monitoring and analyzing anomalies to determine whether they are security events; CC7.3 evaluates events; CC7.4 is incident response; CC7.5 is recovery.
- **Other categories corrected:** A1.1 covers maintaining, monitoring and evaluating processing capacity; A1.2 covers environmental protections, software, data backup processes and recovery infrastructure; A1.3 covers testing recovery plan procedures (RTO/RPO are local management objectives); C1.1 covers identifying and maintaining confidential information and C1.2 covers its disposal; PI1.1-PI1.5 address data quality, inputs, processing, output and storage; privacy criteria P1.1-P8.1 cover notice, choice and consent, collection, use/retention/disposal, access, disclosure and notification, quality, and monitoring and enforcement.
- **Points of focus and local choices:** encryption at rest is a point of focus under CC6.1 when appropriate to the risk mitigation strategy; encryption in transit is a point of focus under CC6.7; classification, labeling, key rotation, retention periods, disposal methods, vulnerability scan cadence, log retention, immutable storage, SIEM products and preferred control automation are local choices, not TSC criteria.
- **Subservice organisations:** a service organisation using a subservice organisation should identify and review the subservice organisation's report and the complementary user entity controls and complementary subservice organisation controls that affect its system; the TSC does not guarantee that every provider publishes a SOC 2 report or that a provider's report covers the entity's own controls.
- **Code and evidence:** replaced the mapping table and CI snippet with `criteria_catalog`, `control_mappings`, `mapping_evidence_links`, `mapping_review_cycles`, `mapping_review_results` and `mapping_gaps`, TypeScript helpers and six Verification SQL queries. Evidence links are append-only with SHA-256 digests; review results must match an in-progress cycle's category and period and an approved mapping; cycle completion is blocked while approved mappings in the category are unreviewed or high-severity gaps are open.

## Symptom / Use-case

A team is preparing for a SOC 2 Type II examination and has a spreadsheet mapping criteria to controls with the wrong criteria descriptions, a CI job dumping exports into object storage with no digest or covered period, and no way to tell which criteria have approved controls, current evidence, or review results for the period. The auditor asks for the mapping and evidence for specific criteria, and the team cannot show whether evidence covers the examination period or whether gaps were remediated. They need a mapping register that:

- Stores the criteria catalog with exact criterion codes, category and family, and validates mappings against it.
- Links approved controls to criteria with owners and descriptions, and tracks draft, approved and retired mappings.
- Attaches evidence artifacts to approved mappings with source, byte size, SHA-256 digest and covered period, append-only.
- Supports category review cycles over specified periods with results per mapping and gap tracking.
- Guards review results and cycle completion so results cannot reference the wrong category or period, cannot be satisfactory with an open gap, and a cycle cannot complete with unreviewed approved mappings or open high-severity gaps.
- Provides verification queries for mappings without evidence, evidence integrity, result scope mismatches, open gaps, review coverage and category mapping counts.

## Context

SOC 2 is an examination report issued by an independent CPA firm on a service organization's system description and controls against selected AICPA Trust Services Criteria. A Type 2 engagement reports on suitability of design and operating effectiveness of controls throughout a specified period, includes an opinion on operating effectiveness and the auditor's detailed description of tests and results. The TSC does not fix the period length, the audit fee or the control tooling.

The criteria catalog structure is 33 common criteria (CC1.1-CC1.5, CC2.1-CC2.3, CC3.1-CC3.4, CC4.1-CC4.2, CC5.1-CC5.3, CC6.1-CC6.8, CC7.1-CC7.5, CC8.1, CC9.1-CC9.2), plus A1.1-A1.3 for availability, PI1.1-PI1.5 for processing integrity, C1.1-C1.2 for confidentiality and 18 privacy criteria P1.1-P8.1. The common criteria apply across the trust services categories; in the schema's local catalog, common criteria are grouped under `SECURITY` with `family = 'COMMON_CRITERIA'` for review-cycle purposes, and the text notes that the common criteria are part of the complete criteria set for any additional category selected. Mapping rows link a control to one criterion; a control that supports several criteria has several mapping rows.

Accurate engineering mappings for the most commonly tested criteria include:

| Criterion | Criterion focus | Plausible evidence (local example) |
|---|---|---|
| CC6.1 | Logical access security software, infrastructure and architectures over protected information assets | Access control configuration, identity architecture, encryption-at-rest settings when used as a risk mitigation measure |
| CC6.2 | Registering and authorizing new users before credentials and access; removing credentials when no longer authorized | Provisioning approvals, user registration records, deprovisioning tickets and identity logs |
| CC6.3 | Authorizing, modifying or removing access based on roles and responsibilities, least privilege and segregation of duties | Role definitions, access matrices, access review approvals, privileged access approvals |
| CC6.4 | Restricting physical access to facilities and protected information assets | Badge and visitor records, data center oversight evidence for subservice organisations |
| CC6.5 | Discontinuing logical and physical protections over physical assets after data and software recoverability is no longer required | Media sanitization and disposal records, asset retirement approvals |
| CC6.6 | Logical access security measures against threats from outside system boundaries | Boundary firewall rules, remote access controls, network change records |
| CC6.7 | Restricting transmission, movement and removal of information and protecting it during those activities | Transfer logs, encryption-in-transit configuration, removable media controls and approvals |
| CC6.8 | Controls to prevent, detect and act upon introduction of unauthorized or malicious software | Endpoint protections, dependency and artifact scanning, software approval records |
| CC7.1 | Detecting configuration changes that introduce vulnerabilities and susceptibilities to newly discovered vulnerabilities | Configuration change monitoring, vulnerability scan results and advisory review records |
| CC7.2 | Monitoring system components for anomalies and analyzing whether they represent security events | Log collection configuration, alert rules, anomaly analysis and triage records |
| CC7.3 | Evaluating security events to determine whether they could or have resulted in a failure (security incidents) and taking action | Event evaluation and incident classification records |
| CC7.4 | Responding to security incidents through a defined incident-response program | Incident response records, containment, remediation and communications |
| CC7.5 | Identifying, developing and implementing recovery activities after incidents | Recovery actions, post-incident corrective actions |
| CC8.1 | Authorizing, designing, developing or acquiring, configuring, documenting, testing, approving and implementing changes | Pull request approvals, CI test results, deployment approvals and records, emergency changes |
| CC9.2 | Assessing and managing risks associated with vendors and business partners | Vendor risk assessments, review records, contract and report reviews |
| A1.1 | Maintaining, monitoring and evaluating processing capacity and system use | Capacity metrics, scaling records, capacity review sign-offs |
| A1.2 | Environmental protections, software, data backup processes and recovery infrastructure | Backup configuration and test records, recovery environment records, facility oversight |
| A1.3 | Testing recovery plan procedures supporting system recovery | Recovery test plans, results, issue tracking (RTO/RPO targets are local objectives) |
| C1.1 | Identifying and maintaining confidential information | Confidential data inventory, handling procedures, classification and encryption records as local controls |
| C1.2 | Disposing of confidential information | Disposal and destruction records |
| PI1.1-PI1.5 | Data quality objectives and definitions; system inputs; processing; output; storage | Specifications, input validation and reconciliation, processing controls, output checks, storage and archive records |
| P1.1-P8.1 | Privacy notice, choice and consent, collection, use/retention/disposal, access, disclosure and notification, quality, monitoring and enforcement | Privacy notice versions, consent records, request handling logs, disclosure records, complaint handling |

These evidence examples are local choices, not TSC-mandated artifacts. The service auditor determines sampling and test procedures. Evidence should be preserved with provenance, covered time window and digest; storing it in a particular bucket product, keeping it "immutable" in a named cloud service, or using a particular CI step is not a TSC requirement. Automated controls and manual controls can both satisfy criteria; the choice depends on the risk and the described control, and manual controls still need evidence of who performed the review, when and with what result. For subservice organisations, the entity should review the subservice organisation's report and the complementary user entity controls and complementary subservice organisation controls it identifies, and evaluate exceptions and any CUEC failures at the entity.

## 1. Schema — Criteria Catalog, Mappings, Evidence Links, Review Cycles, Results and Gaps

```sql
-- migrations/0017_soc2_controls_mapping.sql
CREATE TABLE IF NOT EXISTS criteria_catalog (
  code     TEXT PRIMARY KEY CHECK (
    code GLOB 'CC[1-9].[1-9]*'
    OR code GLOB 'A1.[1-3]*'
    OR code GLOB 'PI1.[1-5]*'
    OR code GLOB 'C1.[1-2]*'
    OR code GLOB 'P[1-8].[1-9]*'
  ),
  category TEXT NOT NULL CHECK (
    category IN ('SECURITY','AVAILABILITY','PROCESSING_INTEGRITY','CONFIDENTIALITY','PRIVACY')
  ),
  family   TEXT NOT NULL CHECK (
    family IN ('COMMON_CRITERIA','AVAILABILITY','PROCESSING_INTEGRITY','CONFIDENTIALITY','PRIVACY')
  ),
  title    TEXT NOT NULL CHECK (length(trim(title)) > 0),
  CHECK (
    (category = 'SECURITY' AND family = 'COMMON_CRITERIA' AND code GLOB 'CC[1-9]*')
    OR (category = 'AVAILABILITY' AND family = 'AVAILABILITY' AND code GLOB 'A1.*')
    OR (category = 'PROCESSING_INTEGRITY' AND family = 'PROCESSING_INTEGRITY' AND code GLOB 'PI1.*')
    OR (category = 'CONFIDENTIALITY' AND family = 'CONFIDENTIALITY' AND code GLOB 'C1.*')
    OR (category = 'PRIVACY' AND family = 'PRIVACY' AND code GLOB 'P[1-8]*')
  )
);

CREATE TABLE IF NOT EXISTS control_mappings (
  id                  TEXT PRIMARY KEY,
  criterion_code      TEXT NOT NULL REFERENCES criteria_catalog(code),
  control_ref         TEXT NOT NULL CHECK (length(trim(control_ref)) > 0),
  control_description TEXT NOT NULL CHECK (length(trim(control_description)) > 0),
  control_owner       TEXT NOT NULL CHECK (length(trim(control_owner)) > 0),
  status              TEXT NOT NULL CHECK (status IN ('DRAFT','APPROVED','RETIRED')),
  created_at          INTEGER NOT NULL,
  approved_at         INTEGER,
  retired_at          INTEGER,
  UNIQUE (criterion_code, control_ref),
  CHECK (
    (status = 'DRAFT' AND approved_at IS NULL AND retired_at IS NULL)
    OR (status = 'APPROVED' AND approved_at IS NOT NULL AND retired_at IS NULL
        AND approved_at >= created_at)
    OR (status = 'RETIRED' AND approved_at IS NOT NULL AND retired_at IS NOT NULL
        AND approved_at >= created_at AND retired_at >= approved_at)
  )
);

CREATE TABLE IF NOT EXISTS mapping_evidence_links (
  id                   TEXT PRIMARY KEY,
  mapping_id           TEXT NOT NULL REFERENCES control_mappings(id),
  artifact_ref         TEXT NOT NULL CHECK (length(trim(artifact_ref)) > 0),
  artifact_description TEXT NOT NULL CHECK (length(trim(artifact_description)) > 0),
  evidence_source      TEXT NOT NULL CHECK (length(trim(evidence_source)) > 0),
  byte_size            INTEGER NOT NULL CHECK (byte_size >= 0),
  sha256               TEXT NOT NULL CHECK (
    length(sha256) = 64 AND sha256 NOT GLOB '*[^0-9a-f]*'
  ),
  covered_from         INTEGER NOT NULL,
  covered_to           INTEGER NOT NULL,
  collected_at         INTEGER NOT NULL,
  CHECK (covered_to >= covered_from),
  CHECK (covered_to <= collected_at),
  UNIQUE (mapping_id, artifact_ref, sha256)
);

CREATE TABLE IF NOT EXISTS mapping_review_cycles (
  id           TEXT PRIMARY KEY,
  category     TEXT NOT NULL CHECK (
    category IN ('SECURITY','AVAILABILITY','PROCESSING_INTEGRITY','CONFIDENTIALITY','PRIVACY')
  ),
  period_start INTEGER NOT NULL,
  period_end   INTEGER NOT NULL,
  reviewer     TEXT NOT NULL CHECK (length(trim(reviewer)) > 0),
  status       TEXT NOT NULL CHECK (status IN ('PLANNED','IN_PROGRESS','COMPLETED')),
  completed_at INTEGER,
  CHECK (period_end >= period_start),
  CHECK (
    (status = 'COMPLETED' AND completed_at IS NOT NULL AND completed_at >= period_end)
    OR (status IN ('PLANNED','IN_PROGRESS') AND completed_at IS NULL)
  )
);

CREATE TABLE IF NOT EXISTS mapping_review_results (
  id          TEXT PRIMARY KEY,
  cycle_id    TEXT NOT NULL REFERENCES mapping_review_cycles(id),
  mapping_id  TEXT NOT NULL REFERENCES control_mappings(id),
  reviewed_at INTEGER NOT NULL,
  result      TEXT NOT NULL CHECK (result IN ('SATISFACTORY','DEFICIENT','NOT_TESTED')),
  notes       TEXT NOT NULL CHECK (length(trim(notes)) > 0),
  UNIQUE (cycle_id, mapping_id)
);

CREATE TABLE IF NOT EXISTS mapping_gaps (
  id              TEXT PRIMARY KEY,
  mapping_id      TEXT NOT NULL REFERENCES control_mappings(id),
  cycle_id        TEXT REFERENCES mapping_review_cycles(id),
  gap_description TEXT NOT NULL CHECK (length(trim(gap_description)) > 0),
  owner           TEXT NOT NULL CHECK (length(trim(owner)) > 0),
  severity        TEXT NOT NULL CHECK (severity IN ('LOW','MEDIUM','HIGH')),
  status          TEXT NOT NULL CHECK (status IN ('OPEN','IN_PROGRESS','REMEDIATED','ACCEPTED')),
  opened_at       INTEGER NOT NULL,
  closed_at       INTEGER,
  CHECK (
    (status IN ('REMEDIATED','ACCEPTED') AND closed_at IS NOT NULL AND closed_at >= opened_at)
    OR (status IN ('OPEN','IN_PROGRESS') AND closed_at IS NULL)
  )
);

CREATE TRIGGER IF NOT EXISTS trg_mapping_evidence_requires_approved
BEFORE INSERT ON mapping_evidence_links
BEGIN
  SELECT CASE
    WHEN NOT EXISTS (
      SELECT 1 FROM control_mappings m
      WHERE m.id = NEW.mapping_id AND m.status IN ('APPROVED','RETIRED')
    )
    THEN RAISE(ABORT, 'evidence link requires an approved or retired mapping')
  END;
END;

CREATE TRIGGER IF NOT EXISTS trg_mapping_evidence_no_update
BEFORE UPDATE ON mapping_evidence_links
BEGIN
  SELECT RAISE(ABORT, 'mapping_evidence_links is append-only');
END;

CREATE TRIGGER IF NOT EXISTS trg_mapping_evidence_no_delete
BEFORE DELETE ON mapping_evidence_links
BEGIN
  SELECT RAISE(ABORT, 'mapping_evidence_links is append-only');
END;

CREATE TRIGGER IF NOT EXISTS trg_mapping_review_result_scope
BEFORE INSERT ON mapping_review_results
BEGIN
  SELECT CASE
    WHEN NOT EXISTS (
      SELECT 1
      FROM mapping_review_cycles cy
      JOIN control_mappings m ON m.id = NEW.mapping_id
      JOIN criteria_catalog c ON c.code = m.criterion_code
      WHERE cy.id = NEW.cycle_id
        AND cy.status = 'IN_PROGRESS'
        AND m.status = 'APPROVED'
        AND c.category = cy.category
        AND NEW.reviewed_at >= cy.period_start
        AND NEW.reviewed_at <= cy.period_end
    )
    THEN RAISE(ABORT, 'review result must match an in-progress cycle category and period with an approved mapping')
  END;
END;

CREATE TRIGGER IF NOT EXISTS trg_mapping_review_result_satisfactory_guard
BEFORE INSERT ON mapping_review_results
WHEN NEW.result = 'SATISFACTORY'
BEGIN
  SELECT CASE
    WHEN EXISTS (
      SELECT 1 FROM mapping_gaps g
      WHERE g.mapping_id = NEW.mapping_id
        AND g.status IN ('OPEN','IN_PROGRESS')
    )
    THEN RAISE(ABORT, 'satisfactory result requires no open gap on the mapping')
  END;
END;

CREATE TRIGGER IF NOT EXISTS trg_mapping_cycle_complete_guard
BEFORE UPDATE OF status ON mapping_review_cycles
WHEN NEW.status = 'COMPLETED'
BEGIN
  SELECT CASE
    WHEN NOT EXISTS (
      SELECT 1 FROM mapping_review_results r WHERE r.cycle_id = NEW.id
    )
    THEN RAISE(ABORT, 'review cycle requires at least one review result before completion')
    WHEN EXISTS (
      SELECT 1
      FROM control_mappings m
      JOIN criteria_catalog c ON c.code = m.criterion_code
      WHERE c.category = NEW.category
        AND m.status = 'APPROVED'
        AND NOT EXISTS (
          SELECT 1 FROM mapping_review_results r
          WHERE r.cycle_id = NEW.id AND r.mapping_id = m.id
        )
    )
    THEN RAISE(ABORT, 'review cycle completion requires results for all approved mappings in the category')
    WHEN EXISTS (
      SELECT 1
      FROM mapping_gaps g
      JOIN control_mappings m ON m.id = g.mapping_id
      JOIN criteria_catalog c ON c.code = m.criterion_code
      WHERE c.category = NEW.category
        AND g.status IN ('OPEN','IN_PROGRESS')
        AND g.severity = 'HIGH'
    )
    THEN RAISE(ABORT, 'review cycle cannot complete with open high-severity gaps in the category')
  END;
END;

CREATE INDEX IF NOT EXISTS idx_control_mappings_criterion
  ON control_mappings(criterion_code, status);
CREATE INDEX IF NOT EXISTS idx_mapping_evidence_mapping
  ON mapping_evidence_links(mapping_id, covered_from, covered_to);
CREATE INDEX IF NOT EXISTS idx_mapping_cycles_category
  ON mapping_review_cycles(category, period_end);
CREATE INDEX IF NOT EXISTS idx_mapping_results_cycle
  ON mapping_review_results(cycle_id, mapping_id);
CREATE INDEX IF NOT EXISTS idx_mapping_gaps_mapping
  ON mapping_gaps(mapping_id, status, severity);
```

The schema treats the criteria catalog as local reference data: the `category = 'SECURITY'` and `family = 'COMMON_CRITERIA'` pairing groups the CC series for review cycles, while the common criteria remain part of the complete criteria set whenever an additional category is selected. Mappings begin as `DRAFT`, require an approval timestamp to become `APPROVED` and a later retirement timestamp to become `RETIRED`. Evidence can attach only to approved or retired mappings, is append-only, and must carry a lowercase SHA-256 digest with `covered_to <= collected_at`. Review results can attach only to an in-progress cycle whose category matches the mapping's criterion category and whose period contains the review timestamp; a `SATISFACTORY` result is blocked while any gap on the mapping is open or in progress. Completing a cycle requires at least one result, a result for every approved mapping in the category and no open or in-progress high-severity gap in the category.

## 2. TypeScript — Criteria, Mapping, Evidence, Review Cycle, Result and Gap Helpers

```typescript
export {};

type Category =
  | 'SECURITY'
  | 'AVAILABILITY'
  | 'PROCESSING_INTEGRITY'
  | 'CONFIDENTIALITY'
  | 'PRIVACY';
type Family =
  | 'COMMON_CRITERIA'
  | 'AVAILABILITY'
  | 'PROCESSING_INTEGRITY'
  | 'CONFIDENTIALITY'
  | 'PRIVACY';
type ReviewResult = 'SATISFACTORY' | 'DEFICIENT' | 'NOT_TESTED';
type GapSeverity = 'LOW' | 'MEDIUM' | 'HIGH';

interface DbResult<T> {
  results: T[];
  success: boolean;
  meta: { changes: number };
}

interface PreparedStatement {
  bind(...values: unknown[]): PreparedStatement;
  first<T = Record<string, unknown>>(): Promise<T | null>;
  all<T = Record<string, unknown>>(): Promise<{ results: T[] }>;
  run<T = Record<string, unknown>>(): Promise<DbResult<T>>;
}

interface Database {
  prepare(sql: string): PreparedStatement;
  batch<T = Record<string, unknown>>(statements: PreparedStatement[]): Promise<DbResult<T>[]>;
}

interface Env {
  DB: Database;
}

const CODE_PATTERNS: ReadonlyArray<{
  pattern: RegExp;
  category: Category;
  family: Family;
}> = [
  { pattern: /^CC[1-9]\.[1-9]\d*$/, category: 'SECURITY', family: 'COMMON_CRITERIA' },
  { pattern: /^A1\.[1-3]$/, category: 'AVAILABILITY', family: 'AVAILABILITY' },
  { pattern: /^PI1\.[1-5]$/, category: 'PROCESSING_INTEGRITY', family: 'PROCESSING_INTEGRITY' },
  { pattern: /^C1\.[1-2]$/, category: 'CONFIDENTIALITY', family: 'CONFIDENTIALITY' },
  { pattern: /^P[1-8]\.[1-9]\d*$/, category: 'PRIVACY', family: 'PRIVACY' },
];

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

function expectedCatalogPlacement(code: string): { category: Category; family: Family } {
  const normalized = requireText(code, 'code');
  const match = CODE_PATTERNS.find((entry) => entry.pattern.test(normalized));
  if (!match) {
    throw new Error(`unsupported criterion code: ${normalized}`);
  }
  return { category: match.category, family: match.family };
}

async function sha256Hex(content: string): Promise<string> {
  const bytes = new TextEncoder().encode(content);
  const hash = await crypto.subtle.digest('SHA-256', bytes);
  return Array.from(new Uint8Array(hash), (byte) =>
    byte.toString(16).padStart(2, '0'),
  ).join('');
}

export async function registerCriterion(
  env: Env,
  input: { code: string; category: Category; family: Family; title: string },
): Promise<void> {
  const expected = expectedCatalogPlacement(input.code);
  if (expected.category !== input.category || expected.family !== input.family) {
    throw new Error('criterion category and family must match its code series');
  }
  await env.DB.prepare(
    `INSERT INTO criteria_catalog (code, category, family, title)
     VALUES (?, ?, ?, ?)`,
  ).bind(
    input.code,
    input.category,
    input.family,
    requireText(input.title, 'title'),
  ).run();
}

export async function createControlMapping(
  env: Env,
  input: {
    criterionCode: string;
    controlRef: string;
    description: string;
    owner: string;
    createdAt?: number;
  },
): Promise<string> {
  const criterion = await env.DB.prepare(
    `SELECT code FROM criteria_catalog WHERE code = ?`,
  ).bind(requireText(input.criterionCode, 'criterionCode')).first<{ code: string }>();
  if (!criterion) {
    throw new Error('criterion is not registered in criteria_catalog');
  }
  const id = crypto.randomUUID();
  await env.DB.prepare(
    `INSERT INTO control_mappings
       (id, criterion_code, control_ref, control_description, control_owner,
        status, created_at)
     VALUES (?, ?, ?, ?, ?, 'DRAFT', ?)`,
  ).bind(
    id,
    criterion.code,
    requireText(input.controlRef, 'controlRef'),
    requireText(input.description, 'description'),
    requireText(input.owner, 'owner'),
    input.createdAt ?? epochSeconds(),
  ).run();
  return id;
}

export async function approveControlMapping(
  env: Env,
  input: { mappingId: string; approvedAt?: number },
): Promise<void> {
  const approvedAt = input.approvedAt ?? epochSeconds();
  const result = await env.DB.prepare(
    `UPDATE control_mappings
     SET status = 'APPROVED', approved_at = ?
     WHERE id = ? AND status = 'DRAFT' AND created_at <= ?
     RETURNING id`,
  ).bind(approvedAt, input.mappingId, approvedAt).run<{ id: string }>();
  if (result.meta.changes !== 1) {
    throw new Error('mapping not found, not DRAFT or approvedAt precedes creation');
  }
}

export async function retireControlMapping(
  env: Env,
  input: { mappingId: string; retiredAt?: number },
): Promise<void> {
  const retiredAt = input.retiredAt ?? epochSeconds();
  const row = await env.DB.prepare(
    `SELECT id, approved_at FROM control_mappings WHERE id = ?`,
  ).bind(input.mappingId).first<{ id: string; approved_at: number | null }>();
  if (!row) {
    throw new Error('mapping not found');
  }
  if (row.approved_at !== null && retiredAt < row.approved_at) {
    throw new Error('retiredAt must not be earlier than approvedAt');
  }
  const result = await env.DB.prepare(
    `UPDATE control_mappings SET status = 'RETIRED', retired_at = ?
     WHERE id = ? AND status = 'APPROVED'
     RETURNING id`,
  ).bind(retiredAt, row.id).run<{ id: string }>();
  if (result.meta.changes !== 1) {
    throw new Error('mapping not found or not APPROVED');
  }
}

export async function linkMappingEvidence(
  env: Env,
  input: {
    mappingId: string;
    artifactRef: string;
    description: string;
    evidenceSource: string;
    content: string;
    coveredFrom: number;
    coveredTo: number;
    collectedAt?: number;
  },
): Promise<{ evidenceId: string; sha256: string; byteSize: number }> {
  if (input.coveredTo < input.coveredFrom) {
    throw new Error('coveredTo must not be earlier than coveredFrom');
  }
  const collectedAt = input.collectedAt ?? epochSeconds();
  if (collectedAt < input.coveredTo) {
    throw new Error('collectedAt must not be earlier than coveredTo');
  }
  const mapping = await env.DB.prepare(
    `SELECT id, status FROM control_mappings WHERE id = ?`,
  ).bind(input.mappingId).first<{ id: string; status: string }>();
  if (!mapping || (mapping.status !== 'APPROVED' && mapping.status !== 'RETIRED')) {
    throw new Error('evidence link requires an approved or retired mapping');
  }
  const bytes = new TextEncoder().encode(input.content);
  const digest = await sha256Hex(input.content);
  if (!/^[0-9a-f]{64}$/.test(digest)) {
    throw new Error('SHA-256 digest is malformed');
  }
  const evidenceId = crypto.randomUUID();
  await env.DB.prepare(
    `INSERT INTO mapping_evidence_links
       (id, mapping_id, artifact_ref, artifact_description, evidence_source,
        byte_size, sha256, covered_from, covered_to, collected_at)
     VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)`,
  ).bind(
    evidenceId,
    mapping.id,
    requireText(input.artifactRef, 'artifactRef'),
    requireText(input.description, 'description'),
    requireText(input.evidenceSource, 'evidenceSource'),
    bytes.length,
    digest,
    input.coveredFrom,
    input.coveredTo,
    collectedAt,
  ).run();
  return { evidenceId, sha256: digest, byteSize: bytes.length };
}

export async function createReviewCycle(
  env: Env,
  input: {
    category: Category;
    periodStart: number;
    periodEnd: number;
    reviewer: string;
  },
): Promise<string> {
  if (input.periodEnd < input.periodStart) {
    throw new Error('periodEnd must not be earlier than periodStart');
  }
  const id = crypto.randomUUID();
  await env.DB.prepare(
    `INSERT INTO mapping_review_cycles
       (id, category, period_start, period_end, reviewer, status)
     VALUES (?, ?, ?, ?, ?, 'PLANNED')`,
  ).bind(
    id,
    input.category,
    input.periodStart,
    input.periodEnd,
    requireText(input.reviewer, 'reviewer'),
  ).run();
  return id;
}

export async function startReviewCycle(
  env: Env,
  input: { cycleId: string },
): Promise<void> {
  const result = await env.DB.prepare(
    `UPDATE mapping_review_cycles SET status = 'IN_PROGRESS'
     WHERE id = ? AND status = 'PLANNED'
     RETURNING id`,
  ).bind(input.cycleId).run<{ id: string }>();
  if (result.meta.changes !== 1) {
    throw new Error('review cycle not found or not PLANNED');
  }
}

export async function recordMappingReviewResult(
  env: Env,
  input: {
    cycleId: string;
    mappingId: string;
    result: ReviewResult;
    notes: string;
    reviewedAt?: number;
  },
): Promise<string> {
  const id = crypto.randomUUID();
  await env.DB.prepare(
    `INSERT INTO mapping_review_results
       (id, cycle_id, mapping_id, reviewed_at, result, notes)
     VALUES (?, ?, ?, ?, ?, ?)`,
  ).bind(
    id,
    input.cycleId,
    input.mappingId,
    input.reviewedAt ?? epochSeconds(),
    input.result,
    requireText(input.notes, 'notes'),
  ).run();
  return id;
}

export async function completeReviewCycle(
  env: Env,
  input: { cycleId: string; completedAt?: number },
): Promise<void> {
  const completedAt = input.completedAt ?? epochSeconds();
  const cycle = await env.DB.prepare(
    `SELECT id, period_end, status FROM mapping_review_cycles WHERE id = ?`,
  ).bind(input.cycleId).first<{ id: string; period_end: number; status: string }>();
  if (!cycle || cycle.status !== 'IN_PROGRESS') {
    throw new Error('review cycle not found or not IN_PROGRESS');
  }
  if (completedAt < cycle.period_end) {
    throw new Error('completedAt must not be earlier than periodEnd');
  }
  const result = await env.DB.prepare(
    `UPDATE mapping_review_cycles
     SET status = 'COMPLETED', completed_at = ?
     WHERE id = ? AND status = 'IN_PROGRESS'
     RETURNING id`,
  ).bind(completedAt, cycle.id).run<{ id: string }>();
  if (result.meta.changes !== 1) {
    throw new Error('review cycle completion failed');
  }
}

export async function openMappingGap(
  env: Env,
  input: {
    mappingId: string;
    cycleId?: string | null;
    description: string;
    owner: string;
    severity: GapSeverity;
    openedAt?: number;
  },
): Promise<string> {
  const mapping = await env.DB.prepare(
    `SELECT id FROM control_mappings WHERE id = ?`,
  ).bind(input.mappingId).first<{ id: string }>();
  if (!mapping) {
    throw new Error('mapping not found');
  }
  const id = crypto.randomUUID();
  await env.DB.prepare(
    `INSERT INTO mapping_gaps
       (id, mapping_id, cycle_id, gap_description, owner, severity, status, opened_at)
     VALUES (?, ?, ?, ?, ?, ?, 'OPEN', ?)`,
  ).bind(
    id,
    mapping.id,
    input.cycleId ?? null,
    requireText(input.description, 'description'),
    requireText(input.owner, 'owner'),
    input.severity,
    input.openedAt ?? epochSeconds(),
  ).run();
  return id;
}

export async function closeMappingGap(
  env: Env,
  input: { gapId: string; status: 'REMEDIATED' | 'ACCEPTED'; closedAt?: number },
): Promise<void> {
  const closedAt = input.closedAt ?? epochSeconds();
  const result = await env.DB.prepare(
    `UPDATE mapping_gaps
     SET status = ?, closed_at = ?
     WHERE id = ? AND status IN ('OPEN','IN_PROGRESS') AND closed_at IS NULL
     RETURNING id`,
  ).bind(input.status, closedAt, input.gapId).run<{ id: string }>();
  if (result.meta.changes !== 1) {
    throw new Error('gap not found or already closed');
  }
}
```

`registerCriterion` validates that the category and family match the criterion code series. `createControlMapping` requires the criterion to exist in the catalog, and mappings move from `DRAFT` to `APPROVED` to `RETIRED` with timestamps checked against creation and approval. `linkMappingEvidence` hashes the exact content passed with SHA-256, records the byte length from `TextEncoder` and relies on the trigger to restrict evidence to approved or retired mappings. Review result insertion relies on the scope trigger for cycle status, category and period, and the satisfactory guard for open gaps; `completeReviewCycle` relies on the completion trigger for coverage and high-gap checks.

## 3. Verification

```sql
SELECT m.id, m.criterion_code, c.category, c.family, m.control_ref, m.status,
       m.created_at, m.approved_at, m.retired_at,
       CASE
         WHEN c.code IS NULL THEN 'MISSING_CATALOG_ENTRY'
         WHEN m.status = 'APPROVED' AND m.approved_at IS NULL
           THEN 'APPROVED_WITHOUT_TIMESTAMP'
         WHEN m.status = 'DRAFT' AND m.approved_at IS NOT NULL
           THEN 'DRAFT_WITH_APPROVAL'
         ELSE 'OK'
       END AS mapping_check
FROM control_mappings m
LEFT JOIN criteria_catalog c ON c.code = m.criterion_code
ORDER BY c.category, m.criterion_code, m.control_ref;
```

```sql
SELECT m.id, m.criterion_code, m.control_ref, m.control_owner, m.status,
       (SELECT COUNT(*) FROM mapping_evidence_links e WHERE e.mapping_id = m.id) AS evidence_links,
       (SELECT COUNT(*) FROM mapping_review_results r WHERE r.mapping_id = m.id) AS review_results
FROM control_mappings m
WHERE m.status = 'APPROVED'
  AND NOT EXISTS (
    SELECT 1 FROM mapping_evidence_links e WHERE e.mapping_id = m.id
  )
ORDER BY m.criterion_code, m.control_ref;
```

```sql
SELECT e.id, e.mapping_id, m.criterion_code, e.artifact_ref, e.evidence_source,
       e.covered_from, e.covered_to, e.collected_at, e.sha256,
       CASE
         WHEN length(e.sha256) != 64 OR e.sha256 GLOB '*[^0-9a-f]*' THEN 'BAD_DIGEST'
         WHEN e.covered_to < e.covered_from THEN 'BAD_COVERAGE'
         WHEN e.covered_to > e.collected_at THEN 'COLLECTED_BEFORE_COVERAGE_END'
         ELSE 'OK'
       END AS evidence_check
FROM mapping_evidence_links e
JOIN control_mappings m ON m.id = e.mapping_id
WHERE length(e.sha256) != 64
   OR e.sha256 GLOB '*[^0-9a-f]*'
   OR e.covered_to < e.covered_from
   OR e.covered_to > e.collected_at
ORDER BY e.collected_at;
```

```sql
SELECT r.id, r.cycle_id, cy.category AS cycle_category, cy.period_start, cy.period_end,
       r.mapping_id, m.criterion_code, c.category AS criterion_category,
       r.reviewed_at, r.result,
       CASE
         WHEN c.code IS NULL THEN 'MISSING_CATALOG_ENTRY'
         WHEN c.category != cy.category THEN 'CATEGORY_MISMATCH'
         WHEN r.reviewed_at < cy.period_start OR r.reviewed_at > cy.period_end
           THEN 'OUTSIDE_CYCLE_PERIOD'
         WHEN r.result = 'SATISFACTORY'
          AND EXISTS (
            SELECT 1 FROM mapping_gaps g
            WHERE g.mapping_id = r.mapping_id
              AND g.status IN ('OPEN','IN_PROGRESS')
          ) THEN 'SATISFACTORY_WITH_OPEN_GAP'
         ELSE 'OK'
       END AS result_check
FROM mapping_review_results r
JOIN mapping_review_cycles cy ON cy.id = r.cycle_id
JOIN control_mappings m ON m.id = r.mapping_id
LEFT JOIN criteria_catalog c ON c.code = m.criterion_code
WHERE c.code IS NULL
   OR c.category != cy.category
   OR r.reviewed_at < cy.period_start
   OR r.reviewed_at > cy.period_end
   OR (r.result = 'SATISFACTORY'
       AND EXISTS (
         SELECT 1 FROM mapping_gaps g
         WHERE g.mapping_id = r.mapping_id
           AND g.status IN ('OPEN','IN_PROGRESS')
       ))
ORDER BY r.reviewed_at;
```

```sql
SELECT g.id, g.mapping_id, m.criterion_code, c.category, g.cycle_id,
       g.severity, g.status, g.owner, g.opened_at, g.closed_at, g.gap_description
FROM mapping_gaps g
JOIN control_mappings m ON m.id = g.mapping_id
LEFT JOIN criteria_catalog c ON c.code = m.criterion_code
WHERE g.status IN ('OPEN','IN_PROGRESS')
ORDER BY CASE g.severity WHEN 'HIGH' THEN 1 WHEN 'MEDIUM' THEN 2 ELSE 3 END,
         g.opened_at, g.id;
```

```sql
SELECT cy.id, cy.category, cy.period_start, cy.period_end, cy.reviewer,
       cy.status, cy.completed_at,
       (SELECT COUNT(*)
        FROM control_mappings m
        JOIN criteria_catalog c ON c.code = m.criterion_code
        WHERE c.category = cy.category AND m.status = 'APPROVED') AS approved_mappings,
       (SELECT COUNT(*) FROM mapping_review_results r WHERE r.cycle_id = cy.id) AS results,
       (SELECT COUNT(*)
        FROM mapping_gaps g
        JOIN control_mappings m ON m.id = g.mapping_id
        JOIN criteria_catalog c ON c.code = m.criterion_code
        WHERE c.category = cy.category
          AND g.status IN ('OPEN','IN_PROGRESS')) AS open_gaps
FROM mapping_review_cycles cy
ORDER BY cy.period_end, cy.id;
```

## Anti-patterns

- Copying the old mapping table that equated CC6.6 with TLS 1.2+, CC6.7 with encryption at rest, CC7.2 with incident tickets, CC6.3 with 24-hour removal or A1.2 with DR test results. Read the criteria statement and map the control to what the criterion actually says; encryption and classification are points of focus or local choices, not the criterion text.
- Treating a spreadsheet mapping as sufficient without approved controls, evidence links and review results. Each approved mapping should identify the control, owner and evidence that shows operation during the period.
- Storing evidence in a named "immutable S3 bucket" or specific CI export step as if the TSC required it. Evidence storage and collection tooling are local choices; preserve provenance, scope, covered window and digest, and follow the engagement's evidence requests.
- Claiming automated controls are preferred over manual ones or that management review requires sign-off instead of minutes (or vice versa). Both designs can satisfy criteria when properly operated and evidenced; the auditor tests the described control and evidence.
- Assuming a cloud provider's SOC 2 report covers the entity's controls or that every provider publishes one. A subservice organisation's report covers its controls; the entity should review the report, complementary user entity controls and subservice organisation controls and evaluate exceptions for its own system.
- Recorded `SATISFACTORY` results while gaps are open, or completing a review cycle while approved mappings in the category are unreviewed or high-severity gaps remain. The triggers block these states; resolve gaps or record `DEFICIENT` and remediation actions.

## Gotchas

- The AICPA TSC does not fix the Type 2 period at 6-12 months. The examination period is specified in the engagement; evidence links record the covered window so the team can verify coverage against the actual engagement period rather than assuming an annual cycle.
- The criteria catalog groups CC criteria under `category = 'SECURITY'` and `family = 'COMMON_CRITERIA'` for local review cycles. The TSC common criteria are part of the complete criteria set for any additional category selected; when reviewing an availability, processing integrity, confidentiality or privacy engagement, include the common criteria mappings and the category mappings in the relevant scope.
- Evidence links require an approved or retired mapping. Create and approve the mapping before linking evidence; draft mappings are rejected by the trigger. Evidence rows are append-only and require `covered_to <= collected_at`; re-collection creates a new evidence row rather than editing the old one.
- The SHA-256 helper hashes the exact JavaScript string passed and computes byte size with `TextEncoder`. Multibyte UTF-8 content must be hashed and sized as bytes; for binary artifacts compute digest and size over the raw bytes in the collector and record matching values.
- `trg_mapping_review_result_scope` requires the cycle status to be `IN_PROGRESS`, the mapping status to be `APPROVED` and the criterion category to match the cycle category, and it requires `reviewed_at` within the cycle period. Use `startReviewCycle` before recording results and ensure the cycle period spans the review dates.
- A `SATISFACTORY` result is blocked while any gap on the mapping is open or in progress, even a low-severity gap. Close or accept the gap first or record `DEFICIENT` with notes. Cycle completion additionally requires at least one result, results for every approved mapping in the category and no open or in-progress high-severity gap in the category.
- Review results and approval events are local records; they do not replace the service auditor's tests and samples. Verification queries surface legacy or bypassed records, including result rows with mismatched categories or periods and approved mappings without evidence.
- D1 limits include 100 bound parameters per statement, 100 KB SQL text, 2 MB per row and 30-second query duration. Evidence content is stored externally with `artifact_ref` and digest; D1 stores metadata only.

## Related

- [SOC 2 compliance overview](soc2-compliance.md)
- [SOC 2 Type 2 controls engineering](soc2-type2-controls-engineering.md)
- [SOC 2 Type II audit preparation](soc2-type-ii-audit-preparation.md)
- [SOC 2 Type 1 vs Type 2 certification path](soc2-type1-vs-type2-certification-path.md)
- [SOC 2 CC6 logical access controls](soc2-cc6-logical-access-controls.md)
- [SOC 2 CC7 system operations](soc2-cc7-system-operations.md)
- [SOC 2 CC8 change management](soc2-cc8-change-management.md)

## Sources

- AICPA 2017 Trust Services Criteria (with revised points of focus 2022): https://www.aicpa-cima.com/resources/download/2017-trust-services-criteria-with-revised-points-of-focus-2022
- AICPA Trust Services Criteria resource page: https://www.aicpa-cima.com/resources/article/2017-trust-services-criteria-with-revised-points-of-focus-2022
- AICPA SOC 2 audit and assurance topic: https://www.aicpa-cima.com/topic/audit-assurance/audit-and-assurance-greater-than-soc-2/
- AICPA SOC suite of services: https://www.aicpa-cima.com/resources/landing/system-and-organization-controls-soc-suite-of-services
- AICPA maintaining high standards for SOC engagements: https://www.aicpa-cima.com/professional-insights/video/maintaining-high-standards-for-soc-engagements
- Cloudflare D1 SQL statements: https://developers.cloudflare.com/d1/sql-api/sql-statements/
- Cloudflare D1 platform limits: https://developers.cloudflare.com/d1/platform/limits/
