# iso-27001-risk-assessment-methodology

**Issue:** Conducting ISO 27001 Clause 6.1.2 information security risk assessments
**Date:** 2026-08-11
**Status:** documented

## Status correction

Corrected on 2026-12-26 against ISO/IEC 27001:2022 Clauses 6.1.1, 6.1.2, 6.1.3, 8.2 and 8.3, ISO/IEC 27005:2022, ISO 31000:2018, ISO/IEC 27002:2022 and Cloudflare D1 documentation.

Earlier revisions described an "ISO/IEC 27005-aligned" framework as the required method, presented a 1 to 5 likelihood-times-impact matrix as though the standard prescribed it, described risk treatment options as "Annex A options", stated that risk assessment must be reviewed at least annually and after significant changes, claimed gaps in the risk-to-control-to-SoA chain are major nonconformities, and said an asset inventory must match the ISMS scope. Corrected positions:

- **Clause 6.1.2 risk assessment requirements**: the organization shall define and apply an information security risk assessment process that (a) establishes and maintains information security risk criteria including (1) risk acceptance criteria and (2) criteria for performing risk assessments; (b) ensures repeated assessments produce consistent, valid and comparable results; (c) identifies risks associated with the loss of confidentiality, integrity and availability for information within the scope of the ISMS and identifies risk owners; (d) analyses risks by assessing potential consequences, assessing realistic likelihood and determining levels of risk; and (e) evaluates risks by comparing results with the criteria and prioritizing analysed risks for treatment. The organization shall retain documented information about the risk assessment process.
- **Clause 6.1.3 risk treatment requirements**: the organization shall define and apply a risk treatment process to (a) select appropriate treatment options taking account of the assessment results; (b) determine all controls necessary to implement the chosen options; (c) compare those controls with Annex A and verify no necessary controls are omitted; (d) produce a Statement of Applicability containing the necessary controls, justification for inclusion, whether they are implemented or not, and justification for excluding any Annex A controls; (e) formulate a risk treatment plan; and (f) obtain risk owners' approval of the plan and acceptance of the residual risks. Documented information about the risk treatment process shall be retained.
- **Method is organization-defined**: ISO/IEC 27001:2022 requires criteria and consistent, comparable results but does not prescribe a 1 to 5 scale, a multiplication formula, a risk matrix or a particular risk register layout. ISO/IEC 27005:2022 is guidance for managing information security risks aligned with ISO 31000:2018, not a certifiable requirement; a qualitative, semi-quantitative or quantitative method is acceptable when documented in the risk criteria and applied consistently. The 5 by 5 scoring used in the schema is an example local method.
- **Treatment options are not only Annex A controls**: the standard requires selecting treatment options, determining all controls necessary to implement them, and comparing them with Annex A; Annex A Note 3 states the control list is not exhaustive and additional controls can be included. Common option categories include avoiding the risk, reducing or modifying it with controls, sharing or transferring it, and accepting it; the organization defines the vocabulary and evaluation logic.
- **Timing**: Clause 8.2 requires risk assessments at planned intervals or when significant changes are proposed or occur, taking account of the criteria in 6.1.2 a). It does not set a minimum annual frequency. Clause 8.3 requires implementing the risk treatment plan and retaining documented information of the treatment results. Clause 6.3 requires planned changes to the ISMS; periodic review intervals are local policy.
- **Traceability and findings**: risk owners, assessment results, treatment plans, controls and SoA entries should be traceable, but ISO/IEC 27001:2022 does not classify a gap as a major nonconformity. Finding classification belongs to the certification body's accredited process and the organization's own internal audit and corrective-action process. The standard also does not state that an asset inventory must equal the ISMS scope; Clause 6.1.2 identifies risks for information within the scope, and asset inventory (Annex A 5.9) is a control selected through risk treatment when needed.
- **Code and evidence**: replaced the prose framework with `risk_criteria`, `risk_assessments`, `risk_register`, `risk_treatment_plans`, `risk_soa_links` and `risk_acceptances`, assessment lifecycle helpers, a documented local scoring function, treatment plan and control-link creation, risk owner plan approval with residual risk acceptance, a completion check and six Verification SQL queries.

## Symptom / Use-case

An organization has a spreadsheet risk register with scores in inconsistent formats, no approved risk criteria, no link from risks to treatment plans or controls, plan owners who are not the risk owners, and residual risks that no one formally accepted. An assessor asks how repeated assessments remain comparable and where the risk owners approved treatment. You need:

- An approved risk criteria record containing the scales, acceptance threshold and scoring method.
- Assessments with a scope, trigger and completion state.
- Risks with confidentiality, integrity or availability impact, likelihood, impact, score, owner and the information asset affected.
- Treatment plans with options, control links, risk owner approval and recorded residual risk acceptance.
- Verification queries for unassessed risks, untreated above-appetite risks, unapproved plans, missing control links, missing residual acceptance and overdue plans.

## Context

ISO/IEC 27001:2022 Clause 6.1.2 defines the information security risk assessment process, Clause 6.1.3 defines risk treatment and the Statement of Applicability, and Clause 8.2 requires the organization to perform risk assessments at planned intervals or when significant changes are proposed or occur. Clause 6.1.2 c) explicitly scopes identification to risks associated with the loss of confidentiality, integrity and availability for information within the ISMS scope, and requires identifying risk owners. Clause 6.1.3 f) requires risk owner approval of the treatment plan and acceptance of residual risks.

ISO/IEC 27005:2022 provides guidance that supports implementation of ISO/IEC 27001 risk requirements and adapts ISO 31000:2018 risk management principles to information security. Those documents are guidance for method design; they do not replace the normative text of ISO/IEC 27001:2022 and ISO/IEC 27005:2022 is not a certifiable management system standard.

The example method in this card uses positive integer likelihood and impact scores and a product score. The formula is not in the standard. Document whatever method the organization chooses in `risk_criteria`, store the criteria version used by each assessment, and keep the method stable within a comparison period so Clause 6.1.2 b) comparability holds. A criteria change creates a new criteria row; existing assessments keep their original criteria reference.

The schema uses text risk and assessment identifiers generated with `crypto.randomUUID()`, Unix-second timestamps, `CHECK` constraints for option, status and CIA impact values, and one D1 `batch()` call for multi-row creation. D1 rejects SQL transaction-control statements through bindings; `batch()` commits its statements in one SQLite transaction.

## 1. Schema — Criteria, Assessments, Risks, Treatment Plans, Control Links and Acceptances

```sql
-- migrations/0001_risk_management.sql
CREATE TABLE IF NOT EXISTS risk_criteria (
  criteria_id INTEGER PRIMARY KEY AUTOINCREMENT,
  version TEXT NOT NULL UNIQUE CHECK (length(trim(version)) > 0),
  likelihood_scale TEXT NOT NULL CHECK (length(trim(likelihood_scale)) > 0),
  impact_scale TEXT NOT NULL CHECK (length(trim(impact_scale)) > 0),
  score_method TEXT NOT NULL CHECK (length(trim(score_method)) > 0),
  acceptance_threshold INTEGER NOT NULL CHECK (acceptance_threshold >= 0),
  approved_at INTEGER NOT NULL,
  approved_by TEXT NOT NULL CHECK (length(trim(approved_by)) > 0)
);

CREATE TABLE IF NOT EXISTS risk_assessments (
  assessment_id TEXT PRIMARY KEY,
  criteria_id INTEGER NOT NULL REFERENCES risk_criteria(criteria_id),
  scope_note TEXT NOT NULL CHECK (length(trim(scope_note)) > 0),
  trigger TEXT NOT NULL CHECK (trigger IN ('planned', 'significant_change')),
  status TEXT NOT NULL CHECK (status IN ('draft', 'completed')),
  started_at INTEGER NOT NULL,
  completed_at INTEGER,
  performed_by TEXT NOT NULL CHECK (length(trim(performed_by)) > 0),
  notes TEXT,
  CHECK (status <> 'completed' OR completed_at IS NOT NULL)
);

CREATE INDEX IF NOT EXISTS idx_risk_assessments_status
  ON risk_assessments (status, started_at DESC);

CREATE TABLE IF NOT EXISTS risk_register (
  risk_id TEXT PRIMARY KEY,
  assessment_id TEXT NOT NULL REFERENCES risk_assessments(assessment_id),
  title TEXT NOT NULL CHECK (length(trim(title)) > 0),
  description TEXT NOT NULL CHECK (length(trim(description)) > 0),
  information_asset TEXT NOT NULL CHECK (length(trim(information_asset)) > 0),
  cia_impact TEXT NOT NULL CHECK (
    cia_impact IN ('confidentiality', 'integrity', 'availability', 'multiple')
  ),
  likelihood_score INTEGER NOT NULL CHECK (likelihood_score > 0),
  impact_score INTEGER NOT NULL CHECK (impact_score > 0),
  risk_score INTEGER NOT NULL CHECK (risk_score > 0),
  risk_owner TEXT NOT NULL CHECK (length(trim(risk_owner)) > 0),
  status TEXT NOT NULL CHECK (
    status IN ('open', 'treatment_planned', 'accepted', 'closed')
  ),
  created_at INTEGER NOT NULL,
  updated_at INTEGER NOT NULL
);

CREATE INDEX IF NOT EXISTS idx_risk_register_assessment
  ON risk_register (assessment_id);

CREATE TABLE IF NOT EXISTS risk_treatment_plans (
  plan_id TEXT PRIMARY KEY,
  risk_id TEXT NOT NULL REFERENCES risk_register(risk_id),
  treatment_option TEXT NOT NULL CHECK (
    treatment_option IN ('avoid', 'reduce', 'share', 'accept')
  ),
  controls_summary TEXT NOT NULL CHECK (length(trim(controls_summary)) > 0),
  plan_owner TEXT NOT NULL CHECK (length(trim(plan_owner)) > 0),
  due_at INTEGER,
  status TEXT NOT NULL CHECK (
    status IN ('planned', 'in_progress', 'implemented', 'verified', 'cancelled')
  ),
  residual_likelihood INTEGER CHECK (residual_likelihood IS NULL OR residual_likelihood > 0),
  residual_impact INTEGER CHECK (residual_impact IS NULL OR residual_impact > 0),
  residual_score INTEGER CHECK (residual_score IS NULL OR residual_score > 0),
  plan_approved_by TEXT,
  plan_approved_at INTEGER,
  created_at INTEGER NOT NULL,
  updated_at INTEGER NOT NULL
);

CREATE INDEX IF NOT EXISTS idx_treatment_plans_risk
  ON risk_treatment_plans (risk_id, status);

CREATE TABLE IF NOT EXISTS risk_soa_links (
  link_id INTEGER PRIMARY KEY AUTOINCREMENT,
  risk_id TEXT NOT NULL,
  plan_id TEXT NOT NULL REFERENCES risk_treatment_plans(plan_id),
  control_id TEXT NOT NULL CHECK (length(trim(control_id)) > 0),
  rationale TEXT NOT NULL CHECK (length(trim(rationale)) > 0),
  created_at INTEGER NOT NULL,
  UNIQUE (risk_id, plan_id, control_id)
);

CREATE TABLE IF NOT EXISTS risk_acceptances (
  acceptance_id INTEGER PRIMARY KEY AUTOINCREMENT,
  risk_id TEXT NOT NULL,
  plan_id TEXT NOT NULL UNIQUE REFERENCES risk_treatment_plans(plan_id),
  accepted_by TEXT NOT NULL CHECK (length(trim(accepted_by)) > 0),
  accepted_at INTEGER NOT NULL,
  rationale TEXT NOT NULL CHECK (length(trim(rationale)) > 0),
  accepted_residual_score INTEGER NOT NULL CHECK (accepted_residual_score > 0)
);

CREATE INDEX IF NOT EXISTS idx_risk_acceptances_plan
  ON risk_acceptances (plan_id);
```

## 2. TypeScript — Criteria, Assessments, Risks, Treatment Plans and Risk Owner Acceptance

```ts
// src/risk/risk-register.ts
export {};
interface RiskEnv {
  DB: D1Database;
}

type CiaImpact = 'confidentiality' | 'integrity' | 'availability' | 'multiple';
type AssessmentTrigger = 'planned' | 'significant_change';
type TreatmentOption = 'avoid' | 'reduce' | 'share' | 'accept';

interface CriteriaInput {
  version: string;
  likelihoodScale: string;
  impactScale: string;
  scoreMethod: string;
  acceptanceThreshold: number;
}

interface AssessmentInput {
  criteriaId: number;
  scopeNote: string;
  trigger: AssessmentTrigger;
  performedBy: string;
  notes: string | null;
}

interface RiskInput {
  assessmentId: string;
  title: string;
  description: string;
  informationAsset: string;
  ciaImpact: CiaImpact;
  likelihood: number;
  impact: number;
  riskOwner: string;
}

interface ControlLinkInput {
  controlId: string;
  rationale: string;
}

interface TreatmentPlanInput {
  riskId: string;
  treatmentOption: TreatmentOption;
  controlsSummary: string;
  planOwner: string;
  dueAt: number | null;
  residualLikelihood: number | null;
  residualImpact: number | null;
  residualScore: number | null;
  controlLinks: ControlLinkInput[];
}

function hasText(value: string | null): boolean {
  return typeof value === 'string' && value.trim().length > 0;
}

function computeRiskScore(likelihood: number, impact: number): number {
  // Example local method documented in risk_criteria.score_method.
  if (!Number.isInteger(likelihood) || likelihood < 1) {
    throw new Error('Likelihood must be a positive integer.');
  }
  if (!Number.isInteger(impact) || impact < 1) {
    throw new Error('Impact must be a positive integer.');
  }
  return likelihood * impact;
}

async function createRiskCriteria(
  env: RiskEnv,
  actor: string,
  input: CriteriaInput,
  now: number = Math.floor(Date.now() / 1000),
): Promise<number> {
  if (!hasText(actor)) throw new Error('An authenticated approver is required.');
  if (!hasText(input.version)) throw new Error('Criteria version is required.');
  if (!hasText(input.likelihoodScale) || !hasText(input.impactScale)) {
    throw new Error('Likelihood and impact scale definitions are required.');
  }
  if (!hasText(input.scoreMethod)) throw new Error('A score method is required.');
  if (!Number.isInteger(input.acceptanceThreshold) || input.acceptanceThreshold < 0) {
    throw new Error('Acceptance threshold must be a non-negative integer.');
  }
  const row = await env.DB.prepare(
    `INSERT INTO risk_criteria
       (version, likelihood_scale, impact_scale, score_method,
        acceptance_threshold, approved_at, approved_by)
     VALUES (?1, ?2, ?3, ?4, ?5, ?6, ?7)
     RETURNING criteria_id`,
  ).bind(
    input.version.trim(),
    input.likelihoodScale.trim(),
    input.impactScale.trim(),
    input.scoreMethod.trim(),
    input.acceptanceThreshold,
    now,
    actor.trim(),
  ).first<{ criteria_id: number }>();
  if (!row) throw new Error('Risk criteria insert failed.');
  return row.criteria_id;
}

async function createRiskAssessment(
  env: RiskEnv,
  input: AssessmentInput,
  now: number = Math.floor(Date.now() / 1000),
): Promise<{ assessmentId: string }> {
  if (!hasText(input.scopeNote)) throw new Error('Assessment scope is required.');
  if (!hasText(input.performedBy)) throw new Error('Performer is required.');
  if (input.trigger !== 'planned' && input.trigger !== 'significant_change') {
    throw new Error('Assessment trigger is not recognized.');
  }
  const criteria = await env.DB.prepare(
    `SELECT criteria_id FROM risk_criteria WHERE criteria_id = ?1`,
  ).bind(input.criteriaId).first<{ criteria_id: number }>();
  if (!criteria) throw new Error('Risk criteria not found.');
  const assessmentId = crypto.randomUUID();
  await env.DB.prepare(
    `INSERT INTO risk_assessments
       (assessment_id, criteria_id, scope_note, trigger, status,
        started_at, completed_at, performed_by, notes)
     VALUES (?1, ?2, ?3, ?4, 'draft', ?5, NULL, ?6, ?7)`,
  ).bind(
    assessmentId,
    input.criteriaId,
    input.scopeNote.trim(),
    input.trigger,
    now,
    input.performedBy.trim(),
    hasText(input.notes) ? input.notes!.trim() : null,
  ).run();
  return { assessmentId };
}

async function addRisk(
  env: RiskEnv,
  input: RiskInput,
  now: number = Math.floor(Date.now() / 1000),
): Promise<{ riskId: string; riskScore: number }> {
  if (!hasText(input.title) || !hasText(input.description)) {
    throw new Error('Risk title and description are required.');
  }
  if (!hasText(input.informationAsset)) {
    throw new Error('An information asset reference is required.');
  }
  if (!hasText(input.riskOwner)) {
    throw new Error('Clause 6.1.2 c) requires a risk owner.');
  }
  const assessment = await env.DB.prepare(
    `SELECT status FROM risk_assessments WHERE assessment_id = ?1`,
  ).bind(input.assessmentId).first<{ status: string }>();
  if (!assessment) throw new Error('Assessment not found.');
  if (assessment.status !== 'draft') {
    throw new Error('Risks can only be added to a draft assessment.');
  }
  const riskScore = computeRiskScore(input.likelihood, input.impact);
  const riskId = crypto.randomUUID();
  await env.DB.prepare(
    `INSERT INTO risk_register
       (risk_id, assessment_id, title, description, information_asset,
        cia_impact, likelihood_score, impact_score, risk_score,
        risk_owner, status, created_at, updated_at)
     VALUES (?1, ?2, ?3, ?4, ?5, ?6, ?7, ?8, ?9, ?10, 'open', ?11, ?11)`,
  ).bind(
    riskId,
    input.assessmentId,
    input.title.trim(),
    input.description.trim(),
    input.informationAsset.trim(),
    input.ciaImpact,
    input.likelihood,
    input.impact,
    riskScore,
    input.riskOwner.trim(),
    now,
  ).run();
  return { riskId, riskScore };
}

async function completeRiskAssessment(
  env: RiskEnv,
  actor: string,
  assessmentId: string,
  now: number = Math.floor(Date.now() / 1000),
): Promise<void> {
  if (!hasText(actor)) throw new Error('An authenticated performer is required.');
  const count = await env.DB.prepare(
    `SELECT COUNT(*) AS risk_count FROM risk_register WHERE assessment_id = ?1`,
  ).bind(assessmentId).first<{ risk_count: number }>();
  if (!count || count.risk_count === 0) {
    throw new Error('A completed assessment must identify at least one risk.');
  }
  const result = await env.DB.prepare(
    `UPDATE risk_assessments
     SET status = 'completed', completed_at = ?2
     WHERE assessment_id = ?1 AND status = 'draft'
     RETURNING assessment_id`,
  ).bind(assessmentId, now).first<{ assessment_id: string }>();
  if (!result) throw new Error('Draft assessment not found.');
}

async function createTreatmentPlan(
  env: RiskEnv,
  input: TreatmentPlanInput,
  now: number = Math.floor(Date.now() / 1000),
): Promise<{ planId: string }> {
  if (!hasText(input.controlsSummary) || !hasText(input.planOwner)) {
    throw new Error('A controls summary and plan owner are required.');
  }
  const options: TreatmentOption[] = ['avoid', 'reduce', 'share', 'accept'];
  if (!options.includes(input.treatmentOption)) {
    throw new Error('Treatment option is not recognized.');
  }
  if (input.treatmentOption === 'reduce' && input.controlLinks.length === 0) {
    throw new Error('A reduce plan must link at least one control.');
  }
  for (const link of input.controlLinks) {
    if (!hasText(link.controlId) || !hasText(link.rationale)) {
      throw new Error('Every control link requires a control identifier and rationale.');
    }
  }
  const residualValues = [
    input.residualLikelihood,
    input.residualImpact,
    input.residualScore,
  ];
  const hasResidual = residualValues.some((value) => value !== null);
  if (hasResidual && residualValues.some((value) => value === null || value <= 0)) {
    throw new Error('Residual likelihood, impact and score must all be positive.');
  }
  const risk = await env.DB.prepare(
    `SELECT risk_id FROM risk_register WHERE risk_id = ?1`,
  ).bind(input.riskId).first<{ risk_id: string }>();
  if (!risk) throw new Error('Risk not found.');
  const planId = crypto.randomUUID();
  const statements = [
    env.DB.prepare(
      `INSERT INTO risk_treatment_plans
         (plan_id, risk_id, treatment_option, controls_summary, plan_owner,
          due_at, status, residual_likelihood, residual_impact, residual_score,
          plan_approved_by, plan_approved_at, created_at, updated_at)
       VALUES (?1, ?2, ?3, ?4, ?5, ?6, 'planned', ?7, ?8, ?9, NULL, NULL, ?10, ?10)`,
    ).bind(
      planId,
      input.riskId,
      input.treatmentOption,
      input.controlsSummary.trim(),
      input.planOwner.trim(),
      input.dueAt,
      input.residualLikelihood,
      input.residualImpact,
      input.residualScore,
      now,
    ),
    env.DB.prepare(
      `UPDATE risk_register
       SET status = 'treatment_planned', updated_at = ?2
       WHERE risk_id = ?1`,
    ).bind(input.riskId, now),
  ];
  for (const link of input.controlLinks) {
    statements.push(
      env.DB.prepare(
        `INSERT INTO risk_soa_links
           (risk_id, plan_id, control_id, rationale, created_at)
         VALUES (?1, ?2, ?3, ?4, ?5)`,
      ).bind(
        input.riskId,
        planId,
        link.controlId.trim(),
        link.rationale.trim(),
        now,
      ),
    );
  }
  await env.DB.batch(statements);
  return { planId };
}

async function approvePlanAndAcceptResidual(
  env: RiskEnv,
  actor: string,
  planId: string,
  rationale: string,
  now: number = Math.floor(Date.now() / 1000),
): Promise<void> {
  if (!hasText(actor)) throw new Error('An authenticated risk owner is required.');
  if (!hasText(rationale)) throw new Error('An acceptance rationale is required.');
  const row = await env.DB.prepare(
    `SELECT p.plan_id, p.risk_id, p.treatment_option, p.plan_approved_at,
            p.residual_score, r.risk_owner
     FROM risk_treatment_plans p
     JOIN risk_register r ON r.risk_id = p.risk_id
     WHERE p.plan_id = ?1`,
  ).bind(planId).first<{
    plan_id: string;
    risk_id: string;
    treatment_option: string;
    plan_approved_at: number | null;
    residual_score: number | null;
    risk_owner: string;
  }>();
  if (!row) throw new Error('Treatment plan not found.');
  if (row.plan_approved_at !== null) {
    throw new Error('Treatment plan is already approved.');
  }
  if (row.risk_owner !== actor.trim()) {
    throw new Error('Clause 6.1.3 f) requires approval by the recorded risk owner.');
  }
  if (row.residual_score === null) {
    throw new Error('Residual risk score is required before acceptance.');
  }
  await env.DB.batch([
    env.DB.prepare(
      `INSERT INTO risk_acceptances
         (risk_id, plan_id, accepted_by, accepted_at, rationale, accepted_residual_score)
       VALUES (?1, ?2, ?3, ?4, ?5, ?6)`,
    ).bind(
      row.risk_id,
      planId,
      actor.trim(),
      now,
      rationale.trim(),
      row.residual_score,
    ),
    env.DB.prepare(
      `UPDATE risk_treatment_plans
       SET plan_approved_by = ?2, plan_approved_at = ?3, updated_at = ?3
       WHERE plan_id = ?1 AND plan_approved_at IS NULL`,
    ).bind(planId, actor.trim(), now),
    env.DB.prepare(
      `UPDATE risk_register
       SET status = 'accepted', updated_at = ?2
       WHERE risk_id = ?1`,
    ).bind(row.risk_id, now),
  ]);
}

export {
  addRisk,
  approvePlanAndAcceptResidual,
  completeRiskAssessment,
  computeRiskScore,
  createRiskAssessment,
  createRiskCriteria,
  createTreatmentPlan,
};
export type {
  AssessmentInput,
  AssessmentTrigger,
  CiaImpact,
  ControlLinkInput,
  CriteriaInput,
  RiskEnv,
  RiskInput,
  TreatmentOption,
  TreatmentPlanInput,
};
```

## 3. Verification

```sql
SELECT a.assessment_id, a.scope_note, a.performed_by, a.completed_at
FROM risk_assessments a
WHERE a.status = 'completed'
  AND NOT EXISTS (
    SELECT 1 FROM risk_register r WHERE r.assessment_id = a.assessment_id
  )
ORDER BY a.completed_at ASC;
```

```sql
SELECT r.risk_id, r.title, r.risk_score, c.acceptance_threshold, r.risk_owner
FROM risk_register r
JOIN risk_assessments a ON a.assessment_id = r.assessment_id
JOIN risk_criteria c ON c.criteria_id = a.criteria_id
WHERE r.risk_score > c.acceptance_threshold
  AND r.status <> 'closed'
  AND NOT EXISTS (
    SELECT 1 FROM risk_treatment_plans p
    WHERE p.risk_id = r.risk_id AND p.status <> 'cancelled'
  )
ORDER BY r.risk_score DESC
LIMIT 100;
```

```sql
SELECT p.plan_id, p.risk_id, p.treatment_option, p.plan_owner, p.plan_approved_at
FROM risk_treatment_plans p
WHERE p.status <> 'cancelled'
  AND (p.plan_approved_at IS NULL OR p.plan_approved_by IS NULL)
ORDER BY p.created_at ASC
LIMIT 100;
```

```sql
SELECT p.plan_id, p.risk_id, p.treatment_option, p.controls_summary
FROM risk_treatment_plans p
WHERE p.treatment_option = 'reduce'
  AND NOT EXISTS (
    SELECT 1 FROM risk_soa_links l WHERE l.plan_id = p.plan_id
  )
ORDER BY p.created_at ASC
LIMIT 100;
```

```sql
SELECT p.plan_id, p.risk_id, p.status, p.residual_score, r.risk_owner
FROM risk_treatment_plans p
JOIN risk_register r ON r.risk_id = p.risk_id
WHERE (
    p.status IN ('implemented', 'verified')
    OR p.plan_approved_at IS NOT NULL
  )
  AND NOT EXISTS (
    SELECT 1 FROM risk_acceptances a WHERE a.plan_id = p.plan_id
  )
ORDER BY p.updated_at ASC
LIMIT 100;
```

```sql
SELECT p.plan_id, p.risk_id, p.plan_owner, p.due_at, p.status
FROM risk_treatment_plans p
WHERE p.due_at IS NOT NULL
  AND p.due_at < unixepoch()
  AND p.status NOT IN ('verified', 'cancelled')
ORDER BY p.due_at ASC
LIMIT 100;
```

## Anti-patterns

- Running ad hoc risk workshops with different scales each time. Clause 6.1.2 b) requires repeated assessments to produce consistent, valid and comparable results; changing criteria requires a documented method change and a new criteria version.
- Using a likelihood-times-impact score without defining likelihood, impact and acceptance criteria. Clause 6.1.2 a) requires both risk acceptance criteria and criteria for performing assessments.
- Listing risks without a named risk owner. Clause 6.1.2 c) 2) requires identifying risk owners, and Clause 6.1.3 f) requires their approval of the treatment plan and acceptance of residual risk.
- Treating Annex A as the only source of controls. Clause 6.1.3 Note 3 allows additional controls, and the comparison in 6.1.3 c) is to verify that no necessary controls were omitted.
- Closing a treatment plan without recording residual likelihood, impact and score and without the risk owner's acceptance. Clause 6.1.3 f) covers both plan approval and residual risk acceptance.
- Assuming an annual risk assessment satisfies Clause 8.2. Perform assessments at the planned intervals defined in policy or when significant changes are proposed or occur.

## Gotchas

- The schema's `computeRiskScore` multiplies likelihood and impact. That is a local example only; if the organization uses a matrix, weighted formula or quantitative analysis, update the function and `risk_criteria.score_method` together.
- `risk_treatment_plans.residual_likelihood`, `residual_impact` and `residual_score` are nullable so that a plan can be drafted before analysis. Approval requires a residual score through the helper; the verification query flags implemented plans that lack any acceptance.
- `risk_soa_links.control_id` is text and is not foreign-keyed to an Annex A catalogue in this card. In an integrated schema, add a foreign key or validate the control identifier against the SoA table used by the organization.
- `approvePlanAndAcceptResidual` compares the authenticated actor string with the recorded `risk_owner`. Treat that as a local implementation of Clause 6.1.3 f); if the risk owner delegates approval, record the delegation and revise the policy and check accordingly.
- A plan created with `treatment_option = 'accept'` still needs a controls summary and residual acceptance. The option records that the organization chose to accept rather than avoid, reduce or share the risk.
- D1 binds at most 100 parameters per statement, 100 KB of SQL text per statement and 30 seconds per query. Each statement in `createTreatmentPlan` binds at most ten parameters; a risk with many control links may require chunking across batches because batch atomicity applies to one `batch()` call.
- `risk_criteria` rows are intended to be immutable. If a method changes, insert a new version and point new assessments at it instead of editing historical criteria, so completed assessments remain comparable with their original basis.

## Related

- [ISO 27001 Annex A controls](iso-27001-annex-a-controls.md)
- [ISO 27001 ISMS scope definition](iso-27001-isms-scope-definition.md)
- [ISO 27001 management review](iso-27001-management-review.md)
- [ISO 27001 compliance](iso-27001-compliance.md)
- [ISO 27001 internal audit process](iso-27001-internal-audit-process.md)
- [ISO 27001 continuous monitoring automation with Workers and D1](iso-27001-continuous-monitoring-automation-workers-d1.md)
- [ISO 27001 asset inventory automation with Workers and D1](iso-27001-asset-inventory-automation-workers-d1.md)
- [Vendor security assessment](vendor-security-assessment.md)

## Sources

- ISO/IEC 27001:2022: https://www.iso.org/standard/27001
- ISO/IEC 27002:2022: https://www.iso.org/standard/27002
- ISO/IEC 27005:2022: https://www.iso.org/standard/80585.html
- ISO 31000:2018: https://www.iso.org/standard/65694.html
- ISO/IEC 27006-1:2024: https://www.iso.org/standard/82908.html
- ISO/IEC 17021-1:2015: https://www.iso.org/standard/61651.html
- Cloudflare D1 limits: https://developers.cloudflare.com/d1/platform/limits/
- Cloudflare D1 SQL statements: https://developers.cloudflare.com/d1/sql-api/sql-statements/
