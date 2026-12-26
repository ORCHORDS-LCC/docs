# HIPAA Breach Notification Workflow on Cloudflare Workers

- **Date:** 2026-08-23
- **Author:** example.com
- **Status:** production

## Status correction

Corrected on 2026-12-26 against 45 CFR Part 164 Subpart D (164.400-164.414), the related definitions and safeguards in 45 CFR 160.103 and 164.308, 164.312 and 164.316, the documentation requirement incorporated by 164.414(a) through 164.530(j), HHS OCR breach notification guidance, and Cloudflare D1, Queues, Workers Cron Triggers and Workers limits documentation.

Earlier revisions treated detection of an anomaly as the legal discovery date, described media notice as applying at 500 or more individuals in a State, described HHS notice for 500 or more individuals as a separate 60-day web notice, used email as the default individual notice method, stored string timestamps and untrusted request headers, omitted the four statutory risk-assessment factors and documentation burden, and described the Security Rule encryption specification in 164.312(a)(2)(iv) as the definition of unsecured PHI. Corrected positions:

- **Breach definition and risk assessment**: 164.402 defines a breach as an acquisition, access, use or disclosure of PHI not permitted under Subpart E that compromises security or privacy, subject to three exclusions. Except for those exclusions, a breach is presumed unless the covered entity or business associate demonstrates a low probability that PHI was compromised based on a documented risk assessment of at least: the nature and extent of PHI involved, including identifiers and likelihood of re-identification; the unauthorized person who used or received the PHI; whether the PHI was actually acquired or viewed; and the extent mitigation has reduced the risk. The covered entity or business associate bears the burden of proof under 164.414(b).
- **Unsecured PHI**: 164.402 defines unsecured PHI by reference to the Secretary's guidance issued under section 13402(h)(2) of the HITECH Act, not by 164.312(a)(2)(iv) directly. Encryption or destruction technologies specified in HHS guidance can render PHI unusable, unreadable or indecipherable so that breach notification is not required; document the technology and the risk analysis rather than assuming every encrypted or hosted system is automatically out of scope.
- **Discovery**: under 164.404(a)(2), a breach is treated as discovered on the first day it is known to the covered entity or would have been known with reasonable diligence, including knowledge of a workforce member or agent other than the person committing the breach. A business associate applies the parallel discovery rule in 164.410(a)(2) and must notify the covered entity without unreasonable delay and no later than 60 calendar days after discovery. Containment or internal investigation dates do not reset or replace the statutory discovery date.
- **Individual notice**: 164.404 requires notice without unreasonable delay and in no case later than 60 calendar days after discovery, except as permitted by 164.412. Notice is written by first-class mail to the last known address, or by email only if the individual agreed to electronic notice and has not withdrawn that agreement; notice to the next of kin or personal representative is addressed in 164.404(d)(1)(ii). Substitute notice applies when insufficient or out-of-date contact information precludes written notice: for fewer than 10 individuals, an alternative form of written notice, telephone or other means may be used; for 10 or more individuals, conspicuous posting for 90 days on the home page or conspicuous major print or broadcast media notice in likely-residence areas plus an active toll-free number for at least 90 days is required. Content and plain-language requirements are in 164.404(c).
- **Media notice**: 164.406 applies to a breach involving more than 500 residents of a State or jurisdiction, not merely 500 or more individuals in the aggregate. The covered entity must notify prominent media outlets serving that State or jurisdiction without unreasonable delay and no later than 60 calendar days after discovery, with content meeting 164.404(c). A multi-state breach requires media notice only for each State or jurisdiction where more than 500 residents are affected; a State below that threshold does not trigger media notice merely because the total across States exceeds 500.
- **HHS notice**: under 164.408, a breach involving 500 or more individuals requires notice to the Secretary contemporaneously with individual notice (except for 164.412 delay) in the manner specified on the HHS website. A breach involving fewer than 500 individuals requires maintaining a log or other documentation and providing the notification to the Secretary not later than 60 days after the end of the calendar year in which the breach was discovered, in the manner specified on the HHS website. There is no separate "annual email notice" rule and no 60-day-from-discovery deadline for the HHS log of a small breach.
- **Law enforcement delay**: 164.412 permits delay when a law enforcement official states that notification would impede a criminal investigation or cause damage to national security. A written statement specifying the delay period controls; an oral statement must be documented with the official's identity and delays notice only temporarily and no longer than 30 days from the oral statement unless a written statement is submitted in that period.
- **Documentation and retention**: 164.414(a) applies the administrative requirements of 164.530(b), (d), (e), (g), (h), (i) and (j), including the requirement in 164.530(j) to maintain documentation sufficient to meet the burden of proof and retain it for six years from creation or the date last in effect, whichever is later. Security Rule documentation retention in 164.316(b)(2)(i) is separate and is not a blanket six-year rule for every log line.
- **Cloudflare platform facts**: Queue delivery is at least once, so consumers must de-duplicate using a stable message identifier; message size is limited to 128 KB and retention is configurable up to 14 days on paid plans (24 hours on free). D1 enforces a maximum of 100 bound parameters per query, a 30-second maximum SQL query duration, a 100 KB statement limit and database size limits of 10 GB paid or 500 MB free. Workers Free has 10 ms CPU per invocation; Workers Paid defaults to 30 seconds CPU and can be raised to 5 minutes for HTTP requests and Cron Triggers under one hour, while Cron Triggers at one-hour-or-longer intervals have a 15-minute CPU allowance and all Cron invocations have a 15-minute wall-time limit. Cron testing locally uses `/cdn-cgi/local/scheduled`. Cloudflare enters a BAA with Enterprise-level customers before PHI is processed, and its current HIPAA in-scope list includes Workers, D1, Queues, Durable Objects, KV, R2 and Logs; confirm the signed BAA and service scope for the account before routing PHI.
- **Code and evidence**: replaced ad hoc interfaces and string timestamps with `breach_incidents`, `breach_risk_assessments`, `breach_notifications` and `breach_law_enforcement_delays`, TypeScript deadline and assessment helpers, six Verification SQL queries, relative Related links and official sources.

## Symptom / Use-case

A Workers application detects unusual ePHI access and must decide whether a breach occurred, notify the covered entity or individuals, and prove that deadlines, content and methods met the Breach Notification Rule. A runbook says "notify HHS and media within 60 days when 500 records are affected, and email everyone", but the team cannot show when the breach was discovered, which risk factors were assessed, whether a State threshold was met for media notice, or whether an affected individual received written notice.

The platform needs an incident register keyed to discovery, a four-factor assessment that records a low-probability determination or marks a breach, notification plans for individual, media, HHS and business-associate notices with distinct thresholds, a law-enforcement-delay record, and queue jobs that carry only IDs and due dates.

## Context

Key requirements in force on 26 December 2026:

- **45 CFR 164.402**: breach definition, exclusions, four-factor risk assessment and unsecured PHI.
- **45 CFR 164.404**: individual notice, discovery rule, 60-calendar-day outer limit, content, plain language, written first-class mail or agreed email, substitute notice.
- **45 CFR 164.406**: media notice for more than 500 residents of a State or jurisdiction within 60 calendar days.
- **45 CFR 164.408**: HHS notice contemporaneous with individual notice for 500 or more individuals; annual log for fewer than 500 within 60 days after calendar year end.
- **45 CFR 164.410**: business-associate notice to the covered entity without unreasonable delay and within 60 calendar days, including individual identification and available notice content.
- **45 CFR 164.412 and 164.414**: law enforcement delay; administrative requirements and burden of proof.
- **45 CFR 164.530(j)**: documentation and six-year retention incorporated by 164.414(a).
- **Cloudflare platform**: D1 transaction batching, 100-parameter and 30-second query limits; Queues at-least-once delivery and 128 KB messages; Workers Cron CPU and wall-time limits; Enterprise-level BAA and in-scope services.

## 1. Schema — Incidents, Risk Assessments, Notification Plans and Delays

```sql
-- migrations/0001_hipaa_breach_workflow.sql
PRAGMA foreign_keys = ON;

CREATE TABLE IF NOT EXISTS breach_incidents (
  id                    TEXT PRIMARY KEY,
  incident_ref          TEXT NOT NULL UNIQUE CHECK (length(trim(incident_ref)) > 0),
  discovered_at         INTEGER NOT NULL CHECK (discovered_at > 0),
  discovered_by_role    TEXT NOT NULL CHECK (discovered_by_role IN ('covered_entity', 'business_associate')),
  description_summary   TEXT NOT NULL CHECK (length(trim(description_summary)) > 0),
  individuals_affected  INTEGER NOT NULL CHECK (individuals_affected >= 0),
  max_state_residents   INTEGER NOT NULL CHECK (max_state_residents >= 0),
  states_affected       TEXT,
  status                TEXT NOT NULL DEFAULT 'candidate'
                        CHECK (status IN ('candidate', 'breach', 'not_breach', 'closed')),
  created_at            INTEGER NOT NULL DEFAULT (unixepoch()),
  CHECK (max_state_residents <= individuals_affected)
);
CREATE INDEX IF NOT EXISTS idx_breach_incidents_discovered
  ON breach_incidents(discovered_at DESC);

CREATE TABLE IF NOT EXISTS breach_risk_assessments (
  id                         TEXT PRIMARY KEY,
  incident_id                TEXT NOT NULL REFERENCES breach_incidents(id),
  assessed_at                INTEGER NOT NULL CHECK (assessed_at > 0),
  assessor_ref               TEXT NOT NULL CHECK (length(trim(assessor_ref)) > 0),
  nature_and_extent          TEXT NOT NULL CHECK (length(trim(nature_and_extent)) > 0),
  unauthorized_person        TEXT NOT NULL CHECK (length(trim(unauthorized_person)) > 0),
  actually_acquired_or_viewed INTEGER NOT NULL CHECK (actually_acquired_or_viewed IN (0, 1)),
  mitigation_extent          TEXT NOT NULL CHECK (length(trim(mitigation_extent)) > 0),
  low_probability            INTEGER NOT NULL CHECK (low_probability IN (0, 1)),
  rationale                  TEXT NOT NULL CHECK (length(trim(rationale)) > 0),
  created_at                 INTEGER NOT NULL DEFAULT (unixepoch())
);
CREATE INDEX IF NOT EXISTS idx_breach_assessments_incident
  ON breach_risk_assessments(incident_id, assessed_at DESC);

CREATE TABLE IF NOT EXISTS breach_notifications (
  id                TEXT PRIMARY KEY,
  incident_id       TEXT NOT NULL REFERENCES breach_incidents(id),
  notification_type TEXT NOT NULL CHECK (notification_type IN (
                      'individual',
                      'media',
                      'hhs_500_plus',
                      'hhs_annual_log',
                      'business_associate'
                    )),
  scope_key         TEXT NOT NULL CHECK (length(trim(scope_key)) > 0),
  due_at            INTEGER NOT NULL CHECK (due_at > 0),
  status            TEXT NOT NULL DEFAULT 'planned'
                    CHECK (status IN ('planned', 'sent', 'delayed_law_enforcement')),
  sent_at           INTEGER,
  method            TEXT,
  content_ref       TEXT,
  recipient_count   INTEGER CHECK (recipient_count IS NULL OR recipient_count >= 0),
  delay_until       INTEGER,
  delay_ref         TEXT,
  created_at        INTEGER NOT NULL DEFAULT (unixepoch()),
  UNIQUE (incident_id, notification_type, scope_key),
  CHECK (sent_at IS NULL OR status = 'sent'),
  CHECK (status != 'sent'
         OR (sent_at IS NOT NULL
             AND length(trim(COALESCE(method, ''))) > 0
             AND length(trim(COALESCE(content_ref, ''))) > 0)),
  CHECK (status != 'delayed_law_enforcement'
         OR (delay_until IS NOT NULL
             AND length(trim(COALESCE(delay_ref, ''))) > 0))
);
CREATE INDEX IF NOT EXISTS idx_breach_notifications_due
  ON breach_notifications(status, due_at);

CREATE TABLE IF NOT EXISTS breach_law_enforcement_delays (
  id                TEXT PRIMARY KEY,
  incident_id       TEXT NOT NULL REFERENCES breach_incidents(id),
  requested_at      INTEGER NOT NULL CHECK (requested_at > 0),
  authority_ref     TEXT NOT NULL CHECK (length(trim(authority_ref)) > 0),
  written_statement INTEGER NOT NULL CHECK (written_statement IN (0, 1)),
  delay_until       INTEGER,
  created_at        INTEGER NOT NULL DEFAULT (unixepoch()),
  CHECK (written_statement = 0 OR delay_until IS NOT NULL),
  CHECK (delay_until IS NULL OR delay_until >= requested_at),
  CHECK (written_statement = 1 OR delay_until IS NULL OR delay_until <= requested_at + 2592000)
);
CREATE INDEX IF NOT EXISTS idx_breach_delays_incident
  ON breach_law_enforcement_delays(incident_id, requested_at DESC);
```

The incident row stores counts and state, not affected individuals' identifiers. `scope_key` distinguishes affected populations or jurisdictions: use `all_individuals` for individual notice, `hhs` for the HHS notice or annual log, and a State or jurisdiction code for each media notice. If more than one State or jurisdiction has more than 500 residents affected, insert a separate media row for each qualifying jurisdiction. The `due_at` value reflects the outer statutory limit; it does not authorize waiting until the last day when notice can be provided earlier without unreasonable delay.

## 2. TypeScript — Deadlines, Assessment, Notification Recording and Reminder Queue

```typescript
export interface Env {
  DB: D1Database;
  NOTIFY_QUEUE: Queue<DeadlineReminderJob>;
}

export interface DeadlineReminderJob {
  notificationId: string;
  incidentId: string;
  dueAt: number;
}

export interface BreachDeadlines {
  individualDueAt: number;
  mediaDueAt: number | null;
  hhsDueAt: number;
}

const DAY_SECONDS = 86_400;
const NOTICE_DAYS = 60;
const CURRENT_YEAR_LOG_DAYS_AFTER_END = 60;

export function addUtcDays(epochSeconds: number, days: number): number {
  return epochSeconds + days * DAY_SECONDS;
}

export function computeBreachDeadlines(
  discoveredAt: number,
  individualsAffected: number,
  maxStateResidents: number,
): BreachDeadlines {
  if (!Number.isInteger(discoveredAt) || discoveredAt <= 0) {
    throw new Error('discoveredAt must be a positive Unix timestamp');
  }
  if (!Number.isInteger(individualsAffected) || individualsAffected < 0) {
    throw new Error('individualsAffected must be a non-negative integer');
  }
  if (!Number.isInteger(maxStateResidents) || maxStateResidents < 0) {
    throw new Error('maxStateResidents must be a non-negative integer');
  }
  if (maxStateResidents > individualsAffected) {
    throw new Error('maxStateResidents cannot exceed individualsAffected');
  }
  const individualDueAt = addUtcDays(discoveredAt, NOTICE_DAYS);
  const mediaDueAt = maxStateResidents > 500 ? individualDueAt : null;
  let hhsDueAt: number;
  if (individualsAffected >= 500) {
    hhsDueAt = individualDueAt;
  } else {
    const year = new Date(discoveredAt * 1000).getUTCFullYear();
    const nextYearStart = Math.floor(Date.UTC(year + 1, 0, 1) / 1000);
    hhsDueAt = addUtcDays(nextYearStart, CURRENT_YEAR_LOG_DAYS_AFTER_END) - 1;
  }
  return { individualDueAt, mediaDueAt, hhsDueAt };
}

function requireText(value: string, field: string, maxLength = 2000): string {
  const trimmed = value.trim();
  if (!trimmed || trimmed.length > maxLength) {
    throw new Error(`${field} must be between 1 and ${maxLength} characters`);
  }
  return trimmed;
}

export async function registerBreachIncident(
  env: Env,
  input: {
    incidentRef: string;
    discoveredAt: number;
    discoveredByRole: 'covered_entity' | 'business_associate';
    descriptionSummary: string;
    individualsAffected: number;
    maxStateResidents: number;
    statesAffected: string | null;
  },
): Promise<string> {
  computeBreachDeadlines(input.discoveredAt, input.individualsAffected, input.maxStateResidents);
  const id = crypto.randomUUID();
  await env.DB.prepare(
    `INSERT INTO breach_incidents
       (id, incident_ref, discovered_at, discovered_by_role, description_summary,
        individuals_affected, max_state_residents, states_affected)
     VALUES (?, ?, ?, ?, ?, ?, ?, ?)`,
  )
    .bind(
      id,
      requireText(input.incidentRef, 'incidentRef', 120),
      input.discoveredAt,
      input.discoveredByRole,
      requireText(input.descriptionSummary, 'descriptionSummary'),
      input.individualsAffected,
      input.maxStateResidents,
      input.statesAffected ? input.statesAffected.trim().slice(0, 200) : null,
    )
    .run();
  return id;
}

export async function recordBreachRiskAssessment(
  env: Env,
  input: {
    incidentId: string;
    assessedAt: number;
    assessorRef: string;
    natureAndExtent: string;
    unauthorizedPerson: string;
    actuallyAcquiredOrViewed: boolean;
    mitigationExtent: string;
    lowProbability: boolean;
    rationale: string;
  },
): Promise<{ assessmentId: string; status: 'breach' | 'not_breach' }> {
  if (!Number.isInteger(input.assessedAt) || input.assessedAt <= 0) {
    throw new Error('assessedAt must be a positive Unix timestamp');
  }
  requireText(input.natureAndExtent, 'natureAndExtent');
  requireText(input.unauthorizedPerson, 'unauthorizedPerson');
  requireText(input.mitigationExtent, 'mitigationExtent');
  requireText(input.rationale, 'rationale', 4000);
  const incident = await env.DB.prepare(
    `SELECT id, discovered_at, individuals_affected, max_state_residents, status
       FROM breach_incidents
      WHERE id = ?`,
  )
    .bind(input.incidentId)
    .first<{
      id: string;
      discovered_at: number;
      individuals_affected: number;
      max_state_residents: number;
      status: string;
    }>();
  if (!incident) throw new Error('incident not found');
  if (incident.status === 'closed') throw new Error('closed incident cannot be reassessed');
  const assessmentId = crypto.randomUUID();
  const statements: D1PreparedStatement[] = [
    env.DB.prepare(
      `INSERT INTO breach_risk_assessments
         (id, incident_id, assessed_at, assessor_ref, nature_and_extent,
          unauthorized_person, actually_acquired_or_viewed, mitigation_extent,
          low_probability, rationale)
       VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)`,
    ).bind(
      assessmentId,
      input.incidentId,
      input.assessedAt,
      requireText(input.assessorRef, 'assessorRef'),
      requireText(input.natureAndExtent, 'natureAndExtent'),
      requireText(input.unauthorizedPerson, 'unauthorizedPerson'),
      input.actuallyAcquiredOrViewed ? 1 : 0,
      requireText(input.mitigationExtent, 'mitigationExtent'),
      input.lowProbability ? 1 : 0,
      requireText(input.rationale, 'rationale', 4000),
    ),
  ];
  const status = input.lowProbability ? 'not_breach' : 'breach';
  statements.push(
    env.DB.prepare(`DELETE FROM breach_notifications WHERE incident_id = ? AND status = 'planned'`).bind(
      input.incidentId,
    ),
    env.DB.prepare(`UPDATE breach_incidents SET status = ? WHERE id = ?`).bind(status, input.incidentId),
  );
  if (!input.lowProbability) {
    const deadlines = computeBreachDeadlines(
      incident.discovered_at,
      incident.individuals_affected,
      incident.max_state_residents,
    );
    const plan: Array<{
      type: string;
      scope: string;
      dueAt: number;
    }> = [
      { type: 'individual', scope: 'all_individuals', dueAt: deadlines.individualDueAt },
      {
        type: incident.individuals_affected >= 500 ? 'hhs_500_plus' : 'hhs_annual_log',
        scope: 'hhs',
        dueAt: deadlines.hhsDueAt,
      },
    ];
    if (deadlines.mediaDueAt !== null) {
      plan.push({ type: 'media', scope: 'media', dueAt: deadlines.mediaDueAt });
    }
    for (const item of plan) {
      statements.push(
        env.DB.prepare(
          `INSERT OR IGNORE INTO breach_notifications
             (id, incident_id, notification_type, scope_key, due_at, status)
           VALUES (?, ?, ?, ?, ?, 'planned')`,
        ).bind(crypto.randomUUID(), input.incidentId, item.type, item.scope, item.dueAt),
      );
    }
  }
  await env.DB.batch(statements);
  return { assessmentId, status };
}

export async function markNotificationSent(
  env: Env,
  input: {
    incidentId: string;
    notificationType: 'individual' | 'media' | 'hhs_500_plus' | 'hhs_annual_log' | 'business_associate';
    scopeKey: string;
    sentAt: number;
    method: string;
    contentRef: string;
    recipientCount: number;
  },
): Promise<boolean> {
  if (!Number.isInteger(input.sentAt) || input.sentAt <= 0) {
    throw new Error('sentAt must be a positive Unix timestamp');
  }
  if (!Number.isInteger(input.recipientCount) || input.recipientCount < 0) {
    throw new Error('recipientCount must be a non-negative integer');
  }
  const result = await env.DB.prepare(
    `UPDATE breach_notifications
        SET status = 'sent', sent_at = ?, method = ?, content_ref = ?, recipient_count = ?
      WHERE incident_id = ?
        AND notification_type = ?
        AND scope_key = ?
        AND status IN ('planned', 'delayed_law_enforcement')`,
  )
    .bind(
      input.sentAt,
      requireText(input.method, 'method', 120),
      requireText(input.contentRef, 'contentRef', 300),
      input.recipientCount,
      input.incidentId,
      input.notificationType,
      requireText(input.scopeKey, 'scopeKey', 80),
    )
    .run();
  return result.meta.changes === 1;
}

export async function recordLawEnforcementDelay(
  env: Env,
  input: {
    incidentId: string;
    requestedAt: number;
    authorityRef: string;
    writtenStatement: boolean;
    delayUntil: number | null;
  },
): Promise<string> {
  if (!Number.isInteger(input.requestedAt) || input.requestedAt <= 0) {
    throw new Error('requestedAt must be a positive Unix timestamp');
  }
  if (input.writtenStatement && input.delayUntil === null) {
    throw new Error('written law enforcement delay requires delayUntil');
  }
  if (
    input.delayUntil !== null &&
    (!Number.isInteger(input.delayUntil) || input.delayUntil < input.requestedAt)
  ) {
    throw new Error('delayUntil must be at or after requestedAt');
  }
  const effectiveDelayUntil = input.writtenStatement
    ? input.delayUntil
    : input.delayUntil ?? input.requestedAt + 30 * DAY_SECONDS;
  if (
    !input.writtenStatement &&
    effectiveDelayUntil !== null &&
    effectiveDelayUntil > input.requestedAt + 30 * DAY_SECONDS
  ) {
    throw new Error('an oral law enforcement delay cannot exceed 30 days');
  }
  const id = crypto.randomUUID();
  const statements: D1PreparedStatement[] = [
    env.DB.prepare(
      `INSERT INTO breach_law_enforcement_delays
         (id, incident_id, requested_at, authority_ref, written_statement, delay_until)
       VALUES (?, ?, ?, ?, ?, ?)`,
    ).bind(
      id,
      input.incidentId,
      input.requestedAt,
      requireText(input.authorityRef, 'authorityRef', 300),
      input.writtenStatement ? 1 : 0,
      effectiveDelayUntil,
    ),
    env.DB.prepare(
      `UPDATE breach_notifications
          SET status = 'delayed_law_enforcement', delay_until = ?, delay_ref = ?
        WHERE incident_id = ? AND status = 'planned'`,
    ).bind(effectiveDelayUntil, requireText(input.authorityRef, 'authorityRef', 300), input.incidentId),
  ];
  await env.DB.batch(statements);
  return id;
}

export async function enqueueDeadlineReminders(
  env: Env,
  now = Math.floor(Date.now() / 1000),
  warningSeconds = 7 * DAY_SECONDS,
): Promise<number> {
  const { results } = await env.DB.prepare(
    `SELECT id, incident_id, due_at
       FROM breach_notifications
      WHERE status IN ('planned', 'delayed_law_enforcement')
        AND due_at <= ?
      ORDER BY due_at ASC
      LIMIT 100`,
  )
    .bind(now + warningSeconds)
    .all<{ id: string; incident_id: string; due_at: number }>();
  let sent = 0;
  for (const row of results) {
    await env.NOTIFY_QUEUE.send({
      notificationId: row.id,
      incidentId: row.incident_id,
      dueAt: row.due_at,
    });
    sent += 1;
  }
  return sent;
}
```

`computeBreachDeadlines` uses UTC seconds for calendar-day arithmetic. The helper plans one media row using `scope_key = 'media'`; when several States or jurisdictions each exceed 500 residents, insert additional `media` rows with the jurisdiction code as `scope_key` and the same `due_at`. `recordBreachRiskAssessment` writes the assessment, incident status and planned notifications in one D1 `batch()` transaction; an assessment can be superseded, and only untouched `planned` rows are replaced. `markNotificationSent` uses a conditional update so retries or duplicate queue deliveries cannot create multiple send records. `recordLawEnforcementDelay` records the authority reference and updates planned notices; keep the written statement or documented oral statement in the evidence store. `enqueueDeadlineReminders` sends only IDs and dates, never PHI; a consumer must treat delivery as at least once and check the notification row before sending a reminder.

## 3. Verification

```sql
-- 1. Latest risk-assessment status and incident totals.
SELECT i.incident_ref, i.status, i.individuals_affected, i.max_state_residents,
       datetime(i.discovered_at, 'unixepoch') AS discovered_utc,
       (SELECT a.low_probability
          FROM breach_risk_assessments AS a
         WHERE a.incident_id = i.id
         ORDER BY a.assessed_at DESC, a.created_at DESC
         LIMIT 1) AS latest_low_probability,
       (SELECT a.assessed_at
          FROM breach_risk_assessments AS a
         WHERE a.incident_id = i.id
         ORDER BY a.assessed_at DESC, a.created_at DESC
         LIMIT 1) AS latest_assessed_at
  FROM breach_incidents AS i
 ORDER BY i.discovered_at DESC
 LIMIT 100;

-- 2. Incidents marked breach or not_breach with no recorded risk assessment.
SELECT i.id, i.incident_ref, i.status,
       datetime(i.discovered_at, 'unixepoch') AS discovered_utc
  FROM breach_incidents AS i
 WHERE i.status IN ('breach', 'not_breach')
   AND NOT EXISTS (
     SELECT 1 FROM breach_risk_assessments AS a WHERE a.incident_id = i.id
   )
 ORDER BY i.discovered_at ASC;

-- 3. Planned or delayed notifications due within the next 7 days or overdue.
SELECT n.id, i.incident_ref, n.notification_type, n.scope_key,
       datetime(n.due_at, 'unixepoch') AS due_utc,
       n.status,
       datetime(n.delay_until, 'unixepoch') AS delay_until_utc
  FROM breach_notifications AS n
  JOIN breach_incidents AS i ON i.id = n.incident_id
 WHERE n.status IN ('planned', 'delayed_law_enforcement')
   AND n.due_at <= unixepoch('now') + 604800
 ORDER BY n.due_at ASC;

-- 4. Notification counts by type and status.
SELECT notification_type, status, COUNT(*) AS notifications,
       SUM(COALESCE(recipient_count, 0)) AS recipients_recorded
  FROM breach_notifications
 GROUP BY notification_type, status
 ORDER BY notification_type, status;

-- 5. Breaches with no notification plan row.
SELECT i.id, i.incident_ref, i.individuals_affected,
       datetime(i.discovered_at, 'unixepoch') AS discovered_utc
  FROM breach_incidents AS i
 WHERE i.status = 'breach'
   AND NOT EXISTS (
     SELECT 1 FROM breach_notifications AS n WHERE n.incident_id = i.id
   )
 ORDER BY i.discovered_at ASC;

-- 6. Active or recorded law enforcement delays with notification impact.
SELECT d.id, i.incident_ref, d.written_statement,
       datetime(d.requested_at, 'unixepoch') AS requested_utc,
       datetime(d.delay_until, 'unixepoch') AS delay_until_utc,
       d.authority_ref
  FROM breach_law_enforcement_delays AS d
  JOIN breach_incidents AS i ON i.id = d.incident_id
 WHERE d.delay_until IS NULL OR d.delay_until >= unixepoch('now')
 ORDER BY d.requested_at DESC;
```

These queries support operational review and evidence collection; they do not replace the legal judgment about whether a breach occurred or whether notice was made without unreasonable delay based on the facts.

## Anti-patterns

- **Starting the 60-day clock at detection, containment or ticket creation** — 164.404(a)(2) and 164.410(a)(2) key discovery to knowledge or knowledge that reasonable diligence would have produced, including knowledge of workforce members and agents other than the person committing the breach. Record the legal discovery date and its basis.
- **Treating "500 affected" as one media-notice threshold** — media notice under 164.406 is triggered by more than 500 residents of a State or jurisdiction. HHS notice for 500 or more individuals is a separate tracking point under 164.408, and a small breach still requires the annual HHS log.
- **Sending individual notice only by email** — 164.404(d) requires written first-class mail to the last known address unless the individual agreed to electronic notice and has not withdrawn it; substitute notice applies when contact information is insufficient or out of date.
- **Using a risk assessment as a rubber stamp for "low risk"** — document all four 164.402 factors and the rationale, and remember that 164.414(b) places the burden of proof on the covered entity or business associate. A breach is presumed unless low probability is demonstrated.
- **Describing unsecured PHI as any data lacking 164.312(a)(2)(iv) encryption** — 164.402 references the Secretary's HITECH guidance; review current HHS guidance for approved encryption and destruction methods and document the specific method used.
- **Batching notifications through a queue that carries PHI or individual contact details** — send IDs and deadlines only, use an idempotency key, and keep delivery content in access-controlled systems. Queue delivery is at least once.
- **Blocking law enforcement delay without written evidence** — 164.412 requires a written statement or a documented oral statement with the official's identity; an oral delay is temporary and no longer than 30 days absent a written statement.
- **Ignoring the Cloudflare BAA boundary** — a signed BAA must be executed before PHI is processed, and the current Cloudflare HIPAA page states that BAA availability is for Enterprise-level customers and lists in-scope services. Do not assume a plan tier or service is covered without confirming the signed agreement and scope.

## Gotchas

- **The HHS annual log due date is 60 days after calendar year end, not 60 days after discovery** — for breaches involving fewer than 500 individuals, the deadline falls on February 29 in a leap year or March 1 otherwise; the `-1` in the helper records the end of that day in Unix seconds.
- **Discovery knowledge includes agents** — under 164.404(a)(2), knowledge of a workforce member or agent other than the person committing the breach counts. Preserve timestamps for when a business associate, vendor or support agent first learned of the incident.
- **Business associate notice is not covered-entity notice** — a business associate notifies the covered entity under 164.410 and must include identifying information and available 164.404(c) content; the covered entity still owns its individual, media and HHS notifications.
- **An incomplete or updated assessment can change the plan** — if a reassessment changes the breach determination or counts, retain the prior assessment row for history and update only `planned` notification rows; never overwrite evidence.
- **D1 batch limits apply to each statement** — `batch()` commits or rolls back together, but each statement is subject to the 100-bound-parameter and 30-second query limits. The inserts here use one parameter per column and stay well within those limits.
- **Cron and Queue limits shape reminders** — Cron Triggers have a 15-minute wall time and CPU limits that differ by plan and interval; daily reminders are usually enough for deadline tracking. Queue messages are at least once and limited to 128 KB, so the reminder consumer must be idempotent.
- **Documentation retention is six years from creation or last in effect** — 164.530(j), applied by 164.414(a), covers required documentation such as assessments, notices and logs; align this with the separate Security Rule documentation retention in 164.316(b)(2)(i) and do not infer a universal retention rule for every application log.
- **Law enforcement delay does not erase the deadline evidence** — keep the delay record, the authority reference and the original due date; when the delay ends or a written statement changes the period, update the notification record with evidence.

## Related

- [HIPAA Compliance](hipaa-compliance.md)
- [HIPAA PHI Handling](hipaa-phi-handling.md)
- [HIPAA Administrative Safeguards](hipaa-administrative-safeguards.md)
- [HIPAA Technical Safeguards](hipaa-technical-safeguards.md)
- [HIPAA Audit Controls](hipaa-audit-controls.md)
- [HIPAA Technical Safeguards for Web APIs](hipaa-technical-safeguards-web-api.md)
- [HIPAA Immutable PHI Access Log — D1 + Workers](hipaa-immutable-access-log-d1-workers.md)
- [HIPAA PHI Access Logging with Workers + D1](workers-hipaa-phi-access-logging-d1.md)
- [GDPR Data Breach Notification](gdpr-data-breach-notification.md)

## Sources

- 45 CFR Part 164 Subpart D, Breach Notification Rule: https://www.ecfr.gov/current/title-45/subtitle-A/subchapter-C/part-164/subpart-D
- 45 CFR Part 164, Security and Privacy: https://www.ecfr.gov/current/title-45/subtitle-A/subchapter-C/part-164
- HHS HIPAA Breach Notification Rule: https://www.hhs.gov/hipaa/for-professionals/breach-notification/index.html
- HHS HIPAA Breach Notification Rule guidance: https://www.hhs.gov/hipaa/for-professionals/breach-notification/guidance/index.html
- HHS HIPAA Covered Entities and Business Associates: https://www.hhs.gov/hipaa/for-professionals/covered-entities/index.html
- HHS HIPAA Security Rule guidance: https://www.hhs.gov/hipaa/for-professionals/security/guidance/index.html
- Cloudflare HIPAA FAQs and BAA information: https://www.cloudflare.com/trust-hub/compliance-resources/hipaa/
- Cloudflare D1 documentation: https://developers.cloudflare.com/d1/
- Cloudflare D1 limits: https://developers.cloudflare.com/d1/platform/limits/
- Cloudflare Queues documentation: https://developers.cloudflare.com/queues/
- Cloudflare Queues delivery guarantees: https://developers.cloudflare.com/queues/reference/delivery-guarantees/
- Cloudflare Workers Cron Triggers: https://developers.cloudflare.com/workers/configuration/cron-triggers/
- Cloudflare Workers limits: https://developers.cloudflare.com/workers/platform/limits/
