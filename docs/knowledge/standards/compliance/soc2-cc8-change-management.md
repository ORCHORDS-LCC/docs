# soc2-cc8-change-management

**Issue:** SOC 2 CC8 change management controls for production environments
**Date:** 2026-08-11
**Status:** documented

## Status correction

Corrected on 2026-12-26 against the AICPA 2017 Trust Services Criteria with revised points of focus (2022), the AICPA SOC 2 guidance pages and Cloudflare D1 documentation.

Earlier revisions stated that CC8 requires a specific six-step workflow built around Jira or Linear tickets, at least one other engineer, a senior engineer plus manager for high-risk changes, a staging environment, deployment exclusively through CI/CD with no manual production changes, a post-deployment verification step, Slack screenshot or phone approval for emergency changes and a retrospective ticket within 24 hours. CC8.1 is an outcome criterion: the entity authorizes, designs, develops or acquires, configures, documents, tests, approves and implements changes to infrastructure, data, software and procedures. Its points of focus describe managing changes across the system life cycle, authorization prior to design or acquisition, secure design and development, documentation and tracking, configuration, testing prior to production, approval prior to implementation, deployment with consideration of segregation of responsibilities, emergency change procedures and timely patch management. The TSC does not name a ticketing product, prescribe a staging environment, require CI/CD-only deployment, fix approval headcount or set a 24-hour retrospective deadline; those are local implementation choices. The card now maps each CC8.1 verb to stored evidence and code, separates the criterion from local approval policy, and adds guarded transitions so a production deployment cannot be recorded without approval or emergency authorization and tests.

- **Criteria scope:** CC8.1 authorization, design, acquisition or development, configuration, documentation, testing, approval and implementation are mapped to change requests, approvals, tests, deployments, emergency authorizations and verifications.
- **Segregation of duties:** the requester cannot approve their own change at both the schema-trigger and helper layers, and local policy requires two distinct approvers for high-risk changes.
- **Emergency changes:** urgent changes use a documented authorization path with reason and requester separation, plus a local retrospective deadline; the 24-hour example is policy, not a TSC constant.
- **Deployment guard:** production deployment requires an approved request and pre-production passed test evidence, or a recorded emergency authorization.

## Symptom / Use-case

A SOC 2 examination with security in scope includes CC8.1. Teams need auditable records showing that every production change, including database migrations, configuration updates, infrastructure changes and procedure changes, was requested, documented with rollback and test plans, tested before production, approved by someone other than the author, deployed under a controlled process and verified after deployment. Emergency changes need a reasoned authorization path and retrospective review without pretending the emergency bypassed all evidence.

## Context

The AICPA 2017 Trust Services Criteria (with revised points of focus 2022) define CC8.1:

> The entity authorizes, designs, develops or acquires, configures, documents, tests, approves, and implements changes to infrastructure, data, software, and procedures to meet its objectives.

Points of focus include:

- Managing changes throughout the system life cycle, including a process for infrastructure, data, software and manual or automated procedures.
- Authorizing changes prior to design, development or acquisition and configuration.
- Designing and developing changes securely, documenting changes, and tracking changes prior to implementation.
- Configuring software and maintaining a baseline configuration of IT technology.
- Testing internally developed and acquired system changes prior to implementation into production, including examples such as unit, integration, regression, static and dynamic source code, quality assurance and automated testing, whether point in time or continuous.
- Approving system changes prior to implementation.
- Deploying system changes with consideration of segregation of responsibilities, for example restricting unilateral code development or testing and implementation by a single user, to prevent or detect unauthorized changes.
- Identifying and evaluating changes, including changes required to remediate incidents, and initiating the change process when such changes are identified.
- Providing a process for authorizing, designing, testing, approving and implementing changes necessary in emergency situations, that is, changes needed in an urgent timeframe.
- Managing patch changes through identification, evaluation, testing, approval and timely implementation.

When availability is in scope, an additional point of focus asks the entity to consider system resilience and test resilience during development. When confidentiality or privacy is in scope, additional points of focus address protecting that information during design, development, testing, implementation and change processes.

The TSC does not prescribe a particular ticketing system, change advisory board, environment topology, CI/CD platform or retrospective duration. Those are local policy choices that should be written into the entity's change management policy and tested against its own criteria. CC8.1 also intersects with CC7.1 configuration and vulnerability monitoring, CC7.4 incident remediation changes, CC6.8 software change controls and malformed-software prevention, and CC7.3 event response. The schema below records organization-controlled change evidence and does not replace the service auditor's tests.

## 1. Change management schema

The schema distinguishes change requests, immutable approval records, test results, deployment records, emergency authorizations and post-deployment verifications. Change types include application, infrastructure, configuration, database and procedure changes because CC8.1 names infrastructure, data, software and procedures. Risk levels are local policy; high-risk changes require two distinct approvers, while emergency changes use the emergency authorization path.

```sql
-- migrations/0008_change_management.sql
CREATE TABLE IF NOT EXISTS change_requests (
  id            TEXT PRIMARY KEY,
  title         TEXT NOT NULL CHECK (length(trim(title)) > 0),
  description   TEXT NOT NULL CHECK (length(trim(description)) > 0),
  change_type   TEXT NOT NULL CHECK (change_type IN ('APPLICATION','INFRASTRUCTURE','CONFIGURATION','DATABASE','PROCEDURE')),
  risk_level    TEXT NOT NULL CHECK (risk_level IN ('LOW','MEDIUM','HIGH','EMERGENCY')),
  requester     TEXT NOT NULL,
  rollback_plan TEXT NOT NULL CHECK (length(trim(rollback_plan)) > 0),
  test_plan     TEXT NOT NULL CHECK (length(trim(test_plan)) > 0),
  status        TEXT NOT NULL CHECK (status IN ('DRAFT','SUBMITTED','APPROVED','REJECTED','DEPLOYED','VERIFIED','ROLLED_BACK')),
  created_at    INTEGER NOT NULL,
  submitted_at  INTEGER,
  CHECK ((status = 'DRAFT' AND submitted_at IS NULL) OR (status != 'DRAFT' AND submitted_at IS NOT NULL)),
  CHECK (risk_level != 'EMERGENCY' OR change_type IN ('APPLICATION','INFRASTRUCTURE','CONFIGURATION','DATABASE','PROCEDURE'))
);

CREATE TABLE IF NOT EXISTS change_approvals (
  id             INTEGER PRIMARY KEY AUTOINCREMENT,
  change_id      TEXT NOT NULL REFERENCES change_requests(id),
  approver       TEXT NOT NULL,
  approval_tier  TEXT NOT NULL CHECK (approval_tier IN ('PEER','SENIOR','MANAGER')),
  decision       TEXT NOT NULL CHECK (decision IN ('APPROVED','REJECTED')),
  decided_at     INTEGER NOT NULL,
  comment        TEXT,
  UNIQUE (change_id, approver)
);

CREATE TRIGGER IF NOT EXISTS trg_change_approvals_no_self
BEFORE INSERT ON change_approvals
BEGIN
  SELECT CASE
    WHEN (SELECT requester FROM change_requests WHERE id = NEW.change_id) = NEW.approver
    THEN RAISE(ABORT, 'requester cannot approve their own change')
  END;
END;

CREATE TRIGGER IF NOT EXISTS trg_change_approvals_only_submitted
BEFORE INSERT ON change_approvals
BEGIN
  SELECT CASE
    WHEN (SELECT status FROM change_requests WHERE id = NEW.change_id) IS NOT 'SUBMITTED'
    THEN RAISE(ABORT, 'change request must be submitted before approval')
  END;
END;

CREATE TRIGGER IF NOT EXISTS trg_change_approvals_no_update
BEFORE UPDATE ON change_approvals
BEGIN
  SELECT RAISE(ABORT, 'change_approvals is append-only');
END;

CREATE TRIGGER IF NOT EXISTS trg_change_approvals_no_delete
BEFORE DELETE ON change_approvals
BEGIN
  SELECT RAISE(ABORT, 'change_approvals is append-only');
END;

CREATE TABLE IF NOT EXISTS change_tests (
  id           INTEGER PRIMARY KEY AUTOINCREMENT,
  change_id    TEXT NOT NULL REFERENCES change_requests(id),
  test_type    TEXT NOT NULL CHECK (test_type IN ('UNIT','INTEGRATION','REGRESSION','STATIC','SECURITY','STAGING','SMOKE')),
  environment  TEXT NOT NULL CHECK (environment IN ('DEVELOPMENT','STAGING','PRODUCTION')),
  passed       INTEGER NOT NULL CHECK (passed IN (0,1)),
  executed_at  INTEGER NOT NULL,
  executed_by  TEXT NOT NULL,
  evidence_ref TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS change_deployments (
  id           TEXT PRIMARY KEY,
  change_id    TEXT NOT NULL REFERENCES change_requests(id),
  environment  TEXT NOT NULL CHECK (environment IN ('STAGING','PRODUCTION')),
  outcome      TEXT NOT NULL CHECK (outcome IN ('SUCCEEDED','FAILED','ROLLED_BACK')),
  deployed_at  INTEGER NOT NULL,
  deployed_by  TEXT NOT NULL,
  artifact_ref TEXT NOT NULL,
  pipeline_ref TEXT,
  notes        TEXT
);

CREATE TABLE IF NOT EXISTS emergency_changes (
  change_id                   TEXT PRIMARY KEY REFERENCES change_requests(id),
  authorized_by               TEXT NOT NULL,
  authorization_channel       TEXT NOT NULL,
  authorization_ref           TEXT NOT NULL,
  authorized_at               INTEGER NOT NULL,
  reason                      TEXT NOT NULL CHECK (length(trim(reason)) > 0),
  retrospective_due_at        INTEGER NOT NULL,
  retrospective_completed_at  INTEGER,
  retrospective_by            TEXT,
  retrospective_notes         TEXT,
  CHECK (retrospective_due_at > authorized_at),
  CHECK ((retrospective_completed_at IS NULL AND retrospective_by IS NULL AND retrospective_notes IS NULL)
      OR (retrospective_completed_at IS NOT NULL AND retrospective_by IS NOT NULL AND retrospective_notes IS NOT NULL AND retrospective_completed_at >= authorized_at))
);

CREATE TRIGGER IF NOT EXISTS trg_emergency_no_self_authorization
BEFORE INSERT ON emergency_changes
BEGIN
  SELECT CASE
    WHEN (SELECT requester FROM change_requests WHERE id = NEW.change_id) = NEW.authorized_by
    THEN RAISE(ABORT, 'requester cannot authorize their own emergency change')
  END;
END;

CREATE TRIGGER IF NOT EXISTS trg_prod_deployment_requires_approval
BEFORE INSERT ON change_deployments
BEGIN
  SELECT CASE
    WHEN NEW.environment = 'PRODUCTION'
     AND NOT EXISTS (SELECT 1 FROM emergency_changes e WHERE e.change_id = NEW.change_id)
     AND COALESCE((SELECT status FROM change_requests WHERE id = NEW.change_id), '') != 'APPROVED'
    THEN RAISE(ABORT, 'production deployment requires an approved change')
  END;
END;

CREATE TRIGGER IF NOT EXISTS trg_emergency_deployment_requires_pending
BEFORE INSERT ON change_deployments
BEGIN
  SELECT CASE
    WHEN NEW.environment = 'PRODUCTION'
     AND EXISTS (SELECT 1 FROM emergency_changes e WHERE e.change_id = NEW.change_id)
     AND COALESCE((SELECT status FROM change_requests WHERE id = NEW.change_id), '') NOT IN ('SUBMITTED','APPROVED')
    THEN RAISE(ABORT, 'emergency change is not awaiting production deployment')
  END;
END;

CREATE TABLE IF NOT EXISTS change_verifications (
  id                 INTEGER PRIMARY KEY AUTOINCREMENT,
  change_id          TEXT NOT NULL REFERENCES change_requests(id),
  deployment_id      TEXT NOT NULL REFERENCES change_deployments(id),
  outcome            TEXT NOT NULL CHECK (outcome IN ('VERIFIED','ISSUES_FOUND','ROLLBACK_REQUIRED')),
  verified_at        INTEGER NOT NULL,
  verified_by        TEXT NOT NULL,
  actual_vs_planned  TEXT NOT NULL CHECK (length(trim(actual_vs_planned)) > 0),
  evidence_ref       TEXT NOT NULL
);

CREATE INDEX IF NOT EXISTS idx_change_requests_status ON change_requests(status, risk_level);
CREATE INDEX IF NOT EXISTS idx_change_tests_change ON change_tests(change_id, executed_at);
CREATE INDEX IF NOT EXISTS idx_change_deployments_change ON change_deployments(change_id, environment, deployed_at);
CREATE INDEX IF NOT EXISTS idx_change_verifications_change ON change_verifications(change_id, verified_at);
```

The trigger on `change_deployments` enforces the production gate even if a caller bypasses the TypeScript helper, and append-only triggers on `change_approvals` preserve the approval history. The request-status check in `approveChange` plus the approval trigger prevents self-approval and approvals against draft, rejected, deployed or verified requests.

## 2. Change request, approval, deployment and emergency helpers

Local policy constants set the number of required approvers by risk level (`LOW` and `MEDIUM` require one, `HIGH` requires two distinct approvals) and the emergency retrospective deadline (24 hours in this example). These values are examples of documented policy, not TSC-mandated numbers.

```typescript
export {};

type ChangeType = 'APPLICATION' | 'INFRASTRUCTURE' | 'CONFIGURATION' | 'DATABASE' | 'PROCEDURE';
type RiskLevel = 'LOW' | 'MEDIUM' | 'HIGH' | 'EMERGENCY';
type ChangeStatus = 'DRAFT' | 'SUBMITTED' | 'APPROVED' | 'REJECTED' | 'DEPLOYED' | 'VERIFIED' | 'ROLLED_BACK';
type ApprovalTier = 'PEER' | 'SENIOR' | 'MANAGER';
type TestType = 'UNIT' | 'INTEGRATION' | 'REGRESSION' | 'STATIC' | 'SECURITY' | 'STAGING' | 'SMOKE';
type TestEnvironment = 'DEVELOPMENT' | 'STAGING' | 'PRODUCTION';

const REQUIRED_APPROVALS: Record<Exclude<RiskLevel, 'EMERGENCY'>, number> = {
  LOW: 1,
  MEDIUM: 1,
  HIGH: 2,
};
const EMERGENCY_RETROSPECTIVE_HOURS = 24;

interface DbResult<T> {
  results: T[];
  success: boolean;
  meta: { changes: number };
}

interface PreparedStatement {
  bind(...values: unknown[]): PreparedStatement;
  first<T = Record<string, unknown>>(): Promise<T | null>;
  run<T = Record<string, unknown>>(): Promise<DbResult<T>>;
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

export async function createChangeRequest(
  env: Env,
  input: {
    title: string;
    description: string;
    changeType: ChangeType;
    riskLevel: RiskLevel;
    requester: string;
    rollbackPlan: string;
    testPlan: string;
    createdAt?: number;
  },
): Promise<string> {
  const id = crypto.randomUUID();
  await env.DB.prepare(
    `INSERT INTO change_requests
       (id, title, description, change_type, risk_level, requester, rollback_plan, test_plan, status, created_at)
     VALUES (?, ?, ?, ?, ?, ?, ?, ?, 'DRAFT', ?)`,
  ).bind(
    id,
    requireText(input.title, 'title'),
    requireText(input.description, 'description'),
    input.changeType,
    input.riskLevel,
    requireText(input.requester, 'requester'),
    requireText(input.rollbackPlan, 'rollbackPlan'),
    requireText(input.testPlan, 'testPlan'),
    input.createdAt ?? epochSeconds(),
  ).run();
  return id;
}

export async function submitChangeRequest(
  env: Env,
  input: { changeId: string; submittedAt?: number },
): Promise<void> {
  const result = await env.DB.prepare(
    `UPDATE change_requests
     SET status = 'SUBMITTED', submitted_at = ?
     WHERE id = ? AND status = 'DRAFT'
     RETURNING id`,
  ).bind(input.submittedAt ?? epochSeconds(), input.changeId).run<{ id: string }>();
  if (result.meta.changes !== 1) {
    throw new Error('change request not found or not in draft');
  }
}

export async function decideChangeApproval(
  env: Env,
  input: {
    changeId: string;
    approver: string;
    tier: ApprovalTier;
    decision: 'APPROVED' | 'REJECTED';
    comment?: string;
    decidedAt?: number;
  },
): Promise<void> {
  const approver = requireText(input.approver, 'approver');
  const decidedAt = input.decidedAt ?? epochSeconds();
  const request = await env.DB.prepare(
    `SELECT id, requester, risk_level, status FROM change_requests WHERE id = ?`,
  ).bind(input.changeId).first<{
    id: string;
    requester: string;
    risk_level: RiskLevel;
    status: ChangeStatus;
  }>();

  if (!request) {
    throw new Error('change request not found');
  }
  if (request.status !== 'SUBMITTED') {
    throw new Error('change request is not awaiting approval');
  }
  if (request.requester === approver) {
    throw new Error('requester cannot approve their own change');
  }
  if (request.risk_level === 'EMERGENCY') {
    throw new Error('emergency changes use the emergency authorization path');
  }

  if (input.decision === 'REJECTED') {
    const results = await env.DB.batch<{ id: string }>([
      env.DB.prepare(
        `INSERT INTO change_approvals (change_id, approver, approval_tier, decision, decided_at, comment)
         VALUES (?, ?, ?, 'REJECTED', ?, ?)`,
      ).bind(request.id, approver, input.tier, decidedAt, input.comment ?? null),
      env.DB.prepare(
        `UPDATE change_requests
         SET status = 'REJECTED'
         WHERE id = ? AND status = 'SUBMITTED'
         RETURNING id`,
      ).bind(request.id),
    ]);
    if (results[1].meta.changes !== 1) {
      throw new Error('change request changed concurrently');
    }
    return;
  }

  const required = REQUIRED_APPROVALS[request.risk_level];
  const results = await env.DB.batch<{ id: string }>([
    env.DB.prepare(
      `INSERT INTO change_approvals (change_id, approver, approval_tier, decision, decided_at, comment)
       VALUES (?, ?, ?, 'APPROVED', ?, ?)`,
    ).bind(request.id, approver, input.tier, decidedAt, input.comment ?? null),
    env.DB.prepare(
      `UPDATE change_requests
       SET status = 'APPROVED'
       WHERE id = ?
         AND status = 'SUBMITTED'
         AND (
           SELECT COUNT(DISTINCT a.approver)
           FROM change_approvals a
           WHERE a.change_id = ? AND a.decision = 'APPROVED'
         ) >= ?
       RETURNING id`,
    ).bind(request.id, request.id, required),
  ]);

  if (results[0].meta.changes !== 1) {
    throw new Error('approval was not recorded');
  }
}

export async function recordChangeTest(
  env: Env,
  input: {
    changeId: string;
    testType: TestType;
    environment: TestEnvironment;
    passed: boolean;
    executedAt: number;
    executedBy: string;
    evidenceRef: string;
  },
): Promise<number> {
  const request = await env.DB.prepare(
    `SELECT status FROM change_requests WHERE id = ?`,
  ).bind(input.changeId).first<{ status: ChangeStatus }>();
  if (!request) {
    throw new Error('change request not found');
  }
  if (request.status === 'DRAFT' || request.status === 'VERIFIED' || request.status === 'ROLLED_BACK') {
    throw new Error(`cannot record test for change in status ${request.status}`);
  }

  const result = await env.DB.prepare(
    `INSERT INTO change_tests
       (change_id, test_type, environment, passed, executed_at, executed_by, evidence_ref)
     VALUES (?, ?, ?, ?, ?, ?, ?)
     RETURNING id`,
  ).bind(
    input.changeId,
    input.testType,
    input.environment,
    input.passed ? 1 : 0,
    input.executedAt,
    requireText(input.executedBy, 'executedBy'),
    requireText(input.evidenceRef, 'evidenceRef'),
  ).run<{ id: number }>();
  const id = result.results[0]?.id;
  if (id === undefined) {
    throw new Error('change test was not recorded');
  }
  return id;
}

export async function authorizeEmergencyChange(
  env: Env,
  input: {
    changeId: string;
    authorizedBy: string;
    channel: string;
    authorizationRef: string;
    reason: string;
    authorizedAt?: number;
  },
): Promise<void> {
  const authorizedBy = requireText(input.authorizedBy, 'authorizedBy');
  const authorizedAt = input.authorizedAt ?? epochSeconds();
  const request = await env.DB.prepare(
    `SELECT id, requester, risk_level, status FROM change_requests WHERE id = ?`,
  ).bind(input.changeId).first<{
    id: string;
    requester: string;
    risk_level: RiskLevel;
    status: ChangeStatus;
  }>();
  if (!request) {
    throw new Error('change request not found');
  }
  if (request.risk_level !== 'EMERGENCY') {
    throw new Error('change request is not marked as emergency');
  }
  if (request.status !== 'SUBMITTED') {
    throw new Error('emergency change must be submitted before authorization');
  }
  if (request.requester === authorizedBy) {
    throw new Error('requester cannot authorize their own emergency change');
  }

  const retrospectiveDueAt = authorizedAt + EMERGENCY_RETROSPECTIVE_HOURS * 3600;
  await env.DB.prepare(
    `INSERT INTO emergency_changes
       (change_id, authorized_by, authorization_channel, authorization_ref, authorized_at, reason, retrospective_due_at)
     VALUES (?, ?, ?, ?, ?, ?, ?)`,
  ).bind(
    request.id,
    authorizedBy,
    requireText(input.channel, 'channel'),
    requireText(input.authorizationRef, 'authorizationRef'),
    authorizedAt,
    requireText(input.reason, 'reason'),
    retrospectiveDueAt,
  ).run();
}

export async function recordChangeDeployment(
  env: Env,
  input: {
    changeId: string;
    environment: 'STAGING' | 'PRODUCTION';
    outcome: 'SUCCEEDED' | 'FAILED' | 'ROLLED_BACK';
    deployedBy: string;
    artifactRef: string;
    pipelineRef?: string | null;
    notes?: string | null;
    deployedAt?: number;
  },
): Promise<string> {
  const deployedBy = requireText(input.deployedBy, 'deployedBy');
  const artifactRef = requireText(input.artifactRef, 'artifactRef');
  const deployedAt = input.deployedAt ?? epochSeconds();
  const request = await env.DB.prepare(
    `SELECT id, requester, risk_level, status FROM change_requests WHERE id = ?`,
  ).bind(input.changeId).first<{
    id: string;
    requester: string;
    risk_level: RiskLevel;
    status: ChangeStatus;
  }>();
  if (!request) {
    throw new Error('change request not found');
  }

  const deploymentId = crypto.randomUUID();

  if (input.environment === 'STAGING') {
    if (!['SUBMITTED', 'APPROVED'].includes(request.status)) {
      throw new Error(`cannot deploy staging change in status ${request.status}`);
    }
    await env.DB.prepare(
      `INSERT INTO change_deployments
         (id, change_id, environment, outcome, deployed_at, deployed_by, artifact_ref, pipeline_ref, notes)
       VALUES (?, ?, 'STAGING', ?, ?, ?, ?, ?, ?)`,
    ).bind(
      deploymentId,
      request.id,
      input.outcome,
      deployedAt,
      deployedBy,
      artifactRef,
      input.pipelineRef ?? null,
      input.notes ?? null,
    ).run();
    return deploymentId;
  }

  if (request.risk_level === 'EMERGENCY') {
    const emergency = await env.DB.prepare(
      `SELECT change_id, authorized_at FROM emergency_changes WHERE change_id = ?`,
    ).bind(request.id).first<{ change_id: string; authorized_at: number }>();
    if (!emergency || emergency.authorized_at > deployedAt) {
      throw new Error('emergency change requires prior authorization');
    }
  } else {
    if (request.status !== 'APPROVED') {
      throw new Error('production deployment requires an approved change');
    }
    const tested = await env.DB.prepare(
      `SELECT COUNT(*) AS passed_tests
       FROM change_tests
       WHERE change_id = ?
         AND passed = 1
         AND environment IN ('DEVELOPMENT','STAGING')
         AND executed_at <= ?`,
    ).bind(request.id, deployedAt).first<{ passed_tests: number }>();
    if (!tested || Number(tested.passed_tests) < 1) {
      throw new Error('production deployment requires passed pre-production test evidence');
    }
  }

  const inserted = env.DB.prepare(
    `INSERT INTO change_deployments
       (id, change_id, environment, outcome, deployed_at, deployed_by, artifact_ref, pipeline_ref, notes)
     VALUES (?, ?, 'PRODUCTION', ?, ?, ?, ?, ?, ?)`,
  ).bind(
    deploymentId,
    request.id,
    input.outcome,
    deployedAt,
    deployedBy,
    artifactRef,
    input.pipelineRef ?? null,
    input.notes ?? null,
  );
  const updatedStatus = env.DB.prepare(
    `UPDATE change_requests
     SET status = 'DEPLOYED'
     WHERE id = ? AND status IN ('APPROVED','SUBMITTED')
     RETURNING id`,
  ).bind(request.id);

  const results = await env.DB.batch<{ id: string }>([inserted, updatedStatus]);
  if (results[0].meta.changes !== 1 || results[1].meta.changes !== 1) {
    throw new Error('change request changed concurrently');
  }
  return deploymentId;
}

export async function recordChangeVerification(
  env: Env,
  input: {
    changeId: string;
    deploymentId: string;
    outcome: 'VERIFIED' | 'ISSUES_FOUND' | 'ROLLBACK_REQUIRED';
    verifiedBy: string;
    actualVsPlanned: string;
    evidenceRef: string;
    verifiedAt?: number;
  },
): Promise<number> {
  const verifiedAt = input.verifiedAt ?? epochSeconds();
  const request = await env.DB.prepare(
    `SELECT status FROM change_requests WHERE id = ?`,
  ).bind(input.changeId).first<{ status: ChangeStatus }>();
  if (!request || request.status !== 'DEPLOYED') {
    throw new Error('change must be deployed before verification');
  }

  const deployment = await env.DB.prepare(
    `SELECT environment FROM change_deployments WHERE id = ? AND change_id = ?`,
  ).bind(input.deploymentId, input.changeId).first<{ environment: string }>();
  if (!deployment || deployment.environment !== 'PRODUCTION') {
    throw new Error('verification requires a production deployment');
  }

  const statements: PreparedStatement[] = [
    env.DB.prepare(
      `INSERT INTO change_verifications
         (change_id, deployment_id, outcome, verified_at, verified_by, actual_vs_planned, evidence_ref)
       VALUES (?, ?, ?, ?, ?, ?, ?)
       RETURNING id`,
    ).bind(
      input.changeId,
      input.deploymentId,
      input.outcome,
      verifiedAt,
      requireText(input.verifiedBy, 'verifiedBy'),
      requireText(input.actualVsPlanned, 'actualVsPlanned'),
      requireText(input.evidenceRef, 'evidenceRef'),
    ),
  ];

  if (input.outcome === 'VERIFIED') {
    statements.push(
      env.DB.prepare(
        `UPDATE change_requests
         SET status = 'VERIFIED'
         WHERE id = ? AND status = 'DEPLOYED'
         RETURNING id`,
      ).bind(input.changeId),
    );
  } else if (input.outcome === 'ROLLBACK_REQUIRED') {
    statements.push(
      env.DB.prepare(
        `UPDATE change_requests
         SET status = 'ROLLED_BACK'
         WHERE id = ? AND status = 'DEPLOYED'
         RETURNING id`,
      ).bind(input.changeId),
    );
  }

  const results = await env.DB.batch<{ id: number | string }>(statements);
  const row = results[0].results[0] as { id?: number } | undefined;
  if (row?.id === undefined) {
    throw new Error('change verification was not recorded');
  }
  if (input.outcome !== 'ISSUES_FOUND' && results[1]?.meta.changes !== 1) {
    throw new Error('change request changed concurrently');
  }
  return Number(row.id);
}

export async function completeEmergencyRetrospective(
  env: Env,
  input: { changeId: string; completedBy: string; notes: string; completedAt?: number },
): Promise<void> {
  const completedBy = requireText(input.completedBy, 'completedBy');
  const now = input.completedAt ?? epochSeconds();
  const result = await env.DB.prepare(
    `UPDATE emergency_changes
     SET retrospective_completed_at = ?, retrospective_by = ?, retrospective_notes = ?
     WHERE change_id = ? AND retrospective_completed_at IS NULL
     RETURNING change_id`,
  ).bind(now, completedBy, requireText(input.notes, 'notes'), input.changeId).run<{ change_id: string }>();
  if (result.meta.changes !== 1) {
    throw new Error('emergency authorization not found or retrospective already complete');
  }
}
```

`decideChangeApproval` inserts the approval and, in the same batch, promotes the request to `APPROVED` only when the distinct-approver count inside the transaction reaches the required threshold; a high-risk request with one approval stays `SUBMITTED` until a second distinct approver acts. `recordChangeDeployment` runs the guarded request transition and deployment insert in one batch so that the status update and deployment record commit together. The production-deployment trigger checks approval or emergency authorization at the schema level, and the pre-production test check is enforced in the helper.

## 3. Verification

```sql
SELECT d.change_id, d.deployed_at, d.deployed_by, r.risk_level, r.status
FROM change_deployments d
JOIN change_requests r ON r.id = d.change_id
WHERE d.environment = 'PRODUCTION'
  AND r.risk_level != 'EMERGENCY'
  AND NOT EXISTS (
    SELECT 1 FROM change_approvals a
    WHERE a.change_id = d.change_id
      AND a.decision = 'APPROVED'
      AND a.decided_at <= d.deployed_at
  )
ORDER BY d.deployed_at;
```

```sql
SELECT d.change_id, d.deployed_at, r.risk_level
FROM change_deployments d
JOIN change_requests r ON r.id = d.change_id
WHERE d.environment = 'PRODUCTION'
  AND r.risk_level != 'EMERGENCY'
  AND NOT EXISTS (
    SELECT 1 FROM change_tests t
    WHERE t.change_id = d.change_id
      AND t.passed = 1
      AND t.environment IN ('DEVELOPMENT','STAGING')
      AND t.executed_at <= d.deployed_at
  )
ORDER BY d.deployed_at;
```

```sql
SELECT r.id, r.title, r.risk_level, r.status,
       COUNT(DISTINCT CASE WHEN a.decision = 'APPROVED' THEN a.approver END) AS approved_approvers
FROM change_requests r
LEFT JOIN change_approvals a ON a.change_id = r.id
WHERE r.risk_level = 'HIGH'
  AND r.status IN ('APPROVED','DEPLOYED','VERIFIED')
GROUP BY r.id, r.title, r.risk_level, r.status
HAVING COUNT(DISTINCT CASE WHEN a.decision = 'APPROVED' THEN a.approver END) < 2;
```

```sql
SELECT a.change_id, a.approver, a.decision, a.decided_at, r.requester
FROM change_approvals a
JOIN change_requests r ON r.id = a.change_id
WHERE a.approver = r.requester
ORDER BY a.decided_at;
```

```sql
SELECT e.change_id, e.authorized_by, e.authorized_at, e.retrospective_due_at,
       e.retrospective_completed_at,
       CASE WHEN e.retrospective_completed_at IS NULL THEN 1 ELSE 0 END AS missing_retrospective
FROM emergency_changes e
WHERE e.retrospective_completed_at IS NULL
   OR e.retrospective_completed_at > e.retrospective_due_at
ORDER BY e.authorized_at;
```

```sql
SELECT r.id, r.title, r.risk_level, r.status,
       COUNT(DISTINCT d.id) AS production_deployments,
       COUNT(DISTINCT v.id) AS verifications
FROM change_requests r
LEFT JOIN change_deployments d
  ON d.change_id = r.id AND d.environment = 'PRODUCTION'
LEFT JOIN change_verifications v
  ON v.change_id = r.id
WHERE r.status IN ('DEPLOYED','VERIFIED','ROLLED_BACK')
GROUP BY r.id, r.title, r.risk_level, r.status
ORDER BY r.id;
```

## Anti-patterns

- Declaring that the TSC requires "no manual production changes" or a specific ticketing product; state the actual control, describe how manual and emergency changes are authorized, tested, approved, documented and segregated.
- Letting the developer who wrote the change be the only approver or the only executor; CC8.1's deployment point of focus calls out segregation to prevent or detect unilateral changes.
- Deploying without recording test evidence prior to production; "we tested locally" without a timestamped passing result is weak audit evidence.
- Treating emergency changes as exempt from evidence; keep authorization, reason, requester separation and retrospective review, with the deadline set by local policy.
- Ignoring database migrations, configuration changes, IAM policy updates and procedure changes; CC8.1 explicitly covers infrastructure, data, software and procedures.
- Recording a request as approved before any approval row exists or editing approval rows after the fact; the schema guard and append-only approval triggers prevent that.

## Gotchas

- The TSC's CC8.1 point of focus on deployment mentions segregation of responsibilities, for example restricting unilateral code development or testing and implementation by a single user; the schema enforces requester-approver separation, and production deployment should also restrict who can execute changes.
- A staging environment is one way to test, not a literal TSC requirement; the point of focus lists unit, integration, regression, static, dynamic, quality assurance and automated testing as examples.
- Risk tiers, approval counts and the emergency retrospective deadline are local policy; align the `REQUIRED_APPROVALS` and `EMERGENCY_RETROSPECTIVE_HOURS` constants with the written change management policy and system description.
- The production-deployment trigger allows a deployment when an emergency authorization row exists even if the request is still `SUBMITTED`; `authorizeEmergencyChange` requires the request to be `EMERGENCY`, submitted, and authorized by someone other than the requester.
- A high-risk request remains `SUBMITTED` after the first approval; the second distinct approver's batch promotes it to `APPROVED`.
- An `UPDATE` matching zero rows is not a transaction failure in D1; check `meta.changes` or `RETURNING` results and rely on triggers for invariants that must hold across concurrent writers.

## Related

- [SOC 2 compliance overview](soc2-compliance.md)
- [SOC 2 CC6 logical access controls](soc2-cc6-logical-access-controls.md)
- [SOC 2 CC7 system operations](soc2-cc7-system-operations.md)
- [SOC 2 continuous compliance](soc2-continuous-compliance.md)
- [SOC 2 evidence collection automation](soc2-evidence-collection-automation.md)
- [SOC 2 Type 2 controls engineering](soc2-type2-controls-engineering.md)

## Sources

- AICPA 2017 Trust Services Criteria (with revised points of focus 2022): https://www.aicpa-cima.com/resources/download/2017-trust-services-criteria-with-revised-points-of-focus-2022
- AICPA Trust Services Criteria resource page: https://www.aicpa-cima.com/resources/article/2017-trust-services-criteria-with-revised-points-of-focus-2022
- AICPA SOC 2 audit and assurance topic: https://www.aicpa-cima.com/topic/audit-assurance/audit-and-assurance-greater-than-soc-2/
- AICPA SOC suite of services: https://www.aicpa-cima.com/resources/landing/system-and-organization-controls-soc-suite-of-services
- Cloudflare D1 SQL statements: https://developers.cloudflare.com/d1/sql-api/sql-statements/
- Cloudflare D1 platform limits: https://developers.cloudflare.com/d1/platform/limits/
- Cloudflare D1 Workers binding API: https://developers.cloudflare.com/d1/worker-api/d1-database/
