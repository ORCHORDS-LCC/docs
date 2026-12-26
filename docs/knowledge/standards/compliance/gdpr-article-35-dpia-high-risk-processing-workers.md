# GDPR Article 35 DPIA for High-Risk Processing with Cloudflare Workers

Date: 2026-08-23 / Author: example.com / Status: production

## Status correction

Corrected on 2026-12-26 against Regulation (EU) 2016/679 (GDPR), in particular Articles 4(7), 9(1), 10, 35 and 36, and WP248 rev.01 (Article 29 Working Party Guidelines on Data Protection Impact Assessment, adopted 4 April 2017 and last revised and adopted on 4 October 2017, endorsed by the EDPB).

Earlier revisions attributed the nine DPIA criteria to "EDPB Guidelines 09/2022" and said those guidelines replaced WP248; the nine criteria and the "two criteria" rule are in WP248 rev.01, while EDPB Guidelines 9/2022 concern personal data breach notification. They paraphrased Article 35(3) loosely, treated two criteria as a hard threshold and one criterion as never sufficient, presented Article 35(3) as the only mandatory trigger, gave the DPO a "sign-off" that approves the DPIA, said the Article 36 clock is suspended only after DPA acknowledgement, omitted the six-week extension and the list, subject-view, legal-basis and review provisions, referenced `dpia_art36_log` without creating it, and cited sources without URLs. Corrected positions:

- **When a DPIA is required (§ 35(1), (3), (4))**: a DPIA must be carried out prior to processing where a type of processing, in particular using new technologies and taking into account the nature, scope, context and purposes, is likely to result in a high risk to the rights and freedoms of natural persons. Article 35(3) makes a DPIA mandatory in particular for (a) a systematic and extensive evaluation of personal aspects based on automated processing, including profiling, and on which decisions are based that produce legal effects or similarly significantly affect the person; (b) large-scale processing of Article 9(1) special-category data or Article 10 criminal-conviction data; and (c) systematic monitoring of a publicly accessible area on a large scale. Article 35(4) requires each supervisory authority to establish and publish a list of processing operations requiring a DPIA. The Article 35(3) list is non-exhaustive ("in particular").
- **Nine WP248 criteria**: (1) evaluation or scoring, including profiling and predicting; (2) automated decision-making with legal or similar significant effect; (3) systematic monitoring; (4) sensitive data or data of a highly personal nature; (5) data processed on a large scale; (6) matching or combining datasets; (7) data concerning vulnerable data subjects; (8) innovative use or applying new technological or organisational solutions; (9) processing that prevents data subjects from exercising a right or using a service or a contract.
- **Threshold is not mechanical**: WP248 rev.01 states that in most cases a controller can consider that processing meeting two criteria requires a DPIA, that meeting more criteria makes high risk more likely regardless of the measures envisaged, and that in some cases a single criterion can require a DPIA. A screening record must therefore document a one-criterion decision rather than treating it as never sufficient, and an Article 35(4) list entry or a likely-high-risk finding under Article 35(1) requires a DPIA even with fewer than two criteria.
- **SA lists (§ 35(4)–(6))**: supervisory authorities must publish the list of processing operations subject to a DPIA and may publish a list of operations for which no DPIA is required. Before adopting either list, the competent supervisory authority applies the Article 63 consistency mechanism where the list involves processing related to offering goods or services to data subjects, monitoring their behaviour in several Member States, or may substantially affect the free movement of personal data in the Union.
- **Content (§ 35(7))**: at least a systematic description of the envisaged processing operations and purposes, including the legitimate interest pursued where applicable; an assessment of necessity and proportionality in relation to the purposes; an assessment of the risks to the rights and freedoms of data subjects; and the measures envisaged to address the risks, including safeguards, security measures and mechanisms to demonstrate compliance, taking into account the rights and legitimate interests of data subjects and other persons concerned. A single assessment may address a set of similar processing operations that present similar high risks (§ 35(1)).
- **DPO advice is not sign-off (§ 35(2), § 39(1)(c))**: the controller must seek the advice of the DPO, where designated, when carrying out the DPIA, and the DPO monitors DPIA performance. The controller remains responsible for the DPIA and must document the DPO's advice and its own decision separately; a DPO "approval" does not substitute for controller accountability.
- **Codes of conduct (§ 35(8))**: compliance with approved Article 40 codes of conduct by the relevant controller or processor must be taken into due account in assessing the impact of the processing operations.
- **Data subject views (§ 35(9))**: where appropriate, the controller must seek the views of data subjects or their representatives on the intended processing, without prejudice to protection of commercial or public interests or the security of processing operations. Record either the views gathered or the justification for not seeking them.
- **Legal-basis carve-out (§ 35(10))**: where processing under Article 6(1)(c) or (e) has a legal basis in Union or Member State law that regulates the specific operation(s) and a DPIA was already carried out as part of a general impact assessment in the context of adopting that legal basis, § 35(1)–(7) do not apply unless Member States deem a prior DPIA necessary. This is a narrow carve-out, not a general exemption for processing under law.
- **Review (§ 35(11))**: where necessary, the controller must review the DPIA to assess whether processing is performed in accordance with it, at least when the risk represented by the processing operations changes. A fixed periodic review interval is an internal policy choice, not a GDPR deadline.
- **Prior consultation (§ 36(1)–(3))**: where the DPIA indicates that processing would result in a high risk in the absence of measures taken by the controller to mitigate the risk, the controller must consult the supervisory authority prior to processing; WP248 reads this as applying where residual risk remains high after the planned measures. The controller must provide the supervisory authority with the responsibilities of controllers, joint controllers and processors (where applicable), the purposes and means of the intended processing, the measures and safeguards to protect data subjects' rights and freedoms, the DPO contact details (where applicable), the DPIA, and any other information the authority requests.
- **Article 36 clock (§ 36(2))**: where the supervisory authority is of the opinion that the intended processing would infringe the Regulation, in particular where the controller has insufficiently identified or mitigated the risk, it must provide written advice within up to eight weeks of receipt of the consultation request; that period may be extended by six weeks (up to 14 weeks) taking into account complexity, and any extension must be notified to the controller within one month of receipt together with the reasons for the delay. The periods may be suspended until the supervisory authority has obtained information it has requested for the purposes of the consultation. The authority may use its Article 58 powers, and Member State law may require prior authorisation for public-interest processing (§ 36(5)).
- **No invented DPA-acknowledgement suspension rule**: the Article 36(2) suspension runs while the authority awaits requested information; the extension notice is due within one month of receipt, not tied to an acknowledgement date.
- **Schema and links**: the Article 36 log table is now created (`gdpr_dpia_art36_log`); the former `dpias` and `dpia_risks` tables were replaced by five `gdpr_dpia*` tables; Related links resolve to existing cards and Sources carry official URLs.

## Symptom / Use-case

A product team plans to launch a Workers feature that profiles customers in real time, scores behaviour or monitors a public space at scale. They ask legal for a DPIA at the end of the sprint, produce a narrative document, call a passing score "low risk", and start processing while still waiting for the supervisory authority to answer a consultation email. The team needs a screening step that records the Article 35(3) triggers, the published supervisory authority list and the nine WP248 criteria; a DPIA record covering Article 35(7) content with a documented risk matrix; separate records of DPO advice, controller decision and data subject views; a review trigger tied to risk changes; and an accurate Article 36 consultation log that tracks the eight-week period, the six-week extension, the one-month extension notice and any suspension while the authority awaits requested information.

## Context

Key requirements in force on 26 December 2026:

- **Instrument**: Regulation (EU) 2016/679 (GDPR), Articles 35 and 36, read with Articles 4(7), 9(1), 10, 39(1)(c) and 63.
- **Before processing**: the DPIA is carried out prior to processing (§ 35(1)); a single assessment may cover similar operations with similar high risks.
- **Triggers**: Article 35(1) likely-high-risk processing, the Article 35(3) cases, the supervisory authority's Article 35(4) list and the WP248 rev.01 nine criteria (two criteria in most cases, one criterion in some cases).
- **DPO**: advice must be sought where a DPO is designated (§ 35(2)); the DPIA remains the controller's responsibility and the DPO monitors its performance (§ 39(1)(c)).
- **Content**: Article 35(7)(a)–(d) description, necessity and proportionality, risks, and measures; Article 35(8) codes of conduct taken into due account; Article 35(9) views of data subjects where appropriate.
- **Review**: Article 35(11) review at least on a change of risk; periodic review is internal practice.
- **Consultation**: Article 36 prior consultation when residual risk remains high; Article 36(2) periods and suspension; Article 36(3) submission package.
- **Evidence**: processing description, screening basis, risk matrix before and after mitigation, DPO advice reference, controller decision, subject-view record or justification, consultation record and review dates.

---

## 1. Screening and Trigger Assessment

```typescript
// src/gdpr/dpia.ts
export const DPIA_CRITERIA = {
  evaluation_scoring: 'Evaluation or scoring, including profiling and predicting',
  automated_decisions: 'Automated decision-making with legal or similarly significant effect',
  systematic_monitoring: 'Systematic monitoring',
  sensitive_data: 'Sensitive data or data of a highly personal nature',
  large_scale: 'Data processed on a large scale',
  matching_combining: 'Matching or combining datasets',
  vulnerable_subjects: 'Data concerning vulnerable data subjects',
  innovative_technology: 'Innovative use or applying new technological or organisational solutions',
  blocking_rights: 'Processing that prevents data subjects from exercising a right or using a service or a contract',
} as const;

export type DpiaCriterion = keyof typeof DPIA_CRITERIA;
export type Art35_3Case = 'a' | 'b' | 'c';
export type ScreeningOutcome = 'required' | 'not_required' | 'needs_assessment';

export interface ScreeningInput {
  onSaList: boolean;
  art35_3Cases: Art35_3Case[];
  likelyHighRisk: boolean;
  criteria: DpiaCriterion[];
  singleCriterionSufficient?: boolean;
  singleCriterionNote?: string;
}

export interface ScreeningResult {
  outcome: ScreeningOutcome;
  basis: Array<'sa_list' | 'art_35_3' | 'likely_high_risk' | 'wp248_two_criteria' | 'wp248_one_criterion'>;
  criteriaFound: DpiaCriterion[];
  rationale: string;
}

export function screenDpia(input: ScreeningInput): ScreeningResult {
  const criteriaFound = [...new Set(input.criteria)];
  const basis: ScreeningResult['basis'] = [];
  if (input.onSaList) basis.push('sa_list');
  if (new Set(input.art35_3Cases).size > 0) basis.push('art_35_3');
  if (input.likelyHighRisk) basis.push('likely_high_risk');
  if (criteriaFound.length >= 2) basis.push('wp248_two_criteria');

  const singleNote = input.singleCriterionNote?.trim() ?? '';
  if (criteriaFound.length === 1 && input.singleCriterionSufficient === true && singleNote.length >= 20) {
    basis.push('wp248_one_criterion');
  }

  if (basis.length > 0) {
    return {
      outcome: 'required',
      basis,
      criteriaFound,
      rationale: `DPIA required (${basis.join(', ')}); ${criteriaFound.length} WP248 criteria recorded`,
    };
  }

  if (criteriaFound.length === 1) {
    return {
      outcome: 'needs_assessment',
      basis,
      criteriaFound,
      rationale: 'One WP248 criterion present: document why a DPIA is or is not required, or check the SA list under Article 35(4)',
    };
  }

  return {
    outcome: 'not_required',
    basis,
    criteriaFound,
    rationale: 'No Article 35(3) case, SA list entry, likely-high-risk finding or WP248 criterion recorded',
  };
}
```

```sql
-- migrations/0001_gdpr_dpia.sql
CREATE TABLE IF NOT EXISTS gdpr_dpia (
  id TEXT PRIMARY KEY,
  title TEXT NOT NULL,
  processing_owner TEXT NOT NULL,
  dpo_name TEXT NOT NULL DEFAULT '',
  dpo_contact TEXT NOT NULL DEFAULT '',
  created_at TEXT NOT NULL DEFAULT (datetime('now')),
  status TEXT NOT NULL DEFAULT 'screening' CHECK (
    status IN ('screening', 'not_required', 'draft', 'in_review', 'art36_required', 'approved', 'rejected', 'retired')
  ),
  processing_description TEXT NOT NULL,
  purposes TEXT NOT NULL,
  lawful_basis TEXT NOT NULL,
  necessity_assessment TEXT NOT NULL DEFAULT '',
  proportionality_assessment TEXT NOT NULL DEFAULT '',
  residual_risk TEXT CHECK (residual_risk IS NULL OR residual_risk IN ('low', 'medium', 'high')),
  dpo_advice_at TEXT,
  dpo_advice_ref TEXT NOT NULL DEFAULT '',
  controller_decision TEXT CHECK (controller_decision IS NULL OR controller_decision IN ('approved', 'rejected', 'art36_required')),
  controller_decided_by TEXT,
  controller_decided_at TEXT,
  legal_basis_carve_out TEXT NOT NULL DEFAULT 'none' CHECK (legal_basis_carve_out IN ('none', 'art_6_1_c', 'art_6_1_e')),
  legal_basis_carve_out_ref TEXT NOT NULL DEFAULT '',
  review_interval_days INTEGER NOT NULL DEFAULT 730 CHECK (review_interval_days >= 30),
  last_reviewed_on TEXT,
  next_review_on TEXT
);

CREATE TABLE IF NOT EXISTS gdpr_dpia_screening (
  id TEXT PRIMARY KEY,
  dpia_id TEXT NOT NULL REFERENCES gdpr_dpia(id),
  screened_at TEXT NOT NULL DEFAULT (datetime('now')),
  screened_by TEXT NOT NULL,
  on_sa_list INTEGER NOT NULL DEFAULT 0 CHECK (on_sa_list IN (0, 1)),
  art35_3_a INTEGER NOT NULL DEFAULT 0 CHECK (art35_3_a IN (0, 1)),
  art35_3_b INTEGER NOT NULL DEFAULT 0 CHECK (art35_3_b IN (0, 1)),
  art35_3_c INTEGER NOT NULL DEFAULT 0 CHECK (art35_3_c IN (0, 1)),
  likely_high_risk INTEGER NOT NULL DEFAULT 0 CHECK (likely_high_risk IN (0, 1)),
  criteria_json TEXT NOT NULL DEFAULT '[]',
  criteria_count INTEGER NOT NULL DEFAULT 0,
  single_criterion_sufficient INTEGER NOT NULL DEFAULT 0 CHECK (single_criterion_sufficient IN (0, 1)),
  single_criterion_note TEXT NOT NULL DEFAULT '',
  outcome TEXT NOT NULL CHECK (outcome IN ('required', 'not_required', 'needs_assessment')),
  rationale TEXT NOT NULL
);

CREATE INDEX IF NOT EXISTS idx_gdpr_dpia_status ON gdpr_dpia(status);
CREATE INDEX IF NOT EXISTS idx_gdpr_dpia_review ON gdpr_dpia(next_review_on);
CREATE INDEX IF NOT EXISTS idx_gdpr_dpia_screening_dpia ON gdpr_dpia_screening(dpia_id);
```

## 2. DPIA Record, Risk Assessment and Mitigations

```typescript
// src/gdpr/dpia-record.ts
import { screenDpia, type ScreeningInput, type ScreeningResult } from './dpia';

export interface NewDpiaInput {
  title: string;
  processingOwner: string;
  dpoName?: string;
  dpoContact?: string;
  processingDescription: string;
  purposes: string;
  lawfulBasis: string;
  screening: ScreeningInput;
  screenedBy: string;
  reviewIntervalDays?: number;
}

export async function createDpia(
  input: NewDpiaInput,
  db: D1Database,
): Promise<{ id: string; screening: ScreeningResult }> {
  const screening = screenDpia(input.screening);
  const id = crypto.randomUUID();
  const status =
    screening.outcome === 'required'
      ? 'draft'
      : screening.outcome === 'not_required'
        ? 'not_required'
        : 'screening';

  await db.batch([
    db.prepare(`
      INSERT INTO gdpr_dpia
        (id, title, processing_owner, dpo_name, dpo_contact, status,
         processing_description, purposes, lawful_basis, review_interval_days)
      VALUES (?1, ?2, ?3, ?4, ?5, ?6, ?7, ?8, ?9, ?10)
    `).bind(
      id,
      input.title,
      input.processingOwner,
      input.dpoName ?? '',
      input.dpoContact ?? '',
      status,
      input.processingDescription,
      input.purposes,
      input.lawfulBasis,
      input.reviewIntervalDays ?? 730,
    ),
    db.prepare(`
      INSERT INTO gdpr_dpia_screening
        (id, dpia_id, screened_by, on_sa_list, art35_3_a, art35_3_b, art35_3_c,
         likely_high_risk, criteria_json, criteria_count, single_criterion_sufficient,
         single_criterion_note, outcome, rationale)
      VALUES (?1, ?2, ?3, ?4, ?5, ?6, ?7, ?8, ?9, ?10, ?11, ?12, ?13, ?14)
    `).bind(
      crypto.randomUUID(),
      id,
      input.screenedBy,
      input.screening.onSaList ? 1 : 0,
      input.screening.art35_3Cases.includes('a') ? 1 : 0,
      input.screening.art35_3Cases.includes('b') ? 1 : 0,
      input.screening.art35_3Cases.includes('c') ? 1 : 0,
      input.screening.likelyHighRisk ? 1 : 0,
      JSON.stringify(screening.criteriaFound),
      screening.criteriaFound.length,
      input.screening.singleCriterionSufficient ? 1 : 0,
      input.screening.singleCriterionNote ?? '',
      screening.outcome,
      screening.rationale,
    ),
  ]);

  return { id, screening };
}

export type RiskLevel = 'low' | 'medium' | 'high';

export interface RiskInput {
  dpiaId: string;
  threat: string;
  affectedRights: string;
  likelihood: number;
  impact: number;
  mitigation: string;
  residualLikelihood: number;
  residualImpact: number;
}

export function riskLevelFromScore(score: number): RiskLevel {
  if (score >= 16) return 'high';
  if (score >= 9) return 'medium';
  return 'low';
}

export async function addRisk(risk: RiskInput, db: D1Database): Promise<string> {
  for (const value of [risk.likelihood, risk.impact, risk.residualLikelihood, risk.residualImpact]) {
    if (!Number.isInteger(value) || value < 1 || value > 5) {
      throw new Error('Risk factors must be integers between 1 and 5');
    }
  }

  const id = crypto.randomUUID();
  await db.prepare(`
    INSERT INTO gdpr_dpia_risk
      (id, dpia_id, threat, affected_rights, likelihood, impact, mitigation,
       residual_likelihood, residual_impact)
    VALUES (?1, ?2, ?3, ?4, ?5, ?6, ?7, ?8, ?9)
  `).bind(
    id,
    risk.dpiaId,
    risk.threat,
    risk.affectedRights,
    risk.likelihood,
    risk.impact,
    risk.mitigation,
    risk.residualLikelihood,
    risk.residualImpact,
  ).run();

  return id;
}

export async function computeResidualRisk(dpiaId: string, db: D1Database): Promise<RiskLevel> {
  const { results } = await db.prepare(`
    SELECT residual_score FROM gdpr_dpia_risk WHERE dpia_id = ?1
  `).bind(dpiaId).all<{ residual_score: number }>();

  if (results.length === 0) return 'low';
  const maxScore = Math.max(...results.map((row) => row.residual_score));
  return riskLevelFromScore(maxScore);
}
```

```sql
CREATE TABLE IF NOT EXISTS gdpr_dpia_risk (
  id TEXT PRIMARY KEY,
  dpia_id TEXT NOT NULL REFERENCES gdpr_dpia(id),
  threat TEXT NOT NULL,
  affected_rights TEXT NOT NULL,
  likelihood INTEGER NOT NULL CHECK (likelihood BETWEEN 1 AND 5),
  impact INTEGER NOT NULL CHECK (impact BETWEEN 1 AND 5),
  risk_score INTEGER GENERATED ALWAYS AS (likelihood * impact) STORED,
  mitigation TEXT NOT NULL,
  residual_likelihood INTEGER NOT NULL CHECK (residual_likelihood BETWEEN 1 AND 5),
  residual_impact INTEGER NOT NULL CHECK (residual_impact BETWEEN 1 AND 5),
  residual_score INTEGER GENERATED ALWAYS AS (residual_likelihood * residual_impact) STORED,
  status TEXT NOT NULL DEFAULT 'open' CHECK (status IN ('open', 'mitigated'))
);

CREATE INDEX IF NOT EXISTS idx_gdpr_dpia_risk_dpia ON gdpr_dpia_risk(dpia_id);
CREATE INDEX IF NOT EXISTS idx_gdpr_dpia_risk_score ON gdpr_dpia_risk(residual_score);
```

## 3. DPO Advice, Controller Decision, Subject Views and Review

```typescript
// src/gdpr/dpia-decision.ts
import { computeResidualRisk, type RiskLevel } from './dpia-record';

export type ControllerDecision = 'approved' | 'rejected' | 'art36_required';

export interface DecisionInput {
  dpiaId: string;
  controllerDecidedBy: string;
  proposedDecision: 'approved' | 'rejected';
}

export function decideAfterResidualRisk(
  residualRisk: RiskLevel,
  proposedDecision: 'approved' | 'rejected',
): { decision: ControllerDecision; priorConsultationRequired: boolean } {
  if (residualRisk === 'high') {
    return { decision: 'art36_required', priorConsultationRequired: true };
  }
  return { decision: proposedDecision, priorConsultationRequired: false };
}

export async function recordDpoAdvice(
  dpiaId: string,
  adviceRef: string,
  db: D1Database,
): Promise<void> {
  if (!adviceRef.trim()) throw new Error('DPO advice reference is required');
  await db.prepare(`
    UPDATE gdpr_dpia
    SET dpo_advice_at = datetime('now'), dpo_advice_ref = ?1
    WHERE id = ?2
  `).bind(adviceRef.trim(), dpiaId).run();
}

export async function recordControllerDecision(
  input: DecisionInput,
  db: D1Database,
): Promise<ControllerDecision> {
  const { results } = await db.prepare(`
    SELECT dpo_name, dpo_advice_at FROM gdpr_dpia WHERE id = ?1
  `).bind(input.dpiaId).all<{ dpo_name: string; dpo_advice_at: string | null }>();

  if (results.length === 0) throw new Error('DPIA record not found');
  if (results[0].dpo_name && !results[0].dpo_advice_at) {
    throw new Error('Record DPO advice before the controller decision');
  }

  const residualRisk = await computeResidualRisk(input.dpiaId, db);
  const { decision } = decideAfterResidualRisk(residualRisk, input.proposedDecision);

  await db.prepare(`
    UPDATE gdpr_dpia
    SET residual_risk = ?1,
        controller_decision = ?2,
        controller_decided_by = ?3,
        controller_decided_at = datetime('now'),
        status = ?2,
        last_reviewed_on = date('now'),
        next_review_on = date('now', '+' || review_interval_days || ' days')
    WHERE id = ?4
  `).bind(residualRisk, decision, input.controllerDecidedBy, input.dpiaId).run();

  return decision;
}

export interface SubjectViewInput {
  dpiaId: string;
  sought: boolean;
  method: string;
  justification: string;
  summary: string;
}

export async function recordSubjectView(input: SubjectViewInput, db: D1Database): Promise<void> {
  if (input.sought && !input.method.trim()) {
    throw new Error('Describe how data subject views were sought');
  }
  if (!input.sought && input.justification.trim().length < 20) {
    throw new Error('Record the justification for not seeking data subject views');
  }

  await db.prepare(`
    INSERT INTO gdpr_dpia_subject_view
      (id, dpia_id, sought, method, justification, sought_at, summary)
    VALUES (?1, ?2, ?3, ?4, ?5, ?6, ?7)
  `).bind(
    crypto.randomUUID(),
    input.dpiaId,
    input.sought ? 1 : 0,
    input.method.trim(),
    input.justification.trim(),
    input.sought ? new Date().toISOString() : null,
    input.summary.trim(),
  ).run();
}
```

```typescript
// src/gdpr/dpia-review.ts
export interface ReviewAlert {
  id: string;
  title: string;
  processingOwner: string;
  status: string;
  residualRisk: string | null;
  nextReviewOn: string;
}

export async function findDueReviews(db: D1Database, withinDays = 60): Promise<ReviewAlert[]> {
  const { results } = await db.prepare(`
    SELECT id, title, processing_owner AS processingOwner, status,
           residual_risk AS residualRisk, next_review_on AS nextReviewOn
    FROM gdpr_dpia
    WHERE status IN ('approved', 'art36_required')
      AND next_review_on IS NOT NULL
      AND julianday(next_review_on) <= julianday('now', '+' || ?1 || ' days')
    ORDER BY next_review_on ASC
  `).bind(withinDays).all<ReviewAlert>();

  return results;
}
```

```typescript
// workers/dpia-review-cron.ts
interface Env {
  DPIA_DB: D1Database;
  DPO_WEBHOOK_URL: string;
}

export default {
  async scheduled(_event: ScheduledEvent, env: Env): Promise<void> {
    const { results } = await env.DPIA_DB.prepare(`
      SELECT id, title, processing_owner, status, residual_risk, next_review_on
      FROM gdpr_dpia
      WHERE status IN ('approved', 'art36_required')
        AND next_review_on IS NOT NULL
        AND julianday(next_review_on) <= julianday('now', '+60 days')
      ORDER BY next_review_on ASC
    `).all();

    if (!results.length) return;

    await fetch(env.DPO_WEBHOOK_URL, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({
        alert: 'GDPR Article 35 DPIA review due',
        count: results.length,
        items: results,
      }),
    });
  },
} satisfies ExportedHandler<Env>;
```

```sql
CREATE TABLE IF NOT EXISTS gdpr_dpia_subject_view (
  id TEXT PRIMARY KEY,
  dpia_id TEXT NOT NULL REFERENCES gdpr_dpia(id),
  sought INTEGER NOT NULL CHECK (sought IN (0, 1)),
  method TEXT NOT NULL DEFAULT '',
  justification TEXT NOT NULL DEFAULT '',
  sought_at TEXT,
  summary TEXT NOT NULL DEFAULT ''
);

CREATE INDEX IF NOT EXISTS idx_gdpr_dpia_subject_view_dpia ON gdpr_dpia_subject_view(dpia_id);
```

## 4. Article 36 Prior Consultation

```typescript
// src/gdpr/art36.ts
export interface ConsultationRequest {
  dpiaId: string;
  saName: string;
  saReference: string;
  jointControllerRoles: string;
  purposesAndMeans: string;
  measuresAndSafeguards: string;
  dpoContact: string;
  dpiaDocumentRef: string;
}

function addUtcMonths(iso: string, months: number): string {
  const date = new Date(iso);
  date.setUTCMonth(date.getUTCMonth() + months);
  return date.toISOString();
}

export function art36AdviceDeadline(submittedAt: string, extended = false): string {
  const weeks = extended ? 14 : 8;
  const due = new Date(submittedAt);
  due.setUTCDate(due.getUTCDate() + weeks * 7);
  return due.toISOString();
}

export function art36ExtensionNoticeDeadline(submittedAt: string): string {
  return addUtcMonths(submittedAt, 1);
}

export function extensionNoticeIsTimely(submittedAt: string, notifiedAt: string): boolean {
  return new Date(notifiedAt) <= new Date(art36ExtensionNoticeDeadline(submittedAt));
}

export async function recordArt36Submission(
  request: ConsultationRequest,
  db: D1Database,
): Promise<{ id: string; adviceDueOn: string }> {
  const submittedAt = new Date().toISOString();
  const adviceDueOn = art36AdviceDeadline(submittedAt, false);
  const id = crypto.randomUUID();

  await db.batch([
    db.prepare(`
      UPDATE gdpr_dpia SET status = 'art36_required' WHERE id = ?1
    `).bind(request.dpiaId),
    db.prepare(`
      INSERT INTO gdpr_dpia_art36_log
        (id, dpia_id, sa_name, sa_reference, submitted_at, controller_roles,
         purposes_and_means, measures_and_safeguards, dpo_contact, dpia_document_ref,
         advice_due_on)
      VALUES (?1, ?2, ?3, ?4, ?5, ?6, ?7, ?8, ?9, ?10, ?11)
    `).bind(
      id,
      request.dpiaId,
      request.saName,
      request.saReference,
      submittedAt,
      request.jointControllerRoles,
      request.purposesAndMeans,
      request.measuresAndSafeguards,
      request.dpoContact,
      request.dpiaDocumentRef,
      adviceDueOn,
    ),
  ]);

  return { id, adviceDueOn };
}

export async function recordArt36Extension(
  logId: string,
  notifiedAt: string,
  db: D1Database,
): Promise<void> {
  const { results } = await db.prepare(`
    SELECT submitted_at FROM gdpr_dpia_art36_log WHERE id = ?1
  `).bind(logId).all<{ submitted_at: string }>();

  if (results.length === 0) throw new Error('Article 36 consultation log entry not found');

  await db.prepare(`
    UPDATE gdpr_dpia_art36_log
    SET extension_requested = 1,
        extension_notified_at = ?1,
        advice_due_on = ?2
    WHERE id = ?3
  `).bind(notifiedAt, art36AdviceDeadline(results[0].submitted_at, true), logId).run();
}

export async function recordArt36InfoRequest(
  logId: string,
  requestedAt: string,
  db: D1Database,
): Promise<void> {
  await db.prepare(`
    UPDATE gdpr_dpia_art36_log SET info_requested_at = ?1 WHERE id = ?2
  `).bind(requestedAt, logId).run();
}

export async function recordArt36InfoProvided(
  logId: string,
  providedAt: string,
  db: D1Database,
): Promise<void> {
  await db.prepare(`
    UPDATE gdpr_dpia_art36_log SET info_provided_at = ?1 WHERE id = ?2
  `).bind(providedAt, logId).run();
}
```

```sql
CREATE TABLE IF NOT EXISTS gdpr_dpia_art36_log (
  id TEXT PRIMARY KEY,
  dpia_id TEXT NOT NULL REFERENCES gdpr_dpia(id),
  sa_name TEXT NOT NULL,
  sa_reference TEXT NOT NULL DEFAULT '',
  submitted_at TEXT NOT NULL,
  controller_roles TEXT NOT NULL,
  purposes_and_means TEXT NOT NULL,
  measures_and_safeguards TEXT NOT NULL,
  dpo_contact TEXT NOT NULL DEFAULT '',
  dpia_document_ref TEXT NOT NULL DEFAULT '',
  extension_requested INTEGER NOT NULL DEFAULT 0 CHECK (extension_requested IN (0, 1)),
  extension_notified_at TEXT,
  info_requested_at TEXT,
  info_provided_at TEXT,
  advice_due_on TEXT NOT NULL,
  advice_received_at TEXT,
  advice_summary TEXT NOT NULL DEFAULT '',
  sa_powers_invoked INTEGER NOT NULL DEFAULT 0 CHECK (sa_powers_invoked IN (0, 1)),
  notes TEXT NOT NULL DEFAULT ''
);

CREATE INDEX IF NOT EXISTS idx_gdpr_dpia_art36_dpia ON gdpr_dpia_art36_log(dpia_id);
CREATE INDEX IF NOT EXISTS idx_gdpr_dpia_art36_due ON gdpr_dpia_art36_log(advice_due_on);
```

## Anti-patterns

- Starting processing before the DPIA is complete (Article 35(1)) or before Article 36 prior consultation when residual risk is high (Article 36(1)); a retrospective DPIA is an enforcement finding, not a cure.
- Treating "two WP248 criteria" as a mechanical pass/fail threshold: rejecting a DPIA because only one criterion is met, ignoring an Article 35(4) supervisory authority list entry, or ignoring an Article 35(3) trigger.
- Calling the nine criteria "EDPB Guidelines 09/2022" or treating EDPB Guidelines 9/2022 as DPIA guidance; those guidelines cover personal data breach notification.
- Recording a "DPO sign-off" as an approval that transfers responsibility away from the controller; the controller remains accountable and must document DPO advice and its own decision separately.
- Marking a high residual risk as "accepted" or excluding it from the residual risk calculation to avoid Article 36 consultation.
- Assuming the DPIA is permanently valid: re-screen when purposes, data categories, recipients, scale, technology or risks change (Article 35(11)); a calendar reminder alone does not capture risk-change triggers.
- Storing DPIA evidence only in email threads and not linking supporting documents, screening rationale and consultation records to the DPIA record.

## Gotchas

- WP248 rev.01 carries the nine criteria and the "in most cases two criteria, in some cases one criterion" rule; EDPB Guidelines 9/2022 concern breach notification and should not be cited as DPIA criteria.
- Article 35(3) is a non-exhaustive list ("in particular"); processing outside (a)–(c) can still require a DPIA under Article 35(1).
- Supervisory authority lists differ by Member State; check the list of the competent authority for the establishment and the processing location, and remember the Article 35(6) consistency procedure applies before a list is adopted.
- Article 35(9) views are required only "where appropriate" and are subject to commercial or public interest and security carve-outs; document the justification when views are not sought, and do not treat a consent record as seeking views (WP248 rev.01).
- Article 35(10) is narrow: it only covers processing under Article 6(1)(c) or (e) where Union or Member State law regulates the specific operation(s) and a DPIA was already carried out in the legislative impact assessment.
- Article 36(2) periods: eight weeks from receipt of the consultation request, extendable by six weeks (14 weeks total) for complexity; the extension notice is due within one month of receipt with reasons; the periods may be suspended until the authority has obtained information it requested; written advice is required where the authority considers the intended processing would infringe the Regulation, and it may use Article 58 powers.
- Article 36(3) requires the DPIA itself and, where applicable, the DPO contact details; an incomplete package invites a further-information request that suspends the clock.
- Risk scoring and thresholds are chosen methodology, not a GDPR formula; document the likelihood and impact scales, the matrix and the residual risk, and keep both pre- and post-mitigation scores.
- A DPO is not required to be the author of the DPIA; if processing is wholly or partly performed by a processor, the processor should assist and provide information under Article 28(3)(f).
- Article 36(5) lets Member State law require consultation and prior authorisation for public-interest processing, including social protection and public health.

## Verification

```sql
-- Screening outcomes that still need a one-criterion assessment
SELECT dpia_id, screened_by, outcome, criteria_count, rationale
FROM gdpr_dpia_screening
WHERE outcome = 'needs_assessment';

-- Required DPIAs with their Article 35(3) triggers and WP248 criteria count
SELECT d.id, d.title, s.art35_3_a, s.art35_3_b, s.art35_3_c,
       s.on_sa_list, s.likely_high_risk, s.criteria_count
FROM gdpr_dpia d
JOIN gdpr_dpia_screening s ON s.dpia_id = d.id
WHERE s.outcome = 'required';

-- High residual risk without a logged Article 36 consultation
SELECT d.id, d.title, d.residual_risk, d.controller_decision
FROM gdpr_dpia d
WHERE d.residual_risk = 'high'
  AND NOT EXISTS (
    SELECT 1 FROM gdpr_dpia_art36_log l WHERE l.dpia_id = d.id
  );

-- Approved DPIAs where a named DPO has no recorded advice
SELECT id, title, dpo_name
FROM gdpr_dpia
WHERE status = 'approved' AND dpo_name != '' AND dpo_advice_at IS NULL;

-- Article 36 consultations pending past the applicable deadline and not awaiting requested information
SELECT id, dpia_id, sa_name, submitted_at, advice_due_on, extension_requested
FROM gdpr_dpia_art36_log
WHERE advice_received_at IS NULL
  AND info_requested_at IS NULL
  AND julianday(advice_due_on) < julianday('now');

-- Article 36 extension notices sent more than one month after submission
SELECT id, dpia_id, submitted_at, extension_notified_at
FROM gdpr_dpia_art36_log
WHERE extension_requested = 1
  AND extension_notified_at IS NOT NULL
  AND julianday(extension_notified_at) > julianday(submitted_at, '+1 month');

-- DPIAs with no recorded data subject view or justification
SELECT d.id, d.title
FROM gdpr_dpia d
WHERE NOT EXISTS (
  SELECT 1 FROM gdpr_dpia_subject_view v WHERE v.dpia_id = d.id
);

-- Approved DPIAs overdue for review
SELECT id, title, next_review_on
FROM gdpr_dpia
WHERE status IN ('approved', 'art36_required')
  AND next_review_on IS NOT NULL
  AND julianday(next_review_on) < julianday('now');

-- Open risks with residual score of 16 or more
SELECT dpia_id, threat, residual_score
FROM gdpr_dpia_risk
WHERE residual_score >= 16 AND status = 'open';
```

```bash
# List DPIAs with high residual risk and their decision state
npx wrangler d1 execute DPIA_DB --command \
  "SELECT id, title, processing_owner, residual_risk, controller_decision FROM gdpr_dpia WHERE residual_risk = 'high'"

# List Article 36 consultations still awaiting advice
npx wrangler d1 execute DPIA_DB --command \
  "SELECT id, dpia_id, sa_name, advice_due_on FROM gdpr_dpia_art36_log WHERE advice_received_at IS NULL"
```

## Related

- [GDPR Article 30 RoPA Automation](gdpr-article-30-ropa-automation.md)
- [GDPR Legitimate Interest Balancing Test on Cloudflare Workers](gdpr-legitimate-interest-balancing-test-workers.md)
- [GDPR Consent Management on Cloudflare Workers — TCF 2.0 at the Edge](gdpr-consent-management-cloudflare-workers.md)
- [Data Protection Impact Assessment (DPIA) for AI Systems](ai-dpia-data-protection-impact-assessment.md)
- [Automated Decision-Making and Profiling — Transparency Obligations (GDPR Art. 22 + EU AI Act)](automated-decision-making-profiling-transparency.md)
- [GDPR DPO Role Requirements](gdpr-dpo-role-requirements.md)
- [Privacy Impact Assessment (PIA) Workflow with Cloudflare Workers + D1](workers-privacy-impact-assessment-d1.md)
- [GDPR Pseudonymization vs Anonymization — Technical Controls in Workers + D1](gdpr-pseudonymization-anonymization-workers-d1.md)

## Sources

- Regulation (EU) 2016/679 (GDPR), official consolidated text: https://eur-lex.europa.eu/eli/reg/2016/679/oj
- WP248 rev.01, Article 29 Working Party Guidelines on Data Protection Impact Assessment (last revised and adopted 4 October 2017), European Commission Article 29 archive: https://ec.europa.eu/newsroom/article29/items/611236
- EDPB legacy Art. 29 Working Party page listing the endorsed WP29 guidelines: https://www.edpb.europa.eu/endorsed-wp29-guidelines_en
- EDPB Guidelines 9/2022 on personal data breach notification under GDPR: https://www.edpb.europa.eu/documents/guidelines/guidelines-92022-on-personal-data-breach-notification-under-gdpr_en
- Cloudflare Workers documentation: https://developers.cloudflare.com/workers/
- Cloudflare D1 documentation: https://developers.cloudflare.com/d1/
