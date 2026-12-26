# Access Control Audit Logging in Cloudflare Workers

Date: 2026-08-24 / Author: example.com / Status: production

## Status correction

Corrected on 2026-12-26 against the AICPA 2017 Trust Services Criteria (with revised points of focus 2022), ISO/IEC 27001:2022 Annex A controls 5.15 through 5.18, 8.2, 8.15 through 8.17, Regulation (EU) 2016/679 Article 32, 45 CFR 164.308(a)(4) and 164.312(a)-(b), Cloudflare Analytics Engine, D1 and Workers limits documentation.

Earlier revisions said access control audit logging is required by SOC 2 CC6.1/CC6.2, cited withdrawn ISO/IEC 27001:2013 Annex A.9.2/A.9.4 controls, treated Analytics Engine as append-only immutable audit storage, exposed an unauthenticated `/access/check` endpoint that accepted any principal from the request body, trusted a caller-supplied `grantedBy` value, blocked privilege grants when the privilege level jumped by more than one level, used text timestamps and ISO dates in D1, derived IP and request IDs from edge headers without separating identity, queried `access_audit_shadow` with `SELECT *`, and presented a 90-day report as a required quarterly review. Corrected positions:

- **Framework scope**: SOC 2 is a voluntary attestation engagement against the AICPA Trust Services Criteria, not a statute. CC6.1 addresses logical access security, CC6.2 registration and authorization of users and removal of credentials when no longer authorized, CC6.3 authorization, modification and removal of access based on roles with least privilege and segregation of duties, and CC7.2 monitoring for anomalies with logging of unusual system activities as a point of focus. ISO/IEC 27001:2022 uses Annex A 5.15 Access control, 5.16 Identity management, 5.17 Authentication information, 5.18 Access rights, 8.2 Privileged access rights, 8.15 Logging, 8.16 Monitoring activities and 8.17 Clock synchronization. The 2013 A.9.2 and A.9.4 references are superseded. Neither framework sets a fixed quarterly access review or mandates a particular permission-check schema. GDPR Article 32 requires appropriate security measures and HIPAA 45 CFR 164.312(b) requires mechanisms that record and examine activity when ePHI is involved; the card states these boundaries rather than treating them as a universal application-event mandate.
- **Analytics Engine is not an audit log**: Workers Analytics Engine is a time-series analytics store. `writeDataPoint()` returns immediately and the runtime writes data in the background; it accepts up to twenty blobs, twenty doubles and one index per call, limits blob content to 16 KB per data point and 96 bytes per index, allows at most 250 data points per Worker invocation, may sample data on write or read with `_sample_interval`, and retains data for three months. It is not append-only, not durable evidence for a year or seven years and not a replacement for a D1 or R2 audit trail. D1 is the authoritative log for permission checks, role changes and review-report generation.
- **Authentication and identity**: the old `/access/check` route was unauthenticated and trusted the client-supplied `principal`. Permission checks and role changes must receive an actor and principal derived from authenticated sessions, not from arbitrary request bodies or `X-User-Id` headers. `CF-Connecting-IP` and `CF-Ray` are edge-populated request metadata, not proof of identity; they are stored only as request context. `grantedBy` is an authenticated actor argument, and the actor's own privilege level is compared with the target role before a grant or revocation.
- **Privilege escalation policy**: a rule that blocks only jumps of more than one numeric level is an invented heuristic, not a security control. The rewrite uses a documented local policy: only an actor holding an active role at least as privileged as the target role may grant or revoke it, self-grants are denied, and every allow or deny decision is recorded. Role levels and thresholds are local configuration; the policy is not attributed to SOC 2 or ISO/IEC 27001.
- **D1 and SQLite limits**: D1 limits a query to 100 bound parameters, 30 seconds and 100 KB of SQL text; a `GLOB` or `LIKE` pattern is limited to 50 bytes. The rewrite avoids dynamic `IN` placeholders by joining active grants, validates resource patterns to 50 bytes, uses Unix-second timestamps, explicit columns and parameterized queries, and treats triggers as droppable defense in depth rather than immutable storage.
- **Review reporting**: the 90-day period and privileged-level threshold are caller-supplied policy parameters, not a statutory quarter. The report query for unused permissions uses `NOT EXISTS` over recorded allow decisions, filters by an explicit column list and records the report request and its counts in `access_review_reports` and `access_audit_log`.
- **Code and evidence**: replaced the Analytics Engine shadow design, unauthenticated routes and heuristic escalation check with `roles`, `role_permissions`, `user_role_grants`, `access_audit_log` and `access_review_reports`, trailing append-only triggers, authenticated helper functions, fail-closed audit recording, soft revocation and six Verification SQL queries.

## Symptom / Use-case

You need a record of permission checks in a Workers application: who tried to access what, with which role, and whether the decision was allow or deny. You also need a role-grant history in D1, an auditable privilege-escalation policy, a way to identify unused permission rules, and a review report that records who generated it. The analytics dashboard can mirror selected counters, but the audit record must survive sampling and retention changes.

## Context

Access control evidence supports several frameworks without any one of them prescribing a fixed event schema:

- AICPA 2017 Trust Services Criteria (with revised points of focus 2022): CC6.1 logical access security; CC6.2 registering and authorizing users and removing credentials when access is no longer authorized; CC6.3 authorizing, modifying or removing access based on roles with least privilege and segregation of duties, including periodic review of access credentials and access roles; CC7.2 monitoring for anomalies. The engagement determines the controls and evidence.
- ISO/IEC 27001:2022 Annex A: 5.15 Access control rules based on business and information security requirements; 5.16 identity life cycle; 5.17 authentication information management; 5.18 access rights provisioned, reviewed, modified and removed per policy; 8.2 privileged access rights restricted and controlled; 8.15 logs produced, stored, protected and analysed; 8.16 monitoring for anomalous behaviour; 8.17 clock synchronization. Annex A controls are selected and risk-treated under 6.1.3 and recorded in the Statement of Applicability.
- GDPR Article 32 requires appropriate technical and organizational security measures; HIPAA 45 CFR 164.308(a)(4) governs information access management and 164.312(a)-(b) governs access control and audit controls for ePHI.

Cloudflare D1 is SQLite-based; SQLite triggers and indexes are available, but rows remain editable by principals with account or schema access. Workers Analytics Engine is designed for high-volume analytics, sampling and short retention, not compliance evidence. Role assignments and decisions are therefore stored in D1 with Unix-second timestamps, explicit columns and parameters, and the append-only triggers are paired with least-privilege database administration and review.

## 1. Schema — Roles, Permissions, Grants, Audit Log and Review Reports

```sql
CREATE TABLE IF NOT EXISTS roles (
  role_id         TEXT    PRIMARY KEY,
  name            TEXT    NOT NULL UNIQUE,
  privilege_level INTEGER NOT NULL CHECK (privilege_level > 0),
  created_at      INTEGER NOT NULL CHECK (created_at > 0)
);

CREATE TABLE IF NOT EXISTS role_permissions (
  permission_id   TEXT    PRIMARY KEY,
  role_id         TEXT    NOT NULL REFERENCES roles (role_id),
  action          TEXT    NOT NULL CHECK (action IN ('read', 'write', 'delete', 'admin')),
  resource_pattern TEXT   NOT NULL CHECK (length(resource_pattern) BETWEEN 1 AND 50),
  rule_name       TEXT    NOT NULL UNIQUE,
  created_at      INTEGER NOT NULL CHECK (created_at > 0)
);

CREATE TABLE IF NOT EXISTS user_role_grants (
  grant_id     TEXT    PRIMARY KEY,
  principal_id TEXT    NOT NULL,
  role_id      TEXT    NOT NULL REFERENCES roles (role_id),
  granted_by   TEXT    NOT NULL,
  grant_reason TEXT    NOT NULL,
  granted_at   INTEGER NOT NULL CHECK (granted_at > 0),
  revoked_at   INTEGER,
  revoked_by   TEXT,
  revocation_reason TEXT,
  CHECK (revoked_at IS NULL OR revoked_at >= granted_at)
);

CREATE UNIQUE INDEX IF NOT EXISTS idx_active_role_grant
  ON user_role_grants (principal_id, role_id)
  WHERE revoked_at IS NULL;

CREATE TABLE IF NOT EXISTS access_audit_log (
  event_id       TEXT    PRIMARY KEY,
  occurred_at    INTEGER NOT NULL CHECK (occurred_at > 0),
  request_id     TEXT    NOT NULL,
  principal_id   TEXT    NOT NULL,
  principal_type TEXT    NOT NULL CHECK (principal_type IN ('user', 'service')),
  resource       TEXT    NOT NULL,
  action         TEXT    NOT NULL CHECK (action IN ('read', 'write', 'delete', 'admin', 'role_assign', 'role_revoke', 'permission_check')),
  decision       TEXT    NOT NULL CHECK (decision IN ('allow', 'deny')),
  reason         TEXT    NOT NULL,
  matched_rule   TEXT,
  roles_json     TEXT    NOT NULL DEFAULT '[]',
  client_ip      TEXT,
  user_agent     TEXT,
  CHECK (length(resource) BETWEEN 1 AND 256)
);

CREATE INDEX IF NOT EXISTS idx_access_audit_time
  ON access_audit_log (occurred_at);
CREATE INDEX IF NOT EXISTS idx_access_audit_principal
  ON access_audit_log (principal_id, occurred_at);
CREATE INDEX IF NOT EXISTS idx_access_audit_decision
  ON access_audit_log (decision, occurred_at);

CREATE TRIGGER IF NOT EXISTS access_audit_log_no_update
BEFORE UPDATE ON access_audit_log
BEGIN
  SELECT RAISE(ABORT, 'access_audit_log is append-only');
END;

CREATE TRIGGER IF NOT EXISTS access_audit_log_no_delete
BEFORE DELETE ON access_audit_log
BEGIN
  SELECT RAISE(ABORT, 'access_audit_log is append-only');
END;

CREATE TABLE IF NOT EXISTS access_review_reports (
  report_id           TEXT    PRIMARY KEY,
  requested_by        TEXT    NOT NULL,
  period_start        INTEGER NOT NULL,
  period_end          INTEGER NOT NULL,
  generated_at        INTEGER NOT NULL CHECK (generated_at > 0),
  total_principals    INTEGER NOT NULL CHECK (total_principals >= 0),
  privileged_grants   INTEGER NOT NULL CHECK (privileged_grants >= 0),
  unused_permissions  INTEGER NOT NULL CHECK (unused_permissions >= 0),
  escalation_attempts INTEGER NOT NULL CHECK (escalation_attempts >= 0),
  CHECK (period_end >= period_start)
);
```

## 2. TypeScript — Fail-Closed Permission Checks, Role Lifecycle and Review Reports

```typescript
export interface Env {
  DB: D1Database;
}

export type AccessAction = 'read' | 'write' | 'delete' | 'admin';

export interface RequestMeta {
  requestId: string;
  clientIp?: string | null;
  userAgent?: string | null;
}

export interface PermissionInput {
  principalId: string;
  principalType?: 'user' | 'service';
  resource: string;
  action: AccessAction;
}

export interface PermissionResult {
  allowed: boolean;
  matchedRule?: string;
  principalRoles: string[];
  auditRecorded: boolean;
}

export interface GrantInput {
  actorId: string;
  principalId: string;
  roleId: string;
  reason: string;
}

const IDENTIFIER_PATTERN = /^[A-Za-z0-9_.:@| -]{1,128}$/;
const RESOURCE_PATTERN = /^[A-Za-z0-9_.:@/ -]{1,256}$/;
const ACTION_PATTERN = /^[a-z0-9][a-z0-9_.-]*$/;

function nowSeconds(): number {
  return Math.floor(Date.now() / 1000);
}

function normalizeMeta(meta: RequestMeta): { requestId: string; clientIp: string | null; userAgent: string | null } {
  const requestId = meta.requestId.slice(0, 128);
  const clientIp = meta.clientIp ? meta.clientIp.slice(0, 64) : null;
  const userAgent = meta.userAgent ? meta.userAgent.slice(0, 256) : null;
  return { requestId, clientIp, userAgent };
}

async function recordAccessEvent(
  db: D1Database,
  event: {
    eventId: string;
    occurredAt: number;
    requestId: string;
    principalId: string;
    principalType: 'user' | 'service';
    resource: string;
    action: 'read' | 'write' | 'delete' | 'admin' | 'role_assign' | 'role_revoke' | 'permission_check';
    decision: 'allow' | 'deny';
    reason: string;
    matchedRule: string | null;
    roles: string[];
    clientIp: string | null;
    userAgent: string | null;
  },
): Promise<void> {
  await db.prepare(
    `INSERT INTO access_audit_log
       (event_id, occurred_at, request_id, principal_id, principal_type, resource,
        action, decision, reason, matched_rule, roles_json, client_ip, user_agent)
     VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)`,
  ).bind(
    event.eventId,
    event.occurredAt,
    event.requestId,
    event.principalId,
    event.principalType,
    event.resource,
    event.action,
    event.decision,
    event.reason,
    event.matchedRule,
    JSON.stringify(event.roles),
    event.clientIp,
    event.userAgent,
  ).run();
}

function validatePermissionInput(input: PermissionInput): void {
  if (!IDENTIFIER_PATTERN.test(input.principalId)) throw new Error('invalid principal');
  if (!RESOURCE_PATTERN.test(input.resource)) throw new Error('invalid resource');
  if (!['read', 'write', 'delete', 'admin'].includes(input.action)) throw new Error('invalid action');
}

export async function checkPermission(
  env: Env,
  input: PermissionInput,
  meta: RequestMeta,
): Promise<PermissionResult> {
  validatePermissionInput(input);
  const context = normalizeMeta(meta);
  const principalType = input.principalType ?? 'user';
  const roleRows = await env.DB.prepare(
    `SELECT r.name
     FROM user_role_grants ur
     JOIN roles r ON r.role_id = ur.role_id
     WHERE ur.principal_id = ? AND ur.revoked_at IS NULL
     ORDER BY r.name ASC`,
  ).bind(input.principalId).all<{ name: string }>();
  const roles = roleRows.results.map((row) => row.name);

  const match = await env.DB.prepare(
    `SELECT rp.rule_name, rp.action
     FROM role_permissions rp
     JOIN user_role_grants ur ON ur.role_id = rp.role_id
     WHERE ur.principal_id = ?
       AND ur.revoked_at IS NULL
       AND rp.action = ?
       AND ? GLOB rp.resource_pattern
     ORDER BY length(rp.resource_pattern) DESC, rp.rule_name ASC
     LIMIT 1`,
  ).bind(input.principalId, input.action, input.resource)
    .first<{ rule_name: string; action: string }>();

  const allowed = match !== null;
  const occurredAt = nowSeconds();
  try {
    await recordAccessEvent(env.DB, {
      eventId: crypto.randomUUID(),
      occurredAt,
      requestId: context.requestId,
      principalId: input.principalId,
      principalType,
      resource: input.resource,
      action: input.action,
      decision: allowed ? 'allow' : 'deny',
      reason: allowed ? 'matched_grant' : 'no_matching_grant',
      matchedRule: match?.rule_name ?? null,
      roles,
      clientIp: context.clientIp,
      userAgent: context.userAgent,
    });
  } catch (error) {
    console.error('[access] audit write failed', error);
    return { allowed: false, principalRoles: roles, auditRecorded: false };
  }

  return {
    allowed,
    matchedRule: match?.rule_name ?? undefined,
    principalRoles: roles,
    auditRecorded: true,
  };
}

async function actorMaxLevel(db: D1Database, actorId: string): Promise<number | null> {
  const row = await db.prepare(
    `SELECT MAX(r.privilege_level) AS max_level
     FROM user_role_grants ur
     JOIN roles r ON r.role_id = ur.role_id
     WHERE ur.principal_id = ? AND ur.revoked_at IS NULL`,
  ).bind(actorId).first<{ max_level: number | null }>();
  return row?.max_level ?? null;
}

async function denyRoleChange(
  db: D1Database,
  actorId: string,
  targetPrincipal: string,
  resource: string,
  action: 'role_assign' | 'role_revoke',
  reason: string,
  meta: RequestMeta,
): Promise<void> {
  const context = normalizeMeta(meta);
  await recordAccessEvent(db, {
    eventId: crypto.randomUUID(),
    occurredAt: nowSeconds(),
    requestId: context.requestId,
    principalId: actorId,
    principalType: 'user',
    resource,
    action,
    decision: 'deny',
    reason,
    matchedRule: null,
    roles: [],
    clientIp: context.clientIp,
    userAgent: context.userAgent,
  });
}

export async function grantRole(
  env: Env,
  input: GrantInput,
  meta: RequestMeta,
): Promise<{ granted: boolean; reason: string }> {
  if (!IDENTIFIER_PATTERN.test(input.actorId) || !IDENTIFIER_PATTERN.test(input.principalId) || !IDENTIFIER_PATTERN.test(input.roleId)) {
    return { granted: false, reason: 'invalid_input' };
  }
  if (input.reason.trim().length < 8 || input.reason.length > 500) {
    return { granted: false, reason: 'invalid_reason' };
  }

  const targetRole = await env.DB.prepare(
    'SELECT role_id, name, privilege_level FROM roles WHERE role_id = ?',
  ).bind(input.roleId).first<{ role_id: string; name: string; privilege_level: number }>();
  if (!targetRole) return { granted: false, reason: 'unknown_role' };

  const actorLevel = await actorMaxLevel(env.DB, input.actorId);
  const resource = `role:${targetRole.name}`;
  if (input.actorId === input.principalId) {
    await denyRoleChange(env.DB, input.actorId, input.principalId, resource, 'role_assign', 'self_grant_denied', meta);
    return { granted: false, reason: 'self_grant_denied' };
  }
  if (actorLevel === null || actorLevel < targetRole.privilege_level) {
    await denyRoleChange(env.DB, input.actorId, input.principalId, resource, 'role_assign', 'privilege_exceeds_grantor', meta);
    return { granted: false, reason: 'privilege_exceeds_grantor' };
  }

  const grantId = crypto.randomUUID();
  const occurredAt = nowSeconds();
  const context = normalizeMeta(meta);
  try {
    await env.DB.batch([
      env.DB.prepare(
        `INSERT INTO user_role_grants
           (grant_id, principal_id, role_id, granted_by, grant_reason, granted_at)
         VALUES (?, ?, ?, ?, ?, ?)`,
      ).bind(grantId, input.principalId, targetRole.role_id, input.actorId, input.reason.trim(), occurredAt),
      env.DB.prepare(
        `INSERT INTO access_audit_log
           (event_id, occurred_at, request_id, principal_id, principal_type, resource,
            action, decision, reason, matched_rule, roles_json, client_ip, user_agent)
         VALUES (?, ?, ?, ?, 'user', ?, 'role_assign', 'allow', 'granted_by_actor', ?, ?, ?, ?)`,
      ).bind(
        crypto.randomUUID(),
        occurredAt,
        context.requestId,
        input.actorId,
        resource,
        targetRole.name,
        JSON.stringify([targetRole.name]),
        context.clientIp,
        context.userAgent,
      ),
    ]);
  } catch (error) {
    console.error('[access] role grant failed', error);
    return { granted: false, reason: 'already_granted_or_write_failed' };
  }
  return { granted: true, reason: 'granted' };
}

export async function revokeRole(
  env: Env,
  input: { actorId: string; grantId: string; reason: string },
  meta: RequestMeta,
): Promise<{ revoked: boolean; reason: string }> {
  if (!IDENTIFIER_PATTERN.test(input.actorId) || !IDENTIFIER_PATTERN.test(input.grantId)) {
    return { revoked: false, reason: 'invalid_input' };
  }
  if (input.reason.trim().length < 8 || input.reason.length > 500) {
    return { revoked: false, reason: 'invalid_reason' };
  }
  const grant = await env.DB.prepare(
    `SELECT ur.grant_id, ur.principal_id, r.name AS role_name, r.privilege_level
     FROM user_role_grants ur
     JOIN roles r ON r.role_id = ur.role_id
     WHERE ur.grant_id = ? AND ur.revoked_at IS NULL`,
  ).bind(input.grantId).first<{ grant_id: string; principal_id: string; role_name: string; privilege_level: number }>();
  if (!grant) return { revoked: false, reason: 'not_found' };

  const actorLevel = await actorMaxLevel(env.DB, input.actorId);
  if (actorLevel === null || actorLevel < grant.privilege_level) {
    await denyRoleChange(env.DB, input.actorId, grant.principal_id, `role:${grant.role_name}`, 'role_revoke', 'privilege_exceeds_grantor', meta);
    return { revoked: false, reason: 'privilege_exceeds_grantor' };
  }

  const occurredAt = nowSeconds();
  const context = normalizeMeta(meta);
  try {
    await env.DB.batch([
      env.DB.prepare(
        `UPDATE user_role_grants
         SET revoked_at = ?, revoked_by = ?, revocation_reason = ?
         WHERE grant_id = ? AND revoked_at IS NULL`,
      ).bind(occurredAt, input.actorId, input.reason.trim(), input.grantId),
      env.DB.prepare(
        `INSERT INTO access_audit_log
           (event_id, occurred_at, request_id, principal_id, principal_type, resource,
            action, decision, reason, matched_rule, roles_json, client_ip, user_agent)
         VALUES (?, ?, ?, ?, 'user', ?, 'role_revoke', 'allow', 'revoked_by_actor', ?, ?, ?, ?)`,
      ).bind(
        crypto.randomUUID(),
        occurredAt,
        context.requestId,
        input.actorId,
        `role:${grant.role_name}`,
        grant.role_name,
        JSON.stringify([grant.role_name]),
        context.clientIp,
        context.userAgent,
      ),
    ]);
  } catch (error) {
    console.error('[access] role revocation failed', error);
    return { revoked: false, reason: 'write_failed' };
  }
  return { revoked: true, reason: 'revoked' };
}

export interface ReviewInput {
  requestedBy: string;
  days: number;
  privilegedLevel: number;
}

export async function generateAccessReview(
  env: Env,
  input: ReviewInput,
  meta: RequestMeta,
): Promise<Record<string, unknown>> {
  if (!IDENTIFIER_PATTERN.test(input.requestedBy)) throw new Error('invalid requester');
  if (!Number.isInteger(input.days) || input.days < 1 || input.days > 366) throw new Error('days must be 1-366');
  if (!Number.isInteger(input.privilegedLevel) || input.privilegedLevel < 1) throw new Error('invalid privileged level');

  const periodEnd = nowSeconds();
  const periodStart = periodEnd - input.days * 86400;
  const context = normalizeMeta(meta);

  const totalRow = await env.DB.prepare(
    'SELECT COUNT(DISTINCT principal_id) AS total FROM user_role_grants WHERE revoked_at IS NULL',
  ).first<{ total: number }>();
  const privilegedCountRow = await env.DB.prepare(
    `SELECT COUNT(*) AS total
     FROM user_role_grants ur
     JOIN roles r ON r.role_id = ur.role_id
     WHERE ur.revoked_at IS NULL AND r.privilege_level >= ?`,
  ).bind(input.privilegedLevel).first<{ total: number }>();
  const escalationCountRow = await env.DB.prepare(
    `SELECT COUNT(*) AS total
     FROM access_audit_log
     WHERE action = 'role_assign' AND decision = 'deny' AND occurred_at >= ?`,
  ).bind(periodStart).first<{ total: number }>();
  const unusedCountRow = await env.DB.prepare(
    `SELECT COUNT(*) AS total
     FROM role_permissions rp
     WHERE NOT EXISTS (
       SELECT 1
       FROM access_audit_log l
       WHERE l.decision = 'allow'
         AND l.matched_rule = rp.rule_name
         AND l.occurred_at >= ?
     )`,
  ).bind(periodStart).first<{ total: number }>();
  const privileged = await env.DB.prepare(
    `SELECT ur.principal_id, r.name AS role_name, r.privilege_level, ur.granted_at
     FROM user_role_grants ur
     JOIN roles r ON r.role_id = ur.role_id
     WHERE ur.revoked_at IS NULL AND r.privilege_level >= ?
     ORDER BY r.privilege_level DESC, ur.principal_id ASC
     LIMIT 100`,
  ).bind(input.privilegedLevel).all();
  const changes = await env.DB.prepare(
    `SELECT ur.grant_id, ur.principal_id, r.name AS role_name, ur.granted_by,
            ur.granted_at, ur.revoked_at, ur.revoked_by
     FROM user_role_grants ur
     JOIN roles r ON r.role_id = ur.role_id
     WHERE ur.granted_at >= ? OR COALESCE(ur.revoked_at, 0) >= ?
     ORDER BY COALESCE(ur.revoked_at, ur.granted_at) DESC
     LIMIT 200`,
  ).bind(periodStart, periodStart).all();
  const escalations = await env.DB.prepare(
    `SELECT event_id, occurred_at, principal_id, resource, decision, reason
     FROM access_audit_log
     WHERE action = 'role_assign' AND decision = 'deny' AND occurred_at >= ?
     ORDER BY occurred_at DESC
     LIMIT 100`,
  ).bind(periodStart).all();
  const unused = await env.DB.prepare(
    `SELECT rp.permission_id, rp.rule_name, rp.action, rp.resource_pattern, r.name AS role_name
     FROM role_permissions rp
     JOIN roles r ON r.role_id = rp.role_id
     WHERE NOT EXISTS (
       SELECT 1
       FROM access_audit_log l
       WHERE l.decision = 'allow'
         AND l.matched_rule = rp.rule_name
         AND l.occurred_at >= ?
     )
     ORDER BY rp.rule_name ASC
     LIMIT 200`,
  ).bind(periodStart).all();

  const reportId = crypto.randomUUID();
  try {
    await env.DB.batch([
      env.DB.prepare(
        `INSERT INTO access_review_reports
           (report_id, requested_by, period_start, period_end, generated_at,
            total_principals, privileged_grants, unused_permissions, escalation_attempts)
         VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)`,
      ).bind(
        reportId,
        input.requestedBy,
        periodStart,
        periodEnd,
        periodEnd,
        totalRow?.total ?? 0,
        privilegedCountRow?.total ?? 0,
        unusedCountRow?.total ?? 0,
        escalationCountRow?.total ?? 0,
      ),
      env.DB.prepare(
        `INSERT INTO access_audit_log
           (event_id, occurred_at, request_id, principal_id, principal_type, resource,
            action, decision, reason, matched_rule, roles_json, client_ip, user_agent)
         VALUES (?, ?, ?, ?, 'user', 'access_review_report', 'admin', 'allow', 'review_generated', NULL, '[]', ?, ?)`,
      ).bind(
        crypto.randomUUID(),
        periodEnd,
        context.requestId,
        input.requestedBy,
        context.clientIp,
        context.userAgent,
      ),
    ]);
  } catch (error) {
    console.error('[access] review report write failed', error);
    throw error;
  }

  return {
    reportId,
    requestedBy: input.requestedBy,
    periodStart,
    periodEnd,
    totalPrincipals: totalRow?.total ?? 0,
    privilegedGrants: privileged.results,
    roleChanges: changes.results,
    escalationDenials: escalations.results,
    unusedPermissions: unused.results,
  };
}
```

## 3. Verification

```sql
SELECT ur.grant_id, ur.principal_id, ur.role_id
FROM user_role_grants ur
LEFT JOIN roles r ON r.role_id = ur.role_id
WHERE ur.revoked_at IS NULL AND r.role_id IS NULL
LIMIT 50;
```

```sql
SELECT principal_id, role_id, COUNT(*) AS copies
FROM user_role_grants
WHERE revoked_at IS NULL
GROUP BY principal_id, role_id
HAVING COUNT(*) > 1
LIMIT 50;
```

```sql
SELECT event_id, occurred_at, principal_id, resource, reason
FROM access_audit_log
WHERE action = 'role_assign'
  AND decision = 'deny'
  AND occurred_at >= unixepoch() - 2592000
ORDER BY occurred_at DESC
LIMIT 50;
```

```sql
SELECT rp.rule_name, rp.action, rp.resource_pattern, r.name AS role_name
FROM role_permissions rp
JOIN roles r ON r.role_id = rp.role_id
WHERE NOT EXISTS (
  SELECT 1
  FROM access_audit_log l
  WHERE l.decision = 'allow'
    AND l.matched_rule = rp.rule_name
    AND l.occurred_at >= unixepoch() - 7776000
)
ORDER BY rp.rule_name ASC
LIMIT 50;
```

```sql
SELECT event_id, occurred_at, principal_id, resource, action, decision, reason
FROM access_audit_log
WHERE decision = 'allow' AND matched_rule IS NULL
ORDER BY occurred_at DESC
LIMIT 50;
```

```sql
SELECT report_id, requested_by, period_start, period_end, generated_at,
       privileged_grants, unused_permissions, escalation_attempts
FROM access_review_reports
ORDER BY generated_at DESC
LIMIT 20;
```

## Anti-patterns

- Using Analytics Engine as the only audit store. It samples at high volume, returns immediately without per-event acknowledgment and retains data for three months; use D1 or R2 for the audit trail and Analytics Engine only for dashboards.
- Accepting `principal` or `grantedBy` from an unauthenticated request body, or reading identity from `X-User-Id`. Derive the actor from a validated session or signed service identity.
- Treating a permission check as allowed when the audit write fails. The rewrite denies the check and reports `auditRecorded: false` so callers fail closed.
- Hardcoding a quarterly review or a numeric "skip level" escalation test as a framework requirement. Both are local policy choices; scope and cadence belong in the ISMS or SOC 2 control description.
- Deleting role grants instead of setting `revoked_at`. Deletion destroys the assignment history and defeats active-grant uniqueness.
- Building a dynamic `IN (?, ?, ...)` list from role names or using a `*` GLOB rule; D1 limits bound parameters and GLOB patterns, and broad rules defeat least privilege.

## Gotchas

- SQLite `GLOB` is case-sensitive and uses `*` and `?` wildcards, while `LIKE` is case-insensitive in ASCII and uses `%` and `_`. D1 limits both patterns to 50 bytes; keep resource patterns short and specific, and validate them at insertion time.
- A partial unique index on `(principal_id, role_id) WHERE revoked_at IS NULL` prevents duplicate active grants while preserving revoked history. A grant after revocation creates a new row; do not rely on `INSERT OR REPLACE`, which would erase the prior grant.
- `CF-Ray` is populated by Cloudflare at the edge and may be absent in local development; fall back to `crypto.randomUUID()` for `requestId`. `CF-Connecting-IP` is request metadata, not authenticated identity.
- The `roles_json` snapshot records the principal's roles at check time and is auxiliary evidence; authoritative authorization is still evaluated from active grants and permissions at request time.
- A batch containing a role change and its audit row succeeds or fails together in D1. Do not put the audit insert in a separate request after the grant; a crash between the two produces an unlogged privilege change.
- Review parameters are local policy: a 90-day window and a chosen privilege threshold are not SOC 2 or ISO/IEC 27001 requirements. Record the parameters used in the report row and control description.

## Related

- [SOC 2 CC6 logical access controls](soc2-cc6-logical-access-controls.md)
- [SOC 2 CC7 system operations](soc2-cc7-system-operations.md)
- [Workers access recertification campaign with D1](workers-access-recertification-campaign-d1.md)
- [Immutable audit log storage in R2 with Workers](workers-audit-log-immutable-r2.md)
- [ISO 27001 A.9 API access logging to D1](workers-iso-27001-access-log-d1.md)
- [ISO 27001 Annex A controls](iso-27001-annex-a-controls.md)
- [HIPAA technical safeguards](hipaa-technical-safeguards.md)

## Sources

- AICPA 2017 Trust Services Criteria (with revised points of focus 2022): https://www.aicpa-cima.com/resources/download/2017-trust-services-criteria-with-revised-points-of-focus-2022
- ISO/IEC 27001:2022: https://www.iso.org/standard/27001
- Regulation (EU) 2016/679 (GDPR): https://eur-lex.europa.eu/eli/reg/2016/679/oj
- eCFR 45 CFR Part 164: https://www.ecfr.gov/current/title-45/subtitle-A/subchapter-C/part-164
- Cloudflare Workers Analytics Engine: https://developers.cloudflare.com/analytics/analytics-engine/
- Cloudflare Workers Analytics Engine limits: https://developers.cloudflare.com/analytics/analytics-engine/limits/
- Cloudflare Workers Analytics Engine get started: https://developers.cloudflare.com/analytics/analytics-engine/get-started/
- Cloudflare Workers Analytics Engine SQL API: https://developers.cloudflare.com/analytics/analytics-engine/sql-api/
- Cloudflare D1 platform limits: https://developers.cloudflare.com/d1/platform/limits/
- Cloudflare D1 SQL statements: https://developers.cloudflare.com/d1/sql-api/sql-statements/
- Cloudflare Workers limits: https://developers.cloudflare.com/workers/platform/limits/
