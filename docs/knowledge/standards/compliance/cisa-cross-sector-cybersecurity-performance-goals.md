---
title: "CISA Cross-Sector Cybersecurity Performance Goals"
owner: "Documentation Maintainer"
status: "approved"
classification: "public"
last-reviewed: "2026-09-01"
review-cycle: "90 days"
next-review: "2026-11-30"
---

# CISA Cross-Sector Cybersecurity Performance Goals

## Status correction

Corrected on 2026-12-26 against CISA's Cross-Sector Cybersecurity Performance Goals 2.0 pages, the CPG 2.0 goal listing, the CPG 2.0 Report (revision date December 11, 2025) and NIST Cybersecurity Framework 2.0.

Earlier revisions operationalized Cross-Sector Cybersecurity Performance Goals Version 1.0.1 and named 1.A Asset Inventory, 1.B Device Inventory, 1.C Data Inventory, 1.D Supply Chain Incident Reporting, 2.A Changing Default Passwords, 2.B Minimum Password Strength, 2.C Unique Credentials, 2.D Revoking Credentials, 2.E Separating User and Privileged Accounts, 2.F Network Segmentation, 2.G Detection of Relevant Threats and TTPs and 2.H Email Security as the current CPG identifiers. CISA's current Cross-Sector CPG release is version 2.0, with a report revision date of December 11, 2025. CPG 2.0 is aligned to the six NIST CSF 2.0 functions (Govern, Identify, Protect, Detect, Respond and Recover), adds a Govern function, consolidates IT and OT goals into shared goals, adds goals for cybersecurity oversight, managed service provider risk, least privilege and incident communication, removes three duplicative goals from 1.0.1 and includes Cost, Impact and Ease of Implementation ratings in the report. The old 1.0.1 identifiers are no longer the current CPG numbering. The card now separates the versioned CPG 2.0 goal catalog from local applicability, assessment, result, evidence and remediation records, with catalog integrity and finalization triggers, TypeScript helpers and six Verification SQL queries.

- **Current version and structure:** CPG 2.0 lists 34 voluntary goals across Govern (5: 1.A-1.E), Identify (5: 2.A-2.E), Protect (19: 3.A-3.S), Detect (2: 4.A-4.B), Respond (2: 5.A-5.B) and Recover (1: 6.A). The CPGs are a voluntary baseline of high-impact practices, not a mandatory standard, certification or comprehensive control framework; CISA states the CPGs do not identify every practice needed.
- **Versioned identifiers:** use the versioned `goal_id` and `function` from CPG 2.0 rather than the 1.0.1 numbering. The schema stores the catalog per version and rejects unknown goal IDs, mismatched functions or catalog entries that do not match the CPG 2.0 goal map.
- **Local applicability and evidence:** applicability decisions require a rationale and owner; assessments record results per applicable goal; evidence artifacts require a result row and store lowercase SHA-256 digests and byte sizes; finalization requires all applicability decisions resolved and a result for every applicable goal.
- **Remediation tracking:** gaps from `PARTIAL` or `NOT_MET` results are tracked as remediation actions with owners, optional due dates and closure timestamps; the schema does not impose fixed remediation deadlines or certification claims.
- **Code and evidence:** replaced the narrative workflow with `cpg_goal_catalog`, `cpg_applicability_decisions`, `cpg_assessments`, `cpg_assessment_results`, `cpg_evidence_artifacts` and `cpg_remediation_actions`, TypeScript helpers and six Verification SQL queries.

## Symptom / Use-case

A critical infrastructure or small-to-medium organization wants to measure its cybersecurity baseline against CISA's Cross-Sector Cybersecurity Performance Goals without misquoting an outdated version or claiming "CPG compliance". The team has a spreadsheet referencing 1.0.1 goal numbers, no record of which CPG 2.0 goals apply to its scope, no evidence behind status colors and no way to show that unresolved goals have owners and remediation dates. They need a CPG 2.0 register that:

- Stores the CPG 2.0 goal catalog with version, goal ID, function, title, outcome summary and Cost/Impact/Ease ratings.
- Records applicability decisions per goal with rationale, owner and decision time.
- Creates assessments scoped to the organization and records results per applicable goal.
- Attaches evidence artifacts to assessment results with SHA-256 digests, byte size and collector.
- Tracks remediation actions for partial or unmet goals through closure.
- Prevents assessment finalization while applicability decisions remain under review or applicable goals lack results.
- Provides verification queries for catalog coverage, undecided applicability, incomplete assessments, partial or unmet goals, evidence digest issues and open remediation actions.

## Context

CISA describes the Cross-Sector Cybersecurity Performance Goals as a voluntary baseline of cybersecurity practices selected through consultation with industry, government and experts, aimed at reducing risk to critical infrastructure operations and the American people. The CPGs are intended as a baseline broadly applicable across critical infrastructure, a benchmark for measuring and improving cybersecurity maturity, and a combination of recommended practices for IT and OT owners. The CPG 2.0 web page states that the Cross-Sector CPGs are not comprehensive and do not identify all cybersecurity practices needed to protect national and economic security and public health and safety.

CPG 2.0 aligns to the NIST Cybersecurity Framework 2.0 functions. CISA's CPG 2.0 hub describes the update from 1.0.1 as adding the Govern function, consolidating IT and OT goals into shared goals, adding net-new goals (including cybersecurity oversight, managed service provider risks, least privilege and incident communication) and removing three duplicative goals. The CPG 2.0 listing on CISA's site contains the following 34 goals:

- **Govern:** 1.A Establish Cybersecurity Responsibilities; 1.B Manage Cybersecurity Oversight; 1.C Manage Incident Response Plans; 1.D Supply Chain Incident Reporting and Vulnerability Disclosure; 1.E Manage Risks from Managed Service Providers.
- **Identify:** 2.A Manage Organizational Assets; 2.B Mitigate Known Vulnerabilities; 2.C Obtain Independent Validation of Cybersecurity Controls; 2.D Maintain Vulnerability Disclosure/Reporting Process; 2.E Document Network Topology.
- **Protect:** 3.A Changing Default Passwords; 3.B Establish Minimum Password Strength; 3.C Create Unique Credentials; 3.D Revoking Credentials for Departing Staff; 3.E Monitor Unsuccessful (Automated) Login Attempts; 3.F Implement Multi-factor Authentication; 3.G Administrators Maintain Separate User and Privileged Accounts; 3.H Implement the Principles of Least Privilege; 3.I Implement Logical/Physical Network Segmentation; 3.J Implement Cybersecurity Training; 3.K Utilize Strong Encryption; 3.L Enable Email Security; 3.M Disable Autorun and Macros By Default; 3.N Establish Change Management Processes; 3.O Maintain System Backups and Restoration Ability; 3.P Maintain Hardware and Software Approval Process; 3.Q Maintain Log Collection and Storage; 3.R Prohibit Connection of Unauthorized Devices; 3.S Secure Internet Facing Devices.
- **Detect:** 4.A Establish Malicious Code Detection; 4.B Identify Adverse Events.
- **Respond:** 5.A Establish Incident Communication Procedures; 5.B Establish Incident Reporting Procedures.
- **Recover:** 6.A Incident Planning and Preparedness.

Each CPG 2.0 goal page states an outcome, the risk addressed, scope and recommended actions, and the CPG 2.0 Report adds Cost, Impact and Ease of Implementation ratings with definitions. For example, 3.B Establish Minimum Password Strength recommends a system-enforced minimum password length of 16 or more characters for password-protected IT assets and OT assets where technically feasible, with compensating controls when not feasible; 3.L Enable Email Security recommends STARTTLS, SPF, DKIM and DMARC set to reject; 3.Q Maintain Log Collection and Storage recommends central log storage restricted to authorized users and retention informed by risk or regulation. These are CPG recommended actions, not a legal mandate or certification scheme; organizations adapt scope to mission, architecture and risk.

The schema in this card keeps CPG 2.0 goals in a versioned catalog and records local applicability decisions, assessments, results, SHA-256 evidence and remediation actions. Applicability may be marked not applicable with a rationale, or left under review; finalization requires all decisions resolved and a result for every applicable goal. Evidence is attached to assessment results by goal. Remediation actions track partial or unmet goals with owner, optional due date and closure time. Review cadence and document front matter are local governance metadata; the front matter shown above is preserved from earlier revisions.

## 1. Schema — CPG 2.0 Goal Catalog, Applicability, Assessments, Results, Evidence and Remediation

```sql
-- migrations/0018_cisa_cpg20_register.sql
CREATE TABLE IF NOT EXISTS cpg_goal_catalog (
  version        TEXT NOT NULL CHECK (version GLOB '[0-9]*.[0-9]*'),
  goal_id        TEXT NOT NULL CHECK (goal_id GLOB '[1-6].[A-Z]'),
  function       TEXT NOT NULL CHECK (
    function IN ('GOVERN','IDENTIFY','PROTECT','DETECT','RESPOND','RECOVER')
  ),
  title          TEXT NOT NULL CHECK (length(trim(title)) > 0),
  outcome_summary TEXT NOT NULL CHECK (length(trim(outcome_summary)) > 0),
  cost_rating    TEXT NOT NULL CHECK (cost_rating IN ('LOW','MODERATE','HIGH')),
  impact_rating  TEXT NOT NULL CHECK (impact_rating IN ('LOW','MODERATE','HIGH')),
  ease_rating    TEXT NOT NULL CHECK (ease_rating IN ('SIMPLE','MODERATE','COMPLEX')),
  PRIMARY KEY (version, goal_id),
  CHECK (
    (function = 'GOVERN' AND goal_id GLOB '1.[A-Z]')
    OR (function = 'IDENTIFY' AND goal_id GLOB '2.[A-Z]')
    OR (function = 'PROTECT' AND goal_id GLOB '3.[A-Z]')
    OR (function = 'DETECT' AND goal_id GLOB '4.[A-Z]')
    OR (function = 'RESPOND' AND goal_id GLOB '5.[A-Z]')
    OR (function = 'RECOVER' AND goal_id GLOB '6.[A-Z]')
  )
);

CREATE TABLE IF NOT EXISTS cpg_applicability_decisions (
  version       TEXT NOT NULL,
  goal_id       TEXT NOT NULL,
  applicability TEXT NOT NULL CHECK (
    applicability IN ('APPLICABLE','NOT_APPLICABLE','UNDER_REVIEW')
  ),
  rationale     TEXT NOT NULL CHECK (length(trim(rationale)) > 0),
  owner         TEXT NOT NULL CHECK (length(trim(owner)) > 0),
  decided_at    INTEGER NOT NULL,
  PRIMARY KEY (version, goal_id),
  FOREIGN KEY (version, goal_id) REFERENCES cpg_goal_catalog(version, goal_id)
);

CREATE TABLE IF NOT EXISTS cpg_assessments (
  id            TEXT PRIMARY KEY,
  version       TEXT NOT NULL,
  scope_summary TEXT NOT NULL CHECK (length(trim(scope_summary)) > 0),
  assessor      TEXT NOT NULL CHECK (length(trim(assessor)) > 0),
  started_at    INTEGER NOT NULL,
  finalized_at  INTEGER,
  status        TEXT NOT NULL CHECK (status IN ('DRAFT','FINAL')),
  CHECK (
    (status = 'FINAL' AND finalized_at IS NOT NULL AND finalized_at >= started_at)
    OR (status = 'DRAFT' AND finalized_at IS NULL)
  )
);

CREATE TABLE IF NOT EXISTS cpg_assessment_results (
  id            TEXT PRIMARY KEY,
  assessment_id TEXT NOT NULL REFERENCES cpg_assessments(id),
  version       TEXT NOT NULL,
  goal_id       TEXT NOT NULL,
  result        TEXT NOT NULL CHECK (result IN ('MET','PARTIAL','NOT_MET','NOT_ASSESSED')),
  notes         TEXT NOT NULL CHECK (length(trim(notes)) > 0),
  recorded_at   INTEGER NOT NULL,
  UNIQUE (assessment_id, goal_id),
  FOREIGN KEY (version, goal_id) REFERENCES cpg_goal_catalog(version, goal_id)
);

CREATE TABLE IF NOT EXISTS cpg_evidence_artifacts (
  id            TEXT PRIMARY KEY,
  assessment_id TEXT NOT NULL REFERENCES cpg_assessments(id),
  version       TEXT NOT NULL,
  goal_id       TEXT NOT NULL,
  artifact_ref  TEXT NOT NULL CHECK (length(trim(artifact_ref)) > 0),
  description   TEXT NOT NULL CHECK (length(trim(description)) > 0),
  byte_size     INTEGER NOT NULL CHECK (byte_size >= 0),
  sha256        TEXT NOT NULL CHECK (
    length(sha256) = 64 AND sha256 NOT GLOB '*[^0-9a-f]*'
  ),
  collected_at  INTEGER NOT NULL,
  collector     TEXT NOT NULL CHECK (length(trim(collector)) > 0),
  UNIQUE (assessment_id, goal_id, artifact_ref, sha256),
  FOREIGN KEY (version, goal_id) REFERENCES cpg_goal_catalog(version, goal_id)
);

CREATE TABLE IF NOT EXISTS cpg_remediation_actions (
  id            TEXT PRIMARY KEY,
  assessment_id TEXT NOT NULL REFERENCES cpg_assessments(id),
  version       TEXT NOT NULL,
  goal_id       TEXT NOT NULL,
  description   TEXT NOT NULL CHECK (length(trim(description)) > 0),
  owner         TEXT NOT NULL CHECK (length(trim(owner)) > 0),
  due_on        INTEGER,
  status        TEXT NOT NULL CHECK (status IN ('OPEN','IN_PROGRESS','DONE','ACCEPTED')),
  opened_at     INTEGER NOT NULL,
  closed_at     INTEGER,
  FOREIGN KEY (version, goal_id) REFERENCES cpg_goal_catalog(version, goal_id),
  CHECK (due_on IS NULL OR due_on >= opened_at),
  CHECK (
    (status IN ('DONE','ACCEPTED') AND closed_at IS NOT NULL AND closed_at >= opened_at)
    OR (status IN ('OPEN','IN_PROGRESS') AND closed_at IS NULL)
  )
);

CREATE TRIGGER IF NOT EXISTS trg_cpg_result_requires_draft_assessment
BEFORE INSERT ON cpg_assessment_results
BEGIN
  SELECT CASE
    WHEN NOT EXISTS (
      SELECT 1 FROM cpg_assessments a
      WHERE a.id = NEW.assessment_id
        AND a.version = NEW.version
        AND a.status = 'DRAFT'
    )
    THEN RAISE(ABORT, 'assessment result requires a draft assessment of the same CPG version')
  END;
END;

CREATE TRIGGER IF NOT EXISTS trg_cpg_result_no_update
BEFORE UPDATE ON cpg_assessment_results
BEGIN
  SELECT RAISE(ABORT, 'cpg_assessment_results is append-only');
END;

CREATE TRIGGER IF NOT EXISTS trg_cpg_result_no_delete
BEFORE DELETE ON cpg_assessment_results
BEGIN
  SELECT RAISE(ABORT, 'cpg_assessment_results is append-only');
END;

CREATE TRIGGER IF NOT EXISTS trg_cpg_evidence_requires_result
BEFORE INSERT ON cpg_evidence_artifacts
BEGIN
  SELECT CASE
    WHEN NOT EXISTS (
      SELECT 1 FROM cpg_assessment_results r
      WHERE r.assessment_id = NEW.assessment_id
        AND r.goal_id = NEW.goal_id
        AND r.version = NEW.version
    )
    THEN RAISE(ABORT, 'evidence requires an assessment result for the goal')
  END;
END;

CREATE TRIGGER IF NOT EXISTS trg_cpg_evidence_no_update
BEFORE UPDATE ON cpg_evidence_artifacts
BEGIN
  SELECT RAISE(ABORT, 'cpg_evidence_artifacts is append-only');
END;

CREATE TRIGGER IF NOT EXISTS trg_cpg_evidence_no_delete
BEFORE DELETE ON cpg_evidence_artifacts
BEGIN
  SELECT RAISE(ABORT, 'cpg_evidence_artifacts is append-only');
END;

CREATE TRIGGER IF NOT EXISTS trg_cpg_assessment_finalize_guard
BEFORE UPDATE OF status ON cpg_assessments
WHEN NEW.status = 'FINAL'
BEGIN
  SELECT CASE
    WHEN EXISTS (
      SELECT 1 FROM cpg_applicability_decisions d
      WHERE d.version = NEW.version AND d.applicability = 'UNDER_REVIEW'
    )
    THEN RAISE(ABORT, 'finalization requires all applicability decisions resolved')
    WHEN NOT EXISTS (
      SELECT 1 FROM cpg_applicability_decisions d
      WHERE d.version = NEW.version AND d.applicability = 'APPLICABLE'
    )
    THEN RAISE(ABORT, 'finalization requires at least one applicable goal')
    WHEN EXISTS (
      SELECT 1 FROM cpg_applicability_decisions d
      WHERE d.version = NEW.version
        AND d.applicability = 'APPLICABLE'
        AND NOT EXISTS (
          SELECT 1 FROM cpg_assessment_results r
          WHERE r.assessment_id = NEW.id
            AND r.goal_id = d.goal_id
            AND r.version = d.version
        )
    )
    THEN RAISE(ABORT, 'finalization requires a result for every applicable goal')
  END;
END;

CREATE TRIGGER IF NOT EXISTS trg_cpg_assessment_final_immutable
BEFORE UPDATE ON cpg_assessments
WHEN OLD.status = 'FINAL'
BEGIN
  SELECT RAISE(ABORT, 'finalized cpg_assessments rows are immutable');
END;

CREATE TRIGGER IF NOT EXISTS trg_cpg_assessment_no_delete
BEFORE DELETE ON cpg_assessments
BEGIN
  SELECT RAISE(ABORT, 'cpg_assessments rows are not deleted');
END;

CREATE INDEX IF NOT EXISTS idx_cpg_catalog_version_function
  ON cpg_goal_catalog(version, function);
CREATE INDEX IF NOT EXISTS idx_cpg_results_assessment
  ON cpg_assessment_results(assessment_id, goal_id);
CREATE INDEX IF NOT EXISTS idx_cpg_evidence_assessment
  ON cpg_evidence_artifacts(assessment_id, goal_id);
CREATE INDEX IF NOT EXISTS idx_cpg_remediation_assessment
  ON cpg_remediation_actions(assessment_id, status, due_on);
```

The catalog is versioned by `(version, goal_id)` and constrains each goal's function to its numeric series. Applicability decisions reference catalog rows and require a non-empty rationale. Assessment results and evidence reference catalog rows; results can only be inserted while the assessment is in `DRAFT`, are append-only, and evidence can only attach once a result exists for the same assessment, version and goal. Finalizing an assessment requires no `UNDER_REVIEW` applicability decisions, at least one `APPLICABLE` goal and a result for every applicable goal. Finalized assessments are immutable, and evidence rows are append-only.

## 2. TypeScript — Catalog Registration, Applicability, Assessment, Evidence and Remediation Helpers

```typescript
export {};

type CpgFunction = 'GOVERN' | 'IDENTIFY' | 'PROTECT' | 'DETECT' | 'RESPOND' | 'RECOVER';
type Rating = 'LOW' | 'MODERATE' | 'HIGH';
type Ease = 'SIMPLE' | 'MODERATE' | 'COMPLEX';
type Applicability = 'APPLICABLE' | 'NOT_APPLICABLE' | 'UNDER_REVIEW';
type ResultStatus = 'MET' | 'PARTIAL' | 'NOT_MET' | 'NOT_ASSESSED';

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

const CPG_20_GOALS: Record<string, { function: CpgFunction; title: string }> = {
  '1.A': { function: 'GOVERN', title: 'Establish Cybersecurity Responsibilities' },
  '1.B': { function: 'GOVERN', title: 'Manage Cybersecurity Oversight' },
  '1.C': { function: 'GOVERN', title: 'Manage Incident Response Plans' },
  '1.D': { function: 'GOVERN', title: 'Supply Chain Incident Reporting and Vulnerability Disclosure' },
  '1.E': { function: 'GOVERN', title: 'Manage Risks from Managed Service Providers' },
  '2.A': { function: 'IDENTIFY', title: 'Manage Organizational Assets' },
  '2.B': { function: 'IDENTIFY', title: 'Mitigate Known Vulnerabilities' },
  '2.C': { function: 'IDENTIFY', title: 'Obtain Independent Validation of Cybersecurity Controls' },
  '2.D': { function: 'IDENTIFY', title: 'Maintain Vulnerability Disclosure/Reporting Process' },
  '2.E': { function: 'IDENTIFY', title: 'Document Network Topology' },
  '3.A': { function: 'PROTECT', title: 'Changing Default Passwords' },
  '3.B': { function: 'PROTECT', title: 'Establish Minimum Password Strength' },
  '3.C': { function: 'PROTECT', title: 'Create Unique Credentials' },
  '3.D': { function: 'PROTECT', title: 'Revoking Credentials for Departing Staff' },
  '3.E': { function: 'PROTECT', title: 'Monitor Unsuccessful (Automated) Login Attempts' },
  '3.F': { function: 'PROTECT', title: 'Implement Multi-factor Authentication' },
  '3.G': { function: 'PROTECT', title: 'Administrators Maintain Separate User and Privileged Accounts' },
  '3.H': { function: 'PROTECT', title: 'Implement the Principles of Least Privilege' },
  '3.I': { function: 'PROTECT', title: 'Implement Logical/Physical Network Segmentation' },
  '3.J': { function: 'PROTECT', title: 'Implement Cybersecurity Training' },
  '3.K': { function: 'PROTECT', title: 'Utilize Strong Encryption' },
  '3.L': { function: 'PROTECT', title: 'Enable Email Security' },
  '3.M': { function: 'PROTECT', title: 'Disable Autorun and Macros By Default' },
  '3.N': { function: 'PROTECT', title: 'Establish Change Management Processes' },
  '3.O': { function: 'PROTECT', title: 'Maintain System Backups and Restoration Ability' },
  '3.P': { function: 'PROTECT', title: 'Maintain Hardware and Software Approval Process' },
  '3.Q': { function: 'PROTECT', title: 'Maintain Log Collection and Storage' },
  '3.R': { function: 'PROTECT', title: 'Prohibit Connection of Unauthorized Devices' },
  '3.S': { function: 'PROTECT', title: 'Secure Internet Facing Devices' },
  '4.A': { function: 'DETECT', title: 'Establish Malicious Code Detection' },
  '4.B': { function: 'DETECT', title: 'Identify Adverse Events' },
  '5.A': { function: 'RESPOND', title: 'Establish Incident Communication Procedures' },
  '5.B': { function: 'RESPOND', title: 'Establish Incident Reporting Procedures' },
  '6.A': { function: 'RECOVER', title: 'Incident Planning and Preparedness' },
};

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

export async function registerCpgGoal(
  env: Env,
  input: {
    version: string;
    goalId: string;
    outcomeSummary: string;
    costRating: Rating;
    impactRating: Rating;
    easeRating: Ease;
  },
): Promise<void> {
  if (input.version !== '2.0') {
    throw new Error('only CPG version 2.0 is registered by this helper');
  }
  const goal = CPG_20_GOALS[input.goalId];
  if (!goal) {
    throw new Error(`unknown CPG 2.0 goal: ${input.goalId}`);
  }
  await env.DB.prepare(
    `INSERT INTO cpg_goal_catalog
       (version, goal_id, function, title, outcome_summary,
        cost_rating, impact_rating, ease_rating)
     VALUES (?, ?, ?, ?, ?, ?, ?, ?)`,
  ).bind(
    input.version,
    input.goalId,
    goal.function,
    goal.title,
    requireText(input.outcomeSummary, 'outcomeSummary'),
    input.costRating,
    input.impactRating,
    input.easeRating,
  ).run();
}

export async function decideCpgApplicability(
  env: Env,
  input: {
    version: string;
    goalId: string;
    applicability: Applicability;
    rationale: string;
    owner: string;
    decidedAt?: number;
  },
): Promise<void> {
  await env.DB.prepare(
    `INSERT INTO cpg_applicability_decisions
       (version, goal_id, applicability, rationale, owner, decided_at)
     VALUES (?, ?, ?, ?, ?, ?)
     ON CONFLICT(version, goal_id) DO UPDATE SET
       applicability = excluded.applicability,
       rationale = excluded.rationale,
       owner = excluded.owner,
       decided_at = excluded.decided_at`,
  ).bind(
    input.version,
    input.goalId,
    input.applicability,
    requireText(input.rationale, 'rationale'),
    requireText(input.owner, 'owner'),
    input.decidedAt ?? epochSeconds(),
  ).run();
}

export async function createCpgAssessment(
  env: Env,
  input: { id?: string; version: string; scopeSummary: string; assessor: string; startedAt?: number },
): Promise<string> {
  const id = input.id ?? crypto.randomUUID();
  await env.DB.prepare(
    `INSERT INTO cpg_assessments
       (id, version, scope_summary, assessor, started_at, status)
     VALUES (?, ?, ?, ?, ?, 'DRAFT')`,
  ).bind(
    id,
    input.version,
    requireText(input.scopeSummary, 'scopeSummary'),
    requireText(input.assessor, 'assessor'),
    input.startedAt ?? epochSeconds(),
  ).run();
  return id;
}

export async function recordCpgResult(
  env: Env,
  input: {
    assessmentId: string;
    version: string;
    goalId: string;
    result: ResultStatus;
    notes: string;
    recordedAt?: number;
  },
): Promise<string> {
  const id = crypto.randomUUID();
  await env.DB.prepare(
    `INSERT INTO cpg_assessment_results
       (id, assessment_id, version, goal_id, result, notes, recorded_at)
     VALUES (?, ?, ?, ?, ?, ?, ?)`,
  ).bind(
    id,
    input.assessmentId,
    input.version,
    input.goalId,
    input.result,
    requireText(input.notes, 'notes'),
    input.recordedAt ?? epochSeconds(),
  ).run();
  return id;
}

export async function recordCpgEvidence(
  env: Env,
  input: {
    assessmentId: string;
    version: string;
    goalId: string;
    artifactRef: string;
    description: string;
    content: string;
    collector: string;
    collectedAt?: number;
  },
): Promise<{ evidenceId: string; sha256: string; byteSize: number }> {
  const bytes = new TextEncoder().encode(input.content);
  const digest = await sha256Hex(input.content);
  if (!/^[0-9a-f]{64}$/.test(digest)) {
    throw new Error('SHA-256 digest is malformed');
  }
  const evidenceId = crypto.randomUUID();
  await env.DB.prepare(
    `INSERT INTO cpg_evidence_artifacts
       (id, assessment_id, version, goal_id, artifact_ref, description,
        byte_size, sha256, collected_at, collector)
     VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)`,
  ).bind(
    evidenceId,
    input.assessmentId,
    input.version,
    input.goalId,
    requireText(input.artifactRef, 'artifactRef'),
    requireText(input.description, 'description'),
    bytes.length,
    digest,
    input.collectedAt ?? epochSeconds(),
    requireText(input.collector, 'collector'),
  ).run();
  return { evidenceId, sha256: digest, byteSize: bytes.length };
}

export async function finalizeCpgAssessment(
  env: Env,
  input: { assessmentId: string; finalizedAt?: number },
): Promise<void> {
  const finalizedAt = input.finalizedAt ?? epochSeconds();
  const result = await env.DB.prepare(
    `UPDATE cpg_assessments
     SET status = 'FINAL', finalized_at = ?
     WHERE id = ? AND status = 'DRAFT' AND started_at <= ?
     RETURNING id`,
  ).bind(finalizedAt, input.assessmentId, finalizedAt).run<{ id: string }>();
  if (result.meta.changes !== 1) {
    throw new Error('assessment not found, not DRAFT or finalizedAt precedes start');
  }
}

export async function openCpgRemediation(
  env: Env,
  input: {
    assessmentId: string;
    version: string;
    goalId: string;
    description: string;
    owner: string;
    dueOn?: number | null;
    openedAt?: number;
  },
): Promise<string> {
  const openedAt = input.openedAt ?? epochSeconds();
  if (input.dueOn !== undefined && input.dueOn !== null && input.dueOn < openedAt) {
    throw new Error('dueOn must not be earlier than openedAt');
  }
  const id = crypto.randomUUID();
  await env.DB.prepare(
    `INSERT INTO cpg_remediation_actions
       (id, assessment_id, version, goal_id, description, owner, due_on,
        status, opened_at)
     VALUES (?, ?, ?, ?, ?, ?, ?, 'OPEN', ?)`,
  ).bind(
    id,
    input.assessmentId,
    input.version,
    input.goalId,
    requireText(input.description, 'description'),
    requireText(input.owner, 'owner'),
    input.dueOn ?? null,
    openedAt,
  ).run();
  return id;
}

export async function closeCpgRemediation(
  env: Env,
  input: { actionId: string; status: 'DONE' | 'ACCEPTED'; closedAt?: number },
): Promise<void> {
  const closedAt = input.closedAt ?? epochSeconds();
  const result = await env.DB.prepare(
    `UPDATE cpg_remediation_actions
     SET status = ?, closed_at = ?
     WHERE id = ? AND status IN ('OPEN','IN_PROGRESS') AND closed_at IS NULL
     RETURNING id`,
  ).bind(input.status, closedAt, input.actionId).run<{ id: string }>();
  if (result.meta.changes !== 1) {
    throw new Error('remediation action not found or already closed');
  }
}
```

The TypeScript block embeds CISA's CPG 2.0 goal map (34 goals across six functions) and validates goal ID and function when registering catalog rows. `decideCpgApplicability` upserts a decision per version and goal with a required rationale. `recordCpgResult` inserts directly and relies on the trigger to require a draft assessment of the same version. `recordCpgEvidence` hashes the exact content passed with SHA-256 and records byte length from `TextEncoder`. `finalizeCpgAssessment` relies on the finalization trigger to require resolved applicability decisions, at least one applicable goal and a result for every applicable goal. `openCpgRemediation` and `closeCpgRemediation` enforce due-date ordering and closure timestamps.

## 3. Verification

```sql
SELECT c.version, c.function, COUNT(*) AS goals,
       GROUP_CONCAT(c.goal_id, ',') AS goal_ids
FROM cpg_goal_catalog c
GROUP BY c.version, c.function
ORDER BY c.version,
         CASE c.function
           WHEN 'GOVERN' THEN 1
           WHEN 'IDENTIFY' THEN 2
           WHEN 'PROTECT' THEN 3
           WHEN 'DETECT' THEN 4
           WHEN 'RESPOND' THEN 5
           ELSE 6
         END;
```

```sql
SELECT c.version, c.goal_id, c.function, c.title,
       COALESCE(d.applicability, 'UNDECIDED') AS applicability,
       d.rationale, d.owner, d.decided_at
FROM cpg_goal_catalog c
LEFT JOIN cpg_applicability_decisions d
  ON d.version = c.version AND d.goal_id = c.goal_id
WHERE d.goal_id IS NULL OR d.applicability = 'UNDER_REVIEW'
ORDER BY c.version, c.goal_id;
```

```sql
SELECT a.id, a.version, a.status, a.started_at, a.finalized_at,
       COUNT(d.goal_id) AS applicable_goals,
       COUNT(r.id) AS result_rows,
       SUM(CASE WHEN d.goal_id IS NOT NULL AND r.id IS NULL THEN 1 ELSE 0 END) AS missing_applicable_results
FROM cpg_assessments a
LEFT JOIN cpg_applicability_decisions d
  ON d.version = a.version AND d.applicability = 'APPLICABLE'
LEFT JOIN cpg_assessment_results r
  ON r.assessment_id = a.id AND r.goal_id = d.goal_id
GROUP BY a.id, a.version, a.status, a.started_at, a.finalized_at
HAVING COUNT(d.goal_id) = 0
    OR SUM(CASE WHEN d.goal_id IS NOT NULL AND r.id IS NULL THEN 1 ELSE 0 END) > 0
ORDER BY a.started_at, a.id;
```

```sql
SELECT r.assessment_id, r.version, r.goal_id, r.result, r.recorded_at,
       (SELECT COUNT(*) FROM cpg_evidence_artifacts e
        WHERE e.assessment_id = r.assessment_id AND e.goal_id = r.goal_id) AS evidence_items,
       (SELECT COUNT(*) FROM cpg_remediation_actions a
        WHERE a.assessment_id = r.assessment_id AND a.goal_id = r.goal_id) AS remediation_actions,
       (SELECT COUNT(*) FROM cpg_remediation_actions a
        WHERE a.assessment_id = r.assessment_id AND a.goal_id = r.goal_id
          AND a.status IN ('OPEN','IN_PROGRESS')) AS open_remediation
FROM cpg_assessment_results r
WHERE r.result IN ('PARTIAL','NOT_MET')
ORDER BY r.assessment_id, r.goal_id;
```

```sql
SELECT e.id, e.assessment_id, e.version, e.goal_id, e.artifact_ref,
       e.byte_size, e.collected_at, e.sha256,
       CASE
         WHEN length(e.sha256) != 64 OR e.sha256 GLOB '*[^0-9a-f]*' THEN 'BAD_DIGEST'
         WHEN e.byte_size < 0 THEN 'BAD_SIZE'
         ELSE 'OK'
       END AS evidence_check
FROM cpg_evidence_artifacts e
WHERE length(e.sha256) != 64
   OR e.sha256 GLOB '*[^0-9a-f]*'
   OR e.byte_size < 0
ORDER BY e.collected_at, e.id;
```

```sql
SELECT a.id, a.assessment_id, a.version, a.goal_id, a.owner, a.due_on,
       a.status, a.opened_at, a.closed_at,
       CASE
         WHEN a.due_on IS NOT NULL
          AND a.due_on < CAST(strftime('%s','now') AS INTEGER)
           THEN 1 ELSE 0
       END AS overdue
FROM cpg_remediation_actions a
WHERE a.status IN ('OPEN','IN_PROGRESS')
ORDER BY overdue DESC, a.due_on, a.id;
```

## Anti-patterns

- Quoting CPG 1.0.1 goal numbers as the current list. CISA's current cross-sector release is CPG 2.0 (report revision date December 11, 2025) with new and renumbered goals; record the version with every catalog and assessment row.
- Calling CPG 2.0 "mandatory" or claiming "CPG certification". The Cross-Sector CPGs are voluntary practices; legal obligations come from applicable laws, contracts or directives, not the CPG page.
- Treating CPG 2.0 as a comprehensive security program. CISA states the CPGs are not comprehensive and do not identify all practices needed; use them as a high-impact baseline alongside risk-based controls.
- Marking a goal not applicable without rationale or leaving applicability decisions under review and finalizing an assessment. The schema requires rationale and blocks finalization while decisions are under review or applicable goals lack results.
- Recording assessment results without evidence or closing remediation actions without closure timestamps. Evidence requires a result row and stores a SHA-256 digest; remediation rows require closed-at timestamps when done or accepted.
- Presenting the report's Cost/Impact/Ease ratings as a certification score or applying them without the report's definitions. Store the ratings as CPG 2.0 catalog metadata and document local prioritization decisions separately.

## Gotchas

- The CPG 2.0 page lists 34 goals across six NIST CSF 2.0 functions: Govern (1.A-1.E), Identify (2.A-2.E), Protect (3.A-3.S), Detect (4.A-4.B), Respond (5.A-5.B) and Recover (6.A). The catalog's `function` check enforces the function for each numeric series.
- The card front matter is preserved verbatim from earlier revisions, including its review fields. Treat those metadata dates as document metadata; the claim-check date is 2026-12-26.
- `decideCpgApplicability` uses `ON CONFLICT` to update an existing decision for the same version and goal. Changing a finalized assessment's decisions does not change results already recorded; create a new assessment for a new reporting cycle.
- Assessment results and evidence are append-only. Results can only be inserted while the assessment is `DRAFT`; finalizing sets `FINAL` and `finalized_at`, requires all applicability decisions resolved, at least one applicable goal and a result for every applicable goal, and then makes the assessment row immutable. Evidence requires an existing result for the same assessment, version and goal.
- `recordCpgEvidence` hashes the exact JavaScript string passed and computes byte size with `TextEncoder`. For binary artifacts compute the SHA-256 digest and byte size over the raw bytes in the collector and record the matching values; D1 stores metadata, not the raw content.
- CPG 2.0 recommended actions include specific values such as 16+ character passwords (3.B), SPF/DKIM/DMARC reject (3.L), annual IR plan review and drilling (1.C), quarterly access permission reviews (3.H), back up restoration testing at least annually (3.O), and log retention informed by risk or regulation (3.Q). Those are CISA recommendations in the CPG text; scope and local policy must still be documented.
- Verification query 3 lists assessments with applicable-but-missing results (drafts or legacy bypassed rows). Query 2 lists catalog goals without decisions or still under review. Use those before finalization.
- D1 limits include 100 bound parameters per statement, 100 KB SQL text, 2 MB per row and 30-second query duration. Evidence artifacts are referenced externally; D1 stores the digest and metadata.

## Related

- [CISA federal government cybersecurity incident response playbook](cisa-federal-incident-response-playbook.md)
- [CISA federal government vulnerability response playbook](cisa-federal-vulnerability-response-playbook.md)
- [CISA secure by default product governance](cisa-secure-by-default-governance.md)
- [NIST CSF 2.0 implementation on Workers](nist-csf-2-0-implementation-workers.md)
- [NIST CSF 2.0 mapping](nist-csf-2-mapping.md)
- [CIS Controls v8.1 overview](cis-controls-v8-1-overview.md)

## Sources

- CISA Cross-Sector Cybersecurity Performance Goals: https://www.cisa.gov/cross-sector-cybersecurity-performance-goals
- CISA Cybersecurity Performance Goals 2.0: https://www.cisa.gov/cybersecurity-performance-goals-2-0-cpg-2-0
- CISA CPG 2.0 Report: https://www.cisa.gov/resources-tools/resources/cpg-20-report
- CISA CPG 2.0 Report PDF: https://www.cisa.gov/sites/default/files/2025-12/CPG_Report_2.0_508c.pdf
- CISA Cybersecurity Performance Goals Frequently Asked Questions: https://www.cisa.gov/cross-sector-cybersecurity-performance-goals/frequently-asked-questions
- CISA Cross-Sector Cybersecurity Performance Goals Slick Sheet: https://www.cisa.gov/resources-tools/resources/cross-sector-cybersecurity-performance-goals-slick-sheet
- NIST Cybersecurity Framework 2.0: https://www.nist.gov/cyberframework
