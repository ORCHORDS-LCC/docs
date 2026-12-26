# SOC 2 Type II Controls for Engineering Teams

**Date:** 2026-08-17
**Author:** the platform team
**Status:** published

## Status correction

Corrected on 2026-12-26 against the AICPA 2017 Trust Services Criteria with revised points of focus (2022), the AICPA SOC 2 guidance pages and Cloudflare D1 documentation.

Earlier revisions described SOC 2 as an "AICPA attestation framework", published a Type I versus Type II comparison table with typical costs of $15k-$30k and $30k-$80k+ and a 6-12-month Type II period, stated that prospects almost always require Type II, reduced CC6.1 to restricting access to authorized users, treated CC6.3 least privilege as satisfied by CODEOWNERS, mislabeled CC7.1 as detecting and monitoring vulnerabilities and configuration drift and CC7.2 as incidents being identified, reported and remediated, listed specific tools (Dependabot, Snyk, Trivy, Datadog, Splunk, Panther, Cloudflare Health Checks, PagerDuty, OpsGenie) as tooling requirements, prescribed monthly dependency scan reports, incident ticket timestamps, on-call rotation evidence and tabletop exercises, claimed a 90-day export satisfies most Type II audit requests, included a GitHub Actions manual-approval deploy gate and a vendor record example pointing at trust.cloudflare.com, compared compliance automation vendors with annual costs, claimed auditors often request 25 of the last 90 deployments, and asserted that a prior auditor's Type II report is not transferable and changing firms starts a new observation period. None of those prices, fixed periods, tool requirements, cadences, sampling rules, vendor names or transferability claims is stated by the AICPA TSC. The TSC defines criteria and conditional points of focus; the service auditor designs testing and sampling; management designs controls and describes them in the system description. A new service auditor performs its own planning and must satisfy itself, taking into account prior auditor work only through applicable procedures and communications, and a change of firm does not automatically start or forbid a new observation period. The card now maps engineering controls to exact criteria through a normalized link table, records operating tests, evidence with SHA-256 digests, gaps and reviews with review guards, TypeScript helpers and six Verification SQL queries.

- **Criteria, not checklists:** the card quotes the criteria for CC6.1-CC6.8, CC7.1-CC7.5, CC8.1 and CC9.2 and links each engineering control to the criteria it supports with a rationale. Products, cadence, sample sizes and retention periods are local choices.
- **Points of focus are conditional:** MFA, encryption, logging, software testing, incident communication and vulnerability scanning are points of focus that apply as appropriate to the entity's risk mitigation strategy and system description, not universal mandates for a named tool or TLS version.
- **Auditor determines testing:** the service auditor determines sampling, test procedures, sample sizes and evidence requests. The entity should preserve evidence across the specified examination period with provenance rather than rely on a 90-day export or a fixed "25 of 90 deployments" expectation.
- **Change of auditor:** a report is engagement-specific. A new CPA firm must perform its own risk assessment and testing; prior-auditor reports and work may inform planning only through the applicable professional standards and communications, and changing firms does not itself reset the period or require a new observation window.
- **Code and evidence:** replaced the checklists, tool tables and vendor catalog with `engineering_controls`, `control_criterion_links`, `control_evidence`, `control_operating_tests`, `control_gaps` and `control_reviews`, TypeScript helpers and six Verification SQL queries. Evidence and reviews are append-only; a PASS review requires no open high-severity gap and evidence covering the review period.

## Symptom / Use-case

An enterprise prospect requests a SOC 2 Type II report. The engineering team needs to know which Trust Services Criteria its day-to-day controls actually support, how to document those links accurately, what evidence each control produces across the examination period, which tests show operating effectiveness, and how to track gaps without pretending a fixed checklist is the AICPA requirement. They need a register that:

- Lists engineering controls with owner, cadence, status and statement.
- Links each control to one or more criteria with a rationale and validates criterion codes against the TSC set.
- Records evidence artifacts with digest, size, source, covered window and collection time, append-only.
- Records operating tests with sample window, sample size, exceptions count and conclusion.
- Tracks gaps linked to a control and criterion through closure.
- Records control reviews while blocking a PASS conclusion when a high-severity gap is open or no evidence covers the review period.
- Provides verification queries for criteria mapping gaps, missing evidence or tests, exceptions, evidence integrity, open gaps and unsupported PASS reviews.

## Context

AICPA TSC paragraph .16 states that a Type 2 SOC 2 engagement reports on the suitability of design and operating effectiveness of controls included in management's description of a service organization's system relevant to one or more trust services criteria throughout a specified period, and includes an opinion on operating effectiveness plus a detailed description of the service auditor's tests of controls and results. A Type 1 engagement addresses the same subject matter but does not include an operating-effectiveness opinion or a detailed description of tests and results. SOC 2 is an examination report issued by an independent CPA firm, not a certification, and the TSC does not fix the period length, fee, audit duration or firm choice.

The criteria most directly supported by engineering controls are in the common criteria series CC6, CC7 and CC8, with CC9.2 for vendor risks and CC4.1-CC4.2 for ongoing monitoring and deficiency evaluation. The criteria state outcomes, not prescribed tools:

- **CC6.1:** the entity implements logical access security software, infrastructure and architectures over protected information assets to protect them from security events. Points of focus include user authentication, multifactor authentication and encryption of data at rest when appropriate based on the risk mitigation strategy.
- **CC6.2:** before issuing system credentials and granting system access, the entity registers and authorizes new internal and external users whose access is administered by the entity; user credentials are removed when access is no longer authorized.
- **CC6.3:** the entity authorizes, modifies or removes access to data, software, functions and other protected information assets based on roles, responsibilities or system design and changes, considering least privilege and segregation of duties.
- **CC6.4:** the entity restricts physical access to facilities and protected information assets to authorized personnel.
- **CC6.5:** the entity discontinues logical and physical protections over physical assets only after the ability to read or recover data and software has been diminished and is no longer required.
- **CC6.6:** the entity implements logical access security measures to protect against threats from sources outside its system boundaries.
- **CC6.7:** the entity restricts the transmission, movement and removal of information to authorized internal and external users and processes and protects it during transmission, movement or removal.
- **CC6.8:** the entity implements controls to prevent or detect and act upon the introduction of unauthorized or malicious software.
- **CC7.1:** the entity uses detection and monitoring procedures to identify changes to configurations that result in the introduction of new vulnerabilities and susceptibilities to newly discovered vulnerabilities.
- **CC7.2:** the entity monitors system components and the operation of those components for anomalies indicative of malicious acts, natural disasters and errors, and analyzes anomalies to determine whether they represent security events.
- **CC7.3:** the entity evaluates security events to determine whether they could or have resulted in a failure to meet its objectives (security incidents) and, if so, takes actions to prevent or address such failures.
- **CC7.4:** the entity responds to identified security incidents by executing a defined incident-response program to understand, contain, remediate and communicate security incidents as appropriate.
- **CC7.5:** the entity identifies, develops and implements activities to recover from identified security incidents.
- **CC8.1:** the entity authorizes, designs, develops or acquires, configures, documents, tests, approves and implements changes to infrastructure, data, software and procedures to meet its objectives.
- **CC9.2:** the entity assesses and manages risks associated with vendors and business partners.

Engineering controls that commonly map to these criteria include identity-provider-backed provisioning and deprovisioning (CC6.2, CC6.3), role-based access and periodic access review (CC6.3), network and external access protections (CC6.6), encryption and transfer controls for data movement (CC6.7), endpoint or code-dependency protections against malicious software (CC6.8), configuration and vulnerability monitoring (CC7.1), logging and anomaly review (CC7.2), security event triage and incident response (CC7.3, CC7.4), recovery activities (CC7.5), code review, automated tests, change approval and deployment records (CC8.1), and third-party component reviews (CC9.2). The control descriptions in the system description should match what actually operates; tools such as source control, CI, ticketing, logging or scanning are local selections.

Evidence should show that the described control operated during the examination period: access approvals and revocations, role assignments and review sign-offs, change tickets or pull requests with approvals and tests, deployment records, configuration and vulnerability monitoring results, incident records, recovery tests and vendor review records. Evidence artifacts are recorded with a lowercase SHA-256 digest of the exact bytes stored, the covered time window, collection timestamp and collector. Screenshots or exports without scope or timestamp context are weak; an export can be valid when its source, scope, completeness and integrity are verifiable. The service auditor chooses samples and procedures; internal tests recorded in this schema are local measures of operating effectiveness, not a substitute for the auditor's examination.

## 1. Schema — Controls, Criteria Links, Evidence, Tests, Gaps and Reviews

```sql
-- migrations/0016_soc2_engineering_controls.sql
CREATE TABLE IF NOT EXISTS engineering_controls (
  id                TEXT PRIMARY KEY,
  control_ref       TEXT NOT NULL UNIQUE CHECK (length(trim(control_ref)) > 0),
  title             TEXT NOT NULL CHECK (length(trim(title)) > 0),
  control_statement TEXT NOT NULL CHECK (length(trim(control_statement)) > 0),
  owner             TEXT NOT NULL CHECK (length(trim(owner)) > 0),
  operating_cadence TEXT NOT NULL CHECK (
    operating_cadence IN ('PER_EVENT','DAILY','WEEKLY','MONTHLY','QUARTERLY','ANNUAL','AD_HOC')
  ),
  status            TEXT NOT NULL CHECK (status IN ('DESIGNED','OPERATING','RETIRED')),
  implemented_at    INTEGER,
  retired_at        INTEGER,
  created_at        INTEGER NOT NULL,
  CHECK (
    (status = 'DESIGNED' AND implemented_at IS NULL AND retired_at IS NULL)
    OR (status = 'OPERATING' AND implemented_at IS NOT NULL AND retired_at IS NULL)
    OR (status = 'RETIRED' AND retired_at IS NOT NULL
        AND (implemented_at IS NULL OR retired_at >= implemented_at))
  )
);

CREATE TABLE IF NOT EXISTS control_criterion_links (
  control_id     TEXT NOT NULL REFERENCES engineering_controls(id),
  criterion_code TEXT NOT NULL CHECK (
    criterion_code GLOB 'CC[1-9].[1-9]*'
    OR criterion_code GLOB 'A1.[1-3]*'
    OR criterion_code GLOB 'PI1.[1-5]*'
    OR criterion_code GLOB 'C1.[1-2]*'
    OR criterion_code GLOB 'P[1-8].[1-9]*'
  ),
  rationale      TEXT NOT NULL CHECK (length(trim(rationale)) > 0),
  linked_at      INTEGER NOT NULL,
  PRIMARY KEY (control_id, criterion_code)
);

CREATE TABLE IF NOT EXISTS control_evidence (
  id            TEXT PRIMARY KEY,
  control_id    TEXT NOT NULL REFERENCES engineering_controls(id),
  evidence_kind TEXT NOT NULL CHECK (
    evidence_kind IN (
      'LOG_EXPORT','TICKET','REVIEW_SIGN_OFF','CONFIGURATION_SNAPSHOT','TEST_RESULT','OTHER'
    )
  ),
  source_ref    TEXT NOT NULL CHECK (length(trim(source_ref)) > 0),
  byte_size     INTEGER NOT NULL CHECK (byte_size >= 0),
  sha256        TEXT NOT NULL CHECK (
    length(sha256) = 64 AND sha256 NOT GLOB '*[^0-9a-f]*'
  ),
  covered_from  INTEGER NOT NULL,
  covered_to    INTEGER NOT NULL,
  collected_at  INTEGER NOT NULL,
  collector     TEXT NOT NULL CHECK (length(trim(collector)) > 0),
  UNIQUE (control_id, source_ref, sha256),
  CHECK (covered_to >= covered_from),
  CHECK (covered_to <= collected_at)
);

CREATE TABLE IF NOT EXISTS control_operating_tests (
  id               TEXT PRIMARY KEY,
  control_id       TEXT NOT NULL REFERENCES engineering_controls(id),
  tested_at        INTEGER NOT NULL,
  tested_by        TEXT NOT NULL CHECK (length(trim(tested_by)) > 0),
  sample_size      INTEGER NOT NULL CHECK (sample_size > 0),
  sample_from      INTEGER NOT NULL,
  sample_to        INTEGER NOT NULL,
  exceptions_found INTEGER NOT NULL CHECK (
    exceptions_found >= 0 AND exceptions_found <= sample_size
  ),
  conclusion       TEXT NOT NULL CHECK (conclusion IN ('EFFECTIVE','DEFICIENT','INCONCLUSIVE')),
  notes            TEXT NOT NULL CHECK (length(trim(notes)) > 0),
  CHECK (sample_to >= sample_from),
  CHECK (tested_at >= sample_to)
);

CREATE TABLE IF NOT EXISTS control_gaps (
  id              TEXT PRIMARY KEY,
  control_id      TEXT NOT NULL REFERENCES engineering_controls(id),
  criterion_code  TEXT NOT NULL CHECK (length(trim(criterion_code)) > 0),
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

CREATE TABLE IF NOT EXISTS control_reviews (
  id           TEXT PRIMARY KEY,
  control_id   TEXT NOT NULL REFERENCES engineering_controls(id),
  reviewed_at  INTEGER NOT NULL,
  reviewer     TEXT NOT NULL CHECK (length(trim(reviewer)) > 0),
  period_start INTEGER NOT NULL,
  period_end   INTEGER NOT NULL,
  conclusion   TEXT NOT NULL CHECK (conclusion IN ('PASS','EXCEPTION')),
  notes        TEXT NOT NULL CHECK (length(trim(notes)) > 0),
  CHECK (period_end >= period_start),
  CHECK (reviewed_at >= period_end)
);

CREATE TRIGGER IF NOT EXISTS trg_control_evidence_no_update
BEFORE UPDATE ON control_evidence
BEGIN
  SELECT RAISE(ABORT, 'control_evidence is append-only');
END;

CREATE TRIGGER IF NOT EXISTS trg_control_evidence_no_delete
BEFORE DELETE ON control_evidence
BEGIN
  SELECT RAISE(ABORT, 'control_evidence is append-only');
END;

CREATE TRIGGER IF NOT EXISTS trg_control_reviews_no_update
BEFORE UPDATE ON control_reviews
BEGIN
  SELECT RAISE(ABORT, 'control_reviews is append-only');
END;

CREATE TRIGGER IF NOT EXISTS trg_control_reviews_no_delete
BEFORE DELETE ON control_reviews
BEGIN
  SELECT RAISE(ABORT, 'control_reviews is append-only');
END;

CREATE TRIGGER IF NOT EXISTS trg_control_gap_criterion_link
BEFORE INSERT ON control_gaps
BEGIN
  SELECT CASE
    WHEN NOT EXISTS (
      SELECT 1
      FROM control_criterion_links l
      WHERE l.control_id = NEW.control_id
        AND l.criterion_code = NEW.criterion_code
    )
    THEN RAISE(ABORT, 'gap criterion must be linked to the control')
  END;
END;

CREATE TRIGGER IF NOT EXISTS trg_control_review_pass_guard
BEFORE INSERT ON control_reviews
BEGIN
  SELECT CASE
    WHEN NEW.conclusion = 'PASS' AND (
      EXISTS (
        SELECT 1 FROM control_gaps g
        WHERE g.control_id = NEW.control_id
          AND g.severity = 'HIGH'
          AND g.status IN ('OPEN','IN_PROGRESS')
      )
      OR NOT EXISTS (
        SELECT 1 FROM control_evidence e
        WHERE e.control_id = NEW.control_id
          AND e.covered_from <= NEW.period_end
          AND e.covered_to >= NEW.period_start
      )
    )
    THEN RAISE(ABORT, 'PASS review requires no open high gaps and evidence covering the review period')
  END;
END;

CREATE INDEX IF NOT EXISTS idx_control_links_criterion
  ON control_criterion_links(criterion_code, control_id);
CREATE INDEX IF NOT EXISTS idx_control_evidence_control
  ON control_evidence(control_id, covered_from, covered_to);
CREATE INDEX IF NOT EXISTS idx_control_tests_control
  ON control_operating_tests(control_id, tested_at);
CREATE INDEX IF NOT EXISTS idx_control_gaps_control
  ON control_gaps(control_id, status, severity);
CREATE INDEX IF NOT EXISTS idx_control_reviews_control
  ON control_reviews(control_id, reviewed_at);
```

Controls begin as `DESIGNED`, move to `OPERATING` with an `implemented_at` timestamp and can be `RETIRED` with a timestamp. A control can link to multiple criteria. Evidence, operating tests and reviews are stored as separate records; evidence and reviews are append-only. Gap criterion codes must already be linked to the control. The PASS review trigger requires that no open or in-progress high-severity gap exists for the control and that at least one evidence record's coverage window overlaps the review period.

## 2. TypeScript — Control, Criteria Link, Evidence, Test, Gap and Review Helpers

```typescript
export {};

type OperatingCadence =
  | 'PER_EVENT'
  | 'DAILY'
  | 'WEEKLY'
  | 'MONTHLY'
  | 'QUARTERLY'
  | 'ANNUAL'
  | 'AD_HOC';
type ControlStatus = 'DESIGNED' | 'OPERATING' | 'RETIRED';
type EvidenceKind =
  | 'LOG_EXPORT'
  | 'TICKET'
  | 'REVIEW_SIGN_OFF'
  | 'CONFIGURATION_SNAPSHOT'
  | 'TEST_RESULT'
  | 'OTHER';
type TestConclusion = 'EFFECTIVE' | 'DEFICIENT' | 'INCONCLUSIVE';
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

const TSC_CRITERIA: readonly string[] = [
  'CC1.1', 'CC1.2', 'CC1.3', 'CC1.4', 'CC1.5',
  'CC2.1', 'CC2.2', 'CC2.3',
  'CC3.1', 'CC3.2', 'CC3.3', 'CC3.4',
  'CC4.1', 'CC4.2',
  'CC5.1', 'CC5.2', 'CC5.3',
  'CC6.1', 'CC6.2', 'CC6.3', 'CC6.4', 'CC6.5', 'CC6.6', 'CC6.7', 'CC6.8',
  'CC7.1', 'CC7.2', 'CC7.3', 'CC7.4', 'CC7.5',
  'CC8.1',
  'CC9.1', 'CC9.2',
  'A1.1', 'A1.2', 'A1.3',
  'PI1.1', 'PI1.2', 'PI1.3', 'PI1.4', 'PI1.5',
  'C1.1', 'C1.2',
  'P1.1', 'P2.1', 'P3.1', 'P3.2',
  'P4.1', 'P4.2', 'P4.3',
  'P5.1', 'P5.2',
  'P6.1', 'P6.2', 'P6.3', 'P6.4', 'P6.5', 'P6.6', 'P6.7',
  'P7.1', 'P8.1',
];

const TSC_CRITERIA_SET: ReadonlySet<string> = new Set(TSC_CRITERIA);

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

function assertCriterionCode(code: string): string {
  const normalized = requireText(code, 'criterionCode');
  if (!TSC_CRITERIA_SET.has(normalized)) {
    throw new Error(`unsupported trust services criterion: ${normalized}`);
  }
  return normalized;
}

async function sha256Hex(content: string): Promise<string> {
  const bytes = new TextEncoder().encode(content);
  const hash = await crypto.subtle.digest('SHA-256', bytes);
  return Array.from(new Uint8Array(hash), (byte) =>
    byte.toString(16).padStart(2, '0'),
  ).join('');
}

export async function registerEngineeringControl(
  env: Env,
  input: {
    controlRef: string;
    title: string;
    statement: string;
    owner: string;
    cadence: OperatingCadence;
    status?: ControlStatus;
    implementedAt?: number | null;
    retiredAt?: number | null;
    createdAt?: number;
  },
): Promise<string> {
  const status: ControlStatus = input.status ?? 'DESIGNED';
  const implementedAt = status === 'DESIGNED' ? null : input.implementedAt ?? epochSeconds();
  const retiredAt = status === 'RETIRED' ? input.retiredAt ?? epochSeconds() : null;
  if (status === 'OPERATING' && implementedAt === null) {
    throw new Error('operating control requires implementedAt');
  }
  if (status === 'RETIRED' && retiredAt !== null && implementedAt !== null && retiredAt < implementedAt) {
    throw new Error('retiredAt must not be earlier than implementedAt');
  }
  const id = crypto.randomUUID();
  await env.DB.prepare(
    `INSERT INTO engineering_controls
       (id, control_ref, title, control_statement, owner, operating_cadence,
        status, implemented_at, retired_at, created_at)
     VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)`,
  ).bind(
    id,
    requireText(input.controlRef, 'controlRef'),
    requireText(input.title, 'title'),
    requireText(input.statement, 'statement'),
    requireText(input.owner, 'owner'),
    input.cadence,
    status,
    implementedAt,
    retiredAt,
    input.createdAt ?? epochSeconds(),
  ).run();
  return id;
}

export async function markControlOperating(
  env: Env,
  input: { controlId: string; implementedAt?: number },
): Promise<void> {
  const implementedAt = input.implementedAt ?? epochSeconds();
  const result = await env.DB.prepare(
    `UPDATE engineering_controls
     SET status = 'OPERATING', implemented_at = ?
     WHERE id = ? AND status = 'DESIGNED'
     RETURNING id`,
  ).bind(implementedAt, input.controlId).run<{ id: string }>();
  if (result.meta.changes !== 1) {
    throw new Error('control not found or not DESIGNED');
  }
}

export async function linkControlCriterion(
  env: Env,
  input: { controlId: string; criterionCode: string; rationale: string; linkedAt?: number },
): Promise<void> {
  const code = assertCriterionCode(input.criterionCode);
  await env.DB.prepare(
    `INSERT INTO control_criterion_links (control_id, criterion_code, rationale, linked_at)
     VALUES (?, ?, ?, ?)`,
  ).bind(
    input.controlId,
    code,
    requireText(input.rationale, 'rationale'),
    input.linkedAt ?? epochSeconds(),
  ).run();
}

export async function recordControlEvidence(
  env: Env,
  input: {
    controlId: string;
    evidenceKind: EvidenceKind;
    sourceRef: string;
    content: string;
    coveredFrom: number;
    coveredTo: number;
    collector: string;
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
  const bytes = new TextEncoder().encode(input.content);
  const digest = await sha256Hex(input.content);
  if (!/^[0-9a-f]{64}$/.test(digest)) {
    throw new Error('SHA-256 digest is malformed');
  }
  const evidenceId = crypto.randomUUID();
  await env.DB.prepare(
    `INSERT INTO control_evidence
       (id, control_id, evidence_kind, source_ref, byte_size, sha256,
        covered_from, covered_to, collected_at, collector)
     VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)`,
  ).bind(
    evidenceId,
    input.controlId,
    input.evidenceKind,
    requireText(input.sourceRef, 'sourceRef'),
    bytes.length,
    digest,
    input.coveredFrom,
    input.coveredTo,
    collectedAt,
    requireText(input.collector, 'collector'),
  ).run();
  return { evidenceId, sha256: digest, byteSize: bytes.length };
}

export async function recordOperatingTest(
  env: Env,
  input: {
    controlId: string;
    testedBy: string;
    sampleSize: number;
    sampleFrom: number;
    sampleTo: number;
    exceptionsFound: number;
    conclusion: TestConclusion;
    notes: string;
    testedAt?: number;
  },
): Promise<string> {
  if (!Number.isInteger(input.sampleSize) || input.sampleSize <= 0) {
    throw new Error('sampleSize must be a positive integer');
  }
  if (input.sampleTo < input.sampleFrom) {
    throw new Error('sampleTo must not be earlier than sampleFrom');
  }
  if (
    !Number.isInteger(input.exceptionsFound)
    || input.exceptionsFound < 0
    || input.exceptionsFound > input.sampleSize
  ) {
    throw new Error('exceptionsFound must be between 0 and sampleSize');
  }
  const testedAt = input.testedAt ?? epochSeconds();
  if (testedAt < input.sampleTo) {
    throw new Error('testedAt must not be earlier than sampleTo');
  }
  const id = crypto.randomUUID();
  await env.DB.prepare(
    `INSERT INTO control_operating_tests
       (id, control_id, tested_at, tested_by, sample_size, sample_from, sample_to,
        exceptions_found, conclusion, notes)
     VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)`,
  ).bind(
    id,
    input.controlId,
    testedAt,
    requireText(input.testedBy, 'testedBy'),
    input.sampleSize,
    input.sampleFrom,
    input.sampleTo,
    input.exceptionsFound,
    input.conclusion,
    requireText(input.notes, 'notes'),
  ).run();
  return id;
}

export async function openControlGap(
  env: Env,
  input: {
    controlId: string;
    criterionCode: string;
    description: string;
    owner: string;
    severity: GapSeverity;
    openedAt?: number;
  },
): Promise<string> {
  const code = assertCriterionCode(input.criterionCode);
  const link = await env.DB.prepare(
    `SELECT 1 AS linked FROM control_criterion_links
     WHERE control_id = ? AND criterion_code = ?`,
  ).bind(input.controlId, code).first<{ linked: number }>();
  if (!link) {
    throw new Error('criterion is not linked to the control');
  }
  const id = crypto.randomUUID();
  await env.DB.prepare(
    `INSERT INTO control_gaps
       (id, control_id, criterion_code, gap_description, owner, severity, status, opened_at)
     VALUES (?, ?, ?, ?, ?, ?, 'OPEN', ?)`,
  ).bind(
    id,
    input.controlId,
    code,
    requireText(input.description, 'description'),
    requireText(input.owner, 'owner'),
    input.severity,
    input.openedAt ?? epochSeconds(),
  ).run();
  return id;
}

export async function closeControlGap(
  env: Env,
  input: { gapId: string; status: 'REMEDIATED' | 'ACCEPTED'; closedAt?: number },
): Promise<void> {
  const closedAt = input.closedAt ?? epochSeconds();
  const result = await env.DB.prepare(
    `UPDATE control_gaps
     SET status = ?, closed_at = ?
     WHERE id = ? AND status IN ('OPEN','IN_PROGRESS') AND closed_at IS NULL
     RETURNING id`,
  ).bind(input.status, closedAt, input.gapId).run<{ id: string }>();
  if (result.meta.changes !== 1) {
    throw new Error('gap not found or already closed');
  }
}

export async function recordControlReview(
  env: Env,
  input: {
    controlId: string;
    reviewer: string;
    periodStart: number;
    periodEnd: number;
    conclusion: 'PASS' | 'EXCEPTION';
    notes: string;
    reviewedAt?: number;
  },
): Promise<string> {
  if (input.periodEnd < input.periodStart) {
    throw new Error('periodEnd must not be earlier than periodStart');
  }
  const reviewedAt = input.reviewedAt ?? epochSeconds();
  if (reviewedAt < input.periodEnd) {
    throw new Error('reviewedAt must not be earlier than periodEnd');
  }
  const id = crypto.randomUUID();
  await env.DB.prepare(
    `INSERT INTO control_reviews
       (id, control_id, reviewed_at, reviewer, period_start, period_end, conclusion, notes)
     VALUES (?, ?, ?, ?, ?, ?, ?, ?)`,
  ).bind(
    id,
    input.controlId,
    reviewedAt,
    requireText(input.reviewer, 'reviewer'),
    input.periodStart,
    input.periodEnd,
    input.conclusion,
    requireText(input.notes, 'notes'),
  ).run();
  return id;
}
```

The helpers validate criterion codes against the 61 TSC criteria (33 common criteria plus A1.1-A1.3, PI1.1-PI1.5, C1.1-C1.2 and the 18 privacy criteria), compute SHA-256 over the exact content passed, and enforce sample and timestamp rules before insert. The schema triggers independently enforce the criterion link for gaps and the PASS review guard. `recordControlReview` inserts directly and lets the trigger abort a `PASS` when an open high-severity gap exists or no evidence covers the review period.

## 3. Verification

```sql
SELECT c.id, c.control_ref, c.title, c.operating_cadence, c.status, c.owner,
       c.implemented_at,
       COUNT(l.criterion_code) AS criteria_linked,
       COALESCE(GROUP_CONCAT(l.criterion_code, ','), '') AS criteria
FROM engineering_controls c
LEFT JOIN control_criterion_links l ON l.control_id = c.id
GROUP BY c.id, c.control_ref, c.title, c.operating_cadence, c.status, c.owner, c.implemented_at
ORDER BY c.control_ref;
```

```sql
SELECT c.id, c.control_ref, c.title, c.owner,
       (SELECT COUNT(*) FROM control_evidence e WHERE e.control_id = c.id) AS evidence_items,
       (SELECT COUNT(*) FROM control_operating_tests t WHERE t.control_id = c.id) AS operating_tests,
       (SELECT COUNT(*) FROM control_gaps g
        WHERE g.control_id = c.id AND g.status IN ('OPEN','IN_PROGRESS')) AS open_gaps
FROM engineering_controls c
WHERE c.status = 'OPERATING'
  AND (
    NOT EXISTS (SELECT 1 FROM control_evidence e WHERE e.control_id = c.id)
    OR NOT EXISTS (SELECT 1 FROM control_operating_tests t WHERE t.control_id = c.id)
  )
ORDER BY c.control_ref;
```

```sql
SELECT t.id, t.control_id, c.control_ref, t.tested_at, t.tested_by,
       t.sample_size, t.sample_from, t.sample_to, t.exceptions_found, t.conclusion,
       (SELECT COUNT(*) FROM control_gaps g
        WHERE g.control_id = t.control_id
          AND g.status IN ('OPEN','IN_PROGRESS')) AS open_gaps
FROM control_operating_tests t
JOIN engineering_controls c ON c.id = t.control_id
WHERE t.conclusion != 'EFFECTIVE' OR t.exceptions_found > 0
ORDER BY t.tested_at;
```

```sql
SELECT e.id, e.control_id, c.control_ref, e.evidence_kind, e.source_ref, e.byte_size,
       e.collected_at, e.covered_from, e.covered_to, e.sha256,
       CASE
         WHEN length(e.sha256) != 64 OR e.sha256 GLOB '*[^0-9a-f]*' THEN 'BAD_DIGEST'
         WHEN e.covered_to < e.covered_from THEN 'BAD_COVERAGE'
         WHEN e.covered_to > e.collected_at THEN 'COLLECTED_BEFORE_COVERAGE_END'
         ELSE 'OK'
       END AS evidence_check
FROM control_evidence e
JOIN engineering_controls c ON c.id = e.control_id
WHERE length(e.sha256) != 64
   OR e.sha256 GLOB '*[^0-9a-f]*'
   OR e.covered_to < e.covered_from
   OR e.covered_to > e.collected_at
ORDER BY e.collected_at;
```

```sql
SELECT g.id, g.control_id, c.control_ref, g.criterion_code, g.severity, g.status,
       g.owner, g.opened_at, g.closed_at, g.gap_description
FROM control_gaps g
JOIN engineering_controls c ON c.id = g.control_id
WHERE g.status IN ('OPEN','IN_PROGRESS')
ORDER BY CASE g.severity WHEN 'HIGH' THEN 1 WHEN 'MEDIUM' THEN 2 ELSE 3 END,
         g.opened_at, g.id;
```

```sql
SELECT r.id, r.control_id, c.control_ref, r.reviewed_at, r.reviewer,
       r.period_start, r.period_end, r.conclusion,
       (SELECT COUNT(*) FROM control_gaps g
        WHERE g.control_id = r.control_id
          AND g.severity = 'HIGH'
          AND g.status IN ('OPEN','IN_PROGRESS')) AS open_high_gaps,
       (SELECT COUNT(*) FROM control_evidence e
        WHERE e.control_id = r.control_id
          AND e.covered_from <= r.period_end
          AND e.covered_to >= r.period_start) AS evidence_in_period
FROM control_reviews r
JOIN engineering_controls c ON c.id = r.control_id
WHERE r.conclusion = 'PASS'
  AND (
    EXISTS (
      SELECT 1 FROM control_gaps g
      WHERE g.control_id = r.control_id
        AND g.severity = 'HIGH'
        AND g.status IN ('OPEN','IN_PROGRESS')
    )
    OR NOT EXISTS (
      SELECT 1 FROM control_evidence e
      WHERE e.control_id = r.control_id
        AND e.covered_from <= r.period_end
        AND e.covered_to >= r.period_start
    )
  )
ORDER BY r.reviewed_at;
```

## Anti-patterns

- Calling SOC 2 an attestation framework or certification and quoting fixed $15k-$30k / $30k-$80k+ costs or a 6-12-month Type II period as facts. The AICPA TSC defines criteria; fees and periods are engagement-specific.
- Mislabeling criteria: CC6.2 covers registering, authorizing and removing user credentials; CC6.3 covers role-based access, least privilege and segregation of duties; CC6.6 covers logical access measures against threats from outside system boundaries; CC6.7 covers transmission, movement and removal of information; CC7.1 covers vulnerability and configuration change detection; CC7.2 covers anomaly monitoring; CC7.3 evaluates security events; CC7.4 is incident response; CC7.5 is recovery.
- Treating named tools (Dependabot, Snyk, Trivy, Datadog, Splunk, Panther, PagerDuty, OpsGenie), monthly scan cadence, on-call rotation logs or tabletop exercises as TSC requirements. They are local engineering choices and apply only as described in the system description.
- Claiming a 90-day export satisfies most Type II requests or that auditors sample 25 of the last 90 deployments. The auditor determines sampling and procedures; retain evidence for the examination period with scope, timestamps and integrity.
- Saying a prior auditor's report is non-transferable and changing firms starts a new observation period. A new auditor performs its own risk assessment and must satisfy itself; prior work is handled under applicable standards and communications, and the engagement period is agreed with the new firm.
- Approving your own pull request, using shared or personal accounts for production actions, or closing a gap without remediation evidence. Controls should be traceable to a named identity and gaps should be remediated or accepted with rationale.

## Gotchas

- The criteria are outcomes, not a product or cadence mandate. For example, CC6.1's points of focus mention multifactor authentication and data-at-rest encryption when appropriate to the risk mitigation strategy; CC7.2 mentions logging of unusual system activities; CC8.1 mentions testing prior to production. A control described as monthly or quarterly must operate at that cadence across the specified period.
- The schema validates criterion codes against the TSC set in TypeScript and a prefix pattern in SQL. Gaps must reference a criterion already linked to the control; link criteria first or the gap trigger aborts.
- Controls must transition from `DESIGNED` to `OPERATING` (setting `implemented_at`) before they satisfy evidence or test expectations; a `RETIRED` control must have `retired_at` on or after `implemented_at`. The verification query for operating controls flags any operating control without evidence or an operating test.
- Evidence rows are append-only and require `covered_to <= collected_at` with `covered_to >= covered_from`. The image of the stored object and the hashed content must be identical; if the collector reformats JSON or lines ending, hash and store the same bytes.
- `recordControlEvidence` hashes the exact JavaScript string passed and uses `TextEncoder` for byte size. For binary artifacts compute the digest and byte size over raw bytes in the collector and record the same values, verifying the stored object matches.
- The PASS review trigger checks for open or in-progress high-severity gaps for the control and at least one evidence row whose coverage overlaps the review period. Low and medium gaps do not block a PASS but should be disclosed in review notes; record `EXCEPTION` when a control did not operate as described.
- D1 limits include 100 bound parameters per statement, 100 KB SQL text, 2 MB per row and 30-second query duration; evidence content is stored externally with `source_ref` and digest, while D1 keeps metadata. D1 rejects explicit transaction-control statements; use `batch()` for multi-statement atomic writes.
- Verification query 6 reports legacy or bypassed PASS reviews; the trigger prevents new ones under the schema rules. Verification queries 2 and 5 identify operating controls missing evidence or tests and open gaps for follow-up.

## Related

- [SOC 2 CC6 logical access controls](soc2-cc6-logical-access-controls.md)
- [SOC 2 CC7 system operations](soc2-cc7-system-operations.md)
- [SOC 2 CC8 change management](soc2-cc8-change-management.md)
- [SOC 2 Type 2 controls mapping](soc2-type2-controls-mapping.md)
- [SOC 2 Type 1 vs Type 2 certification path](soc2-type1-vs-type2-certification-path.md)
- [SOC 2 evidence collection automation](soc2-evidence-collection-automation.md)
- [ISO 27001 ISMS scope definition](iso-27001-isms-scope-definition.md)

## Sources

- AICPA 2017 Trust Services Criteria (with revised points of focus 2022): https://www.aicpa-cima.com/resources/download/2017-trust-services-criteria-with-revised-points-of-focus-2022
- AICPA Trust Services Criteria resource page: https://www.aicpa-cima.com/resources/article/2017-trust-services-criteria-with-revised-points-of-focus-2022
- AICPA SOC 2 audit and assurance topic: https://www.aicpa-cima.com/topic/audit-assurance/audit-and-assurance-greater-than-soc-2/
- AICPA SOC suite of services: https://www.aicpa-cima.com/resources/landing/system-and-organization-controls-soc-suite-of-services
- AICPA maintaining high standards for SOC engagements: https://www.aicpa-cima.com/professional-insights/video/maintaining-high-standards-for-soc-engagements
- Cloudflare D1 SQL statements: https://developers.cloudflare.com/d1/sql-api/sql-statements/
- Cloudflare D1 platform limits: https://developers.cloudflare.com/d1/platform/limits/
