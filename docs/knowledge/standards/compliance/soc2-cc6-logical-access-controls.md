# soc2-cc6-logical-access-controls

**Issue:** Implementing SOC 2 CC6 logical and physical access control requirements
**Date:** 2026-08-11
**Status:** documented

## Status correction

Corrected on 2026-12-26 against the AICPA 2017 Trust Services Criteria with revised points of focus (2022), the AICPA SOC 2 guidance pages and Cloudflare D1 documentation.

Earlier revisions, reviewed as a factual claim check, overstated several points and mislabeled CC6.3 as deprovisioning. CC6.2 requires registration and authorization before credentials are issued and removal when access is no longer authorized; CC6.3 requires authorizing, modifying or removing access based on roles, responsibilities or system design changes, with consideration of least privilege and segregation of duties. The earlier card also compressed CC6 into four of its eight criteria, omitted CC6.4, CC6.5, CC6.7 and CC6.8, and presented fixed practices as criteria: MFA for all production systems, a PAM tool, individual accounts, a ticket system, background checks, termination within 24 hours, quarterly reviews, annual penetration testing and 30-day critical remediation. Those are points of focus or local policy choices, not mandatory TSC language. The criteria table now covers CC6.1 through CC6.8, the card states the boundary between Cloudflare-operated physical infrastructure and organization-controlled identity systems, and the schema and TypeScript helpers implement provisioning, termination, review and revocation as guarded D1 writes.

- **Criteria scope:** all eight CC6 criteria are mapped to the access schema, provisioning, revocation, review and termination helpers.
- **Points of focus:** MFA, encryption, periodic credential and role reviews, privileged access restrictions and boundary protection are implementation considerations under the entity's risk mitigation strategy; cadence, tooling and approval steps are local policy.
- **Evidence model:** approvals, grants, lifecycle events and review decisions are stored with actor and timestamp, with append-only triggers on lifecycle events and review decisions and guarded conditional updates on state transitions.
- **Platform boundary:** physical access criteria CC6.4 and CC6.5 are addressed through Cloudflare's data center controls and the service organization's documented oversight of that subservice organization; organization offices, endpoints and identity providers remain the entity's own control scope.

## Symptom / Use-case

A SOC 2 examination includes security in scope, so all 33 common criteria apply, including the eight criteria in the CC6 series. Teams need a concrete way to implement least-privilege access, timely removal of credentials, periodic role review and guarded revocation, and to produce timestamped, attributable evidence of each access change for the service auditor.

## Context

The AICPA 2017 Trust Services Criteria (with revised points of focus 2022) define CC6 as logical and physical access controls. The criteria are outcome statements, not a control checklist:

- **CC6.1:** implements logical access security software, infrastructure and architectures over protected information assets to protect them from security events.
- **CC6.2:** prior to issuing system credentials and granting system access, registers and authorizes new internal and external users whose access is administered by the entity; credentials are removed when access is no longer authorized.
- **CC6.3:** authorizes, modifies or removes access to data, software, functions and other protected information assets based on roles, responsibilities or system design and changes, giving consideration to least privilege and segregation of duties.
- **CC6.4:** restricts physical access to facilities and protected information assets to authorized personnel.
- **CC6.5:** discontinues logical and physical protections over physical assets only after the ability to read and recover data has been diminished.
- **CC6.6:** implements logical access security measures to protect against threats from sources outside its system boundaries.
- **CC6.7:** restricts transmission, movement and removal of information to authorized internal and external users and processes and protects it during transmission, movement or removal.
- **CC6.8:** implements controls to prevent or detect and act upon the introduction of unauthorized or malicious software.

Points of focus illustrate ways to meet a criterion and are not separate criteria. For example, CC6.1 lists multifactor authentication and encryption as techniques used when deemed appropriate based on the risk mitigation strategy; CC6.2 lists periodic credential review; CC6.3 lists role-based access structures and periodic review of access roles and rules; CC6.6 lists boundary protection systems and additional authentication from outside system boundaries. The TSC does not prescribe a 24-hour termination window, quarterly review cadence, specific ticketing tool, background check, PAM product or annual penetration test. A service organization selects those parameters in its own policy, applies them consistently and retains evidence that the selected controls operated.

For an application hosted on Cloudflare Workers and D1, the service organization controls its own identity provider, application roles, approval workflow and D1 data. Cloudflare operates the underlying data centers; the service organization documents how it relies on Cloudflare's controls for CC6.4 and CC6.5 and defines any complementary user entity controls in its system description. The schema below models only organization-controlled access data and does not claim to implement physical access controls.

## 1. Access control schema

The schema separates accounts, lifecycle events, requests, grants, review campaigns and review decisions. A request must be decided by someone other than the requester, a grant can exist only for an approved request, and at most one active grant can exist per account, resource and role. Updates that end access are conditional so a concurrent caller cannot silently re-revoke or re-approve the same row.

```sql
-- migrations/0006_access_control.sql
CREATE TABLE IF NOT EXISTS identity_accounts (
  id            TEXT PRIMARY KEY,
  principal     TEXT NOT NULL UNIQUE,
  kind          TEXT NOT NULL CHECK (kind IN ('EMPLOYEE','CONTRACTOR','SERVICE_ACCOUNT')),
  status        TEXT NOT NULL CHECK (status IN ('ACTIVE','SUSPENDED','TERMINATED')),
  created_at    INTEGER NOT NULL,
  updated_at    INTEGER NOT NULL,
  terminated_at INTEGER,
  CHECK ((status = 'TERMINATED' AND terminated_at IS NOT NULL) OR (status != 'TERMINATED' AND terminated_at IS NULL))
);

CREATE TABLE IF NOT EXISTS account_lifecycle_events (
  id          INTEGER PRIMARY KEY AUTOINCREMENT,
  account_id  TEXT NOT NULL REFERENCES identity_accounts(id),
  event_type  TEXT NOT NULL CHECK (event_type IN ('CREATED','ROLE_CHANGED','SUSPENDED','REINSTATED','TERMINATED')),
  occurred_at INTEGER NOT NULL,
  actor       TEXT NOT NULL,
  source_ref  TEXT NOT NULL,
  detail      TEXT
);

CREATE UNIQUE INDEX IF NOT EXISTS idx_lifecycle_single_termination
  ON account_lifecycle_events(account_id)
  WHERE event_type = 'TERMINATED';

CREATE TRIGGER IF NOT EXISTS trg_lifecycle_no_update
BEFORE UPDATE ON account_lifecycle_events
BEGIN
  SELECT RAISE(ABORT, 'account_lifecycle_events is append-only');
END;

CREATE TRIGGER IF NOT EXISTS trg_lifecycle_no_delete
BEFORE DELETE ON account_lifecycle_events
BEGIN
  SELECT RAISE(ABORT, 'account_lifecycle_events is append-only');
END;

CREATE TABLE IF NOT EXISTS access_requests (
  id                 TEXT PRIMARY KEY,
  account_id         TEXT NOT NULL REFERENCES identity_accounts(id),
  resource_id        TEXT NOT NULL,
  role_id            TEXT NOT NULL,
  justification      TEXT NOT NULL CHECK (length(trim(justification)) > 0),
  requested_by       TEXT NOT NULL,
  requested_at       INTEGER NOT NULL,
  requested_expires_at INTEGER,
  status             TEXT NOT NULL CHECK (status IN ('PENDING','APPROVED','DENIED','CANCELLED')),
  decided_by         TEXT,
  decided_at         INTEGER,
  decision_note      TEXT,
  CHECK (requested_expires_at IS NULL OR requested_expires_at > requested_at),
  CHECK ((status IN ('PENDING','CANCELLED') AND decided_by IS NULL AND decided_at IS NULL)
      OR (status IN ('APPROVED','DENIED') AND decided_by IS NOT NULL AND decided_at IS NOT NULL)),
  CHECK (decided_by IS NULL OR decided_by != requested_by)
);

CREATE TABLE IF NOT EXISTS access_grants (
  id            TEXT PRIMARY KEY,
  account_id    TEXT NOT NULL REFERENCES identity_accounts(id),
  resource_id   TEXT NOT NULL,
  role_id       TEXT NOT NULL,
  request_id    TEXT NOT NULL UNIQUE REFERENCES access_requests(id),
  approved_by   TEXT NOT NULL,
  granted_at    INTEGER NOT NULL,
  expires_at    INTEGER,
  revoked_at    INTEGER,
  revoked_by    TEXT,
  revoke_reason TEXT,
  CHECK (expires_at IS NULL OR expires_at > granted_at),
  CHECK ((revoked_at IS NULL AND revoked_by IS NULL AND revoke_reason IS NULL)
      OR (revoked_at IS NOT NULL AND revoked_by IS NOT NULL AND revoke_reason IS NOT NULL AND revoked_at >= granted_at))
);

CREATE UNIQUE INDEX IF NOT EXISTS idx_access_grants_active
  ON access_grants(account_id, resource_id, role_id)
  WHERE revoked_at IS NULL;

CREATE TRIGGER IF NOT EXISTS trg_access_grants_require_approval
BEFORE INSERT ON access_grants
BEGIN
  SELECT CASE
    WHEN NOT EXISTS (
      SELECT 1
      FROM access_requests r
      WHERE r.id = NEW.request_id
        AND r.status = 'APPROVED'
        AND r.account_id = NEW.account_id
        AND r.resource_id = NEW.resource_id
        AND r.role_id = NEW.role_id
        AND r.decided_by = NEW.approved_by
    )
    THEN RAISE(ABORT, 'access grant requires a matching approved request')
  END;
END;

CREATE TABLE IF NOT EXISTS access_review_campaigns (
  id                TEXT PRIMARY KEY,
  label             TEXT NOT NULL,
  scope_snapshot_at INTEGER NOT NULL,
  opened_at         INTEGER NOT NULL,
  due_at            INTEGER NOT NULL,
  closed_at         INTEGER,
  opened_by         TEXT NOT NULL,
  closed_by         TEXT,
  CHECK (due_at > opened_at),
  CHECK (scope_snapshot_at <= opened_at),
  CHECK ((closed_at IS NULL AND closed_by IS NULL) OR (closed_at IS NOT NULL AND closed_by IS NOT NULL AND closed_at >= opened_at))
);

CREATE TABLE IF NOT EXISTS access_review_decisions (
  id           INTEGER PRIMARY KEY AUTOINCREMENT,
  campaign_id  TEXT NOT NULL REFERENCES access_review_campaigns(id),
  grant_id     TEXT NOT NULL REFERENCES access_grants(id),
  reviewer     TEXT NOT NULL,
  decision     TEXT NOT NULL CHECK (decision IN ('RETAIN','REVOKE','ESCALATE')),
  decided_at   INTEGER NOT NULL,
  note         TEXT,
  UNIQUE (campaign_id, grant_id)
);

CREATE TRIGGER IF NOT EXISTS trg_review_decisions_no_update
BEFORE UPDATE ON access_review_decisions
BEGIN
  SELECT RAISE(ABORT, 'access_review_decisions is append-only');
END;

CREATE TRIGGER IF NOT EXISTS trg_review_decisions_no_delete
BEFORE DELETE ON access_review_decisions
BEGIN
  SELECT RAISE(ABORT, 'access_review_decisions is append-only');
END;

CREATE INDEX IF NOT EXISTS idx_access_requests_account ON access_requests(account_id, requested_at);
CREATE INDEX IF NOT EXISTS idx_access_grants_account ON access_grants(account_id, revoked_at);
CREATE INDEX IF NOT EXISTS idx_lifecycle_events_account ON account_lifecycle_events(account_id, occurred_at);
```

D1 rejects explicit `BEGIN`, `COMMIT` and `ROLLBACK` statements; multi-statement writes use `env.DB.batch()`, which commits as one SQLite transaction and rolls back all statements if any statement fails. Each statement must stay within D1 limits: at most 100 bound parameters, 100 KB of SQL text and 2 MB per row.

## 2. Provisioning, deprovisioning and review helpers

The helpers use guarded `UPDATE ... WHERE ... RETURNING` transitions and transactions made from `batch()` calls. A zero-row guarded update triggers an explicit error, and the grant trigger aborts a batch if the referenced request is not approved with matching attributes.

```typescript
export {};

type AccountKind = 'EMPLOYEE' | 'CONTRACTOR' | 'SERVICE_ACCOUNT';
type RequestStatus = 'PENDING' | 'APPROVED' | 'DENIED' | 'CANCELLED';
type ReviewDecision = 'RETAIN' | 'REVOKE' | 'ESCALATE';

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

export async function registerAccount(
  env: Env,
  input: {
    principal: string;
    kind: AccountKind;
    actor: string;
    sourceRef: string;
    occurredAt?: number;
  },
): Promise<string> {
  const principal = requireText(input.principal, 'principal');
  const actor = requireText(input.actor, 'actor');
  const sourceRef = requireText(input.sourceRef, 'sourceRef');
  const now = input.occurredAt ?? epochSeconds();
  const accountId = crypto.randomUUID();

  await env.DB.batch([
    env.DB.prepare(
      `INSERT INTO identity_accounts (id, principal, kind, status, created_at, updated_at)
       VALUES (?, ?, ?, 'ACTIVE', ?, ?)`,
    ).bind(accountId, principal, input.kind, now, now),
    env.DB.prepare(
      `INSERT INTO account_lifecycle_events (account_id, event_type, occurred_at, actor, source_ref, detail)
       VALUES (?, 'CREATED', ?, ?, ?, ?)`,
    ).bind(accountId, now, actor, sourceRef, `kind=${input.kind}`),
  ]);

  return accountId;
}

export async function requestAccess(
  env: Env,
  input: {
    accountId: string;
    resourceId: string;
    roleId: string;
    justification: string;
    requestedBy: string;
    expiresAt?: number | null;
  },
): Promise<string> {
  const accountId = requireText(input.accountId, 'accountId');
  const resourceId = requireText(input.resourceId, 'resourceId');
  const roleId = requireText(input.roleId, 'roleId');
  const justification = requireText(input.justification, 'justification');
  const requestedBy = requireText(input.requestedBy, 'requestedBy');
  const now = epochSeconds();
  const expiresAt = input.expiresAt ?? null;

  if (expiresAt !== null && expiresAt <= now) {
    throw new Error('expiresAt must be in the future');
  }

  const account = await env.DB.prepare(
    `SELECT id, status FROM identity_accounts WHERE id = ?`,
  ).bind(accountId).first<{ id: string; status: string }>();
  if (!account || account.status !== 'ACTIVE') {
    throw new Error('account is not active');
  }

  const requestId = crypto.randomUUID();
  await env.DB.prepare(
    `INSERT INTO access_requests
       (id, account_id, resource_id, role_id, justification, requested_by, requested_at, requested_expires_at, status)
     VALUES (?, ?, ?, ?, ?, ?, ?, ?, 'PENDING')`,
  ).bind(requestId, accountId, resourceId, roleId, justification, requestedBy, now, expiresAt).run();

  return requestId;
}

export async function decideAccessRequest(
  env: Env,
  input: {
    requestId: string;
    decision: 'APPROVED' | 'DENIED';
    decidedBy: string;
    note?: string;
  },
): Promise<void> {
  const decidedBy = requireText(input.decidedBy, 'decidedBy');
  const now = epochSeconds();

  const request = await env.DB.prepare(
    `SELECT id, account_id, resource_id, role_id, requested_by, requested_expires_at, status
     FROM access_requests WHERE id = ?`,
  ).bind(input.requestId).first<{
    id: string;
    account_id: string;
    resource_id: string;
    role_id: string;
    requested_by: string;
    requested_expires_at: number | null;
    status: RequestStatus;
  }>();

  if (!request) {
    throw new Error('access request not found');
  }
  if (request.status !== 'PENDING') {
    throw new Error('access request is not pending');
  }
  if (request.requested_by === decidedBy) {
    throw new Error('requester cannot decide their own access request');
  }

  if (input.decision === 'DENIED') {
    const denied = await env.DB.prepare(
      `UPDATE access_requests
       SET status = 'DENIED', decided_by = ?, decided_at = ?, decision_note = ?
       WHERE id = ? AND status = 'PENDING'
       RETURNING id`,
    ).bind(decidedBy, now, input.note ?? null, request.id).run<{ id: string }>();
    if (denied.meta.changes !== 1) {
      throw new Error('access request changed concurrently');
    }
    return;
  }

  const account = await env.DB.prepare(
    `SELECT status FROM identity_accounts WHERE id = ?`,
  ).bind(request.account_id).first<{ status: string }>();
  if (!account || account.status !== 'ACTIVE') {
    throw new Error('cannot approve access for an inactive account');
  }

  const grantId = crypto.randomUUID();
  const results = await env.DB.batch<{ id: string }>([
    env.DB.prepare(
      `UPDATE access_grants
       SET revoked_at = ?, revoked_by = 'SYSTEM_EXPIRY', revoke_reason = 'expired'
       WHERE account_id = ? AND resource_id = ? AND role_id = ?
         AND revoked_at IS NULL AND expires_at IS NOT NULL AND expires_at <= ?`,
    ).bind(now, request.account_id, request.resource_id, request.role_id, now),
    env.DB.prepare(
      `UPDATE access_requests
       SET status = 'APPROVED', decided_by = ?, decided_at = ?, decision_note = ?
       WHERE id = ? AND status = 'PENDING'
       RETURNING id`,
    ).bind(decidedBy, now, input.note ?? null, request.id),
    env.DB.prepare(
      `INSERT INTO access_grants
         (id, account_id, resource_id, role_id, request_id, approved_by, granted_at, expires_at)
       VALUES (?, ?, ?, ?, ?, ?, ?, ?)`,
    ).bind(
      grantId,
      request.account_id,
      request.resource_id,
      request.role_id,
      request.id,
      decidedBy,
      now,
      request.requested_expires_at,
    ),
  ]);

  if (results[1].meta.changes !== 1) {
    throw new Error('access request changed concurrently');
  }
}

export async function revokeGrant(
  env: Env,
  input: { grantId: string; actor: string; reason: string; revokedAt?: number },
): Promise<void> {
  const actor = requireText(input.actor, 'actor');
  const reason = requireText(input.reason, 'reason');
  const now = input.revokedAt ?? epochSeconds();
  const result = await env.DB.prepare(
    `UPDATE access_grants
     SET revoked_at = ?, revoked_by = ?, revoke_reason = ?
     WHERE id = ? AND revoked_at IS NULL
     RETURNING id`,
  ).bind(now, actor, reason, input.grantId).run<{ id: string }>();
  if (result.meta.changes !== 1) {
    throw new Error('grant not found or already revoked');
  }
}

export async function terminateAccount(
  env: Env,
  input: { accountId: string; actor: string; sourceRef: string; occurredAt?: number },
): Promise<void> {
  const actor = requireText(input.actor, 'actor');
  const sourceRef = requireText(input.sourceRef, 'sourceRef');
  const now = input.occurredAt ?? epochSeconds();

  const account = await env.DB.prepare(
    `SELECT id, status FROM identity_accounts WHERE id = ?`,
  ).bind(input.accountId).first<{ id: string; status: string }>();
  if (!account) {
    throw new Error('account not found');
  }
  if (account.status === 'TERMINATED') {
    return;
  }

  const results = await env.DB.batch<{ id: string }>([
    env.DB.prepare(
      `UPDATE identity_accounts
       SET status = 'TERMINATED', terminated_at = ?, updated_at = ?
       WHERE id = ? AND status != 'TERMINATED'
       RETURNING id`,
    ).bind(now, now, account.id),
    env.DB.prepare(
      `UPDATE access_grants
       SET revoked_at = ?, revoked_by = ?, revoke_reason = 'account_terminated'
       WHERE account_id = ? AND revoked_at IS NULL`,
    ).bind(now, actor, account.id),
    env.DB.prepare(
      `INSERT INTO account_lifecycle_events (account_id, event_type, occurred_at, actor, source_ref, detail)
       VALUES (?, 'TERMINATED', ?, ?, ?, NULL)`,
    ).bind(account.id, now, actor, sourceRef),
  ]);

  if (results[0].meta.changes !== 1) {
    throw new Error('account changed concurrently');
  }
}

export async function openReviewCampaign(
  env: Env,
  input: {
    label: string;
    openedBy: string;
    openedAt: number;
    dueAt: number;
  },
): Promise<string> {
  const label = requireText(input.label, 'label');
  const openedBy = requireText(input.openedBy, 'openedBy');
  if (input.dueAt <= input.openedAt) {
    throw new Error('dueAt must be later than openedAt');
  }
  const campaignId = crypto.randomUUID();
  await env.DB.prepare(
    `INSERT INTO access_review_campaigns
       (id, label, scope_snapshot_at, opened_at, due_at, opened_by)
     VALUES (?, ?, ?, ?, ?, ?)`,
  ).bind(campaignId, label, input.openedAt, input.openedAt, input.dueAt, openedBy).run();
  return campaignId;
}

export async function recordReviewDecision(
  env: Env,
  input: {
    campaignId: string;
    grantId: string;
    reviewer: string;
    decision: ReviewDecision;
    note?: string;
    decidedAt?: number;
  },
): Promise<void> {
  const reviewer = requireText(input.reviewer, 'reviewer');
  const decidedAt = input.decidedAt ?? epochSeconds();

  const campaign = await env.DB.prepare(
    `SELECT id, closed_at FROM access_review_campaigns WHERE id = ?`,
  ).bind(input.campaignId).first<{ id: string; closed_at: number | null }>();
  if (!campaign) {
    throw new Error('review campaign not found');
  }
  if (campaign.closed_at !== null) {
    throw new Error('review campaign is closed');
  }

  const grant = await env.DB.prepare(
    `SELECT g.id, g.revoked_at, g.approved_by, a.principal
     FROM access_grants g
     JOIN identity_accounts a ON a.id = g.account_id
     WHERE g.id = ?`,
  ).bind(input.grantId).first<{ id: string; revoked_at: number | null; approved_by: string; principal: string }>();
  if (!grant) {
    throw new Error('grant not found');
  }
  if (grant.principal === reviewer) {
    throw new Error('reviewer cannot review their own access');
  }
  if (grant.approved_by === reviewer) {
    throw new Error('approver cannot review access they approved');
  }

  const statements: PreparedStatement[] = [
    env.DB.prepare(
      `INSERT INTO access_review_decisions (campaign_id, grant_id, reviewer, decision, decided_at, note)
       VALUES (?, ?, ?, ?, ?, ?)`,
    ).bind(input.campaignId, grant.id, reviewer, input.decision, decidedAt, input.note ?? null),
  ];

  if (input.decision === 'REVOKE' && grant.revoked_at === null) {
    statements.push(
      env.DB.prepare(
        `UPDATE access_grants
         SET revoked_at = ?, revoked_by = ?, revoke_reason = 'access_review'
         WHERE id = ? AND revoked_at IS NULL`,
      ).bind(decidedAt, reviewer, grant.id),
    );
  }

  await env.DB.batch(statements);
}

export async function closeReviewCampaign(
  env: Env,
  input: { campaignId: string; closedBy: string; closedAt?: number },
): Promise<void> {
  const closedBy = requireText(input.closedBy, 'closedBy');
  const now = input.closedAt ?? epochSeconds();
  const campaign = await env.DB.prepare(
    `SELECT id, scope_snapshot_at, closed_at FROM access_review_campaigns WHERE id = ?`,
  ).bind(input.campaignId).first<{ id: string; scope_snapshot_at: number; closed_at: number | null }>();
  if (!campaign) {
    throw new Error('review campaign not found');
  }
  if (campaign.closed_at !== null) {
    throw new Error('review campaign is already closed');
  }

  const missing = await env.DB.prepare(
    `SELECT COUNT(*) AS missing
     FROM access_grants g
     WHERE g.granted_at <= ?
       AND (g.revoked_at IS NULL OR g.revoked_at > ?)
       AND (g.expires_at IS NULL OR g.expires_at > ?)
       AND NOT EXISTS (
         SELECT 1 FROM access_review_decisions d
         WHERE d.campaign_id = ? AND d.grant_id = g.id
       )`,
  ).bind(
    campaign.scope_snapshot_at,
    campaign.scope_snapshot_at,
    campaign.scope_snapshot_at,
    campaign.id,
  ).first<{ missing: number }>();

  if (!missing || Number(missing.missing) > 0) {
    throw new Error(`campaign has ${missing?.missing ?? 'unknown'} unreviewed grants`);
  }

  const closed = await env.DB.prepare(
    `UPDATE access_review_campaigns
     SET closed_at = ?, closed_by = ?
     WHERE id = ? AND closed_at IS NULL
     RETURNING id`,
  ).bind(now, closedBy, campaign.id).run<{ id: string }>();
  if (closed.meta.changes !== 1) {
    throw new Error('review campaign changed concurrently');
  }
}
```

The schema constraints also cover two failure modes that are easy to miss in application-only checks: the partial unique index blocks duplicate active grants, and the grant trigger rejects a grant whose request is missing, mismatched or not approved even when an earlier guarded update in the same batch matched zero rows. `terminateAccount` is idempotent for an already terminated account; the partial unique index on `TERMINATED` lifecycle events prevents duplicate termination evidence from concurrent calls.

## 3. Verification

```sql
SELECT a.id, a.principal, a.kind, COUNT(g.id) AS active_grants
FROM identity_accounts a
LEFT JOIN access_grants g
  ON g.account_id = a.id
 AND g.revoked_at IS NULL
 AND (g.expires_at IS NULL OR g.expires_at > CAST(strftime('%s','now') AS INTEGER))
WHERE a.status = 'ACTIVE'
GROUP BY a.id, a.principal, a.kind
HAVING COUNT(g.id) > 0
ORDER BY active_grants DESC, a.principal;
```

```sql
SELECT a.id, a.principal, a.terminated_at, g.id AS grant_id, g.resource_id, g.role_id
FROM identity_accounts a
JOIN access_grants g ON g.account_id = a.id
WHERE a.status = 'TERMINATED'
  AND g.revoked_at IS NULL
ORDER BY a.terminated_at, g.id;
```

```sql
SELECT r.id AS request_id, r.requested_by, r.decided_by, r.decided_at, r.status
FROM access_requests r
WHERE r.decided_by IS NOT NULL
  AND r.decided_by = r.requested_by
ORDER BY r.decided_at;
```

```sql
SELECT g.id, g.account_id, g.resource_id, g.role_id, g.expires_at,
       CAST(strftime('%s','now') AS INTEGER) - g.expires_at AS seconds_overdue
FROM access_grants g
WHERE g.revoked_at IS NULL
  AND g.expires_at IS NOT NULL
  AND g.expires_at <= CAST(strftime('%s','now') AS INTEGER)
ORDER BY g.expires_at;
```

```sql
WITH latest AS (
  SELECT id, scope_snapshot_at
  FROM access_review_campaigns
  WHERE closed_at IS NULL
  ORDER BY opened_at DESC
  LIMIT 1
)
SELECT l.id AS campaign_id, COUNT(g.id) AS missing_decisions
FROM latest l
JOIN access_grants g
  ON g.granted_at <= l.scope_snapshot_at
 AND (g.revoked_at IS NULL OR g.revoked_at > l.scope_snapshot_at)
 AND (g.expires_at IS NULL OR g.expires_at > l.scope_snapshot_at)
LEFT JOIN access_review_decisions d
  ON d.campaign_id = l.id
 AND d.grant_id = g.id
WHERE d.id IS NULL
GROUP BY l.id;
```

```sql
SELECT a.id AS account_id, a.principal, a.status,
       COUNT(DISTINCT g.id) AS total_grants,
       SUM(CASE WHEN g.revoked_at IS NOT NULL THEN 1 ELSE 0 END) AS revoked_grants,
       (SELECT COUNT(*) FROM account_lifecycle_events e WHERE e.account_id = a.id) AS lifecycle_events
FROM identity_accounts a
LEFT JOIN access_grants g ON g.account_id = a.id
GROUP BY a.id, a.principal, a.status
ORDER BY lifecycle_events DESC, a.principal;
```

## Anti-patterns

- Calling CC6 "satisfied" with MFA and a quarterly screenshot alone; the examination tests whether the documented controls designed for each applicable criterion operated throughout the period.
- Approving access with the requester's own identity or granting access before an approval exists; the schema and helper both reject self-approval and grants without an approved request.
- Deleting or editing lifecycle events or review decisions to make an audit trail look complete; evidence must be append-only and corrections recorded as new events.
- Relying on a dashboard export without actor, timestamp and scope; an export is not a substitute for attributable review decisions.
- Treating Cloudflare data center controls as the entity's own CC6.4/CC6.5 controls without describing the subservice organization relationship and any complementary controls.

## Gotchas

- CC6.2 and CC6.3 are different: credential registration and removal when no longer authorized is CC6.2; role-based authorization, least privilege and segregation of duties are CC6.3.
- The TSC uses "periodic" for credential and role reviews without defining a calendar cadence; select a cadence in local policy and keep evidence for every cycle.
- D1 rejects transaction control statements through bindings, and a batch statement whose `UPDATE` matches zero rows does not fail by itself; use `RETURNING` or `meta.changes` checks and schema triggers for invariants.
- `expires_at <= now` grants are still returned by `revoked_at IS NULL`; expire them before granting a replacement or the partial unique index will reject the new row.
- Terminating an account must revoke grants in the same transaction as the account status change; terminating only the identity record leaves usable credentials.
- An access review campaign is not complete just because its due date passed; closing it requires a decision for every grant captured by the snapshot.

## Related

- [SOC 2 compliance overview](soc2-compliance.md)
- [SOC 2 CC7 system operations](soc2-cc7-system-operations.md)
- [SOC 2 CC8 change management](soc2-cc8-change-management.md)
- [SOC 2 continuous compliance](soc2-continuous-compliance.md)
- [Workers access-control audit](workers-access-control-audit.md)
- [ISO 27001 Annex A controls](iso-27001-annex-a-controls.md)

## Sources

- AICPA 2017 Trust Services Criteria (with revised points of focus 2022): https://www.aicpa-cima.com/resources/download/2017-trust-services-criteria-with-revised-points-of-focus-2022
- AICPA Trust Services Criteria resource page: https://www.aicpa-cima.com/resources/article/2017-trust-services-criteria-with-revised-points-of-focus-2022
- AICPA SOC 2 audit and assurance topic: https://www.aicpa-cima.com/topic/audit-assurance/audit-and-assurance-greater-than-soc-2/
- AICPA SOC suite of services: https://www.aicpa-cima.com/resources/landing/system-and-organization-controls-soc-suite-of-services
- Cloudflare D1 SQL statements: https://developers.cloudflare.com/d1/sql-api/sql-statements/
- Cloudflare D1 platform limits: https://developers.cloudflare.com/d1/platform/limits/
- Cloudflare D1 Workers binding API: https://developers.cloudflare.com/d1/worker-api/d1-database/
