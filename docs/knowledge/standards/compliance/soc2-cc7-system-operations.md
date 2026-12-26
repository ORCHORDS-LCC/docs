# soc2-cc7-system-operations

**Issue:** SOC 2 CC7 system operations monitoring and incident response requirements
**Date:** 2026-08-11
**Status:** documented

## Status correction

Corrected on 2026-12-26 against the AICPA 2017 Trust Services Criteria with revised points of focus (2022), the AICPA SOC 2 guidance pages and Cloudflare D1 documentation.

Earlier revisions presented a vendor-specific operational runbook as if the numbers were TSC criteria: monthly vulnerability scans, 30-day critical and 90-day high remediation, annual third-party penetration testing, a SIEM collecting server, network, application and authentication logs, alerts for more than five failed logins in ten minutes, daily alert reviews, four-hour triage, one-hour P1 response, two-hour executive notification, five-business-day post-incident reviews, an annual incident-response plan review and annual disaster recovery testing. The TSC uses outcome criteria and points of focus such as periodic vulnerability scans and after significant changes, logging of unusual system activities, determining an appropriate response time frame, and periodic incident-recovery plan testing; it does not define those numeric thresholds or product categories. CC7.1 was also described only as vulnerability management, while its criterion text addresses detection and monitoring procedures for configuration changes that introduce new vulnerabilities and susceptibility to newly discovered vulnerabilities. The card now maps all five CC7 criteria, separates criteria from local response policy, and models event triage, incidents, actions, communications, reviews and vulnerability findings as auditable D1 records.

- **Criteria scope:** CC7.1 through CC7.5 are mapped to event ingestion, triage, incident transitions, actions, communications, reviews and vulnerability findings.
- **Criteria versus policy:** scan cadence, severity response targets, alert thresholds, communication deadlines, tooling and recovery-test frequency are local policy parameters chosen by the entity and documented in its system description.
- **Triage evidence:** events are immutable and each event has at most one triage record, either dismissed with a reason or escalated to an incident.
- **Incident lifecycle:** status transitions are guarded and require timestamps and actors; closure requires a recorded root cause and lessons learned and no open actions.

## Symptom / Use-case

A SOC 2 examination that includes security tests CC7.1 through CC7.5. Teams need to show that configuration and vulnerability changes are monitored, system anomalies are analyzed to determine whether they are security events, events are evaluated and escalated when needed, incidents follow a defined response program with recovery actions and communications, and post-incident root-cause and lessons-learned activities occur. They also need to retain signed, timestamped evidence for the auditor rather than relying on dashboards or verbal assertions.

## Context

The AICPA 2017 Trust Services Criteria (with revised points of focus 2022) define CC7 as system operations:

- **CC7.1:** to meet its objectives, the entity uses detection and monitoring procedures to identify changes to configurations that result in the introduction of new vulnerabilities and susceptibilities to newly discovered vulnerabilities.
- **CC7.2:** the entity monitors system components and the operation of those components for anomalies that are indicative of malicious acts, natural disasters and errors affecting the entity's ability to meet its objectives; anomalies are analyzed to determine whether they represent security events.
- **CC7.3:** the entity evaluates security events to determine whether they could or have resulted in a failure of the entity to meet its objectives (security incidents) and, if so, takes actions to prevent or address such failures.
- **CC7.4:** the entity responds to identified security incidents by executing a defined incident-response program to understand, contain, remediate and communicate security incidents, as appropriate.
- **CC7.5:** the entity identifies, develops and implements activities to recover from identified security incidents.

Points of focus are illustrative, not additional criteria. CC7.1 lists defined configuration standards, monitoring infrastructure and software for noncompliance, change-detection mechanisms, detection of unknown components, vulnerability scans on a periodic basis and after significant changes, and timely remediation. CC7.2 lists detection policies and tools, logging of unusual system activities, designed detection measures and filtering and summarizing anomalies. CC7.3 lists responding to incidents, communicating events to security management and analyzing impact; additional points of focus apply when confidentiality or privacy is in scope. CC7.4 lists assigned roles, containment, mitigation, resolution, restoration, communications, understanding the incident's nature and severity, remediation and periodic evaluation. CC7.5 lists restoring the affected environment, root cause determination, preventive and detective changes, lessons learned and periodic incident-recovery plan testing.

The TSC does not require a specific SIEM product, a particular log retention period, fixed scan or patch intervals, or fixed incident response deadlines. Those are selected by the entity as local policy and tested by the auditor against the entity's own described controls. CC7 overlaps with CC9.1 (risk mitigation for business disruptions) and A1.3 (availability recovery plan testing) when an incident affects availability; the card distinguishes incident response evidence from business continuity planning. Identity access controls in CC6 and change approvals in CC8 are separate criteria.

## 1. Monitoring and incident schema

Events are immutable raw records. A separate triage table holds exactly one evaluation decision per event: dismissed events retain a reason, while escalated events point to the incident created from that event. The unique key on the incident's triggering event makes repeated escalation attempts fail and roll back the whole batch.

```sql
-- migrations/0007_system_operations.sql
CREATE TABLE IF NOT EXISTS security_events (
  id            TEXT PRIMARY KEY,
  source        TEXT NOT NULL,
  event_type    TEXT NOT NULL,
  severity_hint TEXT NOT NULL CHECK (severity_hint IN ('LOW','MEDIUM','HIGH','CRITICAL')),
  occurred_at   INTEGER NOT NULL,
  received_at   INTEGER NOT NULL,
  actor_ref     TEXT,
  resource_ref  TEXT,
  raw_ref       TEXT NOT NULL
);

CREATE TRIGGER IF NOT EXISTS trg_security_events_no_update
BEFORE UPDATE ON security_events
BEGIN
  SELECT RAISE(ABORT, 'security_events is append-only');
END;

CREATE TRIGGER IF NOT EXISTS trg_security_events_no_delete
BEFORE DELETE ON security_events
BEGIN
  SELECT RAISE(ABORT, 'security_events is append-only');
END;

CREATE TABLE IF NOT EXISTS security_incidents (
  id                  TEXT PRIMARY KEY,
  triggering_event_id TEXT NOT NULL UNIQUE REFERENCES security_events(id),
  title               TEXT NOT NULL,
  severity            TEXT NOT NULL CHECK (severity IN ('SEV1','SEV2','SEV3')),
  status              TEXT NOT NULL CHECK (status IN ('OPEN','CONTAINED','RESOLVED','CLOSED')),
  opened_at           INTEGER NOT NULL,
  contained_at        INTEGER,
  contained_by        TEXT,
  resolved_at         INTEGER,
  resolved_by         TEXT,
  closed_at           INTEGER,
  closed_by           TEXT,
  incident_commander  TEXT NOT NULL,
  resolution_summary  TEXT,
  CHECK ((status = 'OPEN' AND contained_at IS NULL AND contained_by IS NULL AND resolved_at IS NULL AND resolved_by IS NULL AND closed_at IS NULL AND closed_by IS NULL)
      OR (status = 'CONTAINED' AND contained_at IS NOT NULL AND contained_by IS NOT NULL AND resolved_at IS NULL AND resolved_by IS NULL AND closed_at IS NULL AND closed_by IS NULL)
      OR (status = 'RESOLVED' AND contained_at IS NOT NULL AND contained_by IS NOT NULL AND resolved_at IS NOT NULL AND resolved_by IS NOT NULL AND closed_at IS NULL AND closed_by IS NULL AND resolution_summary IS NOT NULL)
      OR (status = 'CLOSED' AND contained_at IS NOT NULL AND contained_by IS NOT NULL AND resolved_at IS NOT NULL AND resolved_by IS NOT NULL AND closed_at IS NOT NULL AND closed_by IS NOT NULL AND resolution_summary IS NOT NULL)),
  CHECK (contained_at IS NULL OR contained_at >= opened_at),
  CHECK (resolved_at IS NULL OR resolved_at >= opened_at),
  CHECK (closed_at IS NULL OR closed_at >= opened_at)
);

CREATE TABLE IF NOT EXISTS security_event_triage (
  event_id    TEXT PRIMARY KEY REFERENCES security_events(id),
  decision    TEXT NOT NULL CHECK (decision IN ('ESCALATED','DISMISSED')),
  triaged_by  TEXT NOT NULL,
  triaged_at  INTEGER NOT NULL,
  triage_note TEXT NOT NULL CHECK (length(trim(triage_note)) > 0),
  incident_id TEXT REFERENCES security_incidents(id),
  CHECK ((decision = 'DISMISSED' AND incident_id IS NULL) OR (decision = 'ESCALATED' AND incident_id IS NOT NULL))
);

CREATE TRIGGER IF NOT EXISTS trg_event_triage_no_update
BEFORE UPDATE ON security_event_triage
BEGIN
  SELECT RAISE(ABORT, 'security_event_triage is append-only');
END;

CREATE TRIGGER IF NOT EXISTS trg_event_triage_no_delete
BEFORE DELETE ON security_event_triage
BEGIN
  SELECT RAISE(ABORT, 'security_event_triage is append-only');
END;

CREATE TABLE IF NOT EXISTS incident_actions (
  id              INTEGER PRIMARY KEY AUTOINCREMENT,
  incident_id     TEXT NOT NULL REFERENCES security_incidents(id),
  action_type     TEXT NOT NULL CHECK (action_type IN ('CONTAIN','ERADICATE','RECOVER','PREVENT_RECURRENCE')),
  description     TEXT NOT NULL CHECK (length(trim(description)) > 0),
  owner           TEXT NOT NULL,
  due_at          INTEGER,
  status          TEXT NOT NULL CHECK (status IN ('OPEN','DONE','CANCELLED')),
  completed_at    INTEGER,
  completion_note TEXT,
  CHECK ((status = 'DONE' AND completed_at IS NOT NULL) OR (status != 'DONE' AND completed_at IS NULL))
);

CREATE TABLE IF NOT EXISTS incident_communications (
  id          INTEGER PRIMARY KEY AUTOINCREMENT,
  incident_id TEXT NOT NULL REFERENCES security_incidents(id),
  audience    TEXT NOT NULL CHECK (audience IN ('INTERNAL','CUSTOMER','PARTNER','REGULATOR')),
  summary     TEXT NOT NULL CHECK (length(trim(summary)) > 0),
  sent_at     INTEGER NOT NULL,
  sent_by     TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS incident_reviews (
  incident_id     TEXT PRIMARY KEY REFERENCES security_incidents(id),
  reviewed_at     INTEGER NOT NULL,
  reviewer        TEXT NOT NULL,
  root_cause      TEXT NOT NULL CHECK (length(trim(root_cause)) > 0),
  lessons_learned TEXT NOT NULL CHECK (length(trim(lessons_learned)) > 0),
  follow_up_ref   TEXT
);

CREATE TABLE IF NOT EXISTS vulnerability_findings (
  id                    TEXT PRIMARY KEY,
  source                TEXT NOT NULL,
  component             TEXT NOT NULL,
  identifier            TEXT NOT NULL,
  severity              TEXT NOT NULL CHECK (severity IN ('CRITICAL','HIGH','MEDIUM','LOW')),
  discovered_at         INTEGER NOT NULL,
  due_at                INTEGER NOT NULL,
  status                TEXT NOT NULL CHECK (status IN ('OPEN','REMEDIATED','ACCEPTED','FALSE_POSITIVE')),
  resolved_at           INTEGER,
  resolved_by           TEXT,
  resolution_note       TEXT,
  acceptance_expires_at INTEGER,
  CHECK (due_at > discovered_at),
  CHECK ((status = 'OPEN' AND resolved_at IS NULL AND resolved_by IS NULL AND resolution_note IS NULL AND acceptance_expires_at IS NULL)
      OR (status = 'REMEDIATED' AND resolved_at IS NOT NULL AND resolved_by IS NOT NULL AND resolution_note IS NOT NULL AND acceptance_expires_at IS NULL)
      OR (status = 'FALSE_POSITIVE' AND resolved_at IS NOT NULL AND resolved_by IS NOT NULL AND resolution_note IS NOT NULL AND acceptance_expires_at IS NULL)
      OR (status = 'ACCEPTED' AND resolved_at IS NOT NULL AND resolved_by IS NOT NULL AND resolution_note IS NOT NULL AND acceptance_expires_at IS NOT NULL AND acceptance_expires_at > discovered_at))
);

CREATE UNIQUE INDEX IF NOT EXISTS idx_vulnerability_open_unique
  ON vulnerability_findings(source, component, identifier)
  WHERE status = 'OPEN';

CREATE INDEX IF NOT EXISTS idx_security_events_received ON security_events(received_at);
CREATE INDEX IF NOT EXISTS idx_incident_actions_incident ON incident_actions(incident_id, status);
CREATE INDEX IF NOT EXISTS idx_incident_comms_incident ON incident_communications(incident_id, sent_at);
CREATE INDEX IF NOT EXISTS idx_vulnerability_due ON vulnerability_findings(status, due_at);
```

The schema models a local incident workflow of `OPEN`, `CONTAINED`, `RESOLVED`, `CLOSED`, with timestamp and actor columns aligned by `CHECK` constraints. Local policy sets response-time targets and acceptance limits; the schema does not embed a universal 30-day or 90-day remediation rule.

## 2. Event triage, incident lifecycle and recovery helpers

The helpers always record who made a triage, transition or resolution decision and when. Escalation inserts the incident and the triage record in one D1 batch; if the event was already triaged, the triage primary key fails and the incident insert rolls back. Closure requires a review with root cause and lessons learned plus no open actions.

```typescript
export {};

type SeverityHint = 'LOW' | 'MEDIUM' | 'HIGH' | 'CRITICAL';
type IncidentSeverity = 'SEV1' | 'SEV2' | 'SEV3';
type IncidentStatus = 'OPEN' | 'CONTAINED' | 'RESOLVED' | 'CLOSED';
type ActionType = 'CONTAIN' | 'ERADICATE' | 'RECOVER' | 'PREVENT_RECURRENCE';
type FindingSeverity = 'CRITICAL' | 'HIGH' | 'MEDIUM' | 'LOW';
type FindingStatus = 'REMEDIATED' | 'ACCEPTED' | 'FALSE_POSITIVE';

const MAX_ACCEPTANCE_DAYS = 90;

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

export async function recordSecurityEvent(
  env: Env,
  input: {
    source: string;
    eventType: string;
    severityHint: SeverityHint;
    occurredAt: number;
    receivedAt?: number;
    actorRef?: string | null;
    resourceRef?: string | null;
    rawRef: string;
  },
): Promise<string> {
  const eventId = crypto.randomUUID();
  const receivedAt = input.receivedAt ?? epochSeconds();
  await env.DB.prepare(
    `INSERT INTO security_events
       (id, source, event_type, severity_hint, occurred_at, received_at, actor_ref, resource_ref, raw_ref)
     VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)`,
  ).bind(
    eventId,
    requireText(input.source, 'source'),
    requireText(input.eventType, 'eventType'),
    input.severityHint,
    input.occurredAt,
    receivedAt,
    input.actorRef ?? null,
    input.resourceRef ?? null,
    requireText(input.rawRef, 'rawRef'),
  ).run();
  return eventId;
}

export async function triageSecurityEvent(
  env: Env,
  input: {
    eventId: string;
    decision: 'DISMISSED' | 'ESCALATED';
    triagedBy: string;
    triageNote: string;
    incident?: {
      title: string;
      severity: IncidentSeverity;
      incidentCommander: string;
    };
    triagedAt?: number;
  },
): Promise<string | null> {
  const triagedBy = requireText(input.triagedBy, 'triagedBy');
  const triageNote = requireText(input.triageNote, 'triageNote');
  const triagedAt = input.triagedAt ?? epochSeconds();

  if (input.decision === 'DISMISSED') {
    await env.DB.prepare(
      `INSERT INTO security_event_triage (event_id, decision, triaged_by, triaged_at, triage_note)
       VALUES (?, 'DISMISSED', ?, ?, ?)`,
    ).bind(input.eventId, triagedBy, triagedAt, triageNote).run();
    return null;
  }

  if (!input.incident) {
    throw new Error('incident details are required for escalation');
  }
  const incidentId = crypto.randomUUID();
  const results = await env.DB.batch<{ id: string }>([
    env.DB.prepare(
      `INSERT INTO security_incidents
         (id, triggering_event_id, title, severity, status, opened_at, incident_commander)
       VALUES (?, ?, ?, ?, 'OPEN', ?, ?)`,
    ).bind(
      incidentId,
      input.eventId,
      requireText(input.incident.title, 'incident.title'),
      input.incident.severity,
      triagedAt,
      requireText(input.incident.incidentCommander, 'incident.incidentCommander'),
    ),
    env.DB.prepare(
      `INSERT INTO security_event_triage (event_id, decision, triaged_by, triaged_at, triage_note, incident_id)
       VALUES (?, 'ESCALATED', ?, ?, ?, ?)`,
    ).bind(input.eventId, triagedBy, triagedAt, triageNote, incidentId),
  ]);

  if (results[1].meta.changes !== 1) {
    throw new Error('event triage was not recorded');
  }
  return incidentId;
}

export async function addIncidentAction(
  env: Env,
  input: {
    incidentId: string;
    actionType: ActionType;
    description: string;
    owner: string;
    dueAt?: number | null;
  },
): Promise<number> {
  const result = await env.DB.prepare(
    `INSERT INTO incident_actions (incident_id, action_type, description, owner, due_at, status)
     VALUES (?, ?, ?, ?, ?, 'OPEN')
     RETURNING id`,
  ).bind(
    input.incidentId,
    input.actionType,
    requireText(input.description, 'description'),
    requireText(input.owner, 'owner'),
    input.dueAt ?? null,
  ).run<{ id: number }>();
  const id = result.results[0]?.id;
  if (id === undefined) {
    throw new Error('incident action was not recorded');
  }
  return id;
}

export async function completeIncidentAction(
  env: Env,
  input: { actionId: number; note: string; completedAt?: number },
): Promise<void> {
  const now = input.completedAt ?? epochSeconds();
  const result = await env.DB.prepare(
    `UPDATE incident_actions
     SET status = 'DONE', completed_at = ?, completion_note = ?
     WHERE id = ? AND status != 'DONE'
     RETURNING id`,
  ).bind(now, requireText(input.note, 'note'), input.actionId).run<{ id: number }>();
  if (result.meta.changes !== 1) {
    throw new Error('action not found or already done');
  }
}

export async function recordIncidentCommunication(
  env: Env,
  input: {
    incidentId: string;
    audience: 'INTERNAL' | 'CUSTOMER' | 'PARTNER' | 'REGULATOR';
    summary: string;
    sentBy: string;
    sentAt?: number;
  },
): Promise<void> {
  await env.DB.prepare(
    `INSERT INTO incident_communications (incident_id, audience, summary, sent_at, sent_by)
     VALUES (?, ?, ?, ?, ?)`,
  ).bind(
    input.incidentId,
    input.audience,
    requireText(input.summary, 'summary'),
    input.sentAt ?? epochSeconds(),
    requireText(input.sentBy, 'sentBy'),
  ).run();
}

export async function recordIncidentReview(
  env: Env,
  input: {
    incidentId: string;
    reviewer: string;
    rootCause: string;
    lessonsLearned: string;
    followUpRef?: string | null;
    reviewedAt?: number;
  },
): Promise<void> {
  await env.DB.prepare(
    `INSERT INTO incident_reviews
       (incident_id, reviewed_at, reviewer, root_cause, lessons_learned, follow_up_ref)
     VALUES (?, ?, ?, ?, ?, ?)`,
  ).bind(
    input.incidentId,
    input.reviewedAt ?? epochSeconds(),
    requireText(input.reviewer, 'reviewer'),
    requireText(input.rootCause, 'rootCause'),
    requireText(input.lessonsLearned, 'lessonsLearned'),
    input.followUpRef ?? null,
  ).run();
}

export async function transitionIncident(
  env: Env,
  input: {
    incidentId: string;
    nextStatus: 'CONTAINED' | 'RESOLVED' | 'CLOSED';
    actor: string;
    resolutionSummary?: string;
    at?: number;
  },
): Promise<void> {
  const actor = requireText(input.actor, 'actor');
  const now = input.at ?? epochSeconds();
  const incident = await env.DB.prepare(
    `SELECT id, status FROM security_incidents WHERE id = ?`,
  ).bind(input.incidentId).first<{ id: string; status: IncidentStatus }>();
  if (!incident) {
    throw new Error('incident not found');
  }

  if (input.nextStatus === 'CONTAINED') {
    if (incident.status !== 'OPEN') {
      throw new Error('only an open incident can be contained');
    }
    const result = await env.DB.prepare(
      `UPDATE security_incidents
       SET status = 'CONTAINED', contained_at = ?, contained_by = ?
       WHERE id = ? AND status = 'OPEN'
       RETURNING id`,
    ).bind(now, actor, incident.id).run<{ id: string }>();
    if (result.meta.changes !== 1) {
      throw new Error('incident changed concurrently');
    }
    return;
  }

  if (input.nextStatus === 'RESOLVED') {
    if (incident.status !== 'CONTAINED') {
      throw new Error('only a contained incident can be resolved');
    }
    const summary = requireText(input.resolutionSummary ?? '', 'resolutionSummary');
    const result = await env.DB.prepare(
      `UPDATE security_incidents
       SET status = 'RESOLVED', resolved_at = ?, resolved_by = ?, resolution_summary = ?
       WHERE id = ? AND status = 'CONTAINED'
       RETURNING id`,
    ).bind(now, actor, summary, incident.id).run<{ id: string }>();
    if (result.meta.changes !== 1) {
      throw new Error('incident changed concurrently');
    }
    return;
  }

  if (incident.status !== 'RESOLVED') {
    throw new Error('only a resolved incident can be closed');
  }

  const review = await env.DB.prepare(
    `SELECT incident_id FROM incident_reviews WHERE incident_id = ?`,
  ).bind(incident.id).first<{ incident_id: string }>();
  if (!review) {
    throw new Error('incident review is required before closure');
  }

  const openActions = await env.DB.prepare(
    `SELECT COUNT(*) AS open_actions FROM incident_actions WHERE incident_id = ? AND status = 'OPEN'`,
  ).bind(incident.id).first<{ open_actions: number }>();
  if (!openActions || Number(openActions.open_actions) > 0) {
    throw new Error('open incident actions must be completed or cancelled before closure');
  }

  const result = await env.DB.prepare(
    `UPDATE security_incidents
     SET status = 'CLOSED', closed_at = ?, closed_by = ?
     WHERE id = ? AND status = 'RESOLVED'
     RETURNING id`,
  ).bind(now, actor, incident.id).run<{ id: string }>();
  if (result.meta.changes !== 1) {
    throw new Error('incident changed concurrently');
  }
}

export async function recordVulnerabilityFinding(
  env: Env,
  input: {
    source: string;
    component: string;
    identifier: string;
    severity: FindingSeverity;
    discoveredAt: number;
    dueAt: number;
  },
): Promise<string> {
  if (input.dueAt <= input.discoveredAt) {
    throw new Error('dueAt must be later than discoveredAt');
  }
  const id = crypto.randomUUID();
  await env.DB.prepare(
    `INSERT INTO vulnerability_findings
       (id, source, component, identifier, severity, discovered_at, due_at, status)
     VALUES (?, ?, ?, ?, ?, ?, ?, 'OPEN')`,
  ).bind(
    id,
    requireText(input.source, 'source'),
    requireText(input.component, 'component'),
    requireText(input.identifier, 'identifier'),
    input.severity,
    input.discoveredAt,
    input.dueAt,
  ).run();
  return id;
}

export async function resolveVulnerabilityFinding(
  env: Env,
  input: {
    findingId: string;
    status: FindingStatus;
    resolvedBy: string;
    note: string;
    acceptanceExpiresAt?: number | null;
    resolvedAt?: number;
  },
): Promise<void> {
  const now = input.resolvedAt ?? epochSeconds();
  const acceptanceExpiresAt = input.status === 'ACCEPTED' ? (input.acceptanceExpiresAt ?? null) : null;

  if (input.status === 'ACCEPTED') {
    if (acceptanceExpiresAt === null || acceptanceExpiresAt <= now) {
      throw new Error('accepted finding requires a future acceptanceExpiresAt');
    }
    if (acceptanceExpiresAt > now + MAX_ACCEPTANCE_DAYS * 86400) {
      throw new Error(`acceptance cannot exceed ${MAX_ACCEPTANCE_DAYS} days`);
    }
  }

  const result = await env.DB.prepare(
    `UPDATE vulnerability_findings
     SET status = ?, resolved_at = ?, resolved_by = ?, resolution_note = ?, acceptance_expires_at = ?
     WHERE id = ? AND status = 'OPEN'
     RETURNING id`,
  ).bind(
    input.status,
    now,
    requireText(input.resolvedBy, 'resolvedBy'),
    requireText(input.note, 'note'),
    acceptanceExpiresAt,
    input.findingId,
  ).run<{ id: string }>();
  if (result.meta.changes !== 1) {
    throw new Error('finding not found or already resolved');
  }
}
```

The acceptance window of 90 days is a local policy constant in the example and should be aligned with the entity's documented risk acceptance process. `recordIncidentReview` inserts one review row per incident, so a duplicate review attempt fails instead of overwriting the original root-cause analysis; if an addendum is needed, record it as a follow-up action or a separate review record in a later schema revision.

## 3. Verification

```sql
SELECT e.id, e.source, e.event_type, e.severity_hint, e.received_at,
       CAST(strftime('%s','now') AS INTEGER) - e.received_at AS age_seconds
FROM security_events e
LEFT JOIN security_event_triage t ON t.event_id = e.id
WHERE t.event_id IS NULL
ORDER BY CASE e.severity_hint
           WHEN 'CRITICAL' THEN 1
           WHEN 'HIGH' THEN 2
           WHEN 'MEDIUM' THEN 3
           ELSE 4
         END,
         e.received_at;
```

```sql
SELECT i.id, i.title, i.severity, i.status, i.opened_at,
       COUNT(a.id) AS total_actions,
       SUM(CASE WHEN a.status = 'OPEN' THEN 1 ELSE 0 END) AS open_actions
FROM security_incidents i
LEFT JOIN incident_actions a ON a.incident_id = i.id
WHERE i.status != 'CLOSED'
GROUP BY i.id, i.title, i.severity, i.status, i.opened_at
ORDER BY i.opened_at;
```

```sql
SELECT i.id, i.status, i.resolved_at, i.closed_at
FROM security_incidents i
LEFT JOIN incident_reviews r ON r.incident_id = i.id
WHERE i.status IN ('RESOLVED','CLOSED')
  AND (r.incident_id IS NULL
    OR length(trim(r.root_cause)) = 0
    OR length(trim(r.lessons_learned)) = 0)
ORDER BY i.resolved_at;
```

```sql
SELECT a.id, a.incident_id, a.action_type, a.owner, a.due_at,
       CAST(strftime('%s','now') AS INTEGER) - a.due_at AS seconds_overdue
FROM incident_actions a
JOIN security_incidents i ON i.id = a.incident_id
WHERE a.status = 'OPEN'
  AND a.due_at IS NOT NULL
  AND a.due_at <= CAST(strftime('%s','now') AS INTEGER)
  AND i.status != 'CLOSED'
ORDER BY a.due_at;
```

```sql
SELECT v.id, v.component, v.identifier, v.severity, v.due_at,
       CAST(strftime('%s','now') AS INTEGER) - v.due_at AS seconds_overdue
FROM vulnerability_findings v
WHERE v.status = 'OPEN'
  AND v.due_at <= CAST(strftime('%s','now') AS INTEGER)
ORDER BY CASE v.severity
           WHEN 'CRITICAL' THEN 1
           WHEN 'HIGH' THEN 2
           WHEN 'MEDIUM' THEN 3
           ELSE 4
         END,
         v.due_at;
```

```sql
SELECT i.id, i.severity, i.status,
       (SELECT COUNT(*) FROM incident_actions a WHERE a.incident_id = i.id) AS actions,
       (SELECT COUNT(*) FROM incident_communications c WHERE c.incident_id = i.id) AS communications,
       (SELECT COUNT(*) FROM incident_reviews r WHERE r.incident_id = i.id) AS reviews,
       (SELECT COUNT(*) FROM security_event_triage t WHERE t.incident_id = i.id) AS triaged_events
FROM security_incidents i
ORDER BY i.opened_at DESC;
```

## Anti-patterns

- Collecting logs without analyzing anomalies or recording triage decisions; CC7.2 requires analysis to determine whether anomalies represent security events.
- Treating every alert as an incident and skipping the triage record; CC7.3 requires evaluating events and taking actions, and dismissed events should retain a documented reason.
- Copying arbitrary industry thresholds into a control description and claiming the TSC requires them; document thresholds as local policy and test them consistently.
- Closing an incident without root cause, lessons learned or resolution of open actions; CC7.4 and CC7.5 evidence depends on those records.
- Overwriting or deleting events and triage decisions after the fact; append-only evidence is what supports the auditor's test of operating effectiveness.
- Using an acceptance date that never expires for a high-severity vulnerability; risk acceptance is a time-bound local decision and should be tracked to expiry.

## Gotchas

- CC7.1 is about detection and monitoring procedures for configuration changes and newly discovered vulnerabilities, not just running a vulnerability scanner; include configuration standard monitoring and change detection in the control description.
- CC7.2 uses the phrase "anomalies are analyzed to determine whether they represent security events"; alert review evidence should show the analysis and conclusion.
- The AICPA TSC leaves response times, scan cadence, incident severity definitions and report timing to the entity; these local values belong in the incident-response policy and the system description.
- CC7.5 includes recovery from security incidents and periodic incident-recovery plan testing; A1.3 separately addresses testing recovery plan procedures for availability, and CC9.1 covers risk mitigation for business disruptions.
- A D1 `batch()` rolls back on a constraint failure, which is what makes an incident insert plus single-use triage insert atomic; if an event was already triaged, the primary-key conflict aborts both statements.
- `incident_reviews` has one row per incident in this schema; an attempted second review fails on the primary key instead of silently replacing the first.

## Related

- [SOC 2 compliance overview](soc2-compliance.md)
- [SOC 2 CC6 logical access controls](soc2-cc6-logical-access-controls.md)
- [SOC 2 CC8 change management](soc2-cc8-change-management.md)
- [SOC 2 continuous compliance](soc2-continuous-compliance.md)
- [Security incident response plan](security-incident-response-plan.md)
- [Business continuity plan](business-continuity-plan.md)

## Sources

- AICPA 2017 Trust Services Criteria (with revised points of focus 2022): https://www.aicpa-cima.com/resources/download/2017-trust-services-criteria-with-revised-points-of-focus-2022
- AICPA Trust Services Criteria resource page: https://www.aicpa-cima.com/resources/article/2017-trust-services-criteria-with-revised-points-of-focus-2022
- AICPA SOC 2 audit and assurance topic: https://www.aicpa-cima.com/topic/audit-assurance/audit-and-assurance-greater-than-soc-2/
- AICPA SOC suite of services: https://www.aicpa-cima.com/resources/landing/system-and-organization-controls-soc-suite-of-services
- Cloudflare D1 SQL statements: https://developers.cloudflare.com/d1/sql-api/sql-statements/
- Cloudflare D1 platform limits: https://developers.cloudflare.com/d1/platform/limits/
