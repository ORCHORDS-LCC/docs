# gdpr-legitimate-interest-assessment

**Issue:** Documenting legitimate interest as a lawful basis under GDPR Article 6(1)(f)
**Date:** 2026-08-11
**Status:** documented

## Status correction

Corrected on 2026-12-26 against Regulation (EU) 2016/679 (GDPR), in particular Articles 6(1)(f), 6(4), 9(2), 10, 13(1)(d), 14(2)(b), 21 and 35 and Recital 47, and Article 29 Working Party Opinion 06/2014 on the notion of legitimate interests (WP217, adopted 9 April 2014; written under Directive 95/46/EC Article 7(f) and cited in WP251 rev.01 for the Article 6(1)(f) balancing exercise).

Earlier revisions stated that legitimate interest cannot be used for children's data, claimed high-risk processing "almost always fails" the test as a legal rule, treated direct marketing as a simple opt-out and omitted the unconditional Article 21(2)–(3) objection and ePrivacy rules, and provided a four-line template with an automatic annual review. Corrected positions:

- **Text and scope of Article 6(1)(f)**: processing is lawful where necessary for the purposes of the legitimate interests pursued by the controller or by a third party, except where such interests are overridden by the interests or fundamental rights and freedoms of the data subject which require protection of personal data, in particular where the data subject is a child. Article 6(1)(f) second subparagraph: point (f) does not apply to processing carried out by public authorities in the performance of their tasks.
- **Three-part assessment (WP217)**: (1) a legitimate interest that is lawful, clearly articulated and specific enough for balancing, and real and present rather than speculative, which may belong to the controller or a third party; (2) necessity of the processing for that interest, with genuine consideration of less intrusive alternatives and narrow interpretation of necessity; (3) a balancing test weighing the interest against the data subject's interests and fundamental rights and freedoms, considering the nature of the data, reasonable expectations, context, potential impact on the data subject and safeguards. The outcome must be documented, not assumed.
- **Children are not an absolute bar**: Article 6(1)(f) expressly says "in particular where the data subject is a child", which requires heightened protection, age-appropriate transparency and an assessment of the child's best interests and reasonable expectations. It is a factor that makes the balancing test harder, not a statutory prohibition; consent under Article 8 is a separate rule for information society services.
- **High-risk processing is not automatically a failure**: high-risk indicators under Article 35 can require a DPIA and make the balancing test harder, but the legal test remains necessity and balancing with safeguards; the old "almost always fails" rule is withdrawn. A DPIA under Article 35 is not a substitute for the Article 6(1)(f) assessment, and this LIA is not a substitute for a DPIA when Article 35 applies.
- **Special categories and criminal data are separate**: Article 6(1)(f) alone does not authorise processing of Article 9(1) special categories or Article 10 criminal-conviction data. An Article 9(2) condition and, for Article 10, a legal basis under Union or Member State law with safeguards are also required.
- **Direct marketing**: Recital 47 recognises direct marketing as a legitimate interest, but Article 21(2)–(3) gives the data subject an unconditional right to object at any time to direct-marketing processing, including profiling related to it, and after objection the data must no longer be processed for direct marketing. Article 21(4) requires that the right be explicitly brought to the data subject's attention at latest at the time of the first communication, clearly and separately from other information. Electronic marketing and terminal-equipment access are additionally governed by Directive 2002/58/EC (ePrivacy) and national law, which may require prior consent.
- **General objection (§ 21(1))**: for processing based on Article 6(1)(e) or (f), including profiling, the data subject may object on grounds relating to their particular situation; the controller must stop unless it demonstrates compelling legitimate grounds that override the data subject's interests, rights and freedoms or for legal claims. Article 21(5) allows automated means in information society services; Article 21(6) provides the research/statistics public-interest exception.
- **Transparency**: Article 13(1)(d) (direct collection) and Article 14(2)(b) (third-party collection) require the legitimate interests pursued to be stated in the privacy notice; the Article 30 RoPA records the purposes of processing. Transparency about the LIA outcome and safeguards supports reasonable expectations.
- **Further processing**: for a new purpose, Article 6(4) requires a compatibility assessment where processing is not based on consent or Union/Member State law; an LIA relying on legitimate interest for the new purpose must be documented and tied to that assessment.
- **Review triggers**: review the assessment when the processing, data categories, recipients, scale, technology, legal framework or risk changes, after a relevant objection or complaint, and at a documented periodic interval; annual review is a policy choice, not a statutory deadline.
- **Evidence**: keep the reasoning, alternatives considered, safeguards, outcome, owner, version and review date; WP29/EDPB guidance expects a documented assessment that can be demonstrated under Article 5(2).
- **Code and links**: replaced the four-line template and dead references with a versioned D1 assessment/safeguard/objection/review schema, TypeScript validation and outcome functions, relative links to existing compliance cards and official sources.

## Symptom / Use-case

A growth team wants to use legitimate interest for behavioural analytics and direct marketing, a product manager asks whether it can cover children's accounts, and legal receives an objection from a user who does not want profiling. The team has no written record of the interest, necessity or balancing tests, has not considered less intrusive alternatives, and claims "opt-out is in the footer" without a separate Article 21(4) notice or ePrivacy review. The team needs a structured LIA record, validators for children and special-category cases, safeguard tracking, objection handling with deadlines and compelling-grounds reasoning, and review triggers.

## Context

Key requirements in force on 26 December 2026:

- **Instrument**: Regulation (EU) 2016/679 (GDPR), Articles 6(1)(f), 6(4), 9(2), 10, 13(1)(d), 14(2)(b), 21 and 35; Recital 47; Directive 2002/58/EC (ePrivacy Directive) Article 5(3) and Article 13.
- **Gate**: legitimate interest of the controller or a third party, necessity, and balancing against the data subject's interests and fundamental rights and freedoms, with particular protection for children.
- **Exclusion**: public authorities cannot rely on Article 6(1)(f) when carrying out their tasks.
- **Limits**: Article 9(2) condition for special categories; Article 10 basis for criminal data; Article 21 objection rights and Article 21(2)–(3) unconditional direct-marketing objection; ePrivacy rules for electronic marketing and cookies.
- **Process**: documented three-part assessment, safeguards, outcome, owner and review triggers; privacy notice disclosure of the legitimate interest; DPIA separately under Article 35 where high risk.
- **Evidence**: versioned assessments, safeguards, objection log with deadlines and outcomes, review history.

---

## 1. LIA Validation and Three-Part Assessment

```typescript
// src/gdpr/lia.ts
export type LiaOutcome = 'proceed' | 'proceed_with_safeguards' | 'do_not_proceed';

export interface LiaDraft {
  interestStatement: string;
  thirdPartyInterest: boolean;
  necessityAnalysis: string;
  alternativesConsidered: string;
  balancingAnalysis: string;
  dataSubjectImpact: string;
  safeguards: string[];
  childrenAffected: boolean;
  childSafeguards?: string;
  specialCategory: boolean;
  specialCategoryCondition?: string;
  criminalConvictionData: boolean;
  criminalLawBasis?: string;
  highRiskProcessing: boolean;
  dpiaRef?: string;
  residualRiskAcceptable: boolean;
  reviewOn: string;
  owner: string;
}

export interface LiaDefect {
  field: string;
  message: string;
}

export function validateLiaDraft(draft: LiaDraft): LiaDefect[] {
  const defects: LiaDefect[] = [];
  const requireText = (field: string, value: string | undefined, minimum = 1) => {
    if (!value || value.trim().length < minimum) {
      defects.push({ field, message: `Provide at least ${minimum} characters` });
    }
  };

  requireText('interestStatement', draft.interestStatement, 15);
  requireText('necessityAnalysis', draft.necessityAnalysis, 20);
  requireText('alternativesConsidered', draft.alternativesConsidered, 10);
  requireText('balancingAnalysis', draft.balancingAnalysis, 20);
  requireText('dataSubjectImpact', draft.dataSubjectImpact, 15);
  requireText('owner', draft.owner, 2);
  if (draft.safeguards.filter((item) => item.trim().length > 0).length === 0) {
    defects.push({ field: 'safeguards', message: 'Record at least one safeguard or explain why none is needed' });
  }
  if (draft.childrenAffected) requireText('childSafeguards', draft.childSafeguards, 15);
  if (draft.specialCategory) requireText('specialCategoryCondition', draft.specialCategoryCondition, 10);
  if (draft.criminalConvictionData) requireText('criminalLawBasis', draft.criminalLawBasis, 10);
  if (draft.highRiskProcessing) requireText('dpiaRef', draft.dpiaRef, 3);
  if (Number.isNaN(new Date(draft.reviewOn).getTime())) {
    defects.push({ field: 'reviewOn', message: 'Provide a valid review date' });
  }
  return defects;
}

export function decideLiaOutcome(draft: LiaDraft): LiaOutcome {
  if (!draft.residualRiskAcceptable) return 'do_not_proceed';
  const heightenedFactors =
    draft.childrenAffected ||
    draft.specialCategory ||
    draft.criminalConvictionData ||
    draft.highRiskProcessing;
  return heightenedFactors ? 'proceed_with_safeguards' : 'proceed';
}

export function addUtcMonths(iso: string, months: number): string {
  const date = new Date(iso);
  date.setUTCMonth(date.getUTCMonth() + months);
  return date.toISOString();
}

export function objectionResponseDueOn(receivedAt: string, extended = false): string {
  return addUtcMonths(receivedAt, extended ? 3 : 1);
}
```

```sql
-- migrations/0001_gdpr_lia.sql
CREATE TABLE IF NOT EXISTS gdpr_lia_assessment (
  id TEXT PRIMARY KEY,
  processing_activity TEXT NOT NULL,
  owner TEXT NOT NULL,
  version INTEGER NOT NULL DEFAULT 1 CHECK (version >= 1),
  interest_statement TEXT NOT NULL,
  third_party_interest INTEGER NOT NULL DEFAULT 0 CHECK (third_party_interest IN (0, 1)),
  necessity_analysis TEXT NOT NULL,
  alternatives_considered TEXT NOT NULL,
  balancing_analysis TEXT NOT NULL,
  data_subject_impact TEXT NOT NULL,
  children_affected INTEGER NOT NULL DEFAULT 0 CHECK (children_affected IN (0, 1)),
  child_safeguards TEXT NOT NULL DEFAULT '',
  special_category INTEGER NOT NULL DEFAULT 0 CHECK (special_category IN (0, 1)),
  special_category_condition TEXT NOT NULL DEFAULT '',
  criminal_conviction_data INTEGER NOT NULL DEFAULT 0 CHECK (criminal_conviction_data IN (0, 1)),
  criminal_law_basis TEXT NOT NULL DEFAULT '',
  high_risk_processing INTEGER NOT NULL DEFAULT 0 CHECK (high_risk_processing IN (0, 1)),
  dpia_ref TEXT NOT NULL DEFAULT '',
  residual_risk_acceptable INTEGER NOT NULL DEFAULT 1 CHECK (residual_risk_acceptable IN (0, 1)),
  outcome TEXT NOT NULL CHECK (outcome IN ('proceed', 'proceed_with_safeguards', 'do_not_proceed')),
  review_on TEXT NOT NULL,
  approved_by TEXT NOT NULL,
  approved_at TEXT NOT NULL DEFAULT (datetime('now')),
  created_at TEXT NOT NULL DEFAULT (datetime('now'))
);

CREATE TABLE IF NOT EXISTS gdpr_lia_safeguard (
  id TEXT PRIMARY KEY,
  assessment_id TEXT NOT NULL REFERENCES gdpr_lia_assessment(id),
  safeguard TEXT NOT NULL,
  category TEXT NOT NULL CHECK (category IN ('minimisation', 'pseudonymisation', 'encryption', 'access_control', 'transparency', 'opt_out', 'retention', 'other')),
  implemented_at TEXT,
  verified_by TEXT NOT NULL DEFAULT ''
);

CREATE INDEX IF NOT EXISTS idx_gdpr_lia_assessment_review ON gdpr_lia_assessment(review_on);
CREATE INDEX IF NOT EXISTS idx_gdpr_lia_safeguard_assessment ON gdpr_lia_safeguard(assessment_id);
```

## 2. Recording an Assessment and Safeguards

```typescript
// src/gdpr/lia-store.ts
import { decideLiaOutcome, validateLiaDraft, type LiaDraft, type LiaOutcome } from './lia';

export interface SaveLiaInput {
  id?: string;
  processingActivity: string;
  approvedBy: string;
  draft: LiaDraft;
}

export async function saveLiaAssessment(
  input: SaveLiaInput,
  db: D1Database,
): Promise<{ id: string; outcome: LiaOutcome }> {
  const defects = validateLiaDraft(input.draft);
  if (defects.length > 0) {
    throw new Error(`LIA has ${defects.length} defect(s): ${defects[0].field}`);
  }

  const id = input.id ?? crypto.randomUUID();
  const draft = input.draft;
  const outcome = decideLiaOutcome(draft);
  const activeSafeguards = draft.safeguards.map((s) => s.trim()).filter((s) => s.length > 0);

  const existing = await db.prepare(`
    SELECT COALESCE(MAX(version), 0) AS version FROM gdpr_lia_assessment WHERE id = ?1
  `).bind(id).all<{ version: number }>();
  const version = (existing.results[0]?.version ?? 0) + 1;

  const statements = [
    db.prepare(`
      INSERT INTO gdpr_lia_assessment
        (id, processing_activity, owner, version, interest_statement, third_party_interest,
         necessity_analysis, alternatives_considered, balancing_analysis, data_subject_impact,
         children_affected, child_safeguards, special_category, special_category_condition,
         criminal_conviction_data, criminal_law_basis, high_risk_processing, dpia_ref,
         residual_risk_acceptable, outcome, review_on, approved_by)
      VALUES (?1, ?2, ?3, ?4, ?5, ?6, ?7, ?8, ?9, ?10, ?11, ?12, ?13, ?14, ?15, ?16, ?17, ?18, ?19, ?20, ?21, ?22)
      ON CONFLICT(id) DO UPDATE SET
        processing_activity = excluded.processing_activity,
        owner = excluded.owner,
        version = excluded.version,
        interest_statement = excluded.interest_statement,
        third_party_interest = excluded.third_party_interest,
        necessity_analysis = excluded.necessity_analysis,
        alternatives_considered = excluded.alternatives_considered,
        balancing_analysis = excluded.balancing_analysis,
        data_subject_impact = excluded.data_subject_impact,
        children_affected = excluded.children_affected,
        child_safeguards = excluded.child_safeguards,
        special_category = excluded.special_category,
        special_category_condition = excluded.special_category_condition,
        criminal_conviction_data = excluded.criminal_conviction_data,
        criminal_law_basis = excluded.criminal_law_basis,
        high_risk_processing = excluded.high_risk_processing,
        dpia_ref = excluded.dpia_ref,
        residual_risk_acceptable = excluded.residual_risk_acceptable,
        outcome = excluded.outcome,
        review_on = excluded.review_on,
        approved_by = excluded.approved_by,
        approved_at = datetime('now')
    `).bind(
      id,
      input.processingActivity.trim(),
      draft.owner.trim(),
      version,
      draft.interestStatement.trim(),
      draft.thirdPartyInterest ? 1 : 0,
      draft.necessityAnalysis.trim(),
      draft.alternativesConsidered.trim(),
      draft.balancingAnalysis.trim(),
      draft.dataSubjectImpact.trim(),
      draft.childrenAffected ? 1 : 0,
      draft.childSafeguards?.trim() ?? '',
      draft.specialCategory ? 1 : 0,
      draft.specialCategoryCondition?.trim() ?? '',
      draft.criminalConvictionData ? 1 : 0,
      draft.criminalLawBasis?.trim() ?? '',
      draft.highRiskProcessing ? 1 : 0,
      draft.dpiaRef?.trim() ?? '',
      draft.residualRiskAcceptable ? 1 : 0,
      outcome,
      draft.reviewOn,
      input.approvedBy.trim(),
    ),
    db.prepare(`DELETE FROM gdpr_lia_safeguard WHERE assessment_id = ?1`).bind(id),
    ...activeSafeguards.map((safeguard) =>
      db.prepare(`
        INSERT INTO gdpr_lia_safeguard (id, assessment_id, safeguard, category)
        VALUES (?1, ?2, ?3, 'other')
      `).bind(crypto.randomUUID(), id, safeguard),
    ),
  ];

  await db.batch(statements);
  return { id, outcome };
}
```

## 3. Objections and Review History

```typescript
// src/gdpr/lia-objection.ts
import { objectionResponseDueOn } from './lia';

export interface ObjectionInput {
  assessmentId: string;
  subjectKey: string;
  channel: 'email' | 'web_form' | 'api' | 'post' | 'phone';
  receivedAt: string;
}

export async function recordObjection(
  input: ObjectionInput,
  db: D1Database,
): Promise<{ id: string; dueOn: string }> {
  const id = crypto.randomUUID();
  const dueOn = objectionResponseDueOn(input.receivedAt, false);
  await db.prepare(`
    INSERT INTO gdpr_lia_objection
      (id, assessment_id, subject_key, channel, received_at, due_on, status)
    VALUES (?1, ?2, ?3, ?4, ?5, ?6, 'received')
  `).bind(id, input.assessmentId, input.subjectKey, input.channel, input.receivedAt, dueOn).run();
  return { id, dueOn };
}

export interface ObjectionDecision {
  objectionId: string;
  status: 'accepted' | 'rejected';
  compellingGrounds: string;
  responseRef: string;
}

export async function resolveObjection(
  input: ObjectionDecision,
  db: D1Database,
): Promise<void> {
  if (input.status === 'rejected' && input.compellingGrounds.trim().length < 20) {
    throw new Error('Record the compelling legitimate grounds for rejecting the objection');
  }
  if (!input.responseRef.trim()) throw new Error('Record the response reference');
  await db.prepare(`
    UPDATE gdpr_lia_objection
    SET status = ?1,
        compelling_grounds = ?2,
        response_ref = ?3,
        resolved_at = datetime('now')
    WHERE id = ?4
  `).bind(
    input.status,
    input.compellingGrounds.trim(),
    input.responseRef.trim(),
    input.objectionId,
  ).run();
}

export interface ReviewInput {
  assessmentId: string;
  trigger: 'periodic' | 'change_of_processing' | 'new_data_category' | 'complaint' | 'legal_change' | 'objection';
  reviewer: string;
  outcome: 'unchanged' | 'updated' | 'withdrawn';
  notes: string;
}

export async function recordLiaReview(input: ReviewInput, db: D1Database): Promise<void> {
  await db.prepare(`
    INSERT INTO gdpr_lia_review
      (id, assessment_id, trigger, reviewer, outcome, notes)
    VALUES (?1, ?2, ?3, ?4, ?5, ?6)
  `).bind(
    crypto.randomUUID(),
    input.assessmentId,
    input.trigger,
    input.reviewer.trim(),
    input.outcome,
    input.notes.trim(),
  ).run();
}
```

```sql
CREATE TABLE IF NOT EXISTS gdpr_lia_objection (
  id TEXT PRIMARY KEY,
  assessment_id TEXT NOT NULL REFERENCES gdpr_lia_assessment(id),
  subject_key TEXT NOT NULL,
  channel TEXT NOT NULL CHECK (channel IN ('email', 'web_form', 'api', 'post', 'phone')),
  received_at TEXT NOT NULL,
  due_on TEXT NOT NULL,
  status TEXT NOT NULL DEFAULT 'received' CHECK (status IN ('received', 'in_review', 'accepted', 'rejected')),
  compelling_grounds TEXT NOT NULL DEFAULT '',
  response_ref TEXT NOT NULL DEFAULT '',
  resolved_at TEXT
);

CREATE TABLE IF NOT EXISTS gdpr_lia_review (
  id TEXT PRIMARY KEY,
  assessment_id TEXT NOT NULL REFERENCES gdpr_lia_assessment(id),
  trigger TEXT NOT NULL CHECK (
    trigger IN ('periodic', 'change_of_processing', 'new_data_category', 'complaint', 'legal_change', 'objection')
  ),
  reviewer TEXT NOT NULL,
  outcome TEXT NOT NULL CHECK (outcome IN ('unchanged', 'updated', 'withdrawn')),
  notes TEXT NOT NULL DEFAULT '',
  reviewed_at TEXT NOT NULL DEFAULT (datetime('now'))
);

CREATE INDEX IF NOT EXISTS idx_gdpr_lia_objection_assessment ON gdpr_lia_objection(assessment_id);
CREATE INDEX IF NOT EXISTS idx_gdpr_lia_objection_due ON gdpr_lia_objection(due_on);
CREATE INDEX IF NOT EXISTS idx_gdpr_lia_review_assessment ON gdpr_lia_review(assessment_id);
```

## Anti-patterns

- Treating "we have a legitimate interest" as a conclusion without documenting the three-part test and the safeguards.
- Asserting that Article 6(1)(f) can never cover children or that high-risk processing automatically fails; both are balancing factors, not statutory bans (and special-category processing needs a separate Article 9(2) condition).
- Relying on legitimate interest for special-category or criminal-conviction data without the separate Article 9(2) or Article 10 basis.
- Using legitimate interest for public-authority processing carried out in the performance of the authority's tasks.
- Relying on a footer opt-out link for direct marketing without the unconditional Article 21(2)–(3) objection, the separate Article 21(4) notice, and any ePrivacy consent required for electronic marketing.
- Treating an LIA as a substitute for a DPIA when Article 35 is triggered, or a DPIA as a substitute for a lawful basis.
- Ignoring a general Article 21(1) objection or rejecting it without documenting compelling legitimate grounds.
- Setting an annual review date and never changing the assessment when the processing, data categories, recipients or law change.

## Gotchas

- Article 6(1)(f) has two parts: the legitimate interest of the controller or a third party, and the necessity of processing for that interest; a legitimate interest does not automatically make any amount of processing lawful.
- WP217 describes a legitimate interest as lawful, clearly articulated/sufficiently specific and real and present; speculative or vague business interests are weak, and illegal interests cannot qualify.
- Need is not the same as convenience: consider less intrusive alternatives, shorter retention, fewer data fields and less granular data.
- Reasonable expectations matter: consider the relationship with the data subject, the context of collection, transparency and whether the processing is unexpected or intrusive.
- Children: Article 6(1)(f) says "in particular where the data subject is a child"; document age-appropriate safeguards, transparency and best-interests reasoning, and note that ePrivacy/national law may impose additional limits on marketing or profiling of children.
- Special categories require an Article 9(2) condition (for example explicit consent, legal obligations, public health or legal claims); criminal-conviction data requires a Union or Member State law basis with safeguards (Article 10).
- Direct marketing: Article 21(2)–(3) objection is unconditional and stops all direct-marketing processing including related profiling; Article 21(4) notice must be explicit, separate and given at latest at first communication; ePrivacy Article 13 and national law may require prior consent for electronic marketing.
- General objections under Article 21(1): the controller must stop unless it demonstrates compelling legitimate grounds that override the data subject's interests, rights and freedoms or for legal claims; a rejection needs a documented compelling-grounds analysis.
- Automated objections under Article 21(5) can be exercised using technical specifications in information society services; honor technical signals where applicable.
- LIA review triggers include changes to processing, new data categories, recipients or scale, legal changes, complaints and objections; the review date alone is not enough.

## Verification

```sql
-- Assessments with a proceed outcome that lack core reasoning fields
SELECT id, processing_activity
FROM gdpr_lia_assessment
WHERE outcome IN ('proceed', 'proceed_with_safeguards')
  AND (trim(interest_statement) = '' OR trim(necessity_analysis) = '' OR trim(balancing_analysis) = '');

-- Assessments that proceed with no recorded safeguard
SELECT a.id, a.processing_activity
FROM gdpr_lia_assessment a
WHERE a.outcome IN ('proceed', 'proceed_with_safeguards')
  AND NOT EXISTS (SELECT 1 FROM gdpr_lia_safeguard s WHERE s.assessment_id = a.id);

-- Children affected without child safeguards
SELECT id, processing_activity
FROM gdpr_lia_assessment
WHERE children_affected = 1 AND trim(child_safeguards) = '';

-- Special-category or criminal data without the separate condition
SELECT id, processing_activity
FROM gdpr_lia_assessment
WHERE (special_category = 1 AND trim(special_category_condition) = '')
   OR (criminal_conviction_data = 1 AND trim(criminal_law_basis) = '');

-- High-risk processing without a linked DPIA
SELECT id, processing_activity
FROM gdpr_lia_assessment
WHERE high_risk_processing = 1 AND trim(dpia_ref) = '';

-- Assessments overdue for review
SELECT id, processing_activity, review_on
FROM gdpr_lia_assessment
WHERE julianday(review_on) < julianday('now');

-- Objections past due and unresolved
SELECT id, assessment_id, received_at, due_on, status
FROM gdpr_lia_objection
WHERE status IN ('received', 'in_review')
  AND julianday(due_on) < julianday('now');

-- Rejected objections without documented compelling grounds
SELECT id, assessment_id, subject_key
FROM gdpr_lia_objection
WHERE status = 'rejected' AND trim(compelling_grounds) = '';

-- Assessments with no review record since approval
SELECT a.id, a.processing_activity
FROM gdpr_lia_assessment a
WHERE NOT EXISTS (SELECT 1 FROM gdpr_lia_review r WHERE r.assessment_id = a.id);
```

```bash
# List LIA outcomes and review dates
npx wrangler d1 execute LIA_DB --command \
  "SELECT id, processing_activity, outcome, review_on FROM gdpr_lia_assessment ORDER BY review_on"
```

## Related

- [GDPR Consent Management](gdpr-consent-management.md)
- [GDPR Privacy Notice Template](gdpr-privacy-notice-template.md)
- [GDPR Article 35 DPIA High-Risk Processing Workers](gdpr-article-35-dpia-high-risk-processing-workers.md)
- [GDPR Article 30 RoPA Automation](gdpr-article-30-ropa-automation.md)
- [GDPR Legitimate Interest Balancing Test on Cloudflare Workers](gdpr-legitimate-interest-balancing-test-workers.md)
- [Automated Decision-Making and Profiling — Transparency Obligations (GDPR Art. 22 + EU AI Act)](automated-decision-making-profiling-transparency.md)
- [GDPR Data Retention Policy](gdpr-data-retention-policy.md)
- [GDPR Data Subject Rights API](gdpr-data-subject-rights-api.md)

## Sources

- Regulation (EU) 2016/679 (GDPR), official consolidated text: https://eur-lex.europa.eu/eli/reg/2016/679/oj
- Article 29 Working Party Opinion 06/2014 on the notion of legitimate interests of the data controller (WP217): https://ec.europa.eu/justice/article-29/documentation/opinion-recommendation/files/2014/wp217_en.pdf
- EDPB endorsed WP29 guidelines page: https://www.edpb.europa.eu/endorsed-wp29-guidelines_en
- Directive 2002/58/EC (ePrivacy Directive), consolidated text: https://eur-lex.europa.eu/eli/dir/2002/58/oj
- Cloudflare Workers documentation: https://developers.cloudflare.com/workers/
- Cloudflare D1 documentation: https://developers.cloudflare.com/d1/
