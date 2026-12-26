---
title: "CISA Federal Government Cybersecurity Incident Response Playbook"
owner: "Documentation Maintainer"
status: "approved"
classification: "public"
last-reviewed: "2026-09-01"
review-cycle: "90 days"
next-review: "2026-11-30"
---

# CISA Federal Government Cybersecurity Incident Response Playbook

## Status correction

Corrected on 2026-12-26 against CISA's Federal Government Cybersecurity Incident and Vulnerability Response Playbooks resource page and PDF (publication November 2021), the CISA release announcement, NIST SP 800-61 Rev. 2 and NIST SP 800-184.

Earlier revisions cited `https://www.cisa.gov/news-events/news/federal-government-cybersecurity-incident-and-vulnerability-response-playbooks` as the primary source; that URL returns a CISA Page Not Found response. The playbooks are published on the CISA resource page under the file `Federal_Government_Cybersecurity_Incident_and_Vulnerability_Response_Playbooks_508C.pdf`, released November 16, 2021, and developed under Section 6 of Executive Order 14028. The old card collapsed the phase structure into four headings and gave general advice about federal reporting without stating that the Incident Response Playbook applies to FCEB incidents involving confirmed malicious cyber activity for which a major incident has been declared or not yet reasonably ruled out, that the playbook starts with declaration and coordination with CISA and agency network defenders, or that the separate phased activities are Preparation; Detection and Analysis; Containment; Eradication and Recovery; and Post-Incident Activities. The card now replaces the narrative workflow with incident case, append-only timeline and evidence, notification, containment action and lesson records, with a closure guard, TypeScript helpers and six Verification SQL queries.

- **Correct source and scope:** the November 2021 CISA PDF presents two playbooks for Federal Civilian Executive Branch (FCEB) information systems: an Incident Response Playbook and a Vulnerability Response Playbook. CISA released them on November 16, 2021 under Executive Order 14028 Section 6. The playbooks apply to FCEB agencies, information systems used or operated by an agency, a contractor of an agency, or another organization on behalf of an agency; CISA notes future iterations may be useful for organizations outside FCEB to standardize practices, but non-FCEB adoption and reporting duties are local or contractual.
- **Correct phases and triggers:** the incident response process starts with declaration (identifying the incident and communicating with CISA and agency network defenders, not only formal major incident declaration). Phases follow NIST SP 800-61 Rev. 2: Preparation; Detection and Analysis; Containment; Eradication and Recovery; Post-Incident Activities (document the incident, inform leadership, harden the environment and apply lessons learned).
- **Evidence and timeline:** timeline events and evidence artifacts are append-only; evidence records SHA-256 digests, byte sizes, source asset, collector/custodian and collection time. Timeline events carry occurred, recorded, phase and event kind.
- **Local closure policy:** the schema blocks closing a case while containment actions are planned or in progress, a notification decision is pending or deferred, a lesson is open or in progress, no lesson is recorded, or a major incident has no preserved evidence. These are local record rules consistent with the playbook's post-incident and evidence activities.
- **Code and evidence:** replaced the general workflow text with `incident_cases`, `incident_timeline`, `incident_evidence`, `incident_notifications`, `incident_containment_actions` and `incident_lessons`, TypeScript helpers and six Verification SQL queries.

## Symptom / Use-case

An organization adapts CISA's Federal Government Cybersecurity Incident Response Playbook and wants an auditable incident record rather than a shared document of notes. During a real incident the team cannot tell whether containment actions are still open, which notifications were required and decided, whether evidence was preserved with a verifiable digest, or whether a post-incident review was completed before leadership wants to close the case. They need an incident register that:

- Records the case, declaration time, incident lead, major-incident flag and lifecycle status.
- Appends timeline events by phase and event kind without rewriting history.
- Records preserved evidence with source asset, custodian, collection time, byte size and lowercase SHA-256 digest.
- Tracks notification decisions (sent, pending, not required, deferred) with requirement source and rationale.
- Tracks short-term and long-term containment actions with approver, owner and completion state.
- Records lessons learned with owners, due dates and closure state.
- Blocks closure while containment or notification actions are unresolved, lessons are open or missing, or a major incident has no evidence.
- Provides verification queries for phase coverage, pending notifications, open containment, evidence integrity, active cases and closure blockers.

## Context

CISA states that Section 6 of Executive Order 14028 directed DHS, via CISA, to develop a standard set of operational procedures (playbook) for planning and conducting cybersecurity vulnerability and incident response activity for FCEB information systems. The November 2021 document presents two playbooks: one for incident response and one for vulnerability response. They provide FCEB agencies with a standard set of procedures to identify, coordinate, remediate, recover and track successful mitigations from incidents and vulnerabilities affecting FCEB systems, data and networks. CISA notes that future iterations may be useful to organizations outside FCEB to standardize incident response practices.

The Incident Response Playbook applies to incidents involving confirmed malicious cyber activity for which a major incident has been declared or not yet been reasonably ruled out. The incident response process starts with declaration of the incident, described as identifying the incident and communicating it to CISA and agency network defenders rather than only a formal major incident declaration. The playbook organizes phases following NIST SP 800-61 Rev. 2:

- **Preparation:** document policies and procedures, designate a coordination lead (incident manager), instrument the environment to detect suspicious and malicious activity, establish staffing plans, train response personnel, exercise recovery capabilities, educate users, leverage threat intelligence and establish baselines and out-of-band communications.
- **Detection and Analysis:** detect and analyze potential incidents, investigate indicators, determine scope and correlate related incidents.
- **Containment:** prevent further damage and reduce immediate impact by removing adversary access, isolating impacted systems and network segments, preserving forensic evidence, updating firewall filtering, blocking unauthorized access and changing compromised credentials as appropriate, while coordinating with CISA for major incidents.
- **Eradication and Recovery:** eliminate incident artifacts and the vulnerabilities or conditions exploited, restore systems to normal operations, confirm remediation success, reconnect systems, tighten perimeter controls and monitor operations for abnormal behavior.
- **Post-Incident Activities:** document the incident, inform agency leadership, adjust sensors, alerts and logging, perform a hotwash lessons-learned analysis, finalize required reports and track corrective actions.
- **Coordination:** a dedicated section describes coordinating with CISA and agency network defenders across the response.

The playbook includes incident response and preparation checklists in its appendices and defines terms such as FCEB agencies, FCEB information systems, major incident, binding operational directive and emergency directive. The playbook's federal notification channels, categories and deadlines come from federal law, OMB guidance, CISA directives and agency policy; an organization outside FCEB cannot rely on the playbook as a legal obligation and must document its own applicable duties.

This card models the operational record: a case declared with a lead and major-incident flag; append-only timeline events tagged by phase and event kind; append-only evidence artifacts with SHA-256 digests and custodians; notification records with the requirement source, decision and rationale; containment actions with approver, owner and completion; and lessons-learned actions with owner, due date and closure. The closure trigger enforces the local rule that a case cannot close while containment actions are open, notifications are pending or deferred, lessons are open or missing, or a major incident lacks preserved evidence. The schema does not encode federal deadlines or categories; use local policy fields to represent applicable notification requirements.

## 1. Schema — Incident Cases, Timeline, Evidence, Notifications, Containment and Lessons

```sql
-- migrations/0019_cisa_incident_response.sql
CREATE TABLE IF NOT EXISTS incident_cases (
  id             TEXT PRIMARY KEY,
  case_ref       TEXT NOT NULL UNIQUE CHECK (length(trim(case_ref)) > 0),
  title          TEXT NOT NULL CHECK (length(trim(title)) > 0),
  declared_at    INTEGER NOT NULL,
  declared_by    TEXT NOT NULL CHECK (length(trim(declared_by)) > 0),
  incident_lead  TEXT NOT NULL CHECK (length(trim(incident_lead)) > 0),
  major_incident INTEGER NOT NULL CHECK (major_incident IN (0,1)),
  status         TEXT NOT NULL CHECK (
    status IN ('OPEN','CONTAINMENT','ERADICATION_RECOVERY','POST_INCIDENT','CLOSED')
  ),
  closed_at      INTEGER,
  CHECK (
    (status = 'CLOSED' AND closed_at IS NOT NULL AND closed_at >= declared_at)
    OR (status != 'CLOSED' AND closed_at IS NULL)
  )
);

CREATE TABLE IF NOT EXISTS incident_timeline (
  id          INTEGER PRIMARY KEY AUTOINCREMENT,
  case_id     TEXT NOT NULL REFERENCES incident_cases(id),
  occurred_at INTEGER NOT NULL,
  recorded_at INTEGER NOT NULL,
  phase       TEXT NOT NULL CHECK (
    phase IN (
      'PREPARATION','DETECTION_ANALYSIS','CONTAINMENT',
      'ERADICATION_RECOVERY','POST_INCIDENT','COORDINATION'
    )
  ),
  event_kind  TEXT NOT NULL CHECK (
    event_kind IN (
      'DECLARATION','DETECTION','ANALYSIS','SCOPE_UPDATE','CONTAINMENT',
      'ERADICATION','RECOVERY','NOTIFICATION','EVIDENCE_PRESERVED',
      'POST_INCIDENT','OTHER'
    )
  ),
  actor       TEXT NOT NULL CHECK (length(trim(actor)) > 0),
  summary     TEXT NOT NULL CHECK (length(trim(summary)) > 0),
  CHECK (recorded_at >= occurred_at)
);

CREATE TABLE IF NOT EXISTS incident_evidence (
  id           TEXT PRIMARY KEY,
  case_id      TEXT NOT NULL REFERENCES incident_cases(id),
  evidence_ref TEXT NOT NULL CHECK (length(trim(evidence_ref)) > 0),
  description  TEXT NOT NULL CHECK (length(trim(description)) > 0),
  source_asset TEXT NOT NULL CHECK (length(trim(source_asset)) > 0),
  collected_at INTEGER NOT NULL,
  custodian    TEXT NOT NULL CHECK (length(trim(custodian)) > 0),
  byte_size    INTEGER NOT NULL CHECK (byte_size >= 0),
  sha256       TEXT NOT NULL CHECK (
    length(sha256) = 64 AND sha256 NOT GLOB '*[^0-9a-f]*'
  ),
  UNIQUE (case_id, evidence_ref, sha256)
);

CREATE TABLE IF NOT EXISTS incident_notifications (
  id                 TEXT PRIMARY KEY,
  case_id            TEXT NOT NULL REFERENCES incident_cases(id),
  recipient          TEXT NOT NULL CHECK (length(trim(recipient)) > 0),
  requirement_source TEXT NOT NULL CHECK (length(trim(requirement_source)) > 0),
  decision           TEXT NOT NULL CHECK (
    decision IN ('SENT','PENDING','NOT_REQUIRED','DEFERRED')
  ),
  decided_at         INTEGER,
  sent_at            INTEGER,
  rationale          TEXT NOT NULL CHECK (length(trim(rationale)) > 0),
  CHECK (
    (decision = 'SENT' AND decided_at IS NOT NULL AND sent_at IS NOT NULL
      AND sent_at >= decided_at)
    OR (decision != 'SENT' AND sent_at IS NULL)
  )
);

CREATE TABLE IF NOT EXISTS incident_containment_actions (
  id           TEXT PRIMARY KEY,
  case_id      TEXT NOT NULL REFERENCES incident_cases(id),
  strategy     TEXT NOT NULL CHECK (strategy IN ('SHORT_TERM','LONG_TERM')),
  description  TEXT NOT NULL CHECK (length(trim(description)) > 0),
  approved_by  TEXT NOT NULL CHECK (length(trim(approved_by)) > 0),
  owner        TEXT NOT NULL CHECK (length(trim(owner)) > 0),
  planned_at   INTEGER NOT NULL,
  status       TEXT NOT NULL CHECK (
    status IN ('PLANNED','IN_PROGRESS','COMPLETED','ABORTED')
  ),
  completed_at INTEGER,
  CHECK (
    (status IN ('COMPLETED','ABORTED') AND completed_at IS NOT NULL
      AND completed_at >= planned_at)
    OR (status IN ('PLANNED','IN_PROGRESS') AND completed_at IS NULL)
  )
);

CREATE TABLE IF NOT EXISTS incident_lessons (
  id          TEXT PRIMARY KEY,
  case_id     TEXT NOT NULL REFERENCES incident_cases(id),
  recorded_at INTEGER NOT NULL,
  finding     TEXT NOT NULL CHECK (length(trim(finding)) > 0),
  owner       TEXT NOT NULL CHECK (length(trim(owner)) > 0),
  due_on      INTEGER,
  status      TEXT NOT NULL CHECK (status IN ('OPEN','IN_PROGRESS','DONE','ACCEPTED')),
  closed_at   INTEGER,
  CHECK (due_on IS NULL OR due_on >= recorded_at),
  CHECK (
    (status IN ('DONE','ACCEPTED') AND closed_at IS NOT NULL AND closed_at >= recorded_at)
    OR (status IN ('OPEN','IN_PROGRESS') AND closed_at IS NULL)
  )
);

CREATE TRIGGER IF NOT EXISTS trg_incident_timeline_no_update
BEFORE UPDATE ON incident_timeline
BEGIN
  SELECT RAISE(ABORT, 'incident_timeline is append-only');
END;

CREATE TRIGGER IF NOT EXISTS trg_incident_timeline_no_delete
BEFORE DELETE ON incident_timeline
BEGIN
  SELECT RAISE(ABORT, 'incident_timeline is append-only');
END;

CREATE TRIGGER IF NOT EXISTS trg_incident_evidence_no_update
BEFORE UPDATE ON incident_evidence
BEGIN
  SELECT RAISE(ABORT, 'incident_evidence is append-only');
END;

CREATE TRIGGER IF NOT EXISTS trg_incident_evidence_no_delete
BEFORE DELETE ON incident_evidence
BEGIN
  SELECT RAISE(ABORT, 'incident_evidence is append-only');
END;

CREATE TRIGGER IF NOT EXISTS trg_incident_case_close_guard
BEFORE UPDATE OF status ON incident_cases
WHEN NEW.status = 'CLOSED'
BEGIN
  SELECT CASE
    WHEN EXISTS (
      SELECT 1 FROM incident_containment_actions a
      WHERE a.case_id = NEW.id AND a.status IN ('PLANNED','IN_PROGRESS')
    )
    THEN RAISE(ABORT, 'cannot close incident with planned or in-progress containment actions')
    WHEN EXISTS (
      SELECT 1 FROM incident_notifications n
      WHERE n.case_id = NEW.id AND n.decision IN ('PENDING','DEFERRED')
    )
    THEN RAISE(ABORT, 'cannot close incident with pending or deferred notification decisions')
    WHEN NOT EXISTS (
      SELECT 1 FROM incident_lessons l WHERE l.case_id = NEW.id
    )
    THEN RAISE(ABORT, 'cannot close incident without a recorded lesson')
    WHEN EXISTS (
      SELECT 1 FROM incident_lessons l
      WHERE l.case_id = NEW.id AND l.status IN ('OPEN','IN_PROGRESS')
    )
    THEN RAISE(ABORT, 'cannot close incident with open lessons')
    WHEN NEW.major_incident = 1 AND NOT EXISTS (
      SELECT 1 FROM incident_evidence e WHERE e.case_id = NEW.id
    )
    THEN RAISE(ABORT, 'closing a major incident requires preserved evidence')
  END;
END;

CREATE TRIGGER IF NOT EXISTS trg_incident_case_closed_immutable
BEFORE UPDATE ON incident_cases
WHEN OLD.status = 'CLOSED'
BEGIN
  SELECT RAISE(ABORT, 'closed incident case is immutable');
END;

CREATE TRIGGER IF NOT EXISTS trg_incident_case_no_delete
BEFORE DELETE ON incident_cases
BEGIN
  SELECT RAISE(ABORT, 'incident cases are not deleted');
END;

CREATE INDEX IF NOT EXISTS idx_incident_timeline_case
  ON incident_timeline(case_id, occurred_at);
CREATE INDEX IF NOT EXISTS idx_incident_evidence_case
  ON incident_evidence(case_id, collected_at);
CREATE INDEX IF NOT EXISTS idx_incident_notifications_case
  ON incident_notifications(case_id, decision);
CREATE INDEX IF NOT EXISTS idx_incident_containment_case
  ON incident_containment_actions(case_id, status);
CREATE INDEX IF NOT EXISTS idx_incident_lessons_case
  ON incident_lessons(case_id, status, due_on);
```

Cases carry a unique reference, declared time, declarer, incident lead, major-incident flag, status and optional closure timestamp. Timeline and evidence rows are append-only; timeline events record both occurred and recorded timestamps with a phase and event kind; evidence records a lowercase 64-character SHA-256 digest, byte size, source asset, collection time and custodian. Notification decisions require a requirement source and rationale; a `SENT` decision requires both decided and sent timestamps with `sent_at >= decided_at`. Containment actions and lessons require closure timestamps for terminal states. Closing a case requires no planned or in-progress containment actions, no pending or deferred notifications, at least one lesson, no open or in-progress lessons and, for a major incident, at least one evidence artifact.

## 2. TypeScript — Case, Timeline, Evidence, Notification, Containment and Lesson Helpers

```typescript
export {};

type IncidentStatus = 'OPEN' | 'CONTAINMENT' | 'ERADICATION_RECOVERY' | 'POST_INCIDENT' | 'CLOSED';
type TimelinePhase =
  | 'PREPARATION'
  | 'DETECTION_ANALYSIS'
  | 'CONTAINMENT'
  | 'ERADICATION_RECOVERY'
  | 'POST_INCIDENT'
  | 'COORDINATION';
type EventKind =
  | 'DECLARATION'
  | 'DETECTION'
  | 'ANALYSIS'
  | 'SCOPE_UPDATE'
  | 'CONTAINMENT'
  | 'ERADICATION'
  | 'RECOVERY'
  | 'NOTIFICATION'
  | 'EVIDENCE_PRESERVED'
  | 'POST_INCIDENT'
  | 'OTHER';
type NotificationDecision = 'SENT' | 'PENDING' | 'NOT_REQUIRED' | 'DEFERRED';

interface DbResult<T> {
  results: T[];
  success: boolean;
  meta: { changes: number };
}

interface PreparedStatement {
  bind(...values: unknown[]): PreparedStatement;
  first<T = Record<string, unknown>(): Promise<T | null>;
  all<T = Record<string, unknown>(): Promise<{ results: T[] }>;
  run<T = Record<string, unknown>(): Promise<DbResult<T>>;
}

interface Database {
  prepare(sql: string): PreparedStatement;
  batch<T = Record<string, unknown>>(statements: PreparedStatement[]): Promise<DbResult<T>[]>;
}

interface Env {
  DB: Database;
}

const INCIDENT_TRANSITIONS: Record<IncidentStatus, readonly IncidentStatus[]> = {
  OPEN: ['CONTAINMENT', 'POST_INCIDENT', 'CLOSED'],
  CONTAINMENT: ['ERADICATION_RECOVERY', 'POST_INCIDENT'],
  ERADICATION_RECOVERY: ['POST_INCIDENT'],
  POST_INCIDENT: ['CLOSED'],
  CLOSED: [],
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

export async function declareIncidentCase(
  env: Env,
  input: {
    caseRef: string;
    title: string;
    declaredBy: string;
    incidentLead: string;
    majorIncident: boolean;
    declaredAt?: number;
  },
): Promise<string> {
  const id = crypto.randomUUID();
  await env.DB.prepare(
    `INSERT INTO incident_cases
       (id, case_ref, title, declared_at, declared_by, incident_lead,
        major_incident, status)
     VALUES (?, ?, ?, ?, ?, ?, ?, 'OPEN')`,
  ).bind(
    id,
    requireText(input.caseRef, 'caseRef'),
    requireText(input.title, 'title'),
    input.declaredAt ?? epochSeconds(),
    requireText(input.declaredBy, 'declaredBy'),
    requireText(input.incidentLead, 'incidentLead'),
    input.majorIncident ? 1 : 0,
  ).run();
  return id;
}

export async function setIncidentStatus(
  env: Env,
  input: { caseId: string; status: IncidentStatus; closedAt?: number },
): Promise<void> {
  const row = await env.DB.prepare(
    `SELECT id, status FROM incident_cases WHERE id = ?`,
  ).bind(input.caseId).first<{ id: string; status: IncidentStatus }>();
  if (!row) {
    throw new Error('incident case not found');
  }
  if (!INCIDENT_TRANSITIONS[row.status].includes(input.status)) {
    throw new Error(`transition ${row.status} to ${input.status} is not allowed`);
  }
  if (input.status === 'CLOSED') {
    const closedAt = input.closedAt ?? epochSeconds();
    const result = await env.DB.prepare(
      `UPDATE incident_cases SET status = 'CLOSED', closed_at = ?
       WHERE id = ? AND status = ? RETURNING id`,
    ).bind(closedAt, row.id, row.status).run<{ id: string }>();
    if (result.meta.changes !== 1) {
      throw new Error('incident case closure failed');
    }
    return;
  }
  const result = await env.DB.prepare(
    `UPDATE incident_cases SET status = ?
     WHERE id = ? AND status = ? RETURNING id`,
  ).bind(input.status, row.id, row.status).run<{ id: string }>();
  if (result.meta.changes !== 1) {
    throw new Error('incident status transition failed');
  }
}

export async function addIncidentTimelineEvent(
  env: Env,
  input: {
    caseId: string;
    occurredAt: number;
    recordedAt?: number;
    phase: TimelinePhase;
    eventKind: EventKind;
    actor: string;
    summary: string;
  },
): Promise<number> {
  const recordedAt = input.recordedAt ?? epochSeconds();
  if (recordedAt < input.occurredAt) {
    throw new Error('recordedAt must not be earlier than occurredAt');
  }
  const result = await env.DB.prepare(
    `INSERT INTO incident_timeline
       (case_id, occurred_at, recorded_at, phase, event_kind, actor, summary)
     VALUES (?, ?, ?, ?, ?, ?, ?)
     RETURNING id`,
  ).bind(
    input.caseId,
    input.occurredAt,
    recordedAt,
    input.phase,
    input.eventKind,
    requireText(input.actor, 'actor'),
    requireText(input.summary, 'summary'),
  ).run<{ id: number }>();
  const id = result.results[0]?.id;
  if (id === undefined) {
    throw new Error('timeline event was not recorded');
  }
  return id;
}

export async function recordIncidentEvidence(
  env: Env,
  input: {
    caseId: string;
    evidenceRef: string;
    description: string;
    sourceAsset: string;
    content: string;
    custodian: string;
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
    `INSERT INTO incident_evidence
       (id, case_id, evidence_ref, description, source_asset, collected_at,
        custodian, byte_size, sha256)
     VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)`,
  ).bind(
    evidenceId,
    input.caseId,
    requireText(input.evidenceRef, 'evidenceRef'),
    requireText(input.description, 'description'),
    requireText(input.sourceAsset, 'sourceAsset'),
    input.collectedAt ?? epochSeconds(),
    requireText(input.custodian, 'custodian'),
    bytes.length,
    digest,
  ).run();
  return { evidenceId, sha256: digest, byteSize: bytes.length };
}

export async function recordIncidentNotification(
  env: Env,
  input: {
    caseId: string;
    recipient: string;
    requirementSource: string;
    decision: NotificationDecision;
    rationale: string;
    decidedAt?: number | null;
    sentAt?: number | null;
  },
): Promise<string> {
  const decidedAt = input.decidedAt ?? (input.decision === 'SENT' ? epochSeconds() : null);
  const sentAt = input.decision === 'SENT' ? input.sentAt ?? decidedAt : null;
  if (input.decision === 'SENT' && (decidedAt === null || sentAt === null || sentAt < decidedAt)) {
    throw new Error('SENT notification requires sentAt on or after decidedAt');
  }
  const id = crypto.randomUUID();
  await env.DB.prepare(
    `INSERT INTO incident_notifications
       (id, case_id, recipient, requirement_source, decision,
        decided_at, sent_at, rationale)
     VALUES (?, ?, ?, ?, ?, ?, ?, ?)`,
  ).bind(
    id,
    input.caseId,
    requireText(input.recipient, 'recipient'),
    requireText(input.requirementSource, 'requirementSource'),
    input.decision,
    decidedAt,
    sentAt,
    requireText(input.rationale, 'rationale'),
  ).run();
  return id;
}

export async function planContainmentAction(
  env: Env,
  input: {
    caseId: string;
    strategy: 'SHORT_TERM' | 'LONG_TERM';
    description: string;
    approvedBy: string;
    owner: string;
    plannedAt?: number;
  },
): Promise<string> {
  const id = crypto.randomUUID();
  await env.DB.prepare(
    `INSERT INTO incident_containment_actions
       (id, case_id, strategy, description, approved_by, owner, planned_at, status)
     VALUES (?, ?, ?, ?, ?, ?, ?, 'PLANNED')`,
  ).bind(
    id,
    input.caseId,
    input.strategy,
    requireText(input.description, 'description'),
    requireText(input.approvedBy, 'approvedBy'),
    requireText(input.owner, 'owner'),
    input.plannedAt ?? epochSeconds(),
  ).run();
  return id;
}

export async function completeContainmentAction(
  env: Env,
  input: { actionId: string; status: 'COMPLETED' | 'ABORTED'; completedAt?: number },
): Promise<void> {
  const completedAt = input.completedAt ?? epochSeconds();
  const result = await env.DB.prepare(
    `UPDATE incident_containment_actions
     SET status = ?, completed_at = ?
     WHERE id = ? AND status IN ('PLANNED','IN_PROGRESS')
     RETURNING id`,
  ).bind(input.status, completedAt, input.actionId).run<{ id: string }>();
  if (result.meta.changes !== 1) {
    throw new Error('containment action not found or already terminal');
  }
}

export async function recordIncidentLesson(
  env: Env,
  input: {
    caseId: string;
    finding: string;
    owner: string;
    dueOn?: number | null;
    recordedAt?: number;
  },
): Promise<string> {
  const recordedAt = input.recordedAt ?? epochSeconds();
  if (input.dueOn !== undefined && input.dueOn !== null && input.dueOn < recordedAt) {
    throw new Error('dueOn must not be earlier than recordedAt');
  }
  const id = crypto.randomUUID();
  await env.DB.prepare(
    `INSERT INTO incident_lessons
       (id, case_id, recorded_at, finding, owner, due_on, status)
     VALUES (?, ?, ?, ?, ?, ?, 'OPEN')`,
  ).bind(
    id,
    input.caseId,
    recordedAt,
    requireText(input.finding, 'finding'),
    requireText(input.owner, 'owner'),
    input.dueOn ?? null,
  ).run();
  return id;
}

export async function closeIncidentLesson(
  env: Env,
  input: { lessonId: string; status: 'DONE' | 'ACCEPTED'; closedAt?: number },
): Promise<void> {
  const closedAt = input.closedAt ?? epochSeconds();
  const result = await env.DB.prepare(
    `UPDATE incident_lessons
     SET status = ?, closed_at = ?
     WHERE id = ? AND status IN ('OPEN','IN_PROGRESS') AND closed_at IS NULL
     RETURNING id`,
  ).bind(input.status, closedAt, input.lessonId).run<{ id: string }>();
  if (result.meta.changes !== 1) {
    throw new Error('lesson not found or already closed');
  }
}
```

The helpers enforce allowed lifecycle transitions for incident cases, timestamp ordering for timeline events, evidence hashing with SHA-256 and byte size, notification consistency, and closure timestamps for containment actions and lessons. `setIncidentStatus` relies on the schema trigger when moving to `CLOSED`; the trigger rejects closure with open containment actions, pending or deferred notifications, missing or open lessons, or a major incident without preserved evidence. Timeline and evidence rows are append-only; closed cases are immutable.

## 3. Verification

```sql
SELECT c.id, c.case_ref, c.title, c.major_incident, c.status, c.declared_at,
       c.incident_lead, c.closed_at,
       (SELECT COUNT(*) FROM incident_timeline t WHERE t.case_id = c.id) AS timeline_events,
       (SELECT COUNT(*) FROM incident_evidence e WHERE e.case_id = c.id) AS evidence_items
FROM incident_cases c
ORDER BY c.declared_at DESC, c.id;
```

```sql
SELECT c.id, c.case_ref, c.status,
       SUM(CASE WHEN t.phase = 'DETECTION_ANALYSIS' THEN 1 ELSE 0 END) AS detection_events,
       SUM(CASE WHEN t.phase = 'CONTAINMENT' THEN 1 ELSE 0 END) AS containment_events,
       SUM(CASE WHEN t.phase = 'ERADICATION_RECOVERY' THEN 1 ELSE 0 END) AS eradication_recovery_events,
       SUM(CASE WHEN t.phase = 'POST_INCIDENT' THEN 1 ELSE 0 END) AS post_incident_events
FROM incident_cases c
LEFT JOIN incident_timeline t ON t.case_id = c.id
WHERE c.status != 'CLOSED'
GROUP BY c.id, c.case_ref, c.status
ORDER BY c.declared_at, c.id;
```

```sql
SELECT n.id, n.case_id, c.case_ref, n.recipient, n.requirement_source,
       n.decision, n.decided_at, n.sent_at, n.rationale
FROM incident_notifications n
JOIN incident_cases c ON c.id = n.case_id
WHERE n.decision IN ('PENDING','DEFERRED')
ORDER BY n.case_id, n.id;
```

```sql
SELECT a.id, a.case_id, c.case_ref, a.strategy, a.owner, a.approved_by,
       a.planned_at, a.status
FROM incident_containment_actions a
JOIN incident_cases c ON c.id = a.case_id
WHERE a.status IN ('PLANNED','IN_PROGRESS')
ORDER BY a.planned_at, a.id;
```

```sql
SELECT e.id, e.case_id, c.case_ref, e.evidence_ref, e.source_asset,
       e.byte_size, e.collected_at, e.custodian, e.sha256,
       CASE
         WHEN length(e.sha256) != 64 OR e.sha256 GLOB '*[^0-9a-f]*' THEN 'BAD_DIGEST'
         WHEN e.byte_size < 0 THEN 'BAD_SIZE'
         ELSE 'OK'
       END AS evidence_check
FROM incident_evidence e
JOIN incident_cases c ON c.id = e.case_id
WHERE length(e.sha256) != 64
   OR e.sha256 GLOB '*[^0-9a-f]*'
   OR e.byte_size < 0
ORDER BY e.collected_at, e.id;
```

```sql
SELECT c.id, c.case_ref, c.status, c.major_incident, c.closed_at,
       (SELECT COUNT(*) FROM incident_lessons l WHERE l.case_id = c.id) AS lessons,
       (SELECT COUNT(*) FROM incident_lessons l
        WHERE l.case_id = c.id AND l.status IN ('OPEN','IN_PROGRESS')) AS open_lessons,
       (SELECT COUNT(*) FROM incident_containment_actions a
        WHERE a.case_id = c.id AND a.status IN ('PLANNED','IN_PROGRESS')) AS open_containment,
       (SELECT COUNT(*) FROM incident_evidence e WHERE e.case_id = c.id) AS evidence_items
FROM incident_cases c
WHERE c.status = 'CLOSED'
  AND (
    NOT EXISTS (SELECT 1 FROM incident_lessons l WHERE l.case_id = c.id)
    OR EXISTS (SELECT 1 FROM incident_lessons l
               WHERE l.case_id = c.id AND l.status IN ('OPEN','IN_PROGRESS'))
    OR EXISTS (SELECT 1 FROM incident_containment_actions a
               WHERE a.case_id = c.id AND a.status IN ('PLANNED','IN_PROGRESS'))
    OR (c.major_incident = 1
        AND NOT EXISTS (SELECT 1 FROM incident_evidence e WHERE e.case_id = c.id))
  )
ORDER BY c.closed_at, c.id;
```

## Anti-patterns

- Citing the dead CISA news URL `federal-government-cybersecurity-incident-and-vulnerability-response-playbooks`. Use the CISA resource page and the November 2021 PDF `Federal_Government_Cybersecurity_Incident_and_Vulnerability_Response_Playbooks_508C.pdf`.
- Treating the playbook as legally binding on non-FCEB organizations or importing federal deadlines and reporting categories into local policy without a legal basis. The playbooks apply to FCEB information systems; other organizations adapt practices and document applicable duties.
- Starting the incident process only after a formal major incident declaration. The playbook's incident response process starts with declaration as identifying the incident and communicating it to CISA and agency network defenders.
- Destroying volatile evidence during containment, declaring scope from a single indicator, restoring systems before removing persistence, or closing lessons without owners and deadlines. Preserve evidence before eradication and recovery, rescope on new signs of compromise and track corrective actions.
- Allowing public messaging to outrun verified facts or omitting notification rationale. Record notification requirement source, decision, decision time, sent time and rationale.
- Closing an incident while containment actions remain open, notification decisions are pending or deferred, lessons are open or missing, or a major incident has no evidence. The closure trigger blocks these states.

## Gotchas

- The playbook PDF is a joint document containing both the Incident Response Playbook and the Vulnerability Response Playbook; the incident response process starts with declaration and is organized into Preparation, Detection and Analysis, Containment, Eradication and Recovery, Post-Incident Activities and a Coordination section. Timeline `phase` accepts these values plus `COORDINATION`.
- The playbook applies to incidents involving confirmed malicious cyber activity for which a major incident has been declared or not yet been reasonably ruled out. The `major_incident` flag is separate from the case status so a case can be opened for suspected activity before a major incident decision.
- `setIncidentStatus` enforces local transitions: `OPEN` to `CONTAINMENT`, `POST_INCIDENT` or `CLOSED`; `CONTAINMENT` to `ERADICATION_RECOVERY` or `POST_INCIDENT`; `ERADICATION_RECOVERY` to `POST_INCIDENT`; `POST_INCIDENT` to `CLOSED`. Closed rows are immutable and cases are not deleted; rework is recorded as new cases or new lessons.
- Timeline events are append-only and require `recorded_at >= occurred_at`. Evidence rows are append-only with a lowercase 64-character SHA-256 check, byte size and custodian; if the collector transforms content before storage, hash and store the same bytes.
- The closure trigger requires no planned or in-progress containment actions, no pending or deferred notification decisions, at least one lesson, no open or in-progress lessons and, for major incidents, at least one evidence artifact. Query 6 lists legacy or bypassed closed rows with blockers.
- `recordIncidentNotification` calculates `sentAt` from `decidedAt` when omitted for `SENT`; the schema requires `sent_at >= decided_at` and forbids `sent_at` for non-`SENT` decisions. Notifications do not encode federal deadlines; put the applicable requirement source in `requirement_source`.
- The card's front matter is preserved verbatim from earlier revisions, including its review fields. Treat it as document metadata rather than a claim that CPG or CISA updated the document.
- D1 limits include 100 bound parameters per statement, 100 KB SQL text, 2 MB per row and 30-second query duration. Evidence content is stored externally with `evidence_ref` and digest; D1 stores metadata only.

## Related

- [CISA cross-sector cybersecurity performance goals](cisa-cross-sector-cybersecurity-performance-goals.md)
- [CISA federal government vulnerability response playbook](cisa-federal-vulnerability-response-playbook.md)
- [CISA secure by default product governance](cisa-secure-by-default-governance.md)
- [CISA secure by design bad-practice exception register](cisa-secure-by-design-bad-practice-exception-register.md)
- [Security incident response plan](security-incident-response-plan.md)
- [SOC 2 CC7 system operations](soc2-cc7-system-operations.md)
- [Audit log mandatory](audit-log-mandatory.md)

## Sources

- CISA Federal Government Cybersecurity Incident and Vulnerability Response Playbooks: https://www.cisa.gov/resources-tools/resources/federal-government-cybersecurity-incident-and-vulnerability-response-playbooks
- CISA Federal Government Cybersecurity Incident and Vulnerability Response Playbooks PDF: https://www.cisa.gov/sites/default/files/2024-08/Federal_Government_Cybersecurity_Incident_and_Vulnerability_Response_Playbooks_508C.pdf
- CISA Incident and Vulnerability Response Playbooks announcement: https://www.cisa.gov/news-events/news/incident-and-vulnerability-response-playbooks
- CISA Cross-Sector Cybersecurity Performance Goals 2.0: https://www.cisa.gov/cybersecurity-performance-goals-2-0-cpg-2-0
- NIST SP 800-61 Rev. 2 Computer Security Incident Handling Guide: https://csrc.nist.gov/pubs/sp/800/61/r2/final
- NIST SP 800-184 Guide for Cybersecurity Event Recovery: https://csrc.nist.gov/pubs/sp/800/184/final
