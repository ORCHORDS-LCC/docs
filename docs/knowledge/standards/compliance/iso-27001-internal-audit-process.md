# iso-27001-internal-audit-process

**Issue:** Running ISO 27001 Clause 9.2 internal audits to maintain certification readiness
**Date:** 2026-08-11
**Status:** documented

## Status correction

Corrected on 2026-12-26 against ISO/IEC 27001:2022 Clauses 7.2, 7.5.3, 9.1, 9.2.1, 9.2.2, 9.3, 10.1 and 10.2, Annex A controls 5.15, 5.18, 8.15, 8.16 and 8.17, and the ISO/IEC 27002:2022, ISO/IEC 17021-1:2015 and ISO 31000:2018 publications.

Earlier revisions stated that an annual internal audit programme is required, with audits at minimum annually and high-risk areas more frequently; required internal auditors to complete ISO 27001 lead auditor training or demonstrate equivalent competence; prescribed a major/minor/observation classification and a five-business-day finding report deadline; called self-auditing a major finding at certification audit; said internal audit reports are confidential legal documents; and omitted the documented-information evidence and corrective-action requirements. Corrected positions:

- **Clause 9.2 is a planned-interval programme, not an annual rule**: 9.2.1 requires internal audits at planned intervals to provide information on whether the ISMS conforms to the organization's own requirements and to ISO/IEC 27001:2022 and whether it is effectively implemented and maintained. 9.2.2 requires planning, establishing, implementing and maintaining one or more audit programmes including frequency, methods, responsibilities, planning requirements and reporting. When establishing the programme, the organization considers the importance of the processes concerned and the results of previous audits. Neither clause sets an annual frequency; an annual full-scope cycle is common practice, not quoted text.
- **Required programme elements**: for each audit, 9.2.2 requires defining audit criteria and scope, selecting auditors and conducting audits to ensure objectivity and impartiality of the audit process, and ensuring results are reported to relevant management. Documented information must be available as evidence of implementing the audit programme and of the audit results. Results also feed management review under 9.3.2 (audit results are an input) and nonconformity handling under 10.2.
- **No lead-auditor certificate mandate in 9.2**: ISO/IEC 27001:2022 Clause 7.2 requires the organization to determine the necessary competence of persons doing work under its control that affects information security performance, ensure those persons are competent, evaluate the effectiveness of actions taken and retain documented evidence. Clause 9.2 requires auditor selection and conduct that ensure objectivity and impartiality; it does not state that internal auditors must hold an ISO 27001 lead auditor certificate. Training or experience can demonstrate competence, and the organization defines the criteria.
- **Findings classification is local**: the standard requires documented information of the nature of nonconformities, actions taken and results of corrective action (10.2). The terms major nonconformity, minor nonconformity and observation are certification-body and industry taxonomy used in third-party audits; they are not a mandated internal-audit classification. ISO/IEC 17021-1:2015 contains requirements for bodies providing audit and certification of management systems; internal audit records are examined during certification, but the internal programme itself is governed by 9.2.
- **No five-day reporting deadline or mandatory follow-up audit**: 9.2.2 requires results to be reported to relevant management; it sets no business-day deadline. 10.2 requires reacting to a nonconformity, evaluating the need for action to eliminate causes by reviewing the nonconformity, determining its causes and determining whether similar nonconformities exist, implementing action, reviewing the effectiveness of corrective action and making ISMS changes if necessary. A follow-up audit is one possible effectiveness review method, not a quoted requirement.
- **Objectivity and confidentiality**: self-auditing conflicts with the objectivity and impartiality required by 9.2.2, so the schema prevents an auditor being recorded as the owner of the audited area, but the standard does not contain a "major finding at certification audit" quote. Audit reports and working papers are documented information controlled under Clause 7.5.3 for identification, review, approval, availability, protection, storage, retention and disposition; they are not automatically legal documents or privileged, and legal classification is a matter for the organization and its counsel.
- **Code and evidence**: replaced the checklist prose with `isms_audit_programmes`, `isms_internal_audits`, `isms_audit_team`, `isms_audit_findings`, `isms_corrective_actions` and `isms_audit_evidence`, TypeScript helpers for programme, audit, impartial team assignment, findings, corrective action and effectiveness review, an explicit-column audit evidence export helper, six Verification SQL queries, relative Related links and official sources.

## Symptom / Use-case

An organization is preparing for ISO/IEC 27001:2022 certification and needs its Clause 9.2 internal audit programme to be defensible. The programme must show frequency and methods, responsibilities, planning and reporting; audits must have defined criteria and scope, impartial auditors and results reported to management; findings and corrective actions need traceable evidence; and the organization needs to show why its frequency is appropriate rather than relying on an unsupported "annual" rule.

## Context

Clause 9.2 of ISO/IEC 27001:2022 is part of the management system requirements:

- 9.2.1 General: conduct internal audits at planned intervals to provide information on whether the ISMS conforms to the organization's own requirements and to the standard and is effectively implemented and maintained.
- 9.2.2 Internal audit programme: plan, establish, implement and maintain audit programme(s) with frequency, methods, responsibilities, planning requirements and reporting; consider the importance of processes and previous audit results; define audit criteria and scope for each audit; select auditors and conduct audits ensuring objectivity and impartiality; ensure results are reported to relevant management; documented information must be available as evidence of implementing the programme and audit results.
- Related clauses: 7.2 competence and documented evidence; 7.5.3 control of documented information including protection, retention and disposition; 9.1 monitoring, measurement, analysis and evaluation; 9.3 management review with audit results as an input; 10.2 nonconformity and corrective action with documented information of nonconformities, actions and results.
- Relevant Annex A controls selected through risk treatment (6.1.3) can include 5.15 Access control, 5.18 Access rights, 8.15 Logging, 8.16 Monitoring activities and 8.17 Clock synchronization. ISO/IEC 27002:2022 provides implementation guidance for Annex A controls and is not certifiable itself.

The frequency, finding taxonomy, due dates and retention period are local policy choices. They should be documented in the audit programme, approved by management and reviewed with the audit results. ISO/IEC 17021-1:2015 governs certification bodies that audit the ISMS; an organization prepares for that audit by operating its own Clause 9.2 programme, not by inventing extra internal requirements.

## 1. Schema — Audit Programmes, Audits, Impartial Teams, Findings, Corrective Actions and Evidence

```sql
CREATE TABLE IF NOT EXISTS isms_audit_programmes (
  programme_id          TEXT    PRIMARY KEY,
  title                 TEXT    NOT NULL CHECK (length(trim(title)) > 0),
  isms_scope            TEXT    NOT NULL CHECK (length(trim(isms_scope)) > 0),
  frequency_months      INTEGER NOT NULL CHECK (frequency_months BETWEEN 1 AND 60),
  methods               TEXT    NOT NULL CHECK (length(trim(methods)) > 0),
  responsibilities      TEXT    NOT NULL CHECK (length(trim(responsibilities)) > 0),
  planning_requirements TEXT    NOT NULL CHECK (length(trim(planning_requirements)) > 0),
  reporting_path        TEXT    NOT NULL CHECK (length(trim(reporting_path)) > 0),
  approved_by           TEXT    NOT NULL CHECK (length(trim(approved_by)) > 0),
  approved_at           INTEGER NOT NULL CHECK (approved_at > 0),
  created_at            INTEGER NOT NULL CHECK (created_at > 0)
);

CREATE TABLE IF NOT EXISTS isms_internal_audits (
  audit_id         TEXT    PRIMARY KEY,
  programme_id     TEXT    NOT NULL REFERENCES isms_audit_programmes (programme_id),
  criteria         TEXT    NOT NULL CHECK (length(trim(criteria)) > 0),
  scope            TEXT    NOT NULL CHECK (length(trim(scope)) > 0),
  lead_auditor     TEXT    NOT NULL CHECK (length(trim(lead_auditor)) > 0),
  planned_start    INTEGER NOT NULL CHECK (planned_start > 0),
  planned_end      INTEGER NOT NULL CHECK (planned_end >= planned_start),
  performed_start  INTEGER,
  performed_end    INTEGER,
  report_issued_at INTEGER,
  reported_to      TEXT,
  status           TEXT    NOT NULL DEFAULT 'planned'
                   CHECK (status IN ('planned', 'in_progress', 'completed', 'cancelled')),
  CHECK (performed_end IS NULL OR performed_start IS NULL OR performed_end >= performed_start),
  CHECK (status <> 'completed' OR (performed_start IS NOT NULL AND performed_end IS NOT NULL)),
  CHECK (status <> 'completed' OR (report_issued_at IS NOT NULL AND reported_to IS NOT NULL AND length(trim(reported_to)) > 0))
);

CREATE INDEX IF NOT EXISTS idx_isms_audits_programme
  ON isms_internal_audits (programme_id, planned_start);

CREATE TABLE IF NOT EXISTS isms_audit_team (
  audit_id             TEXT    NOT NULL REFERENCES isms_internal_audits (audit_id),
  auditor_id           TEXT    NOT NULL CHECK (length(trim(auditor_id)) > 0),
  area_covered         TEXT    NOT NULL CHECK (length(trim(area_covered)) > 0),
  area_owner           TEXT    NOT NULL CHECK (length(trim(area_owner)) > 0),
  impartiality_attested INTEGER NOT NULL CHECK (impartiality_attested IN (0, 1)),
  conflict_note        TEXT,
  PRIMARY KEY (audit_id, auditor_id, area_covered),
  CHECK (auditor_id <> area_owner),
  CHECK (impartiality_attested = 1 OR conflict_note IS NOT NULL)
);

CREATE TABLE IF NOT EXISTS isms_audit_findings (
  finding_id       TEXT    PRIMARY KEY,
  audit_id         TEXT    NOT NULL REFERENCES isms_internal_audits (audit_id),
  finding_type     TEXT    NOT NULL CHECK (finding_type IN ('nonconformity', 'improvement_opportunity', 'observation')),
  clause_ref       TEXT    NOT NULL CHECK (length(trim(clause_ref)) > 0),
  description      TEXT    NOT NULL CHECK (length(trim(description)) > 0),
  objective_evidence TEXT  NOT NULL CHECK (length(trim(objective_evidence)) > 0),
  raised_at        INTEGER NOT NULL CHECK (raised_at > 0),
  reported_to      TEXT    NOT NULL CHECK (length(trim(reported_to)) > 0),
  status           TEXT    NOT NULL DEFAULT 'open' CHECK (status IN ('open', 'closed')),
  closed_at        INTEGER,
  CHECK (status <> 'closed' OR closed_at IS NOT NULL)
);

CREATE INDEX IF NOT EXISTS idx_isms_findings_audit
  ON isms_audit_findings (audit_id, raised_at);

CREATE TABLE IF NOT EXISTS isms_corrective_actions (
  action_id             TEXT    PRIMARY KEY,
  finding_id            TEXT    NOT NULL REFERENCES isms_audit_findings (finding_id),
  cause_analysis        TEXT    NOT NULL CHECK (length(trim(cause_analysis)) > 0),
  action_plan           TEXT    NOT NULL CHECK (length(trim(action_plan)) > 0),
  owner                 TEXT    NOT NULL CHECK (length(trim(owner)) > 0),
  due_at                INTEGER NOT NULL CHECK (due_at > 0),
  implemented_at        INTEGER,
  effectiveness_review_at INTEGER,
  effectiveness_result  TEXT CHECK (effectiveness_result IS NULL OR effectiveness_result IN ('effective', 'not_effective', 'pending')),
  status                TEXT    NOT NULL DEFAULT 'open' CHECK (status IN ('open', 'implemented', 'verified', 'closed')),
  created_at            INTEGER NOT NULL CHECK (created_at > 0),
  CHECK (implemented_at IS NULL OR implemented_at >= created_at),
  CHECK (effectiveness_review_at IS NULL OR implemented_at IS NOT NULL)
);

CREATE INDEX IF NOT EXISTS idx_isms_actions_finding
  ON isms_corrective_actions (finding_id, status);

CREATE TABLE IF NOT EXISTS isms_audit_evidence (
  evidence_id  TEXT    PRIMARY KEY,
  audit_id     TEXT    NOT NULL REFERENCES isms_internal_audits (audit_id),
  description  TEXT    NOT NULL CHECK (length(trim(description)) > 0),
  location     TEXT    NOT NULL CHECK (length(trim(location)) > 0),
  sha256       TEXT    NOT NULL CHECK (length(sha256) = 64),
  recorded_at  INTEGER NOT NULL CHECK (recorded_at > 0)
);

CREATE INDEX IF NOT EXISTS idx_isms_evidence_audit
  ON isms_audit_evidence (audit_id, recorded_at);
```

## 2. TypeScript — Programme, Audit, Impartial Team, Finding, Corrective Action and Evidence Helpers

```typescript
export interface Env {
  DB: D1Database;
}

export type FindingType = 'nonconformity' | 'improvement_opportunity' | 'observation';
export type EffectivenessResult = 'effective' | 'not_effective' | 'pending';

const IDENTIFIER_PATTERN = /^[A-Za-z0-9_.:@| -]{1,128}$/;

function nowSeconds(): number {
  return Math.floor(Date.now() / 1000);
}

function requireText(value: string, field: string, maxLength: number): string {
  if (typeof value !== 'string' || value.trim().length === 0 || value.length > maxLength) {
    throw new Error(`invalid ${field}`);
  }
  return value.trim();
}

function requireIdentifier(value: string, field: string): string {
  if (!IDENTIFIER_PATTERN.test(value)) throw new Error(`invalid ${field}`);
  return value;
}

function requirePositiveInteger(value: number, field: string): number {
  if (!Number.isInteger(value) || value <= 0) throw new Error(`invalid ${field}`);
  return value;
}

export async function createAuditProgramme(
  env: Env,
  input: {
    title: string;
    ismsScope: string;
    frequencyMonths: number;
    methods: string;
    responsibilities: string;
    planningRequirements: string;
    reportingPath: string;
    approvedBy: string;
    approvedAt?: number;
  },
): Promise<string> {
  if (!Number.isInteger(input.frequencyMonths) || input.frequencyMonths < 1 || input.frequencyMonths > 60) {
    throw new Error('frequencyMonths must be between 1 and 60');
  }
  const programmeId = crypto.randomUUID();
  const approvedAt = input.approvedAt ?? nowSeconds();
  await env.DB.prepare(
    `INSERT INTO isms_audit_programmes
       (programme_id, title, isms_scope, frequency_months, methods, responsibilities,
        planning_requirements, reporting_path, approved_by, approved_at, created_at)
     VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)`,
  ).bind(
    programmeId,
    requireText(input.title, 'title', 200),
    requireText(input.ismsScope, 'ismsScope', 1000),
    input.frequencyMonths,
    requireText(input.methods, 'methods', 1000),
    requireText(input.responsibilities, 'responsibilities', 1000),
    requireText(input.planningRequirements, 'planningRequirements', 1000),
    requireText(input.reportingPath, 'reportingPath', 500),
    requireIdentifier(input.approvedBy, 'approvedBy'),
    requirePositiveInteger(approvedAt, 'approvedAt'),
    nowSeconds(),
  ).run();
  return programmeId;
}

export async function scheduleInternalAudit(
  env: Env,
  input: {
    programmeId: string;
    criteria: string;
    scope: string;
    leadAuditor: string;
    plannedStart: number;
    plannedEnd: number;
  },
): Promise<string> {
  requireIdentifier(input.programmeId, 'programmeId');
  requirePositiveInteger(input.plannedStart, 'plannedStart');
  requirePositiveInteger(input.plannedEnd, 'plannedEnd');
  if (input.plannedEnd < input.plannedStart) throw new Error('plannedEnd must not precede plannedStart');
  const programme = await env.DB.prepare(
    'SELECT programme_id FROM isms_audit_programmes WHERE programme_id = ?',
  ).bind(input.programmeId).first<{ programme_id: string }>();
  if (!programme) throw new Error('audit programme not found');

  const auditId = crypto.randomUUID();
  await env.DB.prepare(
    `INSERT INTO isms_internal_audits
       (audit_id, programme_id, criteria, scope, lead_auditor, planned_start, planned_end, status)
     VALUES (?, ?, ?, ?, ?, ?, ?, 'planned')`,
  ).bind(
    auditId,
    input.programmeId,
    requireText(input.criteria, 'criteria', 1000),
    requireText(input.scope, 'scope', 1000),
    requireIdentifier(input.leadAuditor, 'leadAuditor'),
    input.plannedStart,
    input.plannedEnd,
  ).run();
  return auditId;
}

export async function assignAuditor(
  env: Env,
  input: {
    auditId: string;
    auditorId: string;
    areaCovered: string;
    areaOwner: string;
    conflictNote?: string;
  },
): Promise<void> {
  requireIdentifier(input.auditId, 'auditId');
  const auditorId = requireIdentifier(input.auditorId, 'auditorId');
  const areaOwner = requireIdentifier(input.areaOwner, 'areaOwner');
  if (auditorId === areaOwner) throw new Error('auditor cannot be the owner of the audited area');
  const audit = await env.DB.prepare(
    "SELECT audit_id, status FROM isms_internal_audits WHERE audit_id = ?",
  ).bind(input.auditId).first<{ audit_id: string; status: string }>();
  if (!audit) throw new Error('internal audit not found');
  if (audit.status === 'completed' || audit.status === 'cancelled') {
    throw new Error('cannot assign an auditor to a closed audit');
  }
  await env.DB.prepare(
    `INSERT INTO isms_audit_team
       (audit_id, auditor_id, area_covered, area_owner, impartiality_attested, conflict_note)
     VALUES (?, ?, ?, ?, 1, ?)`,
  ).bind(
    input.auditId,
    auditorId,
    requireText(input.areaCovered, 'areaCovered', 200),
    areaOwner,
    input.conflictNote ? requireText(input.conflictNote, 'conflictNote', 500) : null,
  ).run();
}

export async function recordFinding(
  env: Env,
  input: {
    auditId: string;
    findingType: FindingType;
    clauseRef: string;
    description: string;
    objectiveEvidence: string;
    reportedTo: string;
    raisedAt?: number;
  },
): Promise<string> {
  requireIdentifier(input.auditId, 'auditId');
  if (!['nonconformity', 'improvement_opportunity', 'observation'].includes(input.findingType)) {
    throw new Error('invalid finding type');
  }
  const audit = await env.DB.prepare(
    'SELECT audit_id FROM isms_internal_audits WHERE audit_id = ?',
  ).bind(input.auditId).first<{ audit_id: string }>();
  if (!audit) throw new Error('internal audit not found');

  const findingId = crypto.randomUUID();
  await env.DB.prepare(
    `INSERT INTO isms_audit_findings
       (finding_id, audit_id, finding_type, clause_ref, description, objective_evidence,
        raised_at, reported_to, status)
     VALUES (?, ?, ?, ?, ?, ?, ?, ?, 'open')`,
  ).bind(
    findingId,
    input.auditId,
    input.findingType,
    requireText(input.clauseRef, 'clauseRef', 120),
    requireText(input.description, 'description', 2000),
    requireText(input.objectiveEvidence, 'objectiveEvidence', 2000),
    requirePositiveInteger(input.raisedAt ?? nowSeconds(), 'raisedAt'),
    requireIdentifier(input.reportedTo, 'reportedTo'),
  ).run();
  return findingId;
}

export async function recordCorrectiveAction(
  env: Env,
  input: {
    findingId: string;
    causeAnalysis: string;
    actionPlan: string;
    owner: string;
    dueAt: number;
    createdAt?: number;
  },
): Promise<string> {
  requireIdentifier(input.findingId, 'findingId');
  requirePositiveInteger(input.dueAt, 'dueAt');
  const finding = await env.DB.prepare(
    'SELECT finding_id FROM isms_audit_findings WHERE finding_id = ?',
  ).bind(input.findingId).first<{ finding_id: string }>();
  if (!finding) throw new Error('finding not found');
  const createdAt = requirePositiveInteger(input.createdAt ?? nowSeconds(), 'createdAt');
  if (input.dueAt < createdAt) throw new Error('dueAt must not precede createdAt');

  const actionId = crypto.randomUUID();
  await env.DB.prepare(
    `INSERT INTO isms_corrective_actions
       (action_id, finding_id, cause_analysis, action_plan, owner, due_at, status, created_at)
     VALUES (?, ?, ?, ?, ?, ?, 'open', ?)`,
  ).bind(
    actionId,
    input.findingId,
    requireText(input.causeAnalysis, 'causeAnalysis', 2000),
    requireText(input.actionPlan, 'actionPlan', 2000),
    requireIdentifier(input.owner, 'owner'),
    input.dueAt,
    createdAt,
  ).run();
  return actionId;
}

export async function markActionImplemented(
  env: Env,
  actionId: string,
  implementedAt: number = nowSeconds(),
): Promise<void> {
  requireIdentifier(actionId, 'actionId');
  requirePositiveInteger(implementedAt, 'implementedAt');
  const updated = await env.DB.prepare(
    `UPDATE isms_corrective_actions
     SET implemented_at = ?, status = 'implemented'
     WHERE action_id = ? AND status = 'open'
     RETURNING action_id`,
  ).bind(implementedAt, actionId).all<{ action_id: string }>();
  if (updated.results.length === 0) throw new Error('action not open or not found');
}

export async function recordEffectivenessReview(
  env: Env,
  input: { actionId: string; reviewAt?: number; result: EffectivenessResult },
): Promise<void> {
  requireIdentifier(input.actionId, 'actionId');
  if (!['effective', 'not_effective', 'pending'].includes(input.result)) {
    throw new Error('invalid effectiveness result');
  }
  const action = await env.DB.prepare(
    'SELECT implemented_at, status FROM isms_corrective_actions WHERE action_id = ?',
  ).bind(input.actionId).first<{ implemented_at: number | null; status: string }>();
  if (!action) throw new Error('corrective action not found');
  if (action.status !== 'implemented' || action.implemented_at === null) {
    throw new Error('action must be implemented before effectiveness review');
  }
  const reviewAt = requirePositiveInteger(input.reviewAt ?? nowSeconds(), 'reviewAt');
  if (reviewAt < action.implemented_at) throw new Error('reviewAt must not precede implementedAt');
  const nextStatus = input.result === 'effective' ? 'verified' : 'open';
  const updated = await env.DB.prepare(
    `UPDATE isms_corrective_actions
     SET effectiveness_review_at = ?, effectiveness_result = ?, status = ?
     WHERE action_id = ? AND status = 'implemented'
     RETURNING action_id`,
  ).bind(reviewAt, input.result, nextStatus, input.actionId).all<{ action_id: string }>();
  if (updated.results.length === 0) throw new Error('effectiveness review was not recorded');
}

export async function exportAuditEvidence(
  env: Env,
  auditId: string,
): Promise<Record<string, unknown>> {
  requireIdentifier(auditId, 'auditId');
  const audit = await env.DB.prepare(
    `SELECT a.audit_id, a.programme_id, a.criteria, a.scope, a.lead_auditor,
            a.planned_start, a.planned_end, a.performed_start, a.performed_end,
            a.report_issued_at, a.reported_to, a.status,
            p.title AS programme_title, p.frequency_months, p.methods,
            p.responsibilities, p.planning_requirements, p.reporting_path,
            p.approved_by, p.approved_at
     FROM isms_internal_audits a
     JOIN isms_audit_programmes p ON p.programme_id = a.programme_id
     WHERE a.audit_id = ?`,
  ).bind(auditId).first<Record<string, unknown>>();
  if (!audit) throw new Error('internal audit not found');

  const team = await env.DB.prepare(
    `SELECT auditor_id, area_covered, area_owner, impartiality_attested, conflict_note
     FROM isms_audit_team
     WHERE audit_id = ?
     ORDER BY area_covered ASC, auditor_id ASC`,
  ).bind(auditId).all();
  const findings = await env.DB.prepare(
    `SELECT finding_id, finding_type, clause_ref, description, objective_evidence,
            raised_at, reported_to, status, closed_at
     FROM isms_audit_findings
     WHERE audit_id = ?
     ORDER BY raised_at ASC
     LIMIT 500`,
  ).bind(auditId).all();
  const actions = await env.DB.prepare(
    `SELECT c.action_id, c.finding_id, c.cause_analysis, c.action_plan, c.owner,
            c.due_at, c.implemented_at, c.effectiveness_review_at,
            c.effectiveness_result, c.status, c.created_at
     FROM isms_corrective_actions c
     JOIN isms_audit_findings f ON f.finding_id = c.finding_id
     WHERE f.audit_id = ?
     ORDER BY c.created_at ASC
     LIMIT 500`,
  ).bind(auditId).all();
  const evidence = await env.DB.prepare(
    `SELECT evidence_id, description, location, sha256, recorded_at
     FROM isms_audit_evidence
     WHERE audit_id = ?
     ORDER BY recorded_at ASC
     LIMIT 500`,
  ).bind(auditId).all();

  return {
    generatedAt: nowSeconds(),
    audit,
    team: team.results,
    findings: findings.results,
    correctiveActions: actions.results,
    evidence: evidence.results,
  };
}
```

## 3. Verification

```sql
SELECT a.audit_id, a.status, a.planned_start
FROM isms_internal_audits a
WHERE NOT EXISTS (
  SELECT 1
  FROM isms_audit_team t
  WHERE t.audit_id = a.audit_id
    AND t.impartiality_attested = 1
)
ORDER BY a.planned_start ASC
LIMIT 50;
```

```sql
SELECT audit_id, auditor_id, area_covered, area_owner, impartiality_attested
FROM isms_audit_team
WHERE auditor_id = area_owner
ORDER BY audit_id, area_covered
LIMIT 50;
```

```sql
SELECT audit_id, criteria, scope, performed_end, report_issued_at, reported_to, status
FROM isms_internal_audits
WHERE status = 'completed'
  AND (
    performed_end IS NULL
    OR report_issued_at IS NULL
    OR reported_to IS NULL
    OR length(trim(reported_to)) = 0
  )
ORDER BY planned_start ASC
LIMIT 50;
```

```sql
SELECT f.finding_id, f.audit_id, f.clause_ref, f.finding_type, f.raised_at
FROM isms_audit_findings f
WHERE f.finding_type = 'nonconformity'
  AND NOT EXISTS (
    SELECT 1
    FROM isms_corrective_actions c
    WHERE c.finding_id = f.finding_id
  )
ORDER BY f.raised_at ASC
LIMIT 50;
```

```sql
SELECT action_id, finding_id, owner, due_at, implemented_at,
       effectiveness_review_at, effectiveness_result, status
FROM isms_corrective_actions
WHERE status IN ('open', 'implemented')
  AND (due_at < unixepoch() OR effectiveness_review_at IS NULL)
ORDER BY due_at ASC
LIMIT 50;
```

```sql
SELECT
  p.programme_id,
  p.title,
  p.frequency_months,
  p.approved_at,
  COUNT(a.audit_id) AS audit_count,
  MAX(a.planned_end) AS latest_planned_end
FROM isms_audit_programmes p
LEFT JOIN isms_internal_audits a
  ON a.programme_id = p.programme_id
GROUP BY p.programme_id, p.title, p.frequency_months, p.approved_at
ORDER BY p.approved_at ASC
LIMIT 50;
```

## Anti-patterns

- Copying "annual internal audit" or "high-risk areas more frequently" into policy as if Clause 9.2 states a frequency. Clause 9.2.2 requires planned intervals and a programme that considers process importance and previous audit results.
- Running internal audits without defined criteria and scope, without objective and impartial auditors, or without reporting results to relevant management. These are express 9.2.2 requirements.
- Treating an ISO 27001 lead auditor course as the only acceptable evidence of competence. Clause 7.2 requires determined competence and retained evidence; training is one path.
- Adopting certification-body finding labels (major, minor, observation) as a requirement of the standard, or imposing an unsupported five-business-day report deadline.
- Leaving nonconformities without a corrective action or closing them without an effectiveness review. Clause 10.2 requires cause evaluation, action, effectiveness review and documented information.
- Storing entire audit reports and evidence in an unrestricted table or sharing them broadly. Clause 7.5.3 requires control of documented information, access and retention; classify and limit access.

## Gotchas

- The schema enforces auditor and area owner separation and requires impartiality attestation. A conflict that cannot be avoided should be documented and escalated before assigning a different auditor; the check is a design control, not an absolute ethical test.
- `frequency_months` is a planning field, not a legal maximum. The organization should record the rationale for its programme frequency in planning records and review it when processes, risks or previous audit results change.
- Completed audits require a performed end date, a report issuance time and a recipient in the schema. Do not set status to completed before the report is actually issued and reported; use a transaction or ordered updates in the application.
- A `not_effective` effectiveness review returns the action to `open` status with a recorded review date. Create a revised action plan or update the action plan and due date through a controlled correction; do not erase the prior review.
- Certification bodies operate under ISO/IEC 17021-1:2015 and examine internal audit and management review processes as evidence of the ISMS. Missing programme records, criteria, scope, impartiality or reporting are the usual certification findings; a single fixed annual schedule is not the test.
- Retain audit programme, plans, reports, findings and corrective-action records according to the organization's documented information policy and applicable legal or contractual requirements; Clause 9.2 itself does not set a retention duration.

## Related

- [ISO 27001 management review](iso-27001-management-review.md)
- [ISO 27001 ISMS scope definition](iso-27001-isms-scope-definition.md)
- [ISO 27001 risk assessment methodology](iso-27001-risk-assessment-methodology.md)
- [ISO 27001 Annex A controls](iso-27001-annex-a-controls.md)
- [ISO 27001 compliance](iso-27001-compliance.md)
- [Workers ISO 27001 access log with D1](workers-iso-27001-access-log-d1.md)
- [ISO 27001 continuous monitoring automation with Workers and D1](iso-27001-continuous-monitoring-automation-workers-d1.md)

## Sources

- ISO/IEC 27001:2022: https://www.iso.org/standard/27001
- ISO/IEC 27002:2022: https://www.iso.org/standard/27002
- ISO/IEC 17021-1:2015: https://www.iso.org/standard/61651.html
- ISO 31000:2018: https://www.iso.org/standard/65694.html
- ISO/IEC 27000 family overview: https://www.iso.org/standard/iso-iec-27000-family
