# iso-27001-compliance

**Issue:** ISO 27001 — information security management
**Date:** 2026-08-09
**Status:** documented

## Status correction

Corrected on 2026-12-26 against ISO/IEC 27001:2022 Clauses 4 to 10 and Annex A, ISO/IEC 27002:2022, ISO/IEC 27005:2022, ISO/IEC 27006-1:2024, ISO/IEC 17021-1:2015, ISO 31000:2018, the AICPA 2017 Trust Services Criteria (with revised points of focus 2022) and Cloudflare D1 documentation.

Earlier revisions called ISO 27001 "the global standard" and told readers to implement it without qualification, claimed annual surveillance and three-year recertification without citing certification body rules, said the Statement of Applicability requires 93 marked controls with justification for exclusions and an owner for each applicable control, reduced risk treatment to four "Annex A options", said scope exclusions must be justified, described policy approval and communication without the Clause 5.2 content requirements, gave incorrect titles for access control, cryptography, incident, supplier and cloud controls, claimed internal audit must cover all clauses and controls and that all findings must be closed before stage 1, stated unverified cost ranges and a fixed "60% overlap" with SOC 2, and concluded that both ISO 27001 and SOC 2 is the right answer for most apps. Corrected positions:

- **Nature of the standard**: ISO/IEC 27001:2022 is a voluntary international standard specifying requirements for establishing, implementing, maintaining and continually improving an information security management system. Certification is third-party attestation by a certification body operating under ISO/IEC 17021-1:2015 with additional ISMS requirements in ISO/IEC 27006-1:2024. It is not a statute; contracts, customer due diligence or regulation may make certification commercially necessary, but the standard itself does not create a legal duty.
- **Clause structure**: Clauses 4 to 10 cover context of the organization (4), leadership (5), planning (6), support (7), operation (8), performance evaluation (9) and improvement (10). Clause 6.1.2 defines risk assessment, 6.1.3 defines risk treatment and the Statement of Applicability, 7.5 controls documented information, 9.1 monitoring and measurement, 9.2 internal audit, 9.3 management review, and 10.2 nonconformity and corrective action.
- **Annex A**: Annex A Table A.1 is normative and lists 93 controls across four themes: 37 Organizational controls (5.1 to 5.37), 8 People controls (6.1 to 6.8), 14 Physical controls (7.1 to 7.14) and 34 Technological controls (8.1 to 8.34). Annex A is directly derived from and aligned with ISO/IEC 27002:2022 and used in context with Clause 6.1.3. It is not exhaustive; additional controls may be included when necessary.
- **Statement of Applicability**: Clause 6.1.3 d) requires the SoA to contain the necessary controls, justification for their inclusion, whether the necessary controls are implemented or not, and justification for excluding any Annex A controls. The standard does not prescribe listing every control or an owner column, although listing all controls with a disposition is common practice. Exclusions require documented justification; an owner is local governance.
- **Scope**: Clause 4.3 requires determining the boundaries and applicability of the ISMS, considering 4.1 external and internal issues, 4.2 interested-party requirements, and 4.3 c) interfaces and dependencies between activities performed by the organization and other organizations; the scope must be available as documented information. It does not require an annual review and does not itself state an exclusion justification requirement.
- **Leadership and policy**: Clause 5.1 requires top management to demonstrate leadership and commitment, including ensuring policy and objectives are established, integrating ISMS requirements into processes, ensuring resources, communicating importance, ensuring intended outcomes, supporting persons, promoting continual improvement and supporting other management roles. Clause 5.2 requires the information security policy to be appropriate to the organization's purpose; include objectives or a framework for setting them; include a commitment to satisfy applicable information security requirements; include a commitment to continual improvement; be available as documented information; be communicated within the organization; and be available to interested parties as appropriate. Clause 5.3 requires assigned and communicated roles, responsibilities and authorities, including responsibility for ISMS conformity and reporting performance to top management.
- **Control titles corrected**: access control is 5.15 Access control, 5.16 Identity management, 5.17 Authentication information and 5.18 Access rights, with 8.2 Privileged access rights and 8.5 Secure authentication; cryptography is 8.24 Use of cryptography; incident management is 5.24 Information security incident management planning and preparation, 5.25 Assessment and decision on information security events, 5.26 Response to information security incidents, 5.27 Learning from information security incidents and 5.28 Collection of evidence; supplier and cloud controls are 5.19 Information security in supplier relationships, 5.20 Addressing information security within supplier agreements, 5.21 Managing information security in the information and communication technology (ICT) supply chain, 5.22 Monitoring, review and change management of supplier services and 5.23 Information security for use of cloud services. The standard does not prescribe AES or RSA as a mandatory algorithm list; ISO/IEC 27002:2022 provides implementation guidance for 8.24 and cryptographic key management.
- **Risk assessment and treatment**: Clause 6.1.2 requires risk criteria including risk acceptance criteria and criteria for performing assessments, consistent and comparable repeated results, identification of risks to confidentiality, integrity and availability of information within scope, risk owners, analysis of consequences and likelihood, risk levels, evaluation against criteria and prioritization. Clause 6.1.3 requires treatment options, determination of necessary controls, comparison with Annex A, the SoA, a treatment plan and risk owner approval of the plan and acceptance of residual risks. Clause 8.2 requires assessments at planned intervals or when significant changes are proposed or occur; no annual floor is stated.
- **Internal audit, management review and improvement**: Clause 9.2.1 requires internal audits at planned intervals to determine whether the ISMS conforms to the organization's requirements and the standard and is effectively implemented and maintained. Clause 9.2.2 requires an audit programme with frequency, methods, responsibilities, planning and reporting, defined criteria and scope per audit, objective and impartial auditors, reporting to relevant management, and documented information of implementation and results. It does not require auditing every clause in every audit or closing all findings before stage 1 of a certification audit. Clause 9.3.2 lists management review inputs a) to g), including four trend categories in d); 9.3.3 requires decisions related to continual improvement opportunities and any needs for changes to the ISMS and documented information as evidence. Clause 10.2 requires reaction to nonconformity, evaluation of causes and similar nonconformities, action, effectiveness review, ISMS changes if necessary and documented information of the nonconformity, actions and results.
- **Certification audits**: ISO/IEC 17021-1:2015 Clause 9.1.3.2 describes the initial certification audit programme as a two-stage initial audit, surveillance audits in the first and second years following the certification decision, and a recertification audit in the third year prior to expiration of certification; the first three-year cycle begins with the certification decision and subsequent cycles begin with the recertification decision, with a note that an industry-specific scheme can differ. Clause 9.1.3.3 requires surveillance audits at least once a calendar year except in recertification years, with the first surveillance not more than 12 months after the certification decision date. ISO/IEC 27006-1:2024 adds ISMS-specific requirements for certification bodies. The terms stage 1 and stage 2 belong to the certification body's initial audit; they are not an internal audit rule.
- **Cost and comparison claims removed**: ISO/IEC 27001:2022 sets no fee schedule, and no official source supports the earlier tooling, consultant, audit-body or annual cost ranges; cost depends on scope, size, complexity, certification body audit time, remediation and ongoing operation. The claim of a 60% overlap with SOC 2 is not published by ISO or AICPA; overlap depends on the selected scope, systems, controls and criteria. ISO/IEC 27001 certification is a management system certification; a SOC 2 report is an attestation engagement against the AICPA Trust Services Criteria, and choosing either or both depends on customer, regulatory and contractual requirements rather than a generic rule.
- **Code and evidence**: replaced the pattern catalogue with an ISMS readiness register (`isms_clause_checklist`, `isms_evidence_items`, `isms_certification_audits`, `isms_nonconformities`, `isms_objectives`), TypeScript helpers for clause status, evidence hashing, certification audit recording, Clause 10.2 nonconformity closure and measurable objectives, and six Verification SQL queries.

## Symptom / Use-case

A SaaS company has decided to pursue ISO/IEC 27001:2022 certification because enterprise customers ask for it. The team has a policy document, an old spreadsheet claiming "93 controls done", a risk register, a handful of internal audit notes and a quote from a certification body. Nobody can show which clause requires what, which evidence satisfies each clause, how the certification audit schedule maps to ISO/IEC 17021-1, or whether nonconformities were closed with cause analysis and effectiveness review. You need:

- A clause-by-clause readiness register linked to evidence items with digests and collection metadata.
- A certification audit schedule that distinguishes stage 1, stage 2, surveillance and recertification audits and records decisions.
- A nonconformity register aligned with Clause 10.2 fields.
- Information security objectives with measurable targets and evaluation methods under Clause 6.2.
- Verification queries that find ready clauses without evidence, incomplete nonconformity closures, schedule defects and unmeasured objectives.

## Context

ISO/IEC 27001:2022 follows the harmonized management system structure. Its requirements include:

| Clause area | Core requirement |
|---|---|
| 4 Context | Determine external and internal issues (4.1), interested parties and requirements (4.2), ISMS scope (4.3), establish and maintain the ISMS (4.4) |
| 5 Leadership | Top management leadership (5.1), information security policy (5.2), roles, responsibilities and authorities (5.3) |
| 6 Planning | Risks and opportunities (6.1), risk assessment and treatment (6.1.2, 6.1.3), objectives and plans (6.2), planning of changes (6.3) |
| 7 Support | Resources (7.1), competence (7.2), awareness (7.3), communication (7.4), documented information (7.5) |
| 8 Operation | Operational planning and control (8.1), risk assessment execution (8.2), risk treatment implementation (8.3) |
| 9 Performance evaluation | Monitoring, measurement, analysis and evaluation (9.1), internal audit (9.2), management review (9.3) |
| 10 Improvement | Continual improvement (10.1), nonconformity and corrective action (10.2) |

Annex A adds the 93 control reference items. The Statement of Applicability under 6.1.3 d) records why necessary controls are included, whether they are implemented and why any Annex A controls are excluded. ISO/IEC 27002:2022 provides implementation guidance and is not itself certifiable. ISO/IEC 27005:2022 supports risk management and aligns with ISO 31000:2018. Certification bodies apply ISO/IEC 17021-1:2015 and ISO/IEC 27006-1:2024; their audit programme includes initial certification, surveillance and recertification.

The schema implements a local readiness tracker rather than claiming to replace an ISMS. It stores clause references, required evidence, owners, evidence digests, certification audit schedule rows, nonconformities with Clause 10.2 fields and objectives with targets and evaluation methods. All timestamps are Unix seconds. D1 rejects SQL transaction-control statements through bindings; helpers use single statements, and any multi-row updates should use `batch()` for atomicity.

## 1. Schema — Clause Checklist, Evidence, Certification Audits, Nonconformities and Objectives

```sql
-- migrations/0001_isms_readiness.sql
CREATE TABLE IF NOT EXISTS isms_clause_checklist (
  clause_ref TEXT PRIMARY KEY,
  title TEXT NOT NULL CHECK (length(trim(title)) > 0),
  requirement_summary TEXT NOT NULL CHECK (length(trim(requirement_summary)) > 0),
  evidence_required TEXT NOT NULL CHECK (length(trim(evidence_required)) > 0),
  owner TEXT NOT NULL CHECK (length(trim(owner)) > 0),
  status TEXT NOT NULL CHECK (
    status IN ('not_started', 'in_progress', 'ready', 'gap')
  ),
  updated_at INTEGER NOT NULL
);

CREATE TABLE IF NOT EXISTS isms_evidence_items (
  evidence_id TEXT PRIMARY KEY,
  clause_ref TEXT NOT NULL REFERENCES isms_clause_checklist(clause_ref),
  title TEXT NOT NULL CHECK (length(trim(title)) > 0),
  location TEXT NOT NULL CHECK (length(trim(location)) > 0),
  sha256 TEXT NOT NULL CHECK (length(sha256) = 64),
  collected_at INTEGER NOT NULL,
  collected_by TEXT NOT NULL CHECK (length(trim(collected_by)) > 0)
);

CREATE INDEX IF NOT EXISTS idx_isms_evidence_clause
  ON isms_evidence_items (clause_ref, collected_at DESC);

CREATE TABLE IF NOT EXISTS isms_certification_audits (
  audit_id TEXT PRIMARY KEY,
  cycle_id TEXT NOT NULL CHECK (length(trim(cycle_id)) > 0),
  audit_type TEXT NOT NULL CHECK (
    audit_type IN (
      'stage_1',
      'stage_2',
      'surveillance_1',
      'surveillance_2',
      'recertification'
    )
  ),
  planned_date INTEGER NOT NULL,
  completed_date INTEGER,
  decision_at INTEGER,
  report_ref TEXT,
  CHECK (
    completed_date IS NULL
    OR decision_at IS NULL
    OR decision_at >= completed_date
  )
);

CREATE INDEX IF NOT EXISTS idx_cert_audits_cycle
  ON isms_certification_audits (cycle_id, audit_type, planned_date);

CREATE TABLE IF NOT EXISTS isms_nonconformities (
  nc_id TEXT PRIMARY KEY,
  source TEXT NOT NULL CHECK (
    source IN (
      'internal_audit',
      'certification_audit',
      'management_review',
      'monitoring',
      'other'
    )
  ),
  clause_ref TEXT,
  description TEXT NOT NULL CHECK (length(trim(description)) > 0),
  detected_at INTEGER NOT NULL,
  owner TEXT NOT NULL CHECK (length(trim(owner)) > 0),
  due_at INTEGER,
  correction TEXT,
  root_cause TEXT,
  corrective_action TEXT,
  effectiveness_review TEXT,
  effectiveness_reviewed_at INTEGER,
  status TEXT NOT NULL CHECK (
    status IN ('open', 'correction_done', 'action_implemented', 'closed')
  ),
  CHECK (
    status <> 'closed'
    OR (
      correction IS NOT NULL
      AND length(trim(correction)) > 0
      AND root_cause IS NOT NULL
      AND length(trim(root_cause)) > 0
      AND corrective_action IS NOT NULL
      AND length(trim(corrective_action)) > 0
      AND effectiveness_review IS NOT NULL
      AND length(trim(effectiveness_review)) > 0
      AND effectiveness_reviewed_at IS NOT NULL
    )
  )
);

CREATE INDEX IF NOT EXISTS idx_isms_nc_status
  ON isms_nonconformities (status, due_at);

CREATE TABLE IF NOT EXISTS isms_objectives (
  objective_id TEXT PRIMARY KEY,
  objective TEXT NOT NULL CHECK (length(trim(objective)) > 0),
  measurable INTEGER NOT NULL CHECK (measurable IN (0, 1)),
  target_value TEXT,
  current_value TEXT,
  responsible TEXT NOT NULL CHECK (length(trim(responsible)) > 0),
  due_at INTEGER,
  evaluation_method TEXT NOT NULL CHECK (length(trim(evaluation_method)) > 0),
  status TEXT NOT NULL CHECK (
    status IN ('active', 'achieved', 'deferred', 'cancelled')
  ),
  updated_at INTEGER NOT NULL,
  CHECK (
    measurable = 0
    OR (target_value IS NOT NULL AND length(trim(target_value)) > 0)
  )
);
```

## 2. TypeScript — Readiness, Evidence Hashing, Audit Schedule, Nonconformity Closure and Objectives

```ts
// src/isms/readiness.ts
export {};
interface ReadinessEnv {
  DB: D1Database;
}

type ClauseStatus = 'not_started' | 'in_progress' | 'ready' | 'gap';
type AuditType = 'stage_1' | 'stage_2' | 'surveillance_1' | 'surveillance_2' | 'recertification';
type NcSource = 'internal_audit' | 'certification_audit' | 'management_review' | 'monitoring' | 'other';
type NcStatus = 'open' | 'correction_done' | 'action_implemented' | 'closed';
type ObjectiveStatus = 'active' | 'achieved' | 'deferred' | 'cancelled';

interface EvidenceInput {
  clauseRef: string;
  title: string;
  location: string;
  content: string;
  collectedBy: string;
}

interface CertificationAuditInput {
  cycleId: string;
  auditType: AuditType;
  plannedDate: number;
  completedDate: number | null;
  decisionAt: number | null;
  reportRef: string | null;
}

interface NonconformityInput {
  source: NcSource;
  clauseRef: string | null;
  description: string;
  owner: string;
  dueAt: number | null;
  correction: string | null;
  rootCause: string | null;
  correctiveAction: string | null;
  effectivenessReview: string | null;
  status: Exclude<NcStatus, 'closed'>;
}

interface ClosureInput {
  correction: string;
  rootCause: string;
  correctiveAction: string;
  effectivenessReview: string;
}

interface ObjectiveInput {
  objective: string;
  measurable: boolean;
  targetValue: string | null;
  currentValue: string | null;
  responsible: string;
  dueAt: number | null;
  evaluationMethod: string;
  status: ObjectiveStatus;
}

function hasText(value: string | null): boolean {
  return typeof value === 'string' && value.trim().length > 0;
}

async function sha256Hex(content: string): Promise<string> {
  const bytes = new TextEncoder().encode(content);
  const hash = await crypto.subtle.digest('SHA-256', bytes);
  return Array.from(new Uint8Array(hash), (byte) =>
    byte.toString(16).padStart(2, '0'),
  ).join('');
}

async function setClauseStatus(
  env: ReadinessEnv,
  actor: string,
  clauseRef: string,
  status: ClauseStatus,
  now: number = Math.floor(Date.now() / 1000),
): Promise<void> {
  if (!hasText(actor)) throw new Error('An authenticated actor is required.');
  if (!hasText(clauseRef)) throw new Error('Clause reference is required.');
  const statuses: readonly ClauseStatus[] = ['not_started', 'in_progress', 'ready', 'gap'];
  if (!statuses.includes(status)) throw new Error('Clause status is not recognized.');
  const row = await env.DB.prepare(
    `UPDATE isms_clause_checklist
     SET status = ?2, updated_at = ?3
     WHERE clause_ref = ?1
     RETURNING clause_ref`,
  ).bind(clauseRef, status, now).first<{ clause_ref: string }>();
  if (!row) throw new Error('Clause checklist row not found.');
}

async function recordEvidence(
  env: ReadinessEnv,
  input: EvidenceInput,
  now: number = Math.floor(Date.now() / 1000),
): Promise<{ evidenceId: string; sha256: string }> {
  if (!hasText(input.clauseRef)) throw new Error('Clause reference is required.');
  if (!hasText(input.title) || !hasText(input.location)) {
    throw new Error('Evidence title and location are required.');
  }
  if (!hasText(input.collectedBy)) throw new Error('Collector identity is required.');
  const clause = await env.DB.prepare(
    `SELECT clause_ref FROM isms_clause_checklist WHERE clause_ref = ?1`,
  ).bind(input.clauseRef).first<{ clause_ref: string }>();
  if (!clause) throw new Error('Clause checklist row not found.');
  const digest = await sha256Hex(input.content);
  const evidenceId = crypto.randomUUID();
  await env.DB.prepare(
    `INSERT INTO isms_evidence_items
       (evidence_id, clause_ref, title, location, sha256, collected_at, collected_by)
     VALUES (?1, ?2, ?3, ?4, ?5, ?6, ?7)`,
  ).bind(
    evidenceId,
    input.clauseRef,
    input.title.trim(),
    input.location.trim(),
    digest,
    now,
    input.collectedBy.trim(),
  ).run();
  return { evidenceId, sha256: digest };
}

async function recordCertificationAudit(
  env: ReadinessEnv,
  input: CertificationAuditInput,
): Promise<{ auditId: string }> {
  if (!hasText(input.cycleId)) throw new Error('Certification cycle identifier is required.');
  const auditTypes: readonly AuditType[] = [
    'stage_1',
    'stage_2',
    'surveillance_1',
    'surveillance_2',
    'recertification',
  ];
  if (!auditTypes.includes(input.auditType)) {
    throw new Error('Audit type is not recognized.');
  }
  if (!Number.isInteger(input.plannedDate) || input.plannedDate <= 0) {
    throw new Error('A planned audit date is required.');
  }
  if (input.auditType === 'stage_2' && input.completedDate !== null) {
    const stageOne = await env.DB.prepare(
      `SELECT audit_id FROM isms_certification_audits
       WHERE cycle_id = ?1 AND audit_type = 'stage_1' AND completed_date IS NOT NULL
       LIMIT 1`,
    ).bind(input.cycleId).first<{ audit_id: string }>();
    if (!stageOne) {
      throw new Error('Stage 2 completion requires a completed stage 1 audit in the cycle.');
    }
  }
  const auditId = crypto.randomUUID();
  await env.DB.prepare(
    `INSERT INTO isms_certification_audits
       (audit_id, cycle_id, audit_type, planned_date, completed_date, decision_at, report_ref)
     VALUES (?1, ?2, ?3, ?4, ?5, ?6, ?7)`,
  ).bind(
    auditId,
    input.cycleId.trim(),
    input.auditType,
    input.plannedDate,
    input.completedDate,
    input.decisionAt,
    hasText(input.reportRef) ? input.reportRef!.trim() : null,
  ).run();
  return { auditId };
}

async function recordNonconformity(
  env: ReadinessEnv,
  input: NonconformityInput,
  now: number = Math.floor(Date.now() / 1000),
): Promise<{ ncId: string }> {
  const sources: readonly NcSource[] = [
    'internal_audit',
    'certification_audit',
    'management_review',
    'monitoring',
    'other',
  ];
  if (!sources.includes(input.source)) throw new Error('Nonconformity source is not recognized.');
  if (!hasText(input.description) || !hasText(input.owner)) {
    throw new Error('Nonconformity description and owner are required.');
  }
  if (input.status === 'closed') {
    throw new Error('Use closeNonconformity with Clause 10.2 fields to close a nonconformity.');
  }
  const ncId = crypto.randomUUID();
  await env.DB.prepare(
    `INSERT INTO isms_nonconformities
       (nc_id, source, clause_ref, description, detected_at, owner, due_at,
        correction, root_cause, corrective_action, effectiveness_review,
        effectiveness_reviewed_at, status)
     VALUES (?1, ?2, ?3, ?4, ?5, ?6, ?7, ?8, ?9, ?10, ?11, NULL, ?12)`,
  ).bind(
    ncId,
    input.source,
    hasText(input.clauseRef) ? input.clauseRef!.trim() : null,
    input.description.trim(),
    now,
    input.owner.trim(),
    input.dueAt,
    hasText(input.correction) ? input.correction!.trim() : null,
    hasText(input.rootCause) ? input.rootCause!.trim() : null,
    hasText(input.correctiveAction) ? input.correctiveAction!.trim() : null,
    hasText(input.effectivenessReview) ? input.effectivenessReview!.trim() : null,
    input.status,
  ).run();
  return { ncId };
}

async function closeNonconformity(
  env: ReadinessEnv,
  actor: string,
  ncId: string,
  input: ClosureInput,
  now: number = Math.floor(Date.now() / 1000),
): Promise<void> {
  if (!hasText(actor)) throw new Error('An authenticated reviewer is required.');
  if (
    !hasText(input.correction)
    || !hasText(input.rootCause)
    || !hasText(input.correctiveAction)
    || !hasText(input.effectivenessReview)
  ) {
    throw new Error('Clause 10.2 closure requires correction, root cause, action and effectiveness review.');
  }
  const row = await env.DB.prepare(
    `UPDATE isms_nonconformities
     SET correction = ?2,
         root_cause = ?3,
         corrective_action = ?4,
         effectiveness_review = ?5,
         effectiveness_reviewed_at = ?6,
         status = 'closed'
     WHERE nc_id = ?1 AND status <> 'closed'
     RETURNING nc_id`,
  ).bind(
    ncId,
    input.correction.trim(),
    input.rootCause.trim(),
    input.correctiveAction.trim(),
    input.effectivenessReview.trim(),
    now,
  ).first<{ nc_id: string }>();
  if (!row) throw new Error('Open nonconformity not found.');
}

async function saveObjective(
  env: ReadinessEnv,
  objectiveId: string,
  input: ObjectiveInput,
  now: number = Math.floor(Date.now() / 1000),
): Promise<void> {
  if (!hasText(objectiveId)) throw new Error('Objective identifier is required.');
  if (!hasText(input.objective) || !hasText(input.responsible)) {
    throw new Error('Objective and responsible owner are required.');
  }
  if (!hasText(input.evaluationMethod)) {
    throw new Error('Clause 6.2 requires an evaluation method for results.');
  }
  if (input.measurable && !hasText(input.targetValue)) {
    throw new Error('A measurable objective requires a target value.');
  }
  const statuses: readonly ObjectiveStatus[] = ['active', 'achieved', 'deferred', 'cancelled'];
  if (!statuses.includes(input.status)) throw new Error('Objective status is not recognized.');
  await env.DB.prepare(
    `INSERT INTO isms_objectives
       (objective_id, objective, measurable, target_value, current_value,
        responsible, due_at, evaluation_method, status, updated_at)
     VALUES (?1, ?2, ?3, ?4, ?5, ?6, ?7, ?8, ?9, ?10)
     ON CONFLICT(objective_id) DO UPDATE SET
       objective = excluded.objective,
       measurable = excluded.measurable,
       target_value = excluded.target_value,
       current_value = excluded.current_value,
       responsible = excluded.responsible,
       due_at = excluded.due_at,
       evaluation_method = excluded.evaluation_method,
       status = excluded.status,
       updated_at = excluded.updated_at`,
  ).bind(
    objectiveId.trim(),
    input.objective.trim(),
    input.measurable ? 1 : 0,
    hasText(input.targetValue) ? input.targetValue!.trim() : null,
    hasText(input.currentValue) ? input.currentValue!.trim() : null,
    input.responsible.trim(),
    input.dueAt,
    input.evaluationMethod.trim(),
    input.status,
    now,
  ).run();
}

export {
  closeNonconformity,
  recordCertificationAudit,
  recordEvidence,
  recordNonconformity,
  saveObjective,
  setClauseStatus,
  sha256Hex,
};
export type {
  AuditType,
  CertificationAuditInput,
  ClauseStatus,
  ClosureInput,
  EvidenceInput,
  NcSource,
  NcStatus,
  NonconformityInput,
  ObjectiveInput,
  ObjectiveStatus,
  ReadinessEnv,
};
```

## 3. Verification

```sql
SELECT c.clause_ref, c.title, c.owner, c.updated_at
FROM isms_clause_checklist c
WHERE c.status = 'ready'
  AND NOT EXISTS (
    SELECT 1 FROM isms_evidence_items e WHERE e.clause_ref = c.clause_ref
  )
ORDER BY c.clause_ref;
```

```sql
SELECT nc_id, source, clause_ref, description, owner, status
FROM isms_nonconformities
WHERE status = 'closed'
  AND (
    correction IS NULL OR length(trim(correction)) = 0
    OR root_cause IS NULL OR length(trim(root_cause)) = 0
    OR corrective_action IS NULL OR length(trim(corrective_action)) = 0
    OR effectiveness_review IS NULL OR length(trim(effectiveness_review)) = 0
    OR effectiveness_reviewed_at IS NULL
  )
ORDER BY detected_at ASC;
```

```sql
SELECT nc_id, source, description, owner, due_at, status
FROM isms_nonconformities
WHERE status <> 'closed'
  AND due_at IS NOT NULL
  AND due_at < unixepoch()
ORDER BY due_at ASC
LIMIT 100;
```

```sql
SELECT s2.cycle_id, s2.audit_id AS stage_2_id, s2.completed_date
FROM isms_certification_audits s2
WHERE s2.audit_type = 'stage_2'
  AND s2.completed_date IS NOT NULL
  AND NOT EXISTS (
    SELECT 1 FROM isms_certification_audits s1
    WHERE s1.cycle_id = s2.cycle_id
      AND s1.audit_type = 'stage_1'
      AND s1.completed_date IS NOT NULL
  )
ORDER BY s2.completed_date ASC;
```

```sql
SELECT s2.cycle_id, s2.audit_id AS stage_2_id, s2.decision_at,
       s1.audit_id AS surveillance_1_id, s1.planned_date
FROM isms_certification_audits s2
JOIN isms_certification_audits s1
  ON s1.cycle_id = s2.cycle_id
 AND s1.audit_type = 'surveillance_1'
WHERE s2.audit_type = 'stage_2'
  AND s2.decision_at IS NOT NULL
  AND s1.planned_date > CAST(
    strftime('%s', datetime(s2.decision_at, 'unixepoch', '+12 months'))
    AS INTEGER
  )
ORDER BY s2.decision_at ASC;
```

```sql
SELECT objective_id, objective, target_value, current_value, responsible, due_at, status
FROM isms_objectives
WHERE status = 'active'
  AND (
    (due_at IS NOT NULL AND due_at < unixepoch())
    OR current_value IS NULL
    OR length(trim(current_value)) = 0
  )
ORDER BY due_at ASC
LIMIT 100;
```

## Anti-patterns

- Treating ISO/IEC 27001 as a law or as a universal customer requirement. It is a voluntary certifiable standard; determine whether customers, contracts or regulation require certification or whether an alternative assurance report satisfies the need.
- Buying a "93 controls checklist" and marking every control implemented without a risk assessment and Statement of Applicability. Clause 6.1.3 links controls to risk treatment and requires truthful implemented-or-not statements.
- Copying the 2013 Annex A numbering or titles into a 2022 ISMS. The 2013 edition is withdrawn; use the 2022 controls and titles, including 5.15 Access control, 5.22 Monitoring, review and change management of supplier services and 5.23 Information security for use of cloud services.
- Running an internal audit that audits only documents, with no defined criteria or scope and no reporting to management. Clause 9.2.2 requires criteria and scope per audit, objective and impartial auditors, reporting to relevant management and documented information of implementation and results.
- Holding a management review that lists performance data but records no decisions on continual improvement opportunities or ISMS changes. Clause 9.3.3 requires those decisions and documented evidence of the results.
- Closing nonconformities by changing status to closed without cause analysis, corrective action and an effectiveness review. Clause 10.2 requires all of those activities and documented information of the nature of nonconformities, actions and results.

## Gotchas

- ISO/IEC 17021-1:2015 Clause 9.1.3.2 describes a three-year certification cycle with stage 1 and stage 2 initial audits, surveillance audits in the first and second years following the certification decision and a recertification audit in the third year prior to expiration, with a note that industry-specific schemes can differ. Record the certification body's actual schedule and decision dates; the first surveillance audit must not be more than 12 months from the certification decision date under 9.1.3.3.
- Stage 1 and stage 2 audits in this schema refer to the certification body's initial certification audit. Internal audits are Clause 9.2 audits and are not labeled stage 1 or stage 2 by ISO/IEC 27001:2022.
- The checklist is a readiness tool, not a substitute for the ISMS documentation required by the standard. Keep policies, scope, risk assessment, SoA, procedures, audit records and management review records in their controlled repositories and reference them from `isms_evidence_items`.
- `recordEvidence` hashes the content string supplied by the caller. It does not read the object from storage; the caller must pass the exact bytes of the stored artifact or hash the downloaded object before calling the helper. Store the SHA-256 alongside any exported artifact for later comparison.
- `recordCertificationAudit` blocks stage 2 completion when no completed stage 1 exists in the same cycle. The verification query also catches imported history with the same defect; correct data through a documented migration rather than disabling the check.
- The 12-month surveillance rule is specific to ISO/IEC 17021-1:2015; if an industry scheme specifies otherwise, adjust the policy and query rather than treating the query as a universal law.
- ISO/IEC 27001:2022 and ISO/IEC 27002:2022 are distinct: ISO/IEC 27001 contains certifiable requirements, while ISO/IEC 27002 provides control implementation guidance. Do not cite ISO/IEC 27002 as the certifiable standard.
- The earlier cost figures and the 60% SOC 2 overlap claim are not retained because no official source supports them. Obtain scoped quotes from accredited certification bodies and compare scope and criteria against the customer's actual requirement.
- D1 limits include 100 bound parameters per query, 100 KB SQL text per statement and 30 seconds per query. `saveObjective` binds ten parameters; `closeNonconformity` binds six; larger bulk imports should be split into bounded batches.

## Related

- [ISO 27001 Annex A controls](iso-27001-annex-a-controls.md)
- [ISO 27001 ISMS scope definition](iso-27001-isms-scope-definition.md)
- [ISO 27001 risk assessment methodology](iso-27001-risk-assessment-methodology.md)
- [ISO 27001 management review](iso-27001-management-review.md)
- [ISO 27001 internal audit process](iso-27001-internal-audit-process.md)
- [ISO 27001 continuous monitoring automation with Workers and D1](iso-27001-continuous-monitoring-automation-workers-d1.md)
- [Workers ISO 27001 access log with D1](workers-iso-27001-access-log-d1.md)
- [SOC 2 compliance](soc2-compliance.md)

## Sources

- ISO/IEC 27001:2022: https://www.iso.org/standard/27001
- ISO/IEC 27002:2022: https://www.iso.org/standard/27002
- ISO/IEC 27005:2022: https://www.iso.org/standard/80585.html
- ISO/IEC 27006-1:2024: https://www.iso.org/standard/82908.html
- ISO/IEC 17021-1:2015: https://www.iso.org/standard/61651.html
- ISO 31000:2018: https://www.iso.org/standard/65694.html
- AICPA 2017 Trust Services Criteria with revised points of focus 2022: https://www.aicpa-cima.com/resources/download/2017-trust-services-criteria-with-revised-points-of-focus-2022
- Cloudflare D1 limits: https://developers.cloudflare.com/d1/platform/limits/
- Cloudflare D1 SQL statements: https://developers.cloudflare.com/d1/sql-api/sql-statements/
