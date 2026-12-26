# gdpr-data-breach-notification

**Issue:** GDPR Art. 33-34 — 72-hour breach notification to DPA and data subjects
**Date:** 2026-08-11
**Status:** documented

## Status correction

Corrected on 2026-12-26 against Regulation (EU) 2016/679 (GDPR) Articles 4(12), 5(1)(e), 33, 34, 37 and 83(4)(a), EDPB Guidelines 9/2022 on personal data breach notification under GDPR (version 2.0, adopted 28 March 2023), EDPB Guidelines 01/2021 on examples regarding personal data breach notification (version 2.0, adopted 14 December 2021), ICO guidance on personal data breaches and reporting, and Cloudflare Workers and D1 documentation.

Earlier revisions used an unsupported four-tier "negligible / low / medium / high" risk scale as if it were the statutory test, called the loss of an encrypted device with uncompromised keys "not a breach", assumed that hashed passwords make account takeover unlikely, described 72 hours as three calendar days including weekends, claimed that a DPO appointment is mandatory for an adult platform, asserted that breach records must be kept "indefinitely", stated that UK GDPR mirrors the EU rules "exactly", hardcoded adult subscription exposure as automatically high risk, and shipped a notification "template" filled with bracketed placeholders. Corrected positions:

- **Two statutory thresholds**: Article 33(1) requires notification to the competent supervisory authority without undue delay and, where feasible, not later than 72 hours after the controller becomes aware of the breach, unless the breach is unlikely to result in a risk to the rights and freedoms of natural persons. Article 34(1) requires communication to affected data subjects without undue delay only when the breach is likely to result in a high risk. "Negligible", "low", "medium" and "high" are useful internal severity labels at most; the record must show the likelihood and severity assessment that supports the Article 33 and Article 34 decisions (EDPB Guidelines 9/2022, sections IV and V).
- **A breach is a security incident that affects personal data**: Article 4(12) covers accidental or unlawful destruction, loss, alteration, unauthorised disclosure of, or access to personal data, including confidentiality, integrity and availability breaches. A lost or stolen encrypted device remains a personal data breach that must be documented under Article 33(5). Proper encryption can make authority notification unnecessary where the data are unintelligible and availability or a backup exists, but the risk must be re-evaluated if the key or encryption implementation is later compromised, and loss of the only copy is an availability breach that may still require notification (EDPB Guidelines 9/2022, paragraphs 78–79).
- **Risk assessment is factual and context-specific**: EDPB Guidelines 9/2022 assess risk by the likelihood and severity of consequences to individuals, considering the breach type, categories and volume of data, ease of identifying individuals, consequences such as fraud, phishing, identity theft, blackmail or discrimination, and the characteristics of the affected data subjects. Adult content, subscription, preference or pseudonymous data can increase risk in some contexts, but no category is "high risk by default" and no category is automatically safe. Hashed passwords must be assessed by the hashing construction; fast or unsalted hashes and reused credentials create a materially different risk from a salted memory-hard password hash.
- **The 72-hour clock**: it runs continuously from the moment the controller has a reasonable degree of certainty that a security incident occurred and compromised personal data, not from the start of an investigation or the start of business hours. Notifying within 72 hours is "where feasible"; a later notification is still required without undue delay and must explain the reasons for the delay (Article 33(1); EDPB Guidelines 9/2022, section II.C). A processor must notify the controller without undue delay after becoming aware of a breach (Article 33(2)); the controller records when the processor report arrived and when the controller's own awareness was established.
- **Content and phased notification**: Article 33(3)(a)–(d) requires the nature of the breach (categories and approximate number of data subjects and records concerned, where possible), the name and contact details of the data protection officer or other contact point, the likely consequences, and the measures taken or proposed to address the breach and mitigate adverse effects. Article 33(4) permits phased notification without undue delay where full information is not yet available. Article 34(2) requires communication in clear and plain language with at least the elements in Article 33(3)(b), (c) and (d), and without information that could compromise the security of the response or the affected systems.
- **High-risk communication exemptions**: Article 34(3)(a)–(c) excuses individual communication only where appropriate technical and organisational measures such as encryption render the data unintelligible; subsequent measures ensure the high risk is no longer likely; or individual communication would involve disproportionate effort, in which case public communication or a similarly effective measure must be used instead. Article 34(4) lets the supervisory authority require communication or determine that an exemption applies. An Article 34 exemption does not erase the Article 33(5) documentation duty or the Article 33(1) authority notice where a risk remains.
- **Documentation is time-bounded**: Article 33(5) requires a breach register documenting the facts, effects and remedial action taken so the supervisory authority can verify compliance, whether or not notification was required. It does not say "retain indefinitely". Apply Article 5(1)(e) storage limitation: set a documented retention period based on accountability, limitation periods and legal claims, keep the register free of unnecessary affected personal data, and delete or anonymise at the end of the period.
- **DPO appointment is not automatic**: Article 37(1)(a)–(c) requires a DPO for public authorities, core activities involving regular and systematic large-scale monitoring, or core activities involving large-scale special-category or criminal-conviction data; Article 37(4) permits a voluntary appointment otherwise. Record the Article 37 assessment instead of asserting that an adult platform "likely qualifies", and publish or communicate the contact point under Article 37(7) and Article 33(3)(b).
- **UK parallel**: retained UK GDPR corresponds closely to EU GDPR Articles 33 and 34, with the ICO as supervisory authority and the Data Use and Access Act 2025 modifications applicable as amended; it is not a literal copy for every purpose. Controllers may need to notify the competent EU supervisory authority (lead authority where established, otherwise each member state authority where data subjects are affected) and the ICO in parallel.
- **Code and data**: the bracketed notification template, prose placeholders, example domains and untracked statuses were replaced with a D1 register, assessment, notification and event schema, a TypeScript 72-hour clock and validation workflow, deterministic notification payload construction, explicit late-notification reasons and bounded retention; the card now links relative existing compliance pages and official sources.

## Symptom / Use-case

A database, bucket, admin session or processor is compromised and personal data may have been accessed, altered or lost. Someone asks whether the regulator must be told within 72 hours, whether affected users must be contacted, what information the notification must contain, and how to prove the decisions later. The incident team already has a ticketing system and several spreadsheets; one analysis claims encrypted data is "not a breach", another claims hashed passwords mean no notification, and a draft notification is a bracketed template with count estimates missing.

The controller needs a single register with a defensible awareness timestamp, a two-threshold assessment, a 72-hour authority deadline, phased and high-risk subject communication tracking, processor report timestamps, a documented retention end date, and evidence that late notifications carried reasons for delay.

## Context

Key requirements in force on 26 December 2026:

- **Article 4(12)**: personal data breach means a breach of security leading to accidental or unlawful destruction, loss, alteration, unauthorised disclosure of, or access to personal data.
- **Article 33(1)–(5)**: authority notification within 72 hours of awareness unless unlikely risk; processor notification to controller without undue delay; four content elements; phased notification; breach documentation.
- **Article 34(1)–(4)**: high-risk communication without undue delay; plain-language content; three exemptions including public communication for disproportionate effort; supervisory authority power to require communication.
- **Article 5(1)(e) and Article 33(5)**: retention of the breach register is bounded by storage limitation and accountability.
- **Article 37, Article 33(3)(b)**: DPO or contact point; appointment depends on the Article 37 criteria.
- **Article 83(4)(a)**: infringement of controller and processor obligations under Articles 33 and 34 is subject to administrative fines of up to EUR 10 million or 2% of total worldwide annual turnover, whichever is higher.
- **Cloudflare**: D1 batch semantics for atomic register writes, integer Unix-second timestamps, Workers secrets for contact configuration, and no assumption that D1 is an immutable or write-once store.

## 1. Breach Register, Assessment and Notification Schema

```sql
-- migrations/0001_breach_register.sql
PRAGMA foreign_keys = ON;

CREATE TABLE IF NOT EXISTS breach_incidents (
  id                    TEXT PRIMARY KEY,
  reference             TEXT NOT NULL UNIQUE,
  title                 TEXT NOT NULL,
  breach_type           TEXT NOT NULL CHECK (breach_type IN ('confidentiality', 'integrity', 'availability', 'combination')),
  source                TEXT NOT NULL CHECK (source IN ('internal', 'processor', 'data_subject', 'authority', 'third_party')),
  processor_ref         TEXT,
  processor_reported_at INTEGER,
  detected_at           INTEGER NOT NULL,
  awareness_at          INTEGER NOT NULL,
  awareness_basis       TEXT NOT NULL CHECK (length(awareness_basis) > 0),
  status                TEXT NOT NULL DEFAULT 'open' CHECK (status IN ('open', 'contained', 'assessing', 'notifying', 'closed')),
  facts_summary         TEXT,
  effects_summary       TEXT,
  remedial_summary      TEXT,
  closed_at             INTEGER,
  retain_until          INTEGER NOT NULL,
  created_at            INTEGER NOT NULL DEFAULT (unixepoch()),
  updated_at            INTEGER NOT NULL DEFAULT (unixepoch()),
  CHECK (detected_at <= awareness_at),
  CHECK (processor_ref IS NULL OR length(processor_ref) > 0),
  CHECK (processor_reported_at IS NULL OR processor_reported_at <= awareness_at)
);
CREATE INDEX IF NOT EXISTS idx_breach_incidents_awareness
  ON breach_incidents(awareness_at);
CREATE INDEX IF NOT EXISTS idx_breach_incidents_retention
  ON breach_incidents(retain_until);
CREATE INDEX IF NOT EXISTS idx_breach_incidents_status
  ON breach_incidents(status, awareness_at);

CREATE TABLE IF NOT EXISTS breach_assessments (
  id                           TEXT PRIMARY KEY,
  incident_id                  TEXT NOT NULL REFERENCES breach_incidents(id) ON DELETE CASCADE,
  assessed_at                  INTEGER NOT NULL,
  assessed_by                  TEXT NOT NULL CHECK (length(assessed_by) > 0),
  risk_outcome                 TEXT NOT NULL CHECK (risk_outcome IN ('unlikely_risk', 'risk', 'high_risk')),
  data_categories              TEXT NOT NULL CHECK (length(data_categories) > 0),
  subjects_estimate            INTEGER CHECK (subjects_estimate IS NULL OR subjects_estimate >= 0),
  records_estimate             INTEGER CHECK (records_estimate IS NULL OR records_estimate >= 0),
  likely_consequences          TEXT NOT NULL CHECK (length(likely_consequences) > 0),
  measures_taken_or_proposed   TEXT NOT NULL CHECK (length(measures_taken_or_proposed) > 0),
  plain_language_description   TEXT NOT NULL CHECK (length(plain_language_description) > 0),
  likelihood_rationale         TEXT NOT NULL CHECK (length(likelihood_rationale) > 0),
  severity_rationale           TEXT NOT NULL CHECK (length(severity_rationale) > 0),
  encryption_protective        INTEGER NOT NULL DEFAULT 0 CHECK (encryption_protective IN (0, 1)),
  availability_lost            INTEGER NOT NULL DEFAULT 0 CHECK (availability_lost IN (0, 1)),
  backup_restore_verified      INTEGER NOT NULL DEFAULT 0 CHECK (backup_restore_verified IN (0, 1)),
  subject_exemption            TEXT NOT NULL DEFAULT 'none' CHECK (subject_exemption IN ('none', 'encryption', 'subsequent_measures', 'disproportionate_effort')),
  sa_notification_required     INTEGER NOT NULL CHECK (sa_notification_required IN (0, 1)),
  subject_notification_required INTEGER NOT NULL CHECK (subject_notification_required IN (0, 1)),
  public_communication_required INTEGER NOT NULL DEFAULT 0 CHECK (public_communication_required IN (0, 1)),
  next_review_at               INTEGER,
  created_at                   INTEGER NOT NULL DEFAULT (unixepoch()),
  CHECK (assessed_at >= 0),
  CHECK (next_review_at IS NULL OR next_review_at > assessed_at)
);
CREATE INDEX IF NOT EXISTS idx_breach_assessments_incident
  ON breach_assessments(incident_id, assessed_at DESC);
CREATE INDEX IF NOT EXISTS idx_breach_assessments_review
  ON breach_assessments(next_review_at);

CREATE TABLE IF NOT EXISTS breach_notifications (
  id               TEXT PRIMARY KEY,
  incident_id      TEXT NOT NULL REFERENCES breach_incidents(id) ON DELETE CASCADE,
  channel          TEXT NOT NULL CHECK (channel IN ('supervisory_authority', 'uk_ico', 'data_subject', 'public', 'processor')),
  phase            INTEGER NOT NULL DEFAULT 1 CHECK (phase >= 1),
  recipient_ref    TEXT NOT NULL CHECK (length(recipient_ref) > 0),
  content_json     TEXT NOT NULL CHECK (json_valid(content_json)),
  statutory_due_at INTEGER,
  sent_at          INTEGER,
  sent_reference   TEXT,
  delay_reason     TEXT,
  created_at       INTEGER NOT NULL DEFAULT (unixepoch()),
  updated_at       INTEGER NOT NULL DEFAULT (unixepoch()),
  UNIQUE (incident_id, channel, phase),
  CHECK (sent_at IS NULL OR sent_at >= 0),
  CHECK (delay_reason IS NULL OR length(delay_reason) > 0)
);
CREATE INDEX IF NOT EXISTS idx_breach_notifications_due
  ON breach_notifications(sent_at, statutory_due_at);
CREATE INDEX IF NOT EXISTS idx_breach_notifications_incident
  ON breach_notifications(incident_id, channel, phase);

CREATE TABLE IF NOT EXISTS breach_events (
  id          TEXT PRIMARY KEY,
  incident_id TEXT NOT NULL REFERENCES breach_incidents(id) ON DELETE CASCADE,
  occurred_at INTEGER NOT NULL,
  event_type  TEXT NOT NULL CHECK (event_type IN (
                'detected', 'awareness_confirmed', 'processor_report_received',
                'assessment_recorded', 'notification_drafted', 'notification_sent',
                'delay_explained', 'reassessed', 'closed'
              )),
  actor       TEXT NOT NULL CHECK (length(actor) > 0),
  detail_ref  TEXT,
  created_at  INTEGER NOT NULL DEFAULT (unixepoch())
);
CREATE INDEX IF NOT EXISTS idx_breach_events_incident
  ON breach_events(incident_id, occurred_at ASC);
```

All timestamps are integer Unix seconds. Store counts and categories in the register rather than copies of the affected personal data; if evidence must be retained, keep it in a separate access-controlled store referenced by `detail_ref` and delete it on the same retention schedule.

## 2. Recording the Incident and the 72-Hour Clock

```typescript
// src/breach/register.ts
export interface Env {
  DB: D1Database;
  PRIVACY_CONTACT: string;
}

export type BreachType = 'confidentiality' | 'integrity' | 'availability' | 'combination';
export type BreachSource = 'internal' | 'processor' | 'data_subject' | 'authority' | 'third_party';
export type RiskOutcome = 'unlikely_risk' | 'risk' | 'high_risk';
export type SubjectExemption = 'none' | 'encryption' | 'subsequent_measures' | 'disproportionate_effort';

export const AUTHORITY_WINDOW_SECONDS = 72 * 60 * 60;

export interface NewIncident {
  reference: string;
  title: string;
  breachType: BreachType;
  source: BreachSource;
  processorRef?: string | null;
  processorReportedAt?: number | null;
  detectedAt: number;
  awarenessAt: number;
  awarenessBasis: string;
  retainUntil: number;
}

export interface IncidentRow {
  id: string;
  reference: string;
  breach_type: BreachType;
  awareness_at: number;
  retain_until: number;
  facts_summary: string | null;
  effects_summary: string | null;
  remedial_summary: string | null;
}

export function authorityDueAt(awarenessAt: number): number {
  return awarenessAt + AUTHORITY_WINDOW_SECONDS;
}

export async function recordIncident(
  env: Env,
  actor: string,
  input: NewIncident,
  now = Math.floor(Date.now() / 1000),
): Promise<{ incidentId: string; authorityDueAt: number }> {
  if (!input.reference.trim() || !input.title.trim() || !input.awarenessBasis.trim()) {
    throw new Error('reference, title and awareness basis are required');
  }
  if (!Number.isInteger(input.detectedAt) || !Number.isInteger(input.awarenessAt)) {
    throw new Error('timestamps must be integer Unix seconds');
  }
  if (input.detectedAt > input.awarenessAt || input.awarenessAt > now) {
    throw new Error('detectedAt must not follow awarenessAt and awarenessAt must not be in the future');
  }
  if (!Number.isInteger(input.retainUntil) || input.retainUntil <= now) {
    throw new Error('a bounded future retainUntil is required');
  }
  if (input.source === 'processor') {
    if (!input.processorRef || input.processorReportedAt == null) {
      throw new Error('processor reports require processorRef and processorReportedAt');
    }
    if (input.processorReportedAt > input.awarenessAt) {
      throw new Error('processorReportedAt cannot be later than awarenessAt');
    }
  }

  const incidentId = crypto.randomUUID();
  const eventId = crypto.randomUUID();

  // D1 batch runs both statements in one SQLite transaction and commits or
  // rolls back together. Do not add BEGIN or COMMIT statements.
  await env.DB.batch([
    env.DB.prepare(
      `INSERT INTO breach_incidents
         (id, reference, title, breach_type, source, processor_ref,
          processor_reported_at, detected_at, awareness_at, awareness_basis,
          status, retain_until, created_at, updated_at)
       VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, 'open', ?, ?, ?)`,
    ).bind(
      incidentId,
      input.reference.trim(),
      input.title.trim(),
      input.breachType,
      input.source,
      input.processorRef ?? null,
      input.processorReportedAt ?? null,
      input.detectedAt,
      input.awarenessAt,
      input.awarenessBasis.trim(),
      input.retainUntil,
      now,
      now,
    ),
    env.DB.prepare(
      `INSERT INTO breach_events
         (id, incident_id, occurred_at, event_type, actor, detail_ref)
       VALUES (?, ?, ?, 'awareness_confirmed', ?, ?)`,
    ).bind(eventId, incidentId, now, actor, input.reference.trim()),
  ]);

  return { incidentId, authorityDueAt: authorityDueAt(input.awarenessAt) };
}
```

`awarenessAt` is the moment the controller can reasonably conclude that a security incident compromised personal data, supported by `awarenessBasis`. Do not backdate awareness to the start of an investigation or move it forward to avoid the 72-hour window. Processor reports use `source = 'processor'` and keep the processor's report time so the Article 33(2) notice can be evidenced.

## 3. Risk Assessment and Notification Routing

```typescript
// src/breach/assess.ts
import {
  authorityDueAt,
  type Env,
  type IncidentRow,
  type RiskOutcome,
  type SubjectExemption,
} from './register';

export interface NewAssessment {
  incidentId: string;
  assessedAt: number;
  riskOutcome: RiskOutcome;
  dataCategories: string;
  subjectsEstimate: number | null;
  recordsEstimate: number | null;
  likelyConsequences: string;
  measuresTakenOrProposed: string;
  plainLanguageDescription: string;
  likelihoodRationale: string;
  severityRationale: string;
  encryptionProtective: boolean;
  availabilityLost: boolean;
  backupRestoreVerified: boolean;
  subjectExemption: SubjectExemption;
  nextReviewAt: number | null;
}

export interface AssessmentOutcome {
  assessmentId: string;
  saNotificationRequired: boolean;
  subjectNotificationRequired: boolean;
  publicCommunicationRequired: boolean;
}

function assertHighRiskExemption(
  incident: IncidentRow,
  input: NewAssessment,
): void {
  if (input.riskOutcome !== 'high_risk' && input.subjectExemption !== 'none') {
    throw new Error('Article 34(3) exemptions apply only to high-risk breaches');
  }
  if (input.subjectExemption === 'encryption') {
    if (input.riskOutcome !== 'high_risk') {
      throw new Error('encryption exemption requires a high-risk assessment');
    }
    if (incident.breach_type === 'availability' || incident.breach_type === 'integrity') {
      throw new Error('encryption exemption is limited to confidentiality breaches');
    }
    if (!input.encryptionProtective) {
      throw new Error('encryption exemption requires effective encryption');
    }
    if (input.availabilityLost && !input.backupRestoreVerified) {
      throw new Error('lost availability blocks the encryption exemption until restore is verified');
    }
    if (input.nextReviewAt == null || input.nextReviewAt <= input.assessedAt) {
      throw new Error('encryption exemptions require a future reassessment date');
    }
  }
  if (input.subjectExemption === 'disproportionate_effort' && input.riskOutcome !== 'high_risk') {
    throw new Error('disproportionate effort applies only to high-risk breaches');
  }
}

export async function recordAssessment(
  env: Env,
  actor: string,
  input: NewAssessment,
  now = Math.floor(Date.now() / 1000),
): Promise<AssessmentOutcome> {
  if (input.assessedAt > now) {
    throw new Error('assessedAt cannot be in the future');
  }
  if (
    !input.dataCategories.trim() ||
    !input.likelyConsequences.trim() ||
    !input.measuresTakenOrProposed.trim() ||
    !input.plainLanguageDescription.trim() ||
    !input.likelihoodRationale.trim() ||
    !input.severityRationale.trim()
  ) {
    throw new Error('all assessment narrative fields are required');
  }
  if (
    (input.subjectsEstimate != null && input.subjectsEstimate < 0) ||
    (input.recordsEstimate != null && input.recordsEstimate < 0)
  ) {
    throw new Error('estimates cannot be negative');
  }

  const incident = await env.DB.prepare(
    `SELECT id, reference, breach_type, awareness_at, retain_until,
            facts_summary, effects_summary, remedial_summary
       FROM breach_incidents WHERE id = ?`,
  )
    .bind(input.incidentId)
    .first<IncidentRow>();
  if (!incident) throw new Error('incident not found');

  assertHighRiskExemption(incident, input);

  const highRisk = input.riskOutcome === 'high_risk';
  const saNotificationRequired = input.riskOutcome !== 'unlikely_risk';
  const subjectNotificationRequired = highRisk && input.subjectExemption === 'none';
  const publicCommunicationRequired = highRisk && input.subjectExemption === 'disproportionate_effort';
  const assessmentId = crypto.randomUUID();
  const eventId = crypto.randomUUID();
  const nextStatus = saNotificationRequired || subjectNotificationRequired || publicCommunicationRequired
    ? 'notifying'
    : 'assessing';

  await env.DB.batch([
    env.DB.prepare(
      `INSERT INTO breach_assessments
         (id, incident_id, assessed_at, assessed_by, risk_outcome, data_categories,
          subjects_estimate, records_estimate, likely_consequences,
          measures_taken_or_proposed, plain_language_description,
          likelihood_rationale, severity_rationale, encryption_protective,
          availability_lost, backup_restore_verified, subject_exemption,
          sa_notification_required, subject_notification_required,
          public_communication_required, next_review_at, created_at)
       VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)`,
    ).bind(
      assessmentId,
      incident.id,
      input.assessedAt,
      actor,
      input.riskOutcome,
      input.dataCategories.trim(),
      input.subjectsEstimate,
      input.recordsEstimate,
      input.likelyConsequences.trim(),
      input.measuresTakenOrProposed.trim(),
      input.plainLanguageDescription.trim(),
      input.likelihoodRationale.trim(),
      input.severityRationale.trim(),
      input.encryptionProtective ? 1 : 0,
      input.availabilityLost ? 1 : 0,
      input.backupRestoreVerified ? 1 : 0,
      input.subjectExemption,
      saNotificationRequired ? 1 : 0,
      subjectNotificationRequired ? 1 : 0,
      publicCommunicationRequired ? 1 : 0,
      input.nextReviewAt,
      now,
    ),
    env.DB.prepare(
      `UPDATE breach_incidents
          SET status = ?, updated_at = ?
        WHERE id = ?`,
    ).bind(nextStatus, now, incident.id),
    env.DB.prepare(
      `INSERT INTO breach_events
         (id, incident_id, occurred_at, event_type, actor, detail_ref)
       VALUES (?, ?, ?, 'assessment_recorded', ?, ?)`,
    ).bind(eventId, incident.id, now, actor, assessmentId),
  ]);

  return {
    assessmentId,
    saNotificationRequired,
    subjectNotificationRequired,
    publicCommunicationRequired,
  };
}
```

The assessment maps directly to the statutory thresholds:

- `unlikely_risk`: no authority notification and no data-subject communication, but Article 33(5) documentation and period review remain mandatory.
- `risk`: authority notification required within 72 hours of `awarenessAt`; no data-subject communication unless the assessment is high risk.
- `high_risk`: authority notification required within 72 hours and data-subject communication required without undue delay, unless a documented Article 34(3) exemption applies.

For the encryption exemption, require a confidentiality breach of properly encrypted data and a scheduled reassessment. If availability was also lost, require verified restore from backup before the exemption can apply. If the key or encryption implementation may be compromised, or recoverability was not verified after an availability loss, the exemption does not apply and the high risk must be communicated. Record `subsequent_measures` only when the measures are already complete and documented, and use `disproportionate_effort` only when a public communication is planned; the assessment code sets `public_communication_required` for that case.

## 4. Notification Drafting, Sending and Late Reasons

```typescript
// src/breach/notify.ts
import { authorityDueAt, type Env } from './register';

export interface AuthorityContent {
  provision: 'Article 33(3)';
  incidentReference: string;
  nature: {
    breachType: string;
    categories: string;
    subjectsEstimate: number | null;
    recordsEstimate: number | null;
    figuresPending: boolean;
  };
  contact: string;
  likelyConsequences: string;
  measuresTakenOrProposed: string;
  furtherInformationExpected: boolean;
  phased: boolean;
}

export interface SubjectContent {
  provision: 'Article 34(2)';
  incidentReference: string;
  description: string;
  contact: string;
  likelyConsequences: string;
  measuresTakenOrProposed: string;
  publicCommunication: boolean;
}

type NotificationRow = {
  id: string;
  incident_id: string;
  channel: 'supervisory_authority' | 'uk_ico' | 'data_subject' | 'public' | 'processor';
  statutory_due_at: number | null;
  sent_at: number | null;
};

type AssessmentRow = {
  risk_outcome: 'unlikely_risk' | 'risk' | 'high_risk';
  sa_notification_required: number;
  subject_notification_required: number;
  public_communication_required: number;
  data_categories: string;
  subjects_estimate: number | null;
  records_estimate: number | null;
  likely_consequences: string;
  measures_taken_or_proposed: string;
  plain_language_description: string;
  subject_exemption: string;
};

export async function draftAuthorityNotification(
  env: Env,
  actor: string,
  input: {
    incidentId: string;
    channel: 'supervisory_authority' | 'uk_ico';
    phase: number;
    recipientRef: string;
    figuresPending: boolean;
    furtherInformationExpected: boolean;
  },
  now = Math.floor(Date.now() / 1000),
): Promise<{ notificationId: string; statutoryDueAt: number }> {
  if (!env.PRIVACY_CONTACT.trim()) throw new Error('PRIVACY_CONTACT is not configured');
  if (!Number.isInteger(input.phase) || input.phase < 1) throw new Error('invalid phase');
  if (!input.recipientRef.trim()) throw new Error('recipientRef is required');

  const incident = await env.DB.prepare(
    `SELECT id, reference, breach_type, awareness_at FROM breach_incidents WHERE id = ?`,
  )
    .bind(input.incidentId)
    .first<{ id: string; reference: string; breach_type: string; awareness_at: number }>();
  if (!incident) throw new Error('incident not found');

  const assessment = await env.DB.prepare(
    `SELECT risk_outcome, sa_notification_required, subject_notification_required,
            public_communication_required, data_categories, subjects_estimate,
            records_estimate, likely_consequences, measures_taken_or_proposed,
            plain_language_description, subject_exemption
       FROM breach_assessments
      WHERE incident_id = ?
      ORDER BY assessed_at DESC, created_at DESC
      LIMIT 1`,
  )
    .bind(incident.id)
    .first<AssessmentRow>();
  if (!assessment || assessment.sa_notification_required !== 1) {
    throw new Error('no assessment requires authority notification');
  }

  const content: AuthorityContent = {
    provision: 'Article 33(3)',
    incidentReference: incident.reference,
    nature: {
      breachType: incident.breach_type,
      categories: assessment.data_categories,
      subjectsEstimate: assessment.subjects_estimate,
      recordsEstimate: assessment.records_estimate,
      figuresPending: input.figuresPending,
    },
    contact: env.PRIVACY_CONTACT,
    likelyConsequences: assessment.likely_consequences,
    measuresTakenOrProposed: assessment.measures_taken_or_proposed,
    furtherInformationExpected: input.furtherInformationExpected,
    phased: input.phase > 1 || input.figuresPending || input.furtherInformationExpected,
  };

  const notificationId = crypto.randomUUID();
  const eventId = crypto.randomUUID();
  const dueAt = authorityDueAt(incident.awareness_at);

  await env.DB.batch([
    env.DB.prepare(
      `INSERT INTO breach_notifications
         (id, incident_id, channel, phase, recipient_ref, content_json,
          statutory_due_at, created_at, updated_at)
       VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)`,
    ).bind(
      notificationId,
      incident.id,
      input.channel,
      input.phase,
      input.recipientRef.trim(),
      JSON.stringify(content),
      dueAt,
      now,
      now,
    ),
    env.DB.prepare(
      `INSERT INTO breach_events
         (id, incident_id, occurred_at, event_type, actor, detail_ref)
       VALUES (?, ?, ?, 'notification_drafted', ?, ?)`,
    ).bind(eventId, incident.id, now, actor, notificationId),
  ]);

  return { notificationId, statutoryDueAt: dueAt };
}

export async function draftSubjectCommunication(
  env: Env,
  actor: string,
  input: {
    incidentId: string;
    recipientRef: string;
    publicCommunication: boolean;
    phase?: number;
  },
  now = Math.floor(Date.now() / 1000),
): Promise<{ notificationId: string }> {
  if (!env.PRIVACY_CONTACT.trim()) throw new Error('PRIVACY_CONTACT is not configured');
  if (!input.recipientRef.trim()) throw new Error('recipientRef is required');

  const incident = await env.DB.prepare(
    `SELECT id, reference FROM breach_incidents WHERE id = ?`,
  )
    .bind(input.incidentId)
    .first<{ id: string; reference: string }>();
  if (!incident) throw new Error('incident not found');

  const assessment = await env.DB.prepare(
    `SELECT risk_outcome, sa_notification_required, subject_notification_required,
            public_communication_required, data_categories, subjects_estimate,
            records_estimate, likely_consequences, measures_taken_or_proposed,
            plain_language_description, subject_exemption
       FROM breach_assessments
      WHERE incident_id = ?
      ORDER BY assessed_at DESC, created_at DESC
      LIMIT 1`,
  )
    .bind(incident.id)
    .first<AssessmentRow>();
  if (!assessment || assessment.risk_outcome !== 'high_risk') {
    throw new Error('subject communication requires a high-risk assessment');
  }
  const publicRequired = assessment.public_communication_required === 1;
  if (publicRequired !== input.publicCommunication) {
    throw new Error('publicCommunication must match the recorded exemption');
  }
  if (!publicRequired && assessment.subject_notification_required !== 1) {
    throw new Error('no subject communication is required for this assessment');
  }

  const content: SubjectContent = {
    provision: 'Article 34(2)',
    incidentReference: incident.reference,
    description: assessment.plain_language_description,
    contact: env.PRIVACY_CONTACT,
    likelyConsequences: assessment.likely_consequences,
    measuresTakenOrProposed: assessment.measures_taken_or_proposed,
    publicCommunication: publicRequired,
  };

  const notificationId = crypto.randomUUID();
  const eventId = crypto.randomUUID();
  const phase = input.phase ?? 1;

  await env.DB.batch([
    env.DB.prepare(
      `INSERT INTO breach_notifications
         (id, incident_id, channel, phase, recipient_ref, content_json,
          statutory_due_at, created_at, updated_at)
       VALUES (?, ?, ?, ?, ?, ?, NULL, ?, ?)`,
    ).bind(
      notificationId,
      incident.id,
      publicRequired ? 'public' : 'data_subject',
      phase,
      input.recipientRef.trim(),
      JSON.stringify(content),
      now,
      now,
    ),
    env.DB.prepare(
      `INSERT INTO breach_events
         (id, incident_id, occurred_at, event_type, actor, detail_ref)
       VALUES (?, ?, ?, 'notification_drafted', ?, ?)`,
    ).bind(eventId, incident.id, now, actor, notificationId),
  ]);

  return { notificationId };
}

export async function markNotificationSent(
  env: Env,
  actor: string,
  input: {
    notificationId: string;
    sentAt: number;
    sentReference: string;
    delayReason?: string | null;
  },
  now = Math.floor(Date.now() / 1000),
): Promise<void> {
  if (input.sentAt > now + 300) throw new Error('sentAt cannot be in the future');
  if (!input.sentReference.trim()) throw new Error('sentReference is required');

  const notification = await env.DB.prepare(
    `SELECT id, incident_id, channel, statutory_due_at, sent_at
       FROM breach_notifications WHERE id = ?`,
  )
    .bind(input.notificationId)
    .first<NotificationRow>();
  if (!notification) throw new Error('notification not found');
  if (notification.sent_at != null) throw new Error('notification already marked sent');

  const isAuthority = notification.channel === 'supervisory_authority' || notification.channel === 'uk_ico';
  const late = isAuthority && notification.statutory_due_at != null && input.sentAt > notification.statutory_due_at;
  if (late && (!input.delayReason || !input.delayReason.trim())) {
    throw new Error('late authority notifications require a delay reason');
  }

  const eventId = crypto.randomUUID();
  await env.DB.batch([
    env.DB.prepare(
      `UPDATE breach_notifications
          SET sent_at = ?, sent_reference = ?, delay_reason = ?, updated_at = ?
        WHERE id = ? AND sent_at IS NULL`,
    ).bind(
      input.sentAt,
      input.sentReference.trim(),
      input.delayReason?.trim() ?? null,
      now,
      notification.id,
    ),
    env.DB.prepare(
      `INSERT INTO breach_events
         (id, incident_id, occurred_at, event_type, actor, detail_ref)
       VALUES (?, ?, ?, ?, ?, ?)`,
    ).bind(
      eventId,
      notification.incident_id,
      now,
      late ? 'delay_explained' : 'notification_sent',
      actor,
      notification.id,
    ),
  ]);
}
```

Article 33(3)(a) numbers are "where possible": set `figuresPending` to `true` rather than inventing counts or blocking an urgent 72-hour notification. Send a phased notification under Article 33(4), then draft `phase: 2` with updated counts and measures. For subject communication, `draftSubjectCommunication` fails when no high-risk assessment exists and enforces that `publicCommunication` matches the recorded `disproportionate_effort` exemption; record the public URL or publication reference in `recipient_ref` and `sent_reference` when the communication goes out.

## 5. Closing the Incident and Bounded Retention

```typescript
// src/breach/close.ts
import type { Env } from './register';

export async function closeIncident(
  env: Env,
  actor: string,
  input: {
    incidentId: string;
    factsSummary: string;
    effectsSummary: string;
    remedialSummary: string;
    retainUntil: number;
  },
  now = Math.floor(Date.now() / 1000),
): Promise<void> {
  if (!input.factsSummary.trim() || !input.effectsSummary.trim() || !input.remedialSummary.trim()) {
    throw new Error('Article 33(5) facts, effects and remedial action are required');
  }
  if (!Number.isInteger(input.retainUntil) || input.retainUntil <= now) {
    throw new Error('retainUntil must be a future Unix timestamp');
  }

  const incident = await env.DB.prepare(
    `SELECT id, retain_until FROM breach_incidents WHERE id = ?`,
  )
    .bind(input.incidentId)
    .first<{ id: string; retain_until: number }>();
  if (!incident) throw new Error('incident not found');

  const pending = await env.DB.prepare(
    `SELECT
       (SELECT COUNT(*) FROM breach_assessments WHERE incident_id = ?) AS assessment_count,
       (SELECT COUNT(*) FROM breach_notifications
         WHERE incident_id = ?
           AND channel IN ('supervisory_authority', 'uk_ico', 'data_subject', 'public')
           AND sent_at IS NULL
           AND (channel = 'data_subject' OR channel = 'public' OR statutory_due_at IS NOT NULL)) AS pending_required`,
  )
    .bind(incident.id, incident.id)
    .first<{ assessment_count: number; pending_required: number }>();

  if (!pending || pending.assessment_count === 0) {
    throw new Error('at least one assessment is required before closing');
  }
  if (pending.pending_required > 0) {
    throw new Error('drafted notifications must be sent or removed before closing');
  }

  const eventId = crypto.randomUUID();
  await env.DB.batch([
    env.DB.prepare(
      `UPDATE breach_incidents
          SET facts_summary = ?, effects_summary = ?, remedial_summary = ?,
              status = 'closed', closed_at = ?, retain_until = ?, updated_at = ?
        WHERE id = ?`,
    ).bind(
      input.factsSummary.trim(),
      input.effectsSummary.trim(),
      input.remedialSummary.trim(),
      now,
      input.retainUntil,
      now,
      incident.id,
    ),
    env.DB.prepare(
      `INSERT INTO breach_events
         (id, incident_id, occurred_at, event_type, actor, detail_ref)
       VALUES (?, ?, ?, 'closed', ?, ?)`,
    ).bind(eventId, incident.id, now, actor, input.retainUntil.toString()),
  ]);
}
```

`retainUntil` is a policy decision, not a statutory constant. Derive it from the documented retention schedule (for example the limitation period for accountability or contract claims that applies to the controller, together with any sector-specific obligation) and keep it as short as the purpose allows. When the retention date arrives, purge the register row and linked evidence references; do not keep the full breach file indefinitely "for the regulator". D1 is not an immutable store: restrict write access to the incident and notification tables, revoke direct D1 console access from routine users, and archive an export to access-controlled storage if stronger integrity is needed.

## Anti-patterns

- **Using a four-tier severity scale as the legal test** — Article 33(1) asks whether the breach is unlikely to result in a risk; Article 34(1) asks whether it is likely to result in a high risk. Internal labels must map to those decisions with a recorded rationale.
- **Treating encrypted data as "not a breach"** — a lost encrypted device is still a breach to document; check key custody, encryption implementation and availability, and set a reassessment date.
- **Assuming hashed passwords are low risk** — record the hash construction and whether credentials can be reused elsewhere; fast unsalted hashes can enable cracking and account takeover.
- **Stopping the clock at the start of an investigation** — the 72-hour window runs from reasonable awareness; a late notification needs reasons for the delay, not a shifted timestamp.
- **Sending the full personal dataset to the regulator or affected users** — notifications need categories, approximate numbers, consequences and measures, not copies of the breached records.
- **Inventing counts to meet the deadline** — Article 33(3)(a) says "where possible"; use phased notification with `figuresPending: true` and supply updated numbers later.
- **Keeping the breach register forever** — Article 33(5) requires documentation, not indefinite retention; apply Article 5(1)(e) and a documented retention end date.
- **Storing the actor or notification recipient as free text without a source** — derive the actor from the authenticated admin session and keep recipient references minimal.

## Gotchas

- `awareness_at` is a legal fact, not an incident-management field. EDPB Guidelines 9/2022 explain that the controller is aware when it has a reasonable degree of certainty that a security incident compromised personal data; a processor breach is notified to the controller without undue delay under Article 33(2).
- The authority deadline is 72 continuous hours (`72 * 60 * 60` seconds), not three working days. If the deadline falls on a weekend or holiday, the obligation still runs; verify the competent authority's portal and submission route in advance.
- Phased notification does not extend the initial deadline: notify within 72 hours with the information available and explain what is still pending (Article 33(4)).
- Public communication under Article 34(3)(c) is not a free pass: it must be an equally effective way to inform data subjects, and the assessment must document why individual communication would involve disproportionate effort.
- The `encryption` exemption in this schema requires `backup_restore_verified` and a future `next_review_at`. EDPB Guidelines 9/2022 paragraphs 78–79 note that the risk can change if a key is later compromised and that losing the only copy of encrypted data is an availability breach.
- D1 `batch()` commits all statements in one SQLite transaction and rejects `BEGIN`, `COMMIT` or `ROLLBACK` in the batch. Never place transaction control statements inside `env.DB.batch([...])`.
- Do not log `content_json` or evidence references containing personal data to Workers Logs; log incident references and event types only.

## Verification

```sql
-- 1. Open incidents and the Article 33 72-hour deadline calculated from awareness.
SELECT reference, breach_type, status,
       datetime(awareness_at, 'unixepoch') AS aware_utc,
       datetime(awareness_at + 259200, 'unixepoch') AS authority_due_utc,
       CASE WHEN unixepoch('now') > awareness_at + 259200 THEN 'past-72h' ELSE 'within-72h' END AS clock_state
  FROM breach_incidents
 WHERE status NOT IN ('closed')
 ORDER BY awareness_at ASC;

-- 2. Assessments that require an authority notification with no sent notification recorded.
SELECT i.reference, a.risk_outcome,
       datetime(i.awareness_at + 259200, 'unixepoch') AS authority_due_utc,
       datetime(a.assessed_at, 'unixepoch') AS assessed_utc
  FROM breach_incidents i
  JOIN breach_assessments a ON a.incident_id = i.id
 WHERE a.sa_notification_required = 1
   AND NOT EXISTS (
     SELECT 1 FROM breach_notifications n
      WHERE n.incident_id = i.id
        AND n.channel IN ('supervisory_authority', 'uk_ico')
        AND n.sent_at IS NOT NULL
   )
 ORDER BY i.awareness_at ASC;

-- 3. Late authority notifications and the recorded reason for delay.
SELECT i.reference, n.channel, n.phase, n.sent_reference,
       datetime(n.sent_at, 'unixepoch') AS sent_utc,
       datetime(n.statutory_due_at, 'unixepoch') AS due_utc,
       n.delay_reason
  FROM breach_notifications n
  JOIN breach_incidents i ON i.id = n.incident_id
 WHERE n.statutory_due_at IS NOT NULL
   AND n.sent_at IS NOT NULL
   AND n.sent_at > n.statutory_due_at
 ORDER BY n.sent_at DESC;

-- 4. High-risk assessments whose subject or public communication is still unsent.
SELECT i.reference, a.risk_outcome, a.subject_exemption,
       a.subject_notification_required, a.public_communication_required
  FROM breach_incidents i
  JOIN breach_assessments a ON a.incident_id = i.id
 WHERE a.risk_outcome = 'high_risk'
   AND a.subject_notification_required = 1
   AND NOT EXISTS (
     SELECT 1 FROM breach_notifications n
      WHERE n.incident_id = i.id
        AND n.channel IN ('data_subject', 'public')
        AND n.sent_at IS NOT NULL
   )
 ORDER BY i.awareness_at ASC;

-- 5. Encryption exemptions due for reassessment.
SELECT i.reference, a.subject_exemption,
       datetime(a.next_review_at, 'unixepoch') AS review_due_utc
  FROM breach_assessments a
  JOIN breach_incidents i ON i.id = a.incident_id
 WHERE a.subject_exemption = 'encryption'
   AND a.next_review_at IS NOT NULL
   AND a.next_review_at <= unixepoch('now')
 ORDER BY a.next_review_at ASC;

-- 6. Closed incidents missing Article 33(5) facts, effects or remedial action, and retention dates reached.
SELECT reference, closed_at, retain_until
  FROM breach_incidents
 WHERE status = 'closed'
   AND (facts_summary IS NULL OR effects_summary IS NULL OR remedial_summary IS NULL)
 ORDER BY closed_at ASC;

SELECT reference, status,
       datetime(retain_until, 'unixepoch') AS retain_until_utc
  FROM breach_incidents
 WHERE retain_until <= unixepoch('now')
 ORDER BY retain_until ASC
 LIMIT 50;
```

## Related

- [GDPR Breach Notification — 72-Hour Rule](gdpr-breach-notification-72h.md)
- [GDPR Article 30 Records of Processing](gdpr-article-30-ropa-automation.md)
- [GDPR DPA and Standard Contractual Clauses](gdpr-dpa-standard-contractual-clauses.md)
- [GDPR Right to Erasure — Implementation Guide](gdpr-right-to-erasure-implementation.md)
- [Audit Log Mandatory](audit-log-mandatory.md)
- [Audit Log Immutable R2](workers-audit-log-immutable-r2.md)

## Sources

- Regulation (EU) 2016/679 (GDPR), official consolidated text: https://eur-lex.europa.eu/eli/reg/2016/679/oj
- EDPB Guidelines 9/2022 on personal data breach notification under GDPR (version 2.0, adopted 28 March 2023): https://www.edpb.europa.eu/documents/guidelines/guidelines-92022-on-personal-data-breach-notification-under-gdpr_en
- EDPB Guidelines 01/2021 on examples regarding personal data breach notification (version 2.0, adopted 14 December 2021): https://www.edpb.europa.eu/documents/guideline/guidelines-012021-on-examples-regarding-personal-data-breach-notification_en
- ICO — Personal data breaches: a guide: https://ico.org.uk/for-organisations/report-a-breach/personal-data-breach/personal-data-breaches-a-guide
- ICO — Report a data breach: https://ico.org.uk/for-organisations/report-a-breach/
- Cloudflare Workers documentation: https://developers.cloudflare.com/workers/
- Cloudflare D1 documentation: https://developers.cloudflare.com/d1/
- Cloudflare D1 — Define foreign keys: https://developers.cloudflare.com/d1/sql-api/foreign-keys/
