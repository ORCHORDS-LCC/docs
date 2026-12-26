# gdpr-dpo-role-requirements

**Issue:** Determining when a Data Protection Officer is mandatory and what the role requires
**Date:** 2026-08-11
**Status:** documented

## Status correction

Corrected on 2026-12-26 against Regulation (EU) 2016/679 (GDPR), in particular Articles 37, 38, 39 and 83(4)(a) and Recital 97, and Article 29 Working Party Guidelines on Data Protection Officers (WP243 rev.01, adopted 13 December 2016 and last revised and adopted 5 April 2017, endorsed by the EDPB).

Earlier revisions stated as a blanket rule that a DPO "cannot also be CISO/CTO who decides processing purposes", listed "serve as contact for data subjects on rights requests" as an Article 39 task, said DPO designation must be communicated with varying formal notification by Member State, and omitted the Article 38(1) no-instructions rule, the Article 38(2) resources and access duties, the Article 38(4) right of data subjects to contact the DPO and the Article 38(5) confidentiality obligation. Corrected positions:

- **Mandatory triggers (§ 37(1)(a)–(c))**: a DPO must be designated where (a) the processing is carried out by a public authority or body, except for courts acting in their judicial capacity; (b) the core activities of the controller or processor consist of processing operations which, by virtue of their nature, their scope and/or their purposes, require regular and systematic monitoring of data subjects on a large scale; or (c) the core activities of the controller or processor consist of processing on a large scale of Article 9 special-category data or Article 10 criminal-conviction and offences data. Core activities are not incidental processing tasks; large scale requires an assessment of number of data subjects, volume and range of data, duration and geographical extent.
- **Shared DPOs (§ 37(2)–(3))**: a group of undertakings may appoint a single DPO provided the DPO is easily accessible from each establishment; a public authority or body may designate a single DPO for several such authorities or bodies taking into account organisational structure and size.
- **Other cases (§ 37(4))**: in cases other than § 37(1), the controller or processor, or associations and other bodies representing categories of controllers or processors, may — or where required by Union or Member State law shall — designate a DPO; a DPO may act for such associations and bodies. National law may require DPOs in additional situations.
- **Voluntary designations**: where an organisation designates a DPO voluntarily, WP243 states that Articles 37 to 39 apply to the designation, position and tasks as if the designation had been mandatory. If an organisation employs privacy staff without a DPO designation, it should make clear they are not the DPO.
- **Qualifications and engagement (§ 37(5)–(6))**: designation is based on professional qualities, in particular expert knowledge of data protection law and practices and the ability to fulfil the Article 39 tasks; the DPO may be a staff member or fulfil the tasks under a service contract. The GDPR does not require a specific certification.
- **Publishing and communicating contact details (§ 37(7))**: the controller or processor must publish the DPO's contact details and communicate them to the supervisory authority. The Regulation does not require prior authorisation or approval of the designation, and Article 37(7) does not require the published contact details to include the DPO's name; however WP243 notes that communicating the DPO's name to the supervisory authority is essential for the DPO to act as contact point and recommends informing employees internally.
- **Involvement and support (§ 38(1)–(2))**: the DPO must be involved properly and in a timely manner in all issues relating to the protection of personal data; the controller and processor must support the DPO by providing resources necessary to perform the Article 39 tasks, access to personal data and processing operations, and the ability to maintain expert knowledge.
- **Independence (§ 38(3))**: the DPO must not receive instructions regarding the exercise of those tasks, must not be dismissed or penalised for performing them, and directly reports to the highest management level.
- **Identity of the role (§ 38(4))**: data subjects may contact the DPO regarding all issues related to processing of their personal data and to the exercise of their rights under the Regulation. This is not an Article 39 task; Article 39 lists the DPO's minimum tasks.
- **Confidentiality and other duties (§ 38(5)–(6))**: the DPO is bound by secrecy or confidentiality in accordance with Union or Member State law. The DPO may fulfil other tasks and duties only where they do not result in a conflict of interests; per WP243, the DPO cannot hold a position that leads them to determine the purposes and means of processing, and senior management roles such as chief executive, chief operating, chief financial, chief medical officer, head of marketing, head of human resources or head of IT may create conflicts depending on the organisation — assess case by case rather than applying a blanket title ban.
- **Tasks (§ 39(1)(a)–(e))**: (a) inform and advise the controller/processor and employees who carry out processing of their obligations; (b) monitor compliance with the Regulation, other Union/Member State data protection provisions and internal policies, including assignment of responsibilities, awareness-raising, training and related audits; (c) provide advice where requested as regards the DPIA and monitor its performance under Article 35; (d) cooperate with the supervisory authority; and (e) act as contact point for the supervisory authority on issues relating to processing, including the Article 36 prior consultation, and consult where appropriate on any other matter. Article 39(2) requires due regard to the risk associated with processing, taking into account the nature, scope, context and purposes of processing.
- **Role boundaries and accountability**: the controller remains responsible for compliance under Article 24; the DPO is not personally responsible for non-compliance. WP243 recommends that the controller document in writing why it did not follow DPO advice, including in a DPIA under Article 35(2). A DPO must not be instructed how to exercise tasks or the view to take.
- **Enforcement (§ 83(4)(a))**: infringements of controller and processor obligations under Articles 25 to 39 (including Articles 37–39) are subject to administrative fines of up to EUR 10,000,000 or, for an undertaking, up to 2% of total worldwide annual turnover of the preceding financial year, whichever is higher.
- **Code and links**: replaced the abbreviated trigger list and non-link references with a D1 trigger-assessment, designation, advice-log and conflict-review schema, TypeScript assessment and validation functions, relative links to existing compliance cards and official sources.

## Symptom / Use-case

A company appoints its Head of IT as "DPO" because they know security systems, does not publish contact details or tell the supervisory authority, and tells the DPO to sign off risk decisions approved by the executive team. A group subsidiary has its own monitoring product but shares the parent's DPO, while another business unit wants to use a privacy consultant without a DPO title. The team needs a documented Article 37 trigger analysis, a designation record with independence and conflict-of-interest checks, contact publication and supervisory authority communication evidence, task and advice logging with documented departures from advice, and periodic conflict reviews.

## Context

Key requirements in force on 26 December 2026:

- **Instrument**: Regulation (EU) 2016/679 (GDPR), Articles 37, 38 and 39, Article 24, Article 35(2), Article 83(4)(a) and Recital 97; WP243 rev.01.
- **Triggers**: public authority or body (except courts acting judicially); core activities requiring regular and systematic monitoring of data subjects on a large scale; core activities involving large-scale Article 9 special-category or Article 10 criminal-conviction data; Union/Member State law requirements.
- **Designation**: professional qualities and expert knowledge; staff member or service contract; shared DPO for a group or public authorities where accessible; voluntary designations are subject to Articles 37–39 per WP243.
- **Position**: timely involvement in all data protection issues; resources, access and training; no instructions; no dismissal or penalty; direct report to highest management; publish contact details and communicate to the supervisory authority; confidentiality; no conflicts of interest.
- **Tasks**: Article 39(1)(a)–(e), risk-based approach under Article 39(2); data subjects may contact the DPO under Article 38(4); controller remains accountable for compliance.
- **Evidence**: documented trigger analysis, designation and engagement record, contact publication and supervisory authority communication dates, conflict review, advice log and departure reasons, task monitoring.

---

## 1. Article 37 Trigger Assessment

```typescript
// src/gdpr/dpo.ts
export type DpoTriggerBasis = 'art37_1_a' | 'art37_1_b' | 'art37_1_c' | 'art37_4';

export interface DpoTriggerInput {
  publicAuthorityOrBody: boolean;
  courtActingJudicially: boolean;
  coreActivitiesRegularSystematicMonitoring: boolean;
  monitoringLargeScale: boolean;
  coreActivitiesLargeScaleArt9OrArt10: boolean;
  memberStateLawRequires: boolean;
}

export interface DpoTriggerResult {
  required: boolean;
  basis: DpoTriggerBasis[];
  rationale: string;
}

export function assessDpoRequirement(input: DpoTriggerInput): DpoTriggerResult {
  const basis: DpoTriggerBasis[] = [];
  if (input.publicAuthorityOrBody && !input.courtActingJudicially) basis.push('art37_1_a');
  if (input.coreActivitiesRegularSystematicMonitoring && input.monitoringLargeScale) basis.push('art37_1_b');
  if (input.coreActivitiesLargeScaleArt9OrArt10) basis.push('art37_1_c');
  if (input.memberStateLawRequires) basis.push('art37_4');

  return {
    required: basis.length > 0,
    basis,
    rationale: basis.length > 0
      ? `DPO designation required under ${basis.join(', ')}`
      : 'No Article 37(1) trigger or Member State law requirement recorded; document the analysis under Article 24 accountability',
  };
}

export type DpoTask = 'inform_advise' | 'monitor_compliance' | 'dpia_advice' | 'cooperate_sa' | 'sa_contact_point';

export const DPO_TASKS: Record<DpoTask, string> = {
  inform_advise: 'Art. 39(1)(a)',
  monitor_compliance: 'Art. 39(1)(b)',
  dpia_advice: 'Art. 39(1)(c)',
  cooperate_sa: 'Art. 39(1)(d)',
  sa_contact_point: 'Art. 39(1)(e)',
};
```

```sql
-- migrations/0001_gdpr_dpo.sql
CREATE TABLE IF NOT EXISTS gdpr_dpo_trigger_assessment (
  id TEXT PRIMARY KEY,
  assessed_on TEXT NOT NULL,
  assessed_by TEXT NOT NULL,
  public_authority_or_body INTEGER NOT NULL DEFAULT 0 CHECK (public_authority_or_body IN (0, 1)),
  court_acting_judicially INTEGER NOT NULL DEFAULT 0 CHECK (court_acting_judicially IN (0, 1)),
  core_regular_systematic_monitoring INTEGER NOT NULL DEFAULT 0 CHECK (core_regular_systematic_monitoring IN (0, 1)),
  monitoring_large_scale INTEGER NOT NULL DEFAULT 0 CHECK (monitoring_large_scale IN (0, 1)),
  core_large_scale_art9_or_art10 INTEGER NOT NULL DEFAULT 0 CHECK (core_large_scale_art9_or_art10 IN (0, 1)),
  member_state_law_requires INTEGER NOT NULL DEFAULT 0 CHECK (member_state_law_requires IN (0, 1)),
  dpo_required INTEGER NOT NULL CHECK (dpo_required IN (0, 1)),
  basis_json TEXT NOT NULL DEFAULT '[]',
  rationale TEXT NOT NULL,
  next_review_on TEXT
);

CREATE INDEX IF NOT EXISTS idx_gdpr_dpo_trigger_review ON gdpr_dpo_trigger_assessment(next_review_on);
```

## 2. DPO Designation, Independence and Conflict Checks

```typescript
// src/gdpr/dpo-designation.ts
import { assessDpoRequirement, type DpoTriggerInput } from './dpo';

export interface TriggerAssessmentInput extends DpoTriggerInput {
  assessedOn: string;
  assessedBy: string;
  nextReviewOn?: string;
}

export async function recordTriggerAssessment(
  input: TriggerAssessmentInput,
  db: D1Database,
): Promise<{ id: string; required: boolean }> {
  const result = assessDpoRequirement(input);
  const id = crypto.randomUUID();
  await db.prepare(`
    INSERT INTO gdpr_dpo_trigger_assessment
      (id, assessed_on, assessed_by, public_authority_or_body, court_acting_judicially,
       core_regular_systematic_monitoring, monitoring_large_scale, core_large_scale_art9_or_art10,
       member_state_law_requires, dpo_required, basis_json, rationale, next_review_on)
    VALUES (?1, ?2, ?3, ?4, ?5, ?6, ?7, ?8, ?9, ?10, ?11, ?12, ?13)
  `).bind(
    id,
    input.assessedOn,
    input.assessedBy,
    input.publicAuthorityOrBody ? 1 : 0,
    input.courtActingJudicially ? 1 : 0,
    input.coreActivitiesRegularSystematicMonitoring ? 1 : 0,
    input.monitoringLargeScale ? 1 : 0,
    input.coreActivitiesLargeScaleArt9OrArt10 ? 1 : 0,
    input.memberStateLawRequires ? 1 : 0,
    result.required ? 1 : 0,
    JSON.stringify(result.basis),
    result.rationale,
    input.nextReviewOn ?? null,
  ).run();
  return { id, required: result.required };
}

export type DpoEngagement = 'staff_member' | 'service_contract';

export interface DpoDesignationInput {
  dpoName: string;
  engagement: DpoEngagement;
  providerName?: string;
  contactEmail: string;
  contactPhone: string;
  designatedOn: string;
  otherDuties: string[];
  conflictAssessment: string;
  conflictFree: boolean;
  nextConflictReviewOn: string;
}

export function validateDesignation(input: DpoDesignationInput): string[] {
  const defects: string[] = [];
  if (input.dpoName.trim().length < 2) defects.push('dpoName');
  if (!input.contactEmail.includes('@')) defects.push('contactEmail');
  if (input.contactPhone.trim().length < 5) defects.push('contactPhone');
  if (input.engagement === 'service_contract' && !input.providerName?.trim()) defects.push('providerName');
  if (input.conflictAssessment.trim().length < 20) defects.push('conflictAssessment');
  if (!input.conflictFree) defects.push('conflictFree');
  if (input.otherDuties.length > 0 && input.conflictAssessment.trim().length < 20) {
    defects.push('otherDuties conflict assessment');
  }
  return defects;
}

export async function recordDpoDesignation(
  input: DpoDesignationInput,
  db: D1Database,
): Promise<string> {
  const defects = validateDesignation(input);
  if (defects.length > 0) throw new Error(`DPO designation invalid: ${defects.join(', ')}`);
  const id = crypto.randomUUID();
  await db.prepare(`
    INSERT INTO gdpr_dpo_designation
      (id, dpo_name, engagement, provider_name, contact_email, contact_phone,
       designated_on, other_duties_json, conflict_assessment, conflict_free,
       next_conflict_review_on, status)
    VALUES (?1, ?2, ?3, ?4, ?5, ?6, ?7, ?8, ?9, ?10, ?11, 'active')
  `).bind(
    id,
    input.dpoName.trim(),
    input.engagement,
    input.providerName?.trim() ?? '',
    input.contactEmail.trim(),
    input.contactPhone.trim(),
    input.designatedOn,
    JSON.stringify(input.otherDuties),
    input.conflictAssessment.trim(),
    input.conflictFree ? 1 : 0,
    input.nextConflictReviewOn,
  ).run();
  return id;
}

export async function recordDpoContactPublication(
  designationId: string,
  publishedOn: string,
  saCommunicatedOn: string,
  db: D1Database,
): Promise<void> {
  await db.prepare(`
    UPDATE gdpr_dpo_designation
    SET published_on = ?1, sa_communicated_on = ?2
    WHERE id = ?3
  `).bind(publishedOn, saCommunicatedOn, designationId).run();
}
```

```sql
CREATE TABLE IF NOT EXISTS gdpr_dpo_designation (
  id TEXT PRIMARY KEY,
  dpo_name TEXT NOT NULL,
  engagement TEXT NOT NULL CHECK (engagement IN ('staff_member', 'service_contract')),
  provider_name TEXT NOT NULL DEFAULT '',
  contact_email TEXT NOT NULL,
  contact_phone TEXT NOT NULL,
  designated_on TEXT NOT NULL,
  published_on TEXT,
  sa_communicated_on TEXT,
  other_duties_json TEXT NOT NULL DEFAULT '[]',
  conflict_assessment TEXT NOT NULL,
  conflict_free INTEGER NOT NULL CHECK (conflict_free IN (0, 1)),
  next_conflict_review_on TEXT NOT NULL,
  status TEXT NOT NULL DEFAULT 'active' CHECK (status IN ('active', 'replaced', 'ended'))
);

CREATE TABLE IF NOT EXISTS gdpr_dpo_conflict_review (
  id TEXT PRIMARY KEY,
  designation_id TEXT NOT NULL REFERENCES gdpr_dpo_designation(id),
  reviewed_on TEXT NOT NULL,
  reviewer TEXT NOT NULL,
  outcome TEXT NOT NULL CHECK (outcome IN ('no_conflict', 'mitigated', 'conflict_removed')),
  notes TEXT NOT NULL DEFAULT '',
  next_review_on TEXT NOT NULL
);

CREATE INDEX IF NOT EXISTS idx_gdpr_dpo_designation_status ON gdpr_dpo_designation(status);
CREATE INDEX IF NOT EXISTS idx_gdpr_dpo_conflict_designation ON gdpr_dpo_conflict_review(designation_id);
```

## 3. Advice Log and Departure Reasons

```typescript
// src/gdpr/dpo-advice.ts
import { DPO_TASKS, type DpoTask } from './dpo';

export interface AdviceInput {
  designationId: string;
  topic: 'dpia' | 'breach' | 'transfer' | 'other';
  task: DpoTask;
  reference: string;
  adviceGivenAt: string;
  controllerFollowed: boolean;
  departureReason?: string;
}

export async function recordDpoAdvice(input: AdviceInput, db: D1Database): Promise<string> {
  if (!input.reference.trim()) throw new Error('Record the advice reference');
  if (!input.controllerFollowed && (input.departureReason ?? '').trim().length < 20) {
    throw new Error('Document in writing why the controller did not follow DPO advice');
  }
  const id = crypto.randomUUID();
  await db.prepare(`
    INSERT INTO gdpr_dpo_advice_log
      (id, designation_id, topic, task_citation, reference, advice_given_at,
       controller_followed, departure_reason)
    VALUES (?1, ?2, ?3, ?4, ?5, ?6, ?7, ?8)
  `).bind(
    id,
    input.designationId,
    input.topic,
    DPO_TASKS[input.task],
    input.reference.trim(),
    input.adviceGivenAt,
    input.controllerFollowed ? 1 : 0,
    input.departureReason?.trim() ?? '',
  ).run();
  return id;
}

export interface ConflictReviewInput {
  designationId: string;
  reviewedOn: string;
  reviewer: string;
  outcome: 'no_conflict' | 'mitigated' | 'conflict_removed';
  notes: string;
  nextReviewOn: string;
}

export async function recordConflictReview(input: ConflictReviewInput, db: D1Database): Promise<void> {
  await db.batch([
    db.prepare(`
      INSERT INTO gdpr_dpo_conflict_review
        (id, designation_id, reviewed_on, reviewer, outcome, notes, next_review_on)
      VALUES (?1, ?2, ?3, ?4, ?5, ?6, ?7)
    `).bind(
      crypto.randomUUID(),
      input.designationId,
      input.reviewedOn,
      input.reviewer.trim(),
      input.outcome,
      input.notes.trim(),
      input.nextReviewOn,
    ),
    db.prepare(`
      UPDATE gdpr_dpo_designation
      SET next_conflict_review_on = ?1
      WHERE id = ?2
    `).bind(input.nextReviewOn, input.designationId),
  ]);
}
```

```sql
CREATE TABLE IF NOT EXISTS gdpr_dpo_advice_log (
  id TEXT PRIMARY KEY,
  designation_id TEXT NOT NULL REFERENCES gdpr_dpo_designation(id),
  topic TEXT NOT NULL CHECK (topic IN ('dpia', 'breach', 'transfer', 'other')),
  task_citation TEXT NOT NULL,
  reference TEXT NOT NULL,
  advice_given_at TEXT NOT NULL,
  controller_followed INTEGER NOT NULL CHECK (controller_followed IN (0, 1)),
  departure_reason TEXT NOT NULL DEFAULT ''
);

CREATE INDEX IF NOT EXISTS idx_gdpr_dpo_advice_designation ON gdpr_dpo_advice_log(designation_id);
```

## 4. Operating the DPO Role and Reviewing Triggers

```typescript
// workers/dpo-review-cron.ts
interface Env {
  DPO_DB: D1Database;
  DPO_ADMIN_WEBHOOK_URL: string;
}

export default {
  async scheduled(_event: ScheduledEvent, env: Env): Promise<void> {
    const { results } = await env.DPO_DB.prepare(`
      SELECT d.id, d.dpo_name, d.next_conflict_review_on, t.next_review_on AS trigger_review_on
      FROM gdpr_dpo_designation d
      LEFT JOIN gdpr_dpo_trigger_assessment t
        ON t.dpo_required = 1
      WHERE d.status = 'active'
        AND (
          julianday(d.next_conflict_review_on) <= julianday('now', '+30 days')
          OR (t.next_review_on IS NOT NULL AND julianday(t.next_review_on) <= julianday('now', '+30 days'))
        )
      ORDER BY d.next_conflict_review_on ASC
    `).all();

    if (!results.length) return;

    await fetch(env.DPO_ADMIN_WEBHOOK_URL, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({
        alert: 'GDPR DPO review due',
        count: results.length,
        items: results,
      }),
    });
  },
} satisfies ExportedHandler<Env>;
```

```sql
-- Required trigger assessments with no active DPO designation
SELECT t.id, t.assessed_on, t.basis_json
FROM gdpr_dpo_trigger_assessment t
WHERE t.dpo_required = 1
  AND NOT EXISTS (SELECT 1 FROM gdpr_dpo_designation d WHERE d.status = 'active');
```

## Anti-patterns

- Treating a Head of IT, CISO, CTO or other executive as DPO by title without checking whether the role determines the purposes and means of processing or creates another conflict of interest.
- Appointing a DPO without documenting the Article 37 trigger analysis or the designation basis, or labelling privacy staff as DPO without applying Articles 37–39.
- Failing to publish the DPO's contact details and communicate them to the supervisory authority, or refusing to give the DPO resources, access and training.
- Instructing the DPO what conclusions to reach, pressuring the DPO to approve a DPIA, or penalising the DPO for dissenting advice; document any departure from the DPO's advice.
- Treating the DPO as personally responsible for compliance failures; the controller remains accountable under Article 24.
- Listing the Article 38(4) data-subject contact role as if it were an Article 39 task while omitting one of the five Article 39(1)(a)–(e) tasks.
- Ignoring conflicts of interest because the DPO holds "only" another operational role that influences processing decisions.
- Assuming one DPO per legal entity is always required or, conversely, that a group DPO is automatically accessible from every establishment.

## Gotchas

- Article 37(1)(a) covers public authorities and bodies except courts acting in their judicial capacity; national law determines what counts as a public authority or body.
- "Large scale" is not defined numerically in the GDPR: consider the number of data subjects (specific number or proportion of population), volume and range of data, duration/permanence, and geographical extent, as well as regular and systematic monitoring.
- The Article 37(1)(c) trigger covers large-scale special categories under Article 9 or criminal convictions and offences under Article 10; check both.
- A group of undertakings may share a DPO only if the DPO is easily accessible from each establishment; public authorities may share one taking account of structure and size.
- Voluntary DPOs: WP243 says Articles 37–39 apply as if the designation were mandatory. If there is no DPO, staff handling privacy should not be given the DPO title or held out as DPO.
- Article 37(7) requires publishing contact details (the name is not mandatory for the public) and communicating them to the supervisory authority; WP243 says communicating the DPO's name to the supervisory authority is essential for the contact-point role. No prior authorisation of the designation is required.
- Article 38(3) protects the DPO from instructions, dismissal and penalties for performing DPO tasks, and requires direct reporting to the highest management level; dismissal for other lawful reasons remains governed by national labour law.
- Conflicts of interest are case-by-case: a DPO may hold other duties if they do not determine purposes and means or otherwise conflict; senior management, marketing, HR and IT leadership roles may conflict.
- If the controller disagrees with DPO advice on a DPIA, document written reasons in the DPIA documentation (WP243); the DPO should be able to make a dissenting opinion clear to the highest management level and decision-makers.
- The DPO acts as contact point for the supervisory authority including Article 36 prior consultation and may consult the supervisory authority where appropriate, notwithstanding the confidentiality obligation.

## Verification

```sql
-- Required trigger assessments without an active DPO designation
SELECT t.id, t.assessed_on, t.basis_json
FROM gdpr_dpo_trigger_assessment t
WHERE t.dpo_required = 1
  AND NOT EXISTS (SELECT 1 FROM gdpr_dpo_designation d WHERE d.status = 'active');

-- Active designations missing contact publication or supervisory authority communication
SELECT id, dpo_name, published_on, sa_communicated_on
FROM gdpr_dpo_designation
WHERE status = 'active'
  AND (published_on IS NULL OR sa_communicated_on IS NULL);

-- Active designations with a recorded conflict
SELECT id, dpo_name, conflict_assessment
FROM gdpr_dpo_designation
WHERE status = 'active' AND conflict_free = 0;

-- Designations with other duties but no meaningful conflict assessment
SELECT id, dpo_name, other_duties_json
FROM gdpr_dpo_designation
WHERE other_duties_json NOT IN ('[]', '') AND trim(conflict_assessment) = '';

-- Advice not followed without a documented departure reason
SELECT id, designation_id, topic, reference
FROM gdpr_dpo_advice_log
WHERE controller_followed = 0 AND trim(departure_reason) = '';

-- Active designations overdue for a conflict review
SELECT id, dpo_name, next_conflict_review_on
FROM gdpr_dpo_designation
WHERE status = 'active' AND julianday(next_conflict_review_on) < julianday('now');

-- Trigger assessments overdue for review
SELECT id, assessed_on, next_review_on
FROM gdpr_dpo_trigger_assessment
WHERE next_review_on IS NOT NULL AND julianday(next_review_on) < julianday('now');

-- Designations with no recorded conflict review
SELECT d.id, d.dpo_name
FROM gdpr_dpo_designation d
WHERE d.status = 'active'
  AND NOT EXISTS (SELECT 1 FROM gdpr_dpo_conflict_review r WHERE r.designation_id = d.id);
```

```bash
# List active DPO designations and publication dates
npx wrangler d1 execute DPO_DB --command \
  "SELECT id, dpo_name, engagement, published_on, sa_communicated_on FROM gdpr_dpo_designation WHERE status = 'active'"
```

## Related

- [GDPR Privacy Notice Template](gdpr-privacy-notice-template.md)
- [GDPR Article 30 RoPA Automation](gdpr-article-30-ropa-automation.md)
- [GDPR Article 35 DPIA High-Risk Processing Workers](gdpr-article-35-dpia-high-risk-processing-workers.md)
- [GDPR Breach Notification 72h](gdpr-breach-notification-72h.md)
- [GDPR Data Subject Rights API](gdpr-data-subject-rights-api.md)
- [GDPR Consent Management](gdpr-consent-management.md)
- [GDPR Legitimate Interest Assessment](gdpr-legitimate-interest-assessment.md)
- [GDPR Data Retention Policy](gdpr-data-retention-policy.md)

## Sources

- Regulation (EU) 2016/679 (GDPR), official consolidated text: https://eur-lex.europa.eu/eli/reg/2016/679/oj
- WP243 rev.01, Article 29 Working Party Guidelines on Data Protection Officers ('DPOs'): https://ec.europa.eu/newsroom/article29/items/612048
- EDPB endorsed WP29 guidelines page: https://www.edpb.europa.eu/endorsed-wp29-guidelines_en
- Cloudflare Workers documentation: https://developers.cloudflare.com/workers/
- Cloudflare Workers Cron Triggers documentation: https://developers.cloudflare.com/workers/configuration/cron-triggers/
- Cloudflare D1 documentation: https://developers.cloudflare.com/d1/
