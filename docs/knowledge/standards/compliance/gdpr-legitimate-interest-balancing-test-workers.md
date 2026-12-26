# GDPR Legitimate Interest Balancing Test on Cloudflare Workers

- **Date:** 2026-08-22
- **Author:** example.com
- **Status:** production

## Status correction

Corrected on 2026-12-26 against Regulation (EU) 2016/679 (GDPR) Articles 5(1)(a), 5(2), 6(1)(f), 6(1) second subparagraph, 6(4), 9(2), 10, 12(3)–(4), 13(1)(c)–(d), 14(2)(b), 21, 30 and 35, Recital 47, Directive 2002/58/EC, EDPB Guidelines 1/2024 on processing of personal data based on Article 6(1)(f) GDPR version 2.0 (adopted 10 November 2026; version 1.0 adopted 8 October 2024), WP29 Opinion 06/2014 (WP217), and Cloudflare D1, R2 and Queues documentation.

Earlier revisions described EDPB Guidelines 1/2024 without its version and adoption date, said Article 21 gives an "absolute right to object" to every legitimate-interest processing, deleted data automatically on an objection, let a boolean `compellingGroundOverride` from the caller decide an override, described DPO sign-off as a requirement for every LIA, treated a fixed `expiresAt` as a statutory LIA expiry, and claimed LIA records themselves satisfy the Article 30 RoPA. Corrected positions:

- **Three cumulative conditions (§ 6(1)(f))**: the controller must establish (1) a legitimate interest that is lawful, clearly articulated, real and present (of the controller or a third party), (2) necessity of the processing for that interest, with less intrusive alternatives considered, and (3) that data subject interests, rights and freedoms do not take precedence, taking into account the nature of the data, impact, reasonable expectations and safeguards. The assessment is per processing/purpose, performed before processing, documented under Article 5(2), and not a "last resort" or automatic fallback (EDPB Guidelines 1/2024 v2.0; WP217). Article 6(1) second subparagraph excludes public authorities acting in the performance of their tasks.
- **Current guidance version**: EDPB Guidelines 1/2024 version 2.0 was adopted on 10 November 2026 after public consultation (version 1.0 was adopted on 8 October 2024 for consultation). It builds on but adopts the EDPB's position beyond WP217 and addresses fraud prevention, direct marketing, network and information security, children, public authorities and the relationship with data subject rights. Cite the version used in the assessment.
- **Children, special categories and DPIA**: children are a factor requiring heightened protection and attention to reasonable expectations, not an absolute bar. Article 6(1)(f) alone does not authorise Article 9 special-category data or Article 10 criminal data; a separate Article 9(2)/Article 10 condition is required. High-risk processing may require an Article 35 DPIA; a DPIA and a LIA are separate documents that can reference each other.
- **Article 21 is not absolute for general legitimate interest**: for processing based on Article 6(1)(e) or (f), Article 21(1) gives the data subject the right to object at any time, on grounds relating to their particular situation, including profiling based on those provisions. After an objection the controller must stop unless it demonstrates compelling legitimate grounds that override the data subject's interests, rights and freedoms, or grounds for legal claims. The burden is on the controller and "compelling" is a higher threshold than the original LIA (EDPB Guidelines 1/2024 v2.0 section 3.4). Only Article 21(2)–(3) direct-marketing objection is unconditional and cannot be overridden; Article 21(4) requires the right to be brought explicitly to the data subject's attention at the latest at the first communication, separately from other information.
- **Other objections and ePrivacy**: Article 21(5) allows automated means in information society services; Article 21(6) provides the research/statistics public-interest exception; electronic marketing and terminal-equipment access are additionally governed by the ePrivacy Directive and national law. A direct-marketing objection requires an immediate stop for that purpose, not a balancing review.
- **Do not delete data as an automatic objection response**: an objection is a restriction/cessation of processing for that purpose, not a substitute for Article 17 erasure. Deleting evidence needed for legal claims or security can destroy the controller's ability to demonstrate compliance; conversely, keeping processing active while an objection is "pending DPO review" violates the stop-unless-compelling rule. Record the objection, block the subject's processing for that purpose immediately, then decide within the Article 12(3) one-month period whether compelling grounds permit an override, and notify the data subject with reasons if refusing (§ 12(4)).
- **No caller-supplied override boolean**: `compellingGroundOverride: true` in an API call is not evidence. The override decision must be a separate, authenticated act recorded with the individual's particular situation, the compelling grounds, the evidence and the decision maker; it must be impossible to override a direct-marketing objection.
- **DPO role**: the controller decides the LIA; the DPO, where designated, must be involved properly and in a timely manner and monitors DPIAs, but the GDPR does not require the DPO to sign or approve every LIA. Record the decision maker and any DPO advice. An HMAC signature generated inside the same Worker proves little if the key is shared with the application; use an append-only version history, access controls and controlled evidence storage.
- **Review is trigger-based, not a statutory expiry**: neither Article 6(1)(f) nor the guidance prescribes a fixed annual expiry. Set review triggers for changes in purpose, data categories, scale, recipients, technology, legal framework, safeguards, complaints, objections or DPIA outcome, and an internal periodic review interval. A gate may require a current reviewed assessment as an internal control, but do not describe the date as a legal expiry.
- **LIA and RoPA/DPIA**: a LIA is evidence of the Article 6(1)(f) assessment, not the Article 30 record of processing. Reference the RoPA entry in `ropa_ref`; keep Article 30(1) contents in the RoPA and link any DPIA under Article 35.
- **Code and links**: replaced the in-place `lia_records` table, unchecked HMAC field, caller-supplied deletion handler and placeholder D1 commands with versioned assessment, safeguard, objection and review tables; TypeScript for assessment recording and superseding, a subject-level objection block, documented override decisions and review alerts; relative links; and official sources.

## Symptom / Use-case

A social platform relies on legitimate interest for fraud detection and abuse signals. The old gate checked only a `lia_records` row with `balancing_outcome = 'approved'` and `expires_at > now`; it never checked whether the data subject had objected. When an objection arrived, the handler deleted all fraud signals for the subject and returned "upheld", destroying evidence of ongoing abuse while a second path accepted a caller-supplied `compellingGroundOverride: true` and kept processing without recording reasons. The assessment was overwritten in place on every review, so the history of what the DPO reviewed and when was lost. A data subject complains that their objection was ignored, and the regulator asks for the assessment, the balancing analysis, the safeguards, the objection record and the response date. The team needs versioned LIA records, a subject-level objection block that stops processing immediately, a documented override process, and review triggers with evidence.

## Context

Key requirements in force on 26 December 2026:

- **Article 6(1)(f)**: three cumulative conditions; public-authority exclusion; legitimate interest cannot justify disproportionate or unexpected processing; transparency under Articles 13(1)(d) and 14(2)(b) requires the specific interest to be stated.
- **EDPB Guidelines 1/2024 v2.0**: adopted 10 November 2026; applies to fraud prevention, direct marketing, network and information security and other contexts, and explains reasonable expectations, safeguards and objections.
- **Article 21**: general objection to Article 6(1)(e)/(f) processing (stop unless compelling grounds) versus unconditional direct-marketing objection (Articles 21(2)–(3)); notice requirements in Article 21(4); automated means in Article 21(5); research/statistics exception in Article 21(6).
- **Article 12(3)–(4)**: respond to rights requests without undue delay and within one month (two-month extension with notice and reasons); give reasons for refusal and information on complaint and judicial remedy.
- **Article 30 and 35**: RoPA records purposes, bases, categories, recipients and retention; DPIA addresses high-risk processing separately.
- **Storage and security**: keep assessment and objection evidence under Article 5(1)(e) and Article 32; restrict access to assessment documents.

## 1. Versioned Assessment, Safeguard, Objection and Review Schema

```sql
-- migrations/0001_lia_register.sql
CREATE TABLE IF NOT EXISTS lia_assessments (
  id                     TEXT PRIMARY KEY,
  purpose_code           TEXT NOT NULL,
  version_label          TEXT NOT NULL,
  legitimate_interest    TEXT NOT NULL,
  necessity_analysis     TEXT NOT NULL,
  balancing_analysis     TEXT NOT NULL,
  safeguards_summary     TEXT NOT NULL,
  ropa_ref               TEXT NOT NULL,
  direct_marketing       INTEGER NOT NULL DEFAULT 0 CHECK (direct_marketing IN (0, 1)),
  children_involved      INTEGER NOT NULL DEFAULT 0 CHECK (children_involved IN (0, 1)),
  special_category       INTEGER NOT NULL DEFAULT 0 CHECK (special_category IN (0, 1)),
  criminal_data          INTEGER NOT NULL DEFAULT 0 CHECK (criminal_data IN (0, 1)),
  high_risk              INTEGER NOT NULL DEFAULT 0 CHECK (high_risk IN (0, 1)),
  article9_condition_ref TEXT,
  article10_basis_ref    TEXT,
  dpia_ref               TEXT,
  outcome                TEXT NOT NULL CHECK (outcome IN ('approved', 'rejected')),
  approved_by            TEXT NOT NULL,
  approved_at            INTEGER NOT NULL,
  next_review_at         INTEGER NOT NULL,
  superseded_at          INTEGER,
  document_ref           TEXT NOT NULL,
  created_at             INTEGER NOT NULL,
  UNIQUE (purpose_code, version_label),
  CHECK (next_review_at > approved_at),
  CHECK (special_category = 0 OR article9_condition_ref IS NOT NULL),
  CHECK (criminal_data = 0 OR article10_basis_ref IS NOT NULL),
  CHECK (high_risk = 0 OR dpia_ref IS NOT NULL)
);
CREATE INDEX IF NOT EXISTS idx_lia_purpose_active
  ON lia_assessments(purpose_code, outcome, superseded_at, approved_at DESC);
CREATE INDEX IF NOT EXISTS idx_lia_review
  ON lia_assessments(outcome, superseded_at, next_review_at);

CREATE TABLE IF NOT EXISTS lia_safeguards (
  id            TEXT PRIMARY KEY,
  assessment_id TEXT NOT NULL REFERENCES lia_assessments(id),
  measure_type  TEXT NOT NULL CHECK (measure_type IN (
                  'minimisation', 'pseudonymisation', 'access_control',
                  'retention', 'transparency', 'opt_out', 'other'
                )),
  description   TEXT NOT NULL,
  implemented   INTEGER NOT NULL DEFAULT 0 CHECK (implemented IN (0, 1)),
  evidence_ref  TEXT,
  created_at    INTEGER NOT NULL
);
CREATE INDEX IF NOT EXISTS idx_lia_safeguards_assessment
  ON lia_safeguards(assessment_id);

CREATE TABLE IF NOT EXISTS lia_objections (
  id                    TEXT PRIMARY KEY,
  subject_ref           TEXT NOT NULL,
  purpose_code          TEXT NOT NULL,
  direct_marketing      INTEGER NOT NULL DEFAULT 0 CHECK (direct_marketing IN (0, 1)),
  requested_at          INTEGER NOT NULL,
  grounds_summary       TEXT NOT NULL,
  status                TEXT NOT NULL CHECK (status IN ('pending', 'upheld', 'overridden')),
  decision_reason       TEXT,
  override_evidence_ref TEXT,
  decided_by            TEXT,
  decided_at            INTEGER,
  response_sent_at      INTEGER,
  response_due_at       INTEGER NOT NULL
);
CREATE INDEX IF NOT EXISTS idx_lia_objections_subject
  ON lia_objections(subject_ref, purpose_code, requested_at DESC);
CREATE INDEX IF NOT EXISTS idx_lia_objections_status
  ON lia_objections(status, response_due_at);

CREATE TABLE IF NOT EXISTS lia_reviews (
  id            TEXT PRIMARY KEY,
  assessment_id TEXT NOT NULL REFERENCES lia_assessments(id),
  review_trigger TEXT NOT NULL CHECK (review_trigger IN (
                   'scheduled', 'change', 'objection', 'complaint',
                   'dpia', 'legal_change', 'safeguard_change'
                 )),
  reviewed_at   INTEGER NOT NULL,
  reviewer      TEXT NOT NULL,
  outcome       TEXT NOT NULL CHECK (outcome IN ('continue', 'update', 'stop')),
  notes         TEXT NOT NULL,
  next_review_at INTEGER,
  created_at    INTEGER NOT NULL
);
CREATE INDEX IF NOT EXISTS idx_lia_reviews_assessment
  ON lia_reviews(assessment_id, reviewed_at DESC);
```

An approved assessment is current only when `outcome = 'approved'`, `superseded_at IS NULL` and it is the latest approved version for the purpose. `next_review_at` is an internal review deadline, not a statutory expiry; the code below blocks the purpose when review is overdue and emits alerts before expiry. `response_due_at` records the Article 12(3) one-month response target for each objection, computed in code so month arithmetic is visible and testable.

## 2. Assessment Recording and Runtime Gate

```typescript
// src/lia/store.ts
export interface Env {
  LIA_DB: D1Database;
  LIA_DOCUMENTS: R2Bucket;
  LIA_QUEUE: Queue<{ type: 'review_due'; purposeCode: string; assessmentId: string; nextReviewAt: number }>;
}

export interface AssessmentInput {
  purposeCode: string;
  versionLabel: string;
  legitimateInterest: string;
  necessityAnalysis: string;
  balancingAnalysis: string;
  safeguardsSummary: string;
  ropaRef: string;
  directMarketing: boolean;
  childrenInvolved: boolean;
  specialCategory: boolean;
  criminalData: boolean;
  highRisk: boolean;
  article9ConditionRef?: string | null;
  article10BasisRef?: string | null;
  dpiaRef?: string | null;
  outcome: 'approved' | 'rejected';
  approvedBy: string;
  nextReviewAt: number;
  documentRef: string;
  safeguards: Array<{
    measureType: 'minimisation' | 'pseudonymisation' | 'access_control' | 'retention' | 'transparency' | 'opt_out' | 'other';
    description: string;
    implemented: boolean;
    evidenceRef?: string | null;
  }>;
}

function nonEmpty(value: string, field: string): string {
  const trimmed = value.trim();
  if (!trimmed) throw new Error(`missing ${field}`);
  return trimmed;
}

export async function recordLiaAssessment(
  env: Env,
  input: AssessmentInput,
  now = Math.floor(Date.now() / 1000),
): Promise<{ assessmentId: string }> {
  if (!Number.isSafeInteger(input.nextReviewAt) || input.nextReviewAt <= now) {
    throw new Error('nextReviewAt must be a future Unix timestamp in seconds');
  }
  if (input.specialCategory && !input.article9ConditionRef?.trim()) {
    throw new Error('article9ConditionRef required for special-category processing');
  }
  if (input.criminalData && !input.article10BasisRef?.trim()) {
    throw new Error('article10BasisRef required for criminal data');
  }
  if (input.highRisk && !input.dpiaRef?.trim()) {
    throw new Error('dpiaRef required for high-risk processing');
  }
  const document = await env.LIA_DOCUMENTS.head(input.documentRef);
  if (!document) throw new Error('LIA evidence document not found');

  const assessmentId = crypto.randomUUID();
  const statements: D1PreparedStatement[] = [
    env.LIA_DB.prepare(
      `UPDATE lia_assessments
          SET superseded_at = ?
        WHERE purpose_code = ? AND outcome = 'approved' AND superseded_at IS NULL`,
    ).bind(now, input.purposeCode),
    env.LIA_DB.prepare(
      `INSERT INTO lia_assessments
         (id, purpose_code, version_label, legitimate_interest, necessity_analysis,
          balancing_analysis, safeguards_summary, ropa_ref, direct_marketing,
          children_involved, special_category, criminal_data, high_risk,
          article9_condition_ref, article10_basis_ref, dpia_ref, outcome,
          approved_by, approved_at, next_review_at, document_ref, created_at)
       VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)`,
    ).bind(
      assessmentId,
      nonEmpty(input.purposeCode, 'purposeCode'),
      nonEmpty(input.versionLabel, 'versionLabel'),
      nonEmpty(input.legitimateInterest, 'legitimateInterest'),
      nonEmpty(input.necessityAnalysis, 'necessityAnalysis'),
      nonEmpty(input.balancingAnalysis, 'balancingAnalysis'),
      nonEmpty(input.safeguardsSummary, 'safeguardsSummary'),
      nonEmpty(input.ropaRef, 'ropaRef'),
      input.directMarketing ? 1 : 0,
      input.childrenInvolved ? 1 : 0,
      input.specialCategory ? 1 : 0,
      input.criminalData ? 1 : 0,
      input.highRisk ? 1 : 0,
      input.article9ConditionRef?.trim() || null,
      input.article10BasisRef?.trim() || null,
      input.dpiaRef?.trim() || null,
      input.outcome,
      nonEmpty(input.approvedBy, 'approvedBy'),
      now,
      input.nextReviewAt,
      nonEmpty(input.documentRef, 'documentRef'),
      now,
    ),
  ];

  for (const safeguard of input.safeguards) {
    statements.push(
      env.LIA_DB.prepare(
        `INSERT INTO lia_safeguards
           (id, assessment_id, measure_type, description, implemented, evidence_ref, created_at)
         VALUES (?, ?, ?, ?, ?, ?, ?)`,
      ).bind(
        crypto.randomUUID(),
        assessmentId,
        safeguard.measureType,
        nonEmpty(safeguard.description, 'safeguard description'),
        safeguard.implemented ? 1 : 0,
        safeguard.evidenceRef?.trim() || null,
        now,
      ),
    );
  }

  await env.LIA_DB.batch(statements);
  return { assessmentId };
}
```

```typescript
// src/lia/gate.ts
import type { Env } from './store';

export class LiaGateError extends Error {
  constructor(public purposeCode: string, public reason: string) {
    super(`LIA gate blocked '${purposeCode}': ${reason}`);
  }
}

interface ActiveAssessment {
  id: string;
  version_label: string;
  direct_marketing: number;
  next_review_at: number;
}

export async function assertLiaApproved(
  env: Env,
  subjectRef: string,
  purposeCode: string,
  now = Math.floor(Date.now() / 1000),
): Promise<{ assessmentId: string; versionLabel: string }> {
  const assessment = await env.LIA_DB.prepare(
    `SELECT id, version_label, direct_marketing, next_review_at
       FROM lia_assessments
      WHERE purpose_code = ? AND outcome = 'approved' AND superseded_at IS NULL
      ORDER BY approved_at DESC
      LIMIT 1`,
  ).bind(purposeCode).first<ActiveAssessment>();

  if (!assessment) throw new LiaGateError(purposeCode, 'no approved assessment');
  if (assessment.next_review_at <= now) {
    throw new LiaGateError(purposeCode, 'review overdue');
  }

  // Any pending or upheld objection blocks processing immediately. Direct
  // marketing objections are never overridable.
  const objection = await env.LIA_DB.prepare(
    `SELECT id, status, direct_marketing
       FROM lia_objections
      WHERE subject_ref = ? AND purpose_code = ?
        AND status IN ('pending', 'upheld')
      ORDER BY requested_at DESC
      LIMIT 1`,
  ).bind(subjectRef, purposeCode).first<{
    id: string;
    status: string;
    direct_marketing: number;
  }>();

  if (objection) {
    throw new LiaGateError(
      purposeCode,
      objection.status === 'pending' ? 'objection pending review' : 'objection upheld',
    );
  }

  if (assessment.direct_marketing === 1) {
    const anyDirectMarketingObjection = await env.LIA_DB.prepare(
      `SELECT id FROM lia_objections
        WHERE subject_ref = ? AND purpose_code = ? AND direct_marketing = 1
        LIMIT 1`,
    ).bind(subjectRef, purposeCode).first<{ id: string }>();
    if (anyDirectMarketingObjection) {
      throw new LiaGateError(purposeCode, 'direct-marketing objection is unconditional');
    }
  }

  return { assessmentId: assessment.id, versionLabel: assessment.version_label };
}
```

## 3. Objection Intake, Documented Decision and Review Alerts

```typescript
// src/lia/objections.ts
import type { Env } from './store';
import { LiaGateError } from './gate';

function addOneMonth(epochSeconds: number): number {
  const date = new Date(epochSeconds * 1000);
  const day = date.getUTCDate();
  const targetMonth = date.getUTCMonth() + 1;
  const result = new Date(Date.UTC(date.getUTCFullYear(), targetMonth, 1, date.getUTCHours(), date.getUTCMinutes(), date.getUTCSeconds()));
  const lastDay = new Date(Date.UTC(result.getUTCFullYear(), result.getUTCMonth() + 1, 0)).getUTCDate();
  result.setUTCDate(Math.min(day, lastDay));
  return Math.floor(result.getTime() / 1000);
}

export async function handleObjection(
  env: Env,
  subjectRef: string,
  purposeCode: string,
  groundsSummary: string,
  now = Math.floor(Date.now() / 1000),
): Promise<{ objectionId: string; status: 'pending' | 'upheld'; responseDueAt: number }> {
  const assessment = await env.LIA_DB.prepare(
    `SELECT direct_marketing FROM lia_assessments
      WHERE purpose_code = ? AND outcome = 'approved' AND superseded_at IS NULL
      ORDER BY approved_at DESC LIMIT 1`,
  ).bind(purposeCode).first<{ direct_marketing: number }>();

  if (!assessment) throw new LiaGateError(purposeCode, 'no approved assessment');

  const directMarketing = assessment.direct_marketing === 1;
  const objectionId = crypto.randomUUID();
  const status = directMarketing ? 'upheld' : 'pending';
  const responseDueAt = addOneMonth(now);

  await env.LIA_DB.prepare(
    `INSERT INTO lia_objections
       (id, subject_ref, purpose_code, direct_marketing, requested_at,
        grounds_summary, status, decided_at, response_due_at)
     VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)`,
  ).bind(
    objectionId,
    subjectRef,
    purposeCode,
    directMarketing ? 1 : 0,
    now,
    nonEmpty(groundsSummary, 'groundsSummary'),
    status,
    directMarketing ? now : null,
    responseDueAt,
  ).run();

  // Processing is blocked by assertLiaApproved from this commit onward. For
  // direct marketing the status is final and no balancing review is needed.
  return { objectionId, status, responseDueAt };
}

function nonEmpty(value: string, field: string): string {
  const trimmed = value.trim();
  if (!trimmed) throw new Error(`missing ${field}`);
  return trimmed;
}

export async function decideObjection(
  env: Env,
  objectionId: string,
  decision: 'upheld' | 'overridden',
  reason: string,
  decidedBy: string,
  overrideEvidenceRef: string | null = null,
  now = Math.floor(Date.now() / 1000),
): Promise<void> {
  const objection = await env.LIA_DB.prepare(
    `SELECT direct_marketing, status FROM lia_objections WHERE id = ?`,
  ).bind(objectionId).first<{ direct_marketing: number; status: string }>();
  if (!objection) throw new Error('objection not found');

  if (objection.direct_marketing === 1 && decision === 'overridden') {
    throw new Error('direct-marketing objection cannot be overridden');
  }
  if (decision === 'overridden' && (!overrideEvidenceRef?.trim() || !reason.trim())) {
    throw new Error('overrides require a reason and evidence reference');
  }

  await env.LIA_DB.prepare(
    `UPDATE lia_objections
        SET status = ?, decision_reason = ?, override_evidence_ref = ?,
            decided_by = ?, decided_at = ?
      WHERE id = ? AND status = 'pending'`,
  ).bind(
    decision,
    nonEmpty(reason, 'reason'),
    overrideEvidenceRef?.trim() || null,
    nonEmpty(decidedBy, 'decidedBy'),
    now,
    objectionId,
  ).run();
}

export async function markObjectionResponseSent(
  env: Env,
  objectionId: string,
  now = Math.floor(Date.now() / 1000),
): Promise<void> {
  await env.LIA_DB.prepare(
    `UPDATE lia_objections SET response_sent_at = ?
      WHERE id = ? AND status IN ('upheld', 'overridden')`,
  ).bind(now, objectionId).run();
}

export async function auditLiaReviews(
  env: Env,
  now = Math.floor(Date.now() / 1000),
): Promise<number> {
  const warningWindow = now + 30 * 24 * 60 * 60;
  const { results } = await env.LIA_DB.prepare(
    `SELECT id, purpose_code, next_review_at
       FROM lia_assessments
      WHERE outcome = 'approved' AND superseded_at IS NULL
        AND next_review_at <= ?
      ORDER BY next_review_at ASC`,
  ).bind(warningWindow).all<{
    id: string;
    purpose_code: string;
    next_review_at: number;
  }>();

  for (const row of results) {
    await env.LIA_QUEUE.send({
      type: 'review_due',
      purposeCode: row.purpose_code,
      assessmentId: row.id,
      nextReviewAt: row.next_review_at,
    });
  }
  return results.length;
}

export async function recordReview(
  env: Env,
  assessmentId: string,
  trigger: 'scheduled' | 'change' | 'objection' | 'complaint' | 'dpia' | 'legal_change' | 'safeguard_change',
  reviewer: string,
  outcome: 'continue' | 'update' | 'stop',
  notes: string,
  nextReviewAt: number | null,
  now = Math.floor(Date.now() / 1000),
): Promise<void> {
  await env.LIA_DB.prepare(
    `INSERT INTO lia_reviews
       (id, assessment_id, review_trigger, reviewed_at, reviewer, outcome, notes, next_review_at, created_at)
     VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)`,
  ).bind(
    crypto.randomUUID(),
    assessmentId,
    trigger,
    now,
    nonEmpty(reviewer, 'reviewer'),
    outcome,
    nonEmpty(notes, 'notes'),
    nextReviewAt,
    now,
  ).run();
}
```

The runtime gate does not delete data on objection; it blocks processing for that subject and purpose until `decideObjection` records an outcome. If an override is recorded, the data subject must still receive a reasoned response within Article 12(3) and be told of the right to complain and seek a judicial remedy; the Article 12(4) reasons should match `decision_reason`. If the controller cannot demonstrate compelling grounds, the objection is upheld and processing stays stopped.

## Anti-patterns

- A single blanket LIA for "platform operations", "security" or "product improvement". Each purpose needs its own three-part assessment, and a new purpose needs a new or updated assessment.
- Using legitimate interest to avoid ePrivacy consent for analytics cookies or tracking, or to justify processing that users would not reasonably expect and that has no transparency or opt-out.
- Treating an objection as an erasure request and deleting all evidence automatically, or treating it as a support ticket and continuing processing while it is pending. Stop processing for that purpose unless and until compelling grounds are documented.
- Accepting a `compellingGroundOverride` boolean from the same client request that records the objection, or allowing a direct-marketing objection to be overridden.
- Recording a DPO as "approver" when the DPO has not been involved; the controller owns the decision, and DPO advice should be documented as advice.
- Overwriting the old assessment in place. Keep versions, superseded_at and the evidence document that was actually approved.
- Treating `next_review_at` as a legal expiry or sending review reminders only after the date has passed. Use advance alerts and block only according to the documented internal policy.

## Gotchas

- `next_review_at` uses Unix seconds; JavaScript `Date.now()` returns milliseconds. Convert once at the boundary and keep all columns in seconds.
- A `pending` objection blocks processing immediately in the gate. If the team needs an emergency security exception while reviewing, record a specific, time-bound compelling-grounds decision with evidence; do not add a generic "security" bypass.
- For a purpose that also touches special-category or criminal data, the Article 9(2) or Article 10 condition is separate from Article 6(1)(f); the schema enforces a reference but a reference alone does not prove the condition applies.
- If the assessment changes because of a new recipient, data source or safeguard, supersede the old version and reference the review trigger in `lia_reviews`; do not edit the old record.
- Direct-marketing objections include profiling related to direct marketing; stop that profiling as well as the sending, and check ePrivacy and national electronic-marketing rules.
- Reasonable expectations are assessed against the average data subject and the specific relationship, not merely whether the privacy notice mentions the processing (EDPB Guidelines 1/2024 v2.0 section 2.3.3).
- Do not include raw objection grounds containing health or other special-category data in logs; `grounds_summary` should be minimised and access-controlled.

## Verification

```sql
-- 1. Current approved assessments, review dates and overdue reviews.
SELECT purpose_code, version_label, approved_by, approved_at,
       datetime(approved_at, 'unixepoch') AS approved_utc,
       datetime(next_review_at, 'unixepoch') AS next_review_utc,
       CASE WHEN next_review_at <= unixepoch('now') THEN 'overdue' ELSE 'scheduled' END AS review_state
  FROM lia_assessments
 WHERE outcome = 'approved' AND superseded_at IS NULL
 ORDER BY next_review_at ASC;

-- 2. Pending objections and their response deadline.
SELECT id, subject_ref, purpose_code, requested_at,
       datetime(response_due_at, 'unixepoch') AS response_due_utc,
       CASE WHEN response_due_at <= unixepoch('now') THEN 'overdue' ELSE 'open' END AS response_state
  FROM lia_objections
 WHERE status = 'pending'
 ORDER BY response_due_at ASC;

-- 3. Objections with no recorded decision or a direct-marketing override.
SELECT id, purpose_code, direct_marketing, status, decided_at, decision_reason
  FROM lia_objections
 WHERE (status = 'overridden' AND (decision_reason IS NULL OR override_evidence_ref IS NULL))
    OR (direct_marketing = 1 AND status = 'overridden');

-- 4. Safeguards claimed in current assessments that are not implemented.
SELECT a.purpose_code, a.version_label, s.measure_type, s.description, s.implemented
  FROM lia_safeguards s
  JOIN lia_assessments a ON a.id = s.assessment_id
 WHERE a.outcome = 'approved' AND a.superseded_at IS NULL
   AND s.implemented = 0
 ORDER BY a.purpose_code, s.measure_type;
```

## Related

- [GDPR Legitimate Interest Assessment](gdpr-legitimate-interest-assessment.md)
- [GDPR Lawful Basis — Workers D1 Consent Event Log & Consent Gate Middleware](gdpr-lawful-basis-workers-d1-consent.md)
- [GDPR Consent Withdrawal Cascade — D1 + Workers](gdpr-consent-withdrawal-cascade-d1-workers.md)
- [GDPR Article 30 RoPA Automation](gdpr-article-30-ropa-automation.md)
- [GDPR Article 35 DPIA High-Risk Processing Workers](gdpr-article-35-dpia-high-risk-processing-workers.md)
- [GDPR Data Subject Rights API](gdpr-data-subject-rights-api.md)
- [GDPR Privacy Notice Template](gdpr-privacy-notice-template.md)
- [GDPR Data Retention Policy](gdpr-data-retention-policy.md)

## Sources

- Regulation (EU) 2016/679 (GDPR), official consolidated text: https://eur-lex.europa.eu/eli/reg/2016/679/oj
- Directive 2002/58/EC (ePrivacy Directive), consolidated text: https://eur-lex.europa.eu/eli/dir/2002/58/oj
- EDPB Guidelines 1/2024 on processing of personal data based on Article 6(1)(f) GDPR, version 2.0 (10 November 2026): https://www.edpb.europa.eu/system/files/2026-11/edpb_guidelines_202401_legitimateinterest_v2_en.pdf
- EDPB Guidelines 1/2024 on processing of personal data based on Article 6(1)(f) GDPR — document page and previous versions: https://www.edpb.europa.eu/documents/guidelines/guidelines-12024-on-processing-of-personal-data-based-on-article-61f-gdpr_en
- Article 29 Working Party Opinion 06/2014 on the notion of legitimate interests of the data controller (WP217): https://ec.europa.eu/justice/article-29/documentation/opinion-recommendation/files/2014/wp217_en.pdf
- Cloudflare D1 Database API: https://developers.cloudflare.com/d1/worker-api/d1-database/
- Cloudflare R2 documentation: https://developers.cloudflare.com/r2/
- Cloudflare Queues documentation: https://developers.cloudflare.com/queues/
