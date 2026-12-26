# gdpr-international-transfers-schrems2

**Issue:** Lawful mechanisms for transferring EU personal data after Schrems II invalidated Privacy Shield
**Date:** 2026-08-11
**Status:** documented

## Status correction

Corrected on 2026-12-26 against Regulation (EU) 2016/679 (GDPR) Chapter V Articles 44–49, the CJEU judgment in Case C-311/18 Schrems II (16 July 2020), Commission Implementing Decision (EU) 2021/914 (2021 SCCs), Commission Implementing Decision (EU) 2023/1795 (EU-US Data Privacy Framework adequacy decision) and Commission guidance on international transfers.

Earlier revisions presented transfer mechanisms as a strict priority order, claimed a Transfer Impact Assessment is required even when an adequacy decision such as the Data Privacy Framework applies, described the EU-US DPF only as self-certification without the active List, scope and adequacy decision, said SCCs must be used verbatim without noting the Clause 2(a) allowances, described BCRs as approved by the lead DPA and derogations without the Article 49(1)(a)–(g) conditions or Article 49(3) public-authority limit, and listed an adequacy country list as though it were static. Corrected positions:

- **Schrems II holding**: Case C-311/18 (16 July 2020) invalidated Commission Implementing Decision (EU) 2016/1250 on the EU-US Privacy Shield, upheld the validity of the 2010 SCC decision while requiring controllers to verify on a case-by-case basis whether the destination country's law ensures essentially equivalent protection and to adopt supplementary measures where it does not. The judgment did not abolish transfers; it made the assessment and safeguards real obligations.
- **Chapter V structure (§§ 44–49)**: transfers outside the EEA require an adequacy decision under Article 45, appropriate safeguards under Article 46 (with enforceable data subject rights and effective legal remedies) or a specific-situation derogation under Article 49. Article 44 requires all Chapter V provisions to be applied so that the level of protection is not undermined; transfers include onward transfers and remote access from a third country.
- **Article 45 adequacy**: where the Commission has adopted an adequacy decision covering the third country, territory, sector or international organisation, a transfer may take place without specific authorisation and without the Article 46 safeguards analysis. The Commission must review adequacy at least every four years (§ 45(3)) and may repeal or suspend a decision if protection is no longer adequate (§ 45(5)). The Commission publishes the current adequacy list; this card no longer asserts a fixed list of countries. The EU-US Data Privacy Framework (Implementing Decision (EU) 2023/1795, 10 July 2023) is an adequacy decision only for US organisations that are certified and listed on the Data Privacy Framework List.
- **EU-US DPF limits**: a US organisation must be on the active DPF List and the transfer must fall within its scope of certification; certification status and scope are published at dataprivacyframework.gov. Transfers to US organisations not on the list, or outside their certification scope, need SCCs or another mechanism. The DPF remains subject to legal challenge and re-certification; monitor its status and do not treat it as a blanket adequacy for the United States.
- **Article 46 safeguards**: appropriate safeguards may be provided without specific authorisation by a legally binding instrument between public authorities, binding corporate rules under Article 47, standard data protection clauses adopted by the Commission (the 2021 SCCs in Decision (EU) 2021/914) or by a supervisory authority and approved by the Commission, approved codes of conduct with binding commitments, or an approved certification mechanism with binding commitments (§ 46(2)). Other contractual clauses or administrative arrangements between public authorities require authorisation from the competent supervisory authority (§ 46(3)); the consistency mechanism applies (§ 46(4)).
- **2021 SCCs**: Decision (EU) 2021/914 contains four modules — Module 1 controller to controller, Module 2 controller to processor, Module 3 processor to processor, Module 4 processor to controller. Clause 2(a) prohibits modifying the SCCs except to select the applicable module and options, complete annexes, or add clauses that do not contradict the SCCs and do not affect the third-party beneficiary rights of data subjects. The 2010/87/EU clauses were replaced; the transition for contracts concluded before 27 September 2021 ended on 27 December 2022.
- **SCC assessment (Clause 14) and supplementary measures**: where relying on SCCs, the parties must assess whether third-country laws and practices prevent the importer from fulfilling its SCC obligations, taking into account the specific transfer, and document the assessment; EDPB Recommendations 01/2020 set out a methodology for assessing destination law and selecting supplementary measures (for example strong encryption with keys held in the EEA where the importer cannot access keys, pseudonymisation, split or local processing, and additional contractual safeguards). The assessment is commonly called a Transfer Impact Assessment (TIA); the GDPR text uses the Article 46 safeguards requirement and Clause 14 of the SCCs rather than the label "TIA".
- **No automatic TIA for adequacy**: the old statement that a TIA is required even when using SCCs or the DPF was too broad. Where a valid adequacy decision covers the transfer, Article 46 safeguards and the Clause 14 assessment are not the legal basis; still verify the Commission decision's scope, recipient certification (for the DPF) and any sectoral or territorial limits. For SCCs, the Clause 14 assessment and supplementary measures analysis are required.
- **BCRs (§ 47)**: binding corporate rules are approved by the competent supervisory authority through the consistency mechanism (§ 47(1)); they must be legally binding and enforceable on all members of the group of undertakings, including their employees, and specify a set of Article 47(2) elements (structure and contact details, data categories, purposes, data subject rights, complaint procedure, oversight and audit, training, DPO where applicable, redress and liability). BCRs for processors have additional Article 47(2) requirements and are not a self-service mechanism.
- **Derogations (§ 49)**: explicit consent under § 49(1)(a) requires the data subject to be informed of the possible risks before consenting; other derogations cover contract performance, contract in the subject's interest, important public interest, legal claims, vital interests and register transfers. The compelling-legitimate-interests derogation in § 49(1) second subparagraph requires a transfer that is not repetitive, concerns only a limited number of data subjects, is necessary for compelling legitimate interests not overridden by the data subject's rights and freedoms, has been assessed in all circumstances and has suitable safeguards, with notification to the supervisory authority and data subject (§§ 49(1) second subparagraph, 49(3)–(4)); § 49(3) excludes points (a)–(c) of § 49(1) and the compelling-legitimate-interests route for public authorities exercising public powers. Derogations are not a substitute for systematic, routine transfers.
- **UK and other regimes**: UK GDPR transfers require UK mechanisms (the UK IDTA or the UK Addendum to EU SCCs) for UK-to-third-country transfers; EU SCCs alone do not cover UK transfers. Other jurisdictions have their own transfer rules; map them separately.
- **Onward transfers and subprocessors**: every onward transfer to a subprocessor or recipient must have its own Chapter V mechanism; SCC Clause 8.7 and 8.8 impose onward-transfer obligations on the importer, and the processor remains liable to the controller. A data flow map should list every link in the chain.
- **Governance**: maintain a transfer register with destination, recipient, mechanism, decision or SCC reference, assessment date, supplementary measures and review date; monitor adequacy decisions, court judgments, DPF litigation, sanctions, government access law changes and subprocessor changes; escalate high residual risk and document acceptance at the accountable management level, with DPO involvement.
- **Code and links**: replaced the short priority list and dead links with a D1 transfer register, SCC module selector, assessment and onward-transfer schema, TypeScript decision checks, relative links to existing cards and official sources.

## Symptom / Use-case

An EU controller uses a US analytics platform that claims "Privacy Shield certified" on its website, sends support data to a second US vendor without checking whether it is on the Data Privacy Framework List, and relies on 2010 SCCs for a subprocessor. A regulator asks for the transfer register, the destination-law assessments and the supplementary measures for law-enforcement access risk. The team needs a flow map with roles and mechanisms, a DPF certification check, the correct 2021 SCC module, a documented Clause 14 assessment with supplementary measures, and monitoring of adequacy and legal changes.

## Context

Key requirements in force on 26 December 2026:

- **Instrument**: GDPR Articles 44–49 and 46(2)–(4); CJEU Case C-311/18 Schrems II; Commission Implementing Decision (EU) 2021/914 (2021 SCCs); Commission Implementing Decision (EU) 2023/1795 (EU-US DPF adequacy); Commission adequacy decisions list.
- **Mechanisms**: adequacy (§ 45), appropriate safeguards under § 46 (SCCs, BCRs, codes, certification, public-authority instruments), or narrow § 49 derogations; § 46(3) ad hoc clauses and administrative arrangements require supervisory authority authorisation.
- **DPF**: only active certified US organisations on the Data Privacy Framework List within the scope of certification.
- **SCCs**: four modules; Clause 2(a) modification limits; Clause 14 assessment; supplementary measures where destination law or practice prevents compliance; 2010 SCC transition ended 27 December 2022.
- **BCRs and derogations**: Article 47 approval by the competent supervisory authority; Article 49 derogations interpreted narrowly and generally non-systematic; compelling-legitimate-interests route requires non-repetitive, limited transfers with safeguards, SA notification and subject notice.
- **Records**: data flow map, transfer register, DPF or adequacy reference, SCC module and annexes, Clause 14 assessment, supplementary measures, onward-transfer evidence, review dates.

---

## 1. Transfer Classification, SCC Module Selection and Assessment Requirement

```typescript
// src/gdpr/international-transfers.ts
export type TransferMechanism = 'adequacy' | 'sccs' | 'bcrs' | 'article_46_code' | 'article_46_certification' | 'article_49_derogation' | 'none';
export type Role = 'controller' | 'processor';
export type SccModule = 1 | 2 | 3 | 4;

export function selectSccModule(exporter: Role, importer: Role): SccModule {
  if (exporter === 'controller' && importer === 'controller') return 1;
  if (exporter === 'controller' && importer === 'processor') return 2;
  if (exporter === 'processor' && importer === 'processor') return 3;
  return 4;
}

export function requiresClause14Assessment(mechanism: TransferMechanism): boolean {
  return mechanism === 'sccs';
}

export interface DpfCheck {
  onDpfList: boolean;
  certificationActive: boolean;
  scopeCoversTransfer: boolean;
}

export function dpfAdequacyAvailable(check: DpfCheck): boolean {
  return check.onDpfList && check.certificationActive && check.scopeCoversTransfer;
}

export interface TransferInput {
  destinationCountry: string;
  mechanism: TransferMechanism;
  sccModule?: SccModule;
  dpfCheck?: DpfCheck;
  adequacyDecisionRef?: string;
  bcrApprovalRef?: string;
  derogationGround?: 'explicit_consent_informed' | 'contract' | 'contract_in_interest' | 'public_interest' | 'legal_claims' | 'vital_interests' | 'register' | 'compelling_legitimate_interests';
  nonRepetitiveAndLimited?: boolean;
  safeguardsDocumented?: boolean;
}

export function validateTransfer(input: TransferInput): string[] {
  const defects: string[] = [];
  if (!input.destinationCountry.trim()) defects.push('destinationCountry');
  if (input.mechanism === 'adequacy') {
    if (!input.adequacyDecisionRef?.trim()) defects.push('adequacyDecisionRef');
    if (input.destinationCountry === 'US' && input.dpfCheck && !dpfAdequacyAvailable(input.dpfCheck)) {
      defects.push('dpfCheck');
    }
  }
  if (input.mechanism === 'sccs' && !input.sccModule) defects.push('sccModule');
  if (input.mechanism === 'bcrs' && !input.bcrApprovalRef?.trim()) defects.push('bcrApprovalRef');
  if (input.mechanism === 'article_49_derogation') {
    if (!input.derogationGround) defects.push('derogationGround');
    if (input.derogationGround === 'compelling_legitimate_interests') {
      if (!input.nonRepetitiveAndLimited) defects.push('nonRepetitiveAndLimited');
      if (!input.safeguardsDocumented) defects.push('safeguardsDocumented');
    }
  }
  if (input.mechanism === 'none') defects.push('mechanism');
  return defects;
}
```

```sql
-- migrations/0001_gdpr_transfers.sql
CREATE TABLE IF NOT EXISTS gdpr_transfer_register (
  id TEXT PRIMARY KEY,
  destination_country TEXT NOT NULL,
  recipient_name TEXT NOT NULL,
  recipient_role TEXT NOT NULL CHECK (recipient_role IN ('controller', 'processor', 'subprocessor', 'joint_controller')),
  data_categories TEXT NOT NULL,
  purposes TEXT NOT NULL,
  mechanism TEXT NOT NULL CHECK (
    mechanism IN ('adequacy', 'sccs', 'bcrs', 'article_46_code', 'article_46_certification', 'article_49_derogation', 'none')
  ),
  scc_module INTEGER CHECK (scc_module IS NULL OR scc_module BETWEEN 1 AND 4),
  adequacy_decision_ref TEXT NOT NULL DEFAULT '',
  dpf_certified INTEGER NOT NULL DEFAULT 0 CHECK (dpf_certified IN (0, 1)),
  dpf_list_verified_on TEXT,
  bcr_approval_ref TEXT NOT NULL DEFAULT '',
  derogation_ground TEXT NOT NULL DEFAULT '',
  law_assessment_ref TEXT NOT NULL DEFAULT '',
  supplementary_measures TEXT NOT NULL DEFAULT '',
  reviewed_on TEXT NOT NULL,
  next_review_on TEXT NOT NULL,
  status TEXT NOT NULL DEFAULT 'active' CHECK (status IN ('planned', 'active', 'suspended', 'terminated'))
);

CREATE INDEX IF NOT EXISTS idx_gdpr_transfer_register_status ON gdpr_transfer_register(status);
CREATE INDEX IF NOT EXISTS idx_gdpr_transfer_register_review ON gdpr_transfer_register(next_review_on);
```

## 2. Registering Transfers and DPF Verification

```typescript
// src/gdpr/transfer-register.ts
import { validateTransfer, type SccModule, type TransferMechanism, type TransferInput } from './international-transfers';

export interface RegisterTransferInput extends TransferInput {
  recipientName: string;
  recipientRole: 'controller' | 'processor' | 'subprocessor' | 'joint_controller';
  dataCategories: string;
  purposes: string;
  reviewedOn: string;
  nextReviewOn: string;
  supplementaryMeasures?: string;
  lawAssessmentRef?: string;
}

export async function registerTransfer(
  input: RegisterTransferInput,
  db: D1Database,
): Promise<{ id: string }> {
  const defects = validateTransfer(input);
  if (defects.length > 0) throw new Error(`Transfer record invalid: ${defects.join(', ')}`);
  const id = crypto.randomUUID();
  await db.prepare(`
    INSERT INTO gdpr_transfer_register
      (id, destination_country, recipient_name, recipient_role, data_categories, purposes,
       mechanism, scc_module, adequacy_decision_ref, dpf_certified, dpf_list_verified_on,
       bcr_approval_ref, derogation_ground, law_assessment_ref, supplementary_measures,
       reviewed_on, next_review_on)
    VALUES (?1, ?2, ?3, ?4, ?5, ?6, ?7, ?8, ?9, ?10, ?11, ?12, ?13, ?14, ?15, ?16, ?17)
  `).bind(
    id,
    input.destinationCountry.trim(),
    input.recipientName.trim(),
    input.recipientRole,
    input.dataCategories.trim(),
    input.purposes.trim(),
    input.mechanism,
    input.sccModule ?? null,
    input.adequacyDecisionRef?.trim() ?? '',
    input.dpfCheck ? (input.dpfCheck.onDpfList ? 1 : 0) : 0,
    input.dpfCheck ? input.reviewedOn : null,
    input.bcrApprovalRef?.trim() ?? '',
    input.derogationGround ?? '',
    input.lawAssessmentRef?.trim() ?? '',
    input.supplementaryMeasures?.trim() ?? '',
    input.reviewedOn,
    input.nextReviewOn,
  ).run();
  return { id };
}

export interface DpfVerification {
  transferId: string;
  verifiedOn: string;
  onList: boolean;
  certificationActive: boolean;
  scopeCoversProcessing: boolean;
  evidenceRef: string;
}

export async function recordDpfVerification(
  verification: DpfVerification,
  db: D1Database,
): Promise<void> {
  if (!verification.evidenceRef.trim()) throw new Error('Record the DPF List evidence reference');
  const usable = verification.onList && verification.certificationActive && verification.scopeCoversProcessing;
  await db.batch([
    db.prepare(`
      INSERT INTO gdpr_transfer_dpf_check
        (id, transfer_id, verified_on, on_list, certification_active, scope_covers_processing, evidence_ref)
      VALUES (?1, ?2, ?3, ?4, ?5, ?6, ?7)
    `).bind(
      crypto.randomUUID(),
      verification.transferId,
      verification.verifiedOn,
      verification.onList ? 1 : 0,
      verification.certificationActive ? 1 : 0,
      verification.scopeCoversProcessing ? 1 : 0,
      verification.evidenceRef.trim(),
    ),
    db.prepare(`
      UPDATE gdpr_transfer_register
      SET dpf_certified = ?1, dpf_list_verified_on = ?2
      WHERE id = ?3
    `).bind(usable ? 1 : 0, verification.verifiedOn, verification.transferId),
  ]);
}
```

```sql
CREATE TABLE IF NOT EXISTS gdpr_transfer_dpf_check (
  id TEXT PRIMARY KEY,
  transfer_id TEXT NOT NULL REFERENCES gdpr_transfer_register(id),
  verified_on TEXT NOT NULL,
  on_list INTEGER NOT NULL CHECK (on_list IN (0, 1)),
  certification_active INTEGER NOT NULL CHECK (certification_active IN (0, 1)),
  scope_covers_processing INTEGER NOT NULL CHECK (scope_covers_processing IN (0, 1)),
  evidence_ref TEXT NOT NULL
);

CREATE INDEX IF NOT EXISTS idx_gdpr_transfer_dpf_transfer ON gdpr_transfer_dpf_check(transfer_id);
```

## 3. Clause 14 Assessments, Supplementary Measures and Onward Transfers

```typescript
// src/gdpr/transfer-assessment.ts
export interface AssessmentInput {
  transferId: string;
  destinationCountry: string;
  relevantLaws: string;
  governmentAccess: string;
  redressMechanism: string;
  riskToDataSubjects: string;
  supplementaryMeasures: string;
  residualRisk: 'low' | 'medium' | 'high';
  assessedOn: string;
  assessedBy: string;
  nextReviewOn: string;
}

export async function recordTransferAssessment(
  input: AssessmentInput,
  db: D1Database,
): Promise<void> {
  if (input.relevantLaws.trim().length < 20 || input.governmentAccess.trim().length < 20) {
    throw new Error('Document the destination law and government access analysis');
  }
  if (input.residualRisk === 'high' && input.supplementaryMeasures.trim().length < 20) {
    throw new Error('Record supplementary measures or stop the transfer when residual risk is high');
  }
  await db.prepare(`
    INSERT INTO gdpr_transfer_assessment
      (id, transfer_id, destination_country, relevant_laws, government_access,
       redress_mechanism, risk_to_data_subjects, supplementary_measures, residual_risk,
       assessed_on, assessed_by, next_review_on)
    VALUES (?1, ?2, ?3, ?4, ?5, ?6, ?7, ?8, ?9, ?10, ?11, ?12)
  `).bind(
    crypto.randomUUID(),
    input.transferId,
    input.destinationCountry.trim(),
    input.relevantLaws.trim(),
    input.governmentAccess.trim(),
    input.redressMechanism.trim(),
    input.riskToDataSubjects.trim(),
    input.supplementaryMeasures.trim(),
    input.residualRisk,
    input.assessedOn,
    input.assessedBy.trim(),
    input.nextReviewOn,
  ).run();
}

export interface OnwardTransferInput {
  transferId: string;
  recipientName: string;
  destinationCountry: string;
  mechanism: 'adequacy' | 'sccs' | 'bcrs' | 'article_49_derogation';
  mechanismRef: string;
  contractClauseRef: string;
}

export async function recordOnwardTransfer(
  input: OnwardTransferInput,
  db: D1Database,
): Promise<void> {
  if (!input.mechanismRef.trim() || !input.contractClauseRef.trim()) {
    throw new Error('Record the onward-transfer mechanism and contract clause reference');
  }
  await db.prepare(`
    INSERT INTO gdpr_transfer_onward
      (id, transfer_id, recipient_name, destination_country, mechanism, mechanism_ref, contract_clause_ref)
    VALUES (?1, ?2, ?3, ?4, ?5, ?6, ?7)
  `).bind(
    crypto.randomUUID(),
    input.transferId,
    input.recipientName.trim(),
    input.destinationCountry.trim(),
    input.mechanism,
    input.mechanismRef.trim(),
    input.contractClauseRef.trim(),
  ).run();
}
```

```sql
CREATE TABLE IF NOT EXISTS gdpr_transfer_assessment (
  id TEXT PRIMARY KEY,
  transfer_id TEXT NOT NULL REFERENCES gdpr_transfer_register(id),
  destination_country TEXT NOT NULL,
  relevant_laws TEXT NOT NULL,
  government_access TEXT NOT NULL,
  redress_mechanism TEXT NOT NULL DEFAULT '',
  risk_to_data_subjects TEXT NOT NULL,
  supplementary_measures TEXT NOT NULL DEFAULT '',
  residual_risk TEXT NOT NULL CHECK (residual_risk IN ('low', 'medium', 'high')),
  assessed_on TEXT NOT NULL,
  assessed_by TEXT NOT NULL,
  next_review_on TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS gdpr_transfer_onward (
  id TEXT PRIMARY KEY,
  transfer_id TEXT NOT NULL REFERENCES gdpr_transfer_register(id),
  recipient_name TEXT NOT NULL,
  destination_country TEXT NOT NULL,
  mechanism TEXT NOT NULL CHECK (mechanism IN ('adequacy', 'sccs', 'bcrs', 'article_49_derogation')),
  mechanism_ref TEXT NOT NULL,
  contract_clause_ref TEXT NOT NULL
);

CREATE INDEX IF NOT EXISTS idx_gdpr_transfer_assessment_transfer ON gdpr_transfer_assessment(transfer_id);
CREATE INDEX IF NOT EXISTS idx_gdpr_transfer_onward_transfer ON gdpr_transfer_onward(transfer_id);
```

## Anti-patterns

- Treating a vendor's "Privacy Shield certified" or "GDPR compliant" statement as a valid transfer mechanism; Privacy Shield was invalidated in Schrems II and a US vendor must be on the active DPF List or have SCCs or another valid mechanism.
- Assuming DPF adequacy covers all US recipients or all data categories; check the DPF List, active certification status and certification scope.
- Claiming a TIA is always required for adequacy-based transfers, or skipping the Clause 14 assessment and supplementary-measures analysis when relying on SCCs.
- Using an old SCC version (2010/87/EU) or the wrong 2021 SCC module, leaving annexes blank, or modifying core clauses beyond Clause 2(a).
- Relying on Article 49 derogations for routine, systematic transfers or forgetting that explicit consent requires informing the data subject of the possible risks.
- Ignoring onward transfers and subprocessor chains; each link needs its own Chapter V mechanism and contract flow-down.
- Listing adequacy countries from memory instead of checking the Commission's current adequacy decisions page, or treating UK transfers as covered by EU SCCs alone.
- Leaving transfer assessments and supplementary measures undocumented or unreviewed after legal changes, court judgments or new government-access powers.

## Gotchas

- Article 44 requires the level of protection not to be undermined by transfers, including remote access from a third country and onward transfers.
- Adequacy under Article 45 removes the need for Article 46 safeguards authorisation, but the Commission reviews decisions at least every four years and can repeal or suspend them (§ 45(3), (5)); maintain a monitoring process.
- The EU-US DPF (Implementing Decision (EU) 2023/1795) covers only self-certified US organisations listed at dataprivacyframework.gov within their certification scope; re-certification lapses can remove coverage.
- Article 46(2) safeguards include codes of conduct and certification with binding commitments as well as SCCs and BCRs; Article 46(3) ad hoc contractual clauses and administrative arrangements require supervisory authority authorisation and the Article 63 consistency mechanism applies.
- 2021 SCC Module selection: Module 1 controller-to-controller, Module 2 controller-to-processor, Module 3 processor-to-processor, Module 4 processor-to-controller. Clause 2(a) allows annex completion and additional non-contradictory clauses that do not affect data subject third-party rights.
- SCC Clause 14 assessment must be specific to the transfer: destination laws and practices, government access, redress, data categories and importer role; supplementary measures must be effective in practice (for example encryption where the importer cannot access keys or local processing) rather than contractual promises alone.
- Article 49(1)(a) explicit consent requires prior information about the possible risks due to the absence of adequacy and safeguards; the compelling-legitimate-interests route in § 49(1) second subparagraph is limited to non-repetitive transfers concerning a limited number of data subjects with suitable safeguards, SA notification and data subject notice; § 49(3) excludes points (a)–(c) of § 49(1) and the compelling-legitimate-interests route for public authorities exercising public powers.
- BCRs require approval by the competent supervisory authority through the consistency mechanism and must be binding on all group members; they are not adopted unilaterally by the group.
- UK GDPR transfers need the UK IDTA or UK Addendum to EU SCCs for UK-to-third-country transfers; check the UK's own adequacy regulations separately.
- Processor-to-processor transfers need their own module and contract; the upstream controller's DPA does not automatically cover the downstream link.

## Verification

```sql
-- Active transfers with no valid mechanism
SELECT id, recipient_name, destination_country, mechanism
FROM gdpr_transfer_register
WHERE status = 'active' AND mechanism = 'none';

-- SCC transfers without a module or assessment reference
SELECT id, recipient_name, destination_country, scc_module, law_assessment_ref
FROM gdpr_transfer_register
WHERE status = 'active'
  AND mechanism = 'sccs'
  AND (scc_module IS NULL OR trim(law_assessment_ref) = '');

-- US DPF-based transfers with an unverified or failing DPF check
SELECT r.id, r.recipient_name, c.on_list, c.certification_active, c.scope_covers_processing
FROM gdpr_transfer_register r
LEFT JOIN gdpr_transfer_dpf_check c ON c.transfer_id = r.id
WHERE r.destination_country = 'US'
  AND r.mechanism = 'adequacy'
  AND (
    c.id IS NULL
    OR c.on_list = 0
    OR c.certification_active = 0
    OR c.scope_covers_processing = 0
  );

-- Assessment records with high residual risk and no supplementary measures
SELECT id, transfer_id, destination_country, residual_risk
FROM gdpr_transfer_assessment
WHERE residual_risk = 'high' AND trim(supplementary_measures) = '';

-- Transfers relying on SCCs but with no Clause 14 assessment record
SELECT r.id, r.recipient_name
FROM gdpr_transfer_register r
WHERE r.mechanism = 'sccs'
  AND NOT EXISTS (SELECT 1 FROM gdpr_transfer_assessment a WHERE a.transfer_id = r.id);

-- Onward transfers missing a mechanism reference
SELECT id, transfer_id, recipient_name, mechanism
FROM gdpr_transfer_onward
WHERE trim(mechanism_ref) = '' OR trim(contract_clause_ref) = '';

-- Active transfers overdue for review
SELECT id, recipient_name, destination_country, next_review_on
FROM gdpr_transfer_register
WHERE status = 'active' AND julianday(next_review_on) < julianday('now');

-- Transfer assessments overdue for review
SELECT id, transfer_id, destination_country, next_review_on
FROM gdpr_transfer_assessment
WHERE julianday(next_review_on) < julianday('now');

-- Derogation transfers without a recorded ground
SELECT id, recipient_name, mechanism, derogation_ground
FROM gdpr_transfer_register
WHERE mechanism = 'article_49_derogation' AND trim(derogation_ground) = '';
```

```bash
# List active transfers by mechanism
npx wrangler d1 execute TRANSFER_DB --command \
  "SELECT mechanism, destination_country, COUNT(*) AS transfers FROM gdpr_transfer_register WHERE status = 'active' GROUP BY mechanism, destination_country"
```

## Related

- [GDPR DPA and Standard Contractual Clauses](gdpr-dpa-standard-contractual-clauses.md)
- [Cross-Border Data Transfer Mechanisms](cross-border-data-transfer-mechanisms.md)
- [GDPR Data Processor Agreement Audit with D1 Evidence Store](gdpr-data-processor-agreement-audit-d1.md)
- [GDPR Article 30 RoPA Automation](gdpr-article-30-ropa-automation.md)
- [GDPR Article 35 DPIA High-Risk Processing Workers](gdpr-article-35-dpia-high-risk-processing-workers.md)
- [Vendor Security Assessment](vendor-security-assessment.md)
- [Data Classification Policy](data-classification-policy.md)
- [GDPR Pseudonymization vs Anonymization — Technical Controls in Workers + D1](gdpr-pseudonymization-anonymization-workers-d1.md)

## Sources

- Regulation (EU) 2016/679 (GDPR), official consolidated text: https://eur-lex.europa.eu/eli/reg/2016/679/oj
- CJEU Case C-311/18, Data Protection Commissioner v Facebook Ireland and Maximillian Schrems (16 July 2020): https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:62018CJ0311
- Commission Implementing Decision (EU) 2021/914 on standard contractual clauses for international transfers: https://eur-lex.europa.eu/eli/dec_impl/2021/914/oj
- Commission Implementing Decision (EU) 2023/1795 on the adequate level of protection of personal data under the EU-US Data Privacy Framework: https://eur-lex.europa.eu/eli/dec_impl/2023/1795/oj
- European Commission, adequacy decisions: https://commission.europa.eu/law/law-topic/data-protection/international-dimension-data-protection/adequacy-decisions_en
- European Commission, standard contractual clauses for international transfers: https://commission.europa.eu/law/law-topic/data-protection/international-dimension-data-protection/standard-contractual-clauses-scc_en
- European Commission, EU-US data transfers: https://commission.europa.eu/law/law-topic/data-protection/international-dimension-data-protection/eu-us-data-transfers_en
- Data Privacy Framework List: https://www.dataprivacyframework.gov/
- Cloudflare D1 documentation: https://developers.cloudflare.com/d1/
