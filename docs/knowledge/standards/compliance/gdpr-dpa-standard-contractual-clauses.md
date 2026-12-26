# gdpr-dpa-standard-contractual-clauses

**Issue:** Executing valid Data Processing Agreements and Standard Contractual Clauses for international data transfers under GDPR Art. 28 and Art. 46
**Date:** 2026-08-11
**Status:** documented

## Status correction

Corrected on 2026-12-26 against Regulation (EU) 2016/679 (GDPR) Articles 28, 44–49 and 83, Commission Implementing Decision (EU) 2021/914 on standard contractual clauses for international transfers, Commission Implementing Decision (EU) 2023/1795 on the EU-US Data Privacy Framework, and Commission guidance on international transfers.

Earlier revisions gave a partial Article 28(3) checklist, said SCCs cannot be modified without qualification, did not cover subprocessor authorisation and flow-down or the Article 28(9)–(10) rules, left a non-existent related page and bare references, and replaced the subprocessor register with an unverified Python list presenting a 30-day notice as recommended practice. Corrected positions:

- **DPA content (§ 28(3)(a)–(h))**: the written contract must require the processor to (a) process only on documented instructions from the controller, including transfers to a third country unless required by Union or Member State law and subject to prior notification where permitted; (b) ensure persons authorised to process are committed to confidentiality or a statutory obligation; (c) take all measures required under Article 32; (d) respect the Article 28(2) and (4) conditions for engaging another processor; (e) assist the controller by appropriate technical and organisational measures for fulfilling the controller's obligation to respond to data subject rights requests; (f) assist the controller in ensuring compliance with Articles 32–36, taking into account the nature of processing and information available; (g) at the controller's choice, delete or return all personal data after the end of provision of services and delete existing copies unless Union or Member State law requires storage; and (h) make available all information necessary to demonstrate compliance and allow and contribute to audits, including inspections, by the controller or an auditor mandated by the controller.
- **Written form and related Article 28 rules**: the contract must be in writing, including electronic form (§ 28(9)). A processor must not engage another processor without prior specific or general written authorisation; where general written authorisation is given, the processor must inform the controller of intended changes concerning addition or replacement of subprocessors so the controller can object (§ 28(2)). The subprocessor contract must impose the same data protection obligations as in the main contract, and the processor remains liable to the controller for the subprocessor's performance (§ 28(2), (4)). A processor that determines purposes and means of processing is treated as a controller for that processing (§ 28(10)).
- **DPA is separate from transfer mechanisms**: an Article 28 DPA does not authorise a transfer outside the EEA. Chapter V additionally requires an adequacy decision (§ 45), appropriate safeguards under Article 46 (most commonly the 2021 SCCs under Decision (EU) 2021/914, or approved binding corporate rules under Article 47), or a narrow Article 49 derogation. Check whether the recipient is another controller, a processor or a subprocessor and contract accordingly.
- **2021 SCC modules**: four modules match the roles — Module 1 controller to controller; Module 2 controller to processor; Module 3 processor to processor; Module 4 processor to controller. Select every module needed for the data flow, including processor-to-subprocessor chains.
- **No core modification**: Clause 2(a) of Decision (EU) 2021/914 requires the parties not to modify the SCCs except to select the applicable module(s) and options, add or update Annexes, or add additional clauses that do not contradict the SCCs and do not affect the rights of data subjects as third-party beneficiaries. Complete the annexes accurately; do not treat signed but blank annexes as a valid mechanism.
- **Transfer assessment (SCC Clause 14)**: for transfers relying on SCCs, Clause 14 requires the parties to assess whether third-country laws and practices prevent the importer from fulfilling its obligations, taking into account the specific circumstances of the transfer, and to document that assessment. EDPB Recommendations 01/2020 provide the supplementary-measures methodology (step-by-step mapping, tool selection, law assessment, supplementary measures, procedural steps). The old claim that a TIA is automatically required even when an adequacy decision applies is withdrawn: where a valid adequacy decision covers the recipient and transfer, the Article 46 safeguards assessment is not the mechanism, but scope, re-certification and monitoring still matter.
- **EU-US Data Privacy Framework**: Commission Implementing Decision (EU) 2023/1795 is an adequacy decision under Article 45 of the GDPR for personal data transferred to US organisations that are certified under the EU-US DPF and listed on the Data Privacy Framework List. US organisations not on the active list do not benefit from the adequacy decision; they need SCCs or another mechanism. The DPF covers the certified organisation's scope of certification; check the certification status and monitor litigation or changes to the programme.
- **Other adequacy decisions**: the Commission publishes and maintains the list of adequacy decisions; the card no longer asserts a fixed list of countries, because decisions can be amended, renewed or annulled. Check the Commission adequacy decisions page for each destination country and recipient before relying on it. The UK has its own transfer framework for UK GDPR transfers (IDTA or the UK Addendum to EU SCCs), and EU SCCs alone do not cover UK-to-third-country transfers.
- **Derogations (§ 49)**: Article 49 derogations (explicit consent after being informed of risks, contract performance, important public interest, legal claims, vital interests, compelling legitimate interests under the conditions in § 49(1) second subparagraph) are narrow and generally for occasional, non-systematic transfers, not routine repeated transfers; document why no Article 45/46/47 mechanism is available.
- **2010 SCCs**: Decision (EU) 2021/914 replaced the 2010/87/EU clauses; the transition period for contracts concluded before 27 September 2021 ended on 27 December 2022. Audit legacy papering and re-paper to the 2021 SCCs or another valid mechanism.
- **Subprocessors**: Article 28(2) does not prescribe a 30-day notice; notice period, objection window and approval flow are contractual choices (often 30 days as market practice). Maintain a subprocessor register with country, purpose, data categories, transfer mechanism and notice history; notify customers of changes as promised and allow objections.
- **Audit rights**: Article 28(3)(h) requires the processor to allow and contribute to audits, including inspections, by the controller or another auditor mandated by the controller. A veto or "mutual agreement" clause that lets the processor refuse all audits does not satisfy the obligation; practical safeguards (confidentiality, scope, independence, security) are acceptable.
- **Code and links**: replaced the partial checklist and vendor snippet with a D1 DPA register, SCC annex, transfer assessment and subprocessor schema, TypeScript module selection and validation functions, relative links to existing cards and official sources.

## Symptom / Use-case

A SaaS company signs a customer DPA template and sends customer data to a US vendor that is not on the Data Privacy Framework List, relying on an old 2010 SCC attachment. The DPA lacks the Article 28(3)(e) data subject rights assistance clause, the subprocessor list is outdated, and the team has no record of whether the destination law prevents the vendor from complying with the SCCs. A customer audit asks for the audit rights, transfer assessment and subprocessor notices. The team needs a contract register with Article 28 checks, correct SCC module selection, completed annexes, transfer assessments and subprocessor change records.

## Context

Key requirements in force on 26 December 2026:

- **Instrument**: GDPR Articles 28, 44–49 and 83; Decision (EU) 2021/914 (2021 SCCs); Decision (EU) 2023/1795 (EU-US DPF adequacy decision); Commission adequacy decisions list; EDPB Recommendations 01/2020.
- **Article 28(3)(a)–(h)**: documented instructions, confidentiality, Article 32 security, subprocessor authorisation, data subject rights assistance, breach/DPIA assistance, deletion or return, audit rights; written form (§ 28(9)); subprocessor flow-down and processor liability (§ 28(2), (4)); processor-as-controller for own purposes (§ 28(10)).
- **Chapter V**: adequacy (§ 45), SCCs or other Article 46 safeguards, BCRs (§ 47), or narrow derogations (§ 49); 2021 SCC modules 1–4; Clause 2(a) modification limits; Clause 14 assessment; EDPB Recommendations 01/2020 supplementary measures.
- **EU-US DPF**: applies only to US organisations on the active DPF List; not a blanket adequacy for the US; check certification scope and monitor legal challenges.
- **Records**: DPA register, annex completion, transfer assessments, subprocessor register, review dates, audit evidence.

---

## 1. DPA Register, Role Mapping and SCC Module Selection

```typescript
// src/gdpr/dpa-scc.ts
export type TransferMechanism = 'adequacy' | 'sccs' | 'bcrs' | 'derogation' | 'none';
export type Role = 'controller' | 'processor';
export type SccModule = 1 | 2 | 3 | 4;

export interface SccScenario {
  exporterRole: Role;
  importerRole: Role;
}

export function selectSccModule(scenario: SccScenario): SccModule {
  if (scenario.exporterRole === 'controller' && scenario.importerRole === 'controller') return 1;
  if (scenario.exporterRole === 'controller' && scenario.importerRole === 'processor') return 2;
  if (scenario.exporterRole === 'processor' && scenario.importerRole === 'processor') return 3;
  return 4;
}

export interface DpaRecord {
  id: string;
  counterparty: string;
  role: 'processor' | 'subprocessor' | 'joint_controller';
  service: string;
  dataCategories: string;
  dataSubjects: string;
  purposes: string;
  securityMeasuresRef: string;
  subprocessorListRef: string;
  auditRightsVerified: boolean;
  transferMechanism: TransferMechanism;
  sccModule?: SccModule;
  adequacyDecisionRef?: string;
  tiaRef?: string;
  signedOn: string;
  reviewOn: string;
}

export interface DpaDefect {
  field: string;
  message: string;
}

export function validateDpaRecord(record: DpaRecord): DpaDefect[] {
  const defects: DpaDefect[] = [];
  const text = (field: string, value: string, min = 1) => {
    if (!value || value.trim().length < min) defects.push({ field, message: 'Required DPA detail is missing' });
  };
  text('counterparty', record.counterparty, 2);
  text('service', record.service, 5);
  text('dataCategories', record.dataCategories, 5);
  text('dataSubjects', record.dataSubjects, 5);
  text('purposes', record.purposes, 5);
  text('securityMeasuresRef', record.securityMeasuresRef, 3);
  if (record.role !== 'joint_controller') text('subprocessorListRef', record.subprocessorListRef, 3);
  if (!record.auditRightsVerified) {
    defects.push({ field: 'auditRightsVerified', message: 'Verify Article 28(3)(h) audit and inspection rights' });
  }
  if (record.transferMechanism === 'sccs') {
    if (!record.sccModule) defects.push({ field: 'sccModule', message: 'Select the applicable 2021 SCC module' });
    text('tiaRef', record.tiaRef ?? '', 3);
  }
  if (record.transferMechanism === 'adequacy') {
    text('adequacyDecisionRef', record.adequacyDecisionRef ?? '', 3);
  }
  if (record.transferMechanism === 'derogation') {
    text('tiaRef', record.tiaRef ?? '', 3);
  }
  return defects;
}

export function requiresClause14Assessment(mechanism: TransferMechanism): boolean {
  return mechanism === 'sccs' || mechanism === 'bcrs' || mechanism === 'derogation';
}

export function dpfRecipientUsable(onDpfList: boolean, certificationActive: boolean, certificationScopeCoversProcessing: boolean): boolean {
  return onDpfList && certificationActive && certificationScopeCoversProcessing;
}
```

```sql
-- migrations/0001_gdpr_dpa.sql
CREATE TABLE IF NOT EXISTS gdpr_dpa_register (
  id TEXT PRIMARY KEY,
  counterparty TEXT NOT NULL,
  role TEXT NOT NULL CHECK (role IN ('processor', 'subprocessor', 'joint_controller')),
  service TEXT NOT NULL,
  data_categories TEXT NOT NULL,
  data_subjects TEXT NOT NULL,
  purposes TEXT NOT NULL,
  security_measures_ref TEXT NOT NULL,
  subprocessor_list_ref TEXT NOT NULL DEFAULT '',
  audit_rights_verified INTEGER NOT NULL DEFAULT 0 CHECK (audit_rights_verified IN (0, 1)),
  transfer_mechanism TEXT NOT NULL CHECK (transfer_mechanism IN ('adequacy', 'sccs', 'bcrs', 'derogation', 'none')),
  scc_module INTEGER CHECK (scc_module IS NULL OR scc_module BETWEEN 1 AND 4),
  adequacy_decision_ref TEXT NOT NULL DEFAULT '',
  tia_ref TEXT NOT NULL DEFAULT '',
  signed_on TEXT NOT NULL,
  review_on TEXT NOT NULL,
  status TEXT NOT NULL DEFAULT 'active' CHECK (status IN ('draft', 'active', 'expired', 'terminated')),
  created_at TEXT NOT NULL DEFAULT (datetime('now'))
);

CREATE INDEX IF NOT EXISTS idx_gdpr_dpa_register_status ON gdpr_dpa_register(status);
CREATE INDEX IF NOT EXISTS idx_gdpr_dpa_register_review ON gdpr_dpa_register(review_on);
```

## 2. SCC Annex, Transfer Assessment and Supplementary Measures

```typescript
// src/gdpr/dpa-transfer.ts
import { requiresClause14Assessment, selectSccModule, validateDpaRecord, type DpaRecord, type TransferMechanism } from './dpa-scc';

export async function saveDpaRecord(record: DpaRecord, db: D1Database): Promise<void> {
  const defects = validateDpaRecord(record);
  if (defects.length > 0) throw new Error(`DPA record invalid: ${defects[0].field}`);
  await db.prepare(`
    INSERT INTO gdpr_dpa_register
      (id, counterparty, role, service, data_categories, data_subjects, purposes,
       security_measures_ref, subprocessor_list_ref, audit_rights_verified,
       transfer_mechanism, scc_module, adequacy_decision_ref, tia_ref, signed_on, review_on)
    VALUES (?1, ?2, ?3, ?4, ?5, ?6, ?7, ?8, ?9, ?10, ?11, ?12, ?13, ?14, ?15, ?16)
    ON CONFLICT(id) DO UPDATE SET
      counterparty = excluded.counterparty,
      role = excluded.role,
      service = excluded.service,
      data_categories = excluded.data_categories,
      data_subjects = excluded.data_subjects,
      purposes = excluded.purposes,
      security_measures_ref = excluded.security_measures_ref,
      subprocessor_list_ref = excluded.subprocessor_list_ref,
      audit_rights_verified = excluded.audit_rights_verified,
      transfer_mechanism = excluded.transfer_mechanism,
      scc_module = excluded.scc_module,
      adequacy_decision_ref = excluded.adequacy_decision_ref,
      tia_ref = excluded.tia_ref,
      signed_on = excluded.signed_on,
      review_on = excluded.review_on
  `).bind(
    record.id,
    record.counterparty.trim(),
    record.role,
    record.service.trim(),
    record.dataCategories.trim(),
    record.dataSubjects.trim(),
    record.purposes.trim(),
    record.securityMeasuresRef.trim(),
    record.subprocessorListRef.trim(),
    record.auditRightsVerified ? 1 : 0,
    record.transferMechanism,
    record.sccModule ?? null,
    record.adequacyDecisionRef?.trim() ?? '',
    record.tiaRef?.trim() ?? '',
    record.signedOn,
    record.reviewOn,
  ).run();
}

export interface SccAnnexInput {
  dpaId: string;
  module: 1 | 2 | 3 | 4;
  competentSa: string;
  dockingClauseEnabled: boolean;
  annexRef: string;
  exporterRole: 'controller' | 'processor';
  importerRole: 'controller' | 'processor';
}

export async function recordSccAnnex(input: SccAnnexInput, db: D1Database): Promise<void> {
  const expected = selectSccModule({ exporterRole: input.exporterRole, importerRole: input.importerRole });
  if (input.module !== expected) {
    throw new Error(`Module ${input.module} does not match the selected exporter/importer roles (expected ${expected})`);
  }
  if (input.annexRef.trim().length < 5) throw new Error('Record the completed annex reference');
  await db.prepare(`
    INSERT INTO gdpr_dpa_scc_annex
      (id, dpa_id, module, competent_sa, docking_clause_enabled, annex_ref, completed, verified_on)
    VALUES (?1, ?2, ?3, ?4, ?5, ?6, 1, datetime('now'))
  `).bind(
    crypto.randomUUID(),
    input.dpaId,
    input.module,
    input.competentSa.trim(),
    input.dockingClauseEnabled ? 1 : 0,
    input.annexRef.trim(),
  ).run();
}

export interface TransferAssessmentInput {
  dpaId: string;
  destinationCountry: string;
  mechanism: TransferMechanism;
  lawsAssessed: string;
  safeguards: string;
  supplementaryMeasures: string;
  residualRisk: 'low' | 'medium' | 'high';
  assessedOn: string;
  reviewer: string;
  reviewOn: string;
}

export async function recordTransferAssessment(
  input: TransferAssessmentInput,
  db: D1Database,
): Promise<void> {
  if (input.lawsAssessed.trim().length < 20 || input.safeguards.trim().length < 20) {
    throw new Error('Document the destination law assessment and safeguards');
  }
  const clause14Required = requiresClause14Assessment(input.mechanism);
  await db.prepare(`
    INSERT INTO gdpr_dpa_transfer_assessment
      (id, dpa_id, destination_country, mechanism, clause14_assessment_required,
       laws_assessed, safeguards, supplementary_measures, residual_risk,
       assessed_on, reviewer, review_on)
    VALUES (?1, ?2, ?3, ?4, ?5, ?6, ?7, ?8, ?9, ?10, ?11, ?12)
  `).bind(
    crypto.randomUUID(),
    input.dpaId,
    input.destinationCountry.trim(),
    input.mechanism,
    clause14Required ? 1 : 0,
    input.lawsAssessed.trim(),
    input.safeguards.trim(),
    input.supplementaryMeasures.trim(),
    input.residualRisk,
    input.assessedOn,
    input.reviewer.trim(),
    input.reviewOn,
  ).run();
}
```

```sql
CREATE TABLE IF NOT EXISTS gdpr_dpa_scc_annex (
  id TEXT PRIMARY KEY,
  dpa_id TEXT NOT NULL REFERENCES gdpr_dpa_register(id),
  module INTEGER NOT NULL CHECK (module BETWEEN 1 AND 4),
  competent_sa TEXT NOT NULL,
  docking_clause_enabled INTEGER NOT NULL DEFAULT 0 CHECK (docking_clause_enabled IN (0, 1)),
  annex_ref TEXT NOT NULL,
  completed INTEGER NOT NULL DEFAULT 0 CHECK (completed IN (0, 1)),
  verified_on TEXT
);

CREATE TABLE IF NOT EXISTS gdpr_dpa_transfer_assessment (
  id TEXT PRIMARY KEY,
  dpa_id TEXT NOT NULL REFERENCES gdpr_dpa_register(id),
  destination_country TEXT NOT NULL,
  mechanism TEXT NOT NULL CHECK (mechanism IN ('adequacy', 'sccs', 'bcrs', 'derogation', 'none')),
  clause14_assessment_required INTEGER NOT NULL CHECK (clause14_assessment_required IN (0, 1)),
  laws_assessed TEXT NOT NULL,
  safeguards TEXT NOT NULL,
  supplementary_measures TEXT NOT NULL DEFAULT '',
  residual_risk TEXT NOT NULL CHECK (residual_risk IN ('low', 'medium', 'high')),
  assessed_on TEXT NOT NULL,
  reviewer TEXT NOT NULL,
  review_on TEXT NOT NULL
);

CREATE INDEX IF NOT EXISTS idx_gdpr_dpa_scc_dpa ON gdpr_dpa_scc_annex(dpa_id);
CREATE INDEX IF NOT EXISTS idx_gdpr_dpa_transfer_dpa ON gdpr_dpa_transfer_assessment(dpa_id);
```

## 3. Subprocessor Register and Change Notices

```typescript
// src/gdpr/dpa-subprocessors.ts
export interface SubprocessorInput {
  dpaId: string;
  name: string;
  country: string;
  purpose: string;
  transferMechanism: 'adequacy' | 'sccs' | 'none';
  mechanismRef: string;
  noticeGivenOn?: string;
  objectionDeadline?: string;
}

export async function registerSubprocessor(
  input: SubprocessorInput,
  db: D1Database,
): Promise<void> {
  if (input.transferMechanism !== 'none' && input.mechanismRef.trim().length < 3) {
    throw new Error('Record the transfer mechanism reference for the subprocessor');
  }
  if (input.transferMechanism === 'none' && input.country !== 'EEA') {
    throw new Error('Subprocessor outside the EEA requires an adequacy decision, SCCs or another valid mechanism');
  }
  await db.prepare(`
    INSERT INTO gdpr_dpa_subprocessor
      (id, dpa_id, name, country, purpose, transfer_mechanism, mechanism_ref,
       notice_given_on, objection_deadline, status)
    VALUES (?1, ?2, ?3, ?4, ?5, ?6, ?7, ?8, ?9, 'notified')
  `).bind(
    crypto.randomUUID(),
    input.dpaId,
    input.name.trim(),
    input.country.trim(),
    input.purpose.trim(),
    input.transferMechanism,
    input.mechanismRef.trim(),
    input.noticeGivenOn ?? null,
    input.objectionDeadline ?? null,
  ).run();
}

export async function recordSubprocessorObjection(
  subprocessorId: string,
  objected: boolean,
  resolution: string,
  db: D1Database,
): Promise<void> {
  if (resolution.trim().length < 10) throw new Error('Record the objection outcome or reason');
  await db.prepare(`
    UPDATE gdpr_dpa_subprocessor
    SET status = ?1, resolution = ?2
    WHERE id = ?3
  `).bind(objected ? 'objected' : 'acknowledged', resolution.trim(), subprocessorId).run();
}
```

```sql
CREATE TABLE IF NOT EXISTS gdpr_dpa_subprocessor (
  id TEXT PRIMARY KEY,
  dpa_id TEXT NOT NULL REFERENCES gdpr_dpa_register(id),
  name TEXT NOT NULL,
  country TEXT NOT NULL,
  purpose TEXT NOT NULL,
  transfer_mechanism TEXT NOT NULL CHECK (transfer_mechanism IN ('adequacy', 'sccs', 'none')),
  mechanism_ref TEXT NOT NULL DEFAULT '',
  notice_given_on TEXT,
  objection_deadline TEXT,
  status TEXT NOT NULL DEFAULT 'notified' CHECK (status IN ('notified', 'acknowledged', 'objected', 'removed')),
  resolution TEXT NOT NULL DEFAULT ''
);

CREATE INDEX IF NOT EXISTS idx_gdpr_dpa_subprocessor_dpa ON gdpr_dpa_subprocessor(dpa_id);
```

## Anti-patterns

- Signing a DPA template that omits Article 28(3)(e) data subject rights assistance, Article 28(3)(f) breach/DPIA assistance, Article 28(3)(g) return or deletion, or Article 28(3)(h) audit and inspection rights.
- Relying on a DPA alone for a transfer outside the EEA without an adequacy decision, SCCs, BCRs or another Chapter V tool.
- Using the wrong 2021 SCC module for the actual role chain, leaving annexes blank, or modifying core clauses.
- Claiming every US recipient is covered by the EU-US DPF; only certified organisations on the active Data Privacy Framework List within their certification scope are covered.
- Believing a TIA is automatically required when a valid adequacy decision covers the transfer, or skipping the Clause 14 assessment when relying on SCCs.
- Automatically treating a 30-day subprocessor notice as a statutory rule; Article 28(2) requires a mechanism for objection, while the notice period is contractual.
- Giving the processor a blanket veto over all audits under the guise of "mutual agreement".
- Relying on 2010 SCCs after the transitional period ended on 27 December 2022, or leaving the subprocessor list and transfer register unreviewed.

## Gotchas

- Article 28(3)(a) permits transfers to third countries only on documented instructions unless required by Union or Member State law; where a law requires a transfer, the processor should notify the controller unless prohibited.
- The contract must cover the specific processing: subject matter, duration, nature and purpose, type of personal data, categories of data subjects, and controller obligations and rights (§ 28(3) opening words).
- Controller-to-controller transfers use SCC Module 1, not Module 2; processor-to-controller transfers use Module 4; processor-to-processor subprocessor links use Module 3.
- Clause 2(a) allows additional clauses only if they do not contradict the SCCs and do not affect data subjects' third-party beneficiary rights; local-law additions must be checked against that limit.
- Clause 14 assessment is transfer-specific: assess the laws and practices of the destination country, relevant to the specific transfer, recipient and data categories, and document supplementary measures such as strong encryption with keys held in the EEA, pseudonymisation, split processing or contractual and technical safeguards.
- EU-US DPF adequacy decision (EU) 2023/1795 covers certified US organisations only; check the DPF List, certification status, scope and re-certification dates, and monitor litigation that could affect the framework.
- Adequacy decisions can be amended, renewed or invalidated; consult the Commission's current adequacy list rather than relying on an old country list. The UK uses the IDTA or UK Addendum for UK GDPR transfers; EU SCCs alone do not cover UK-to-third-country transfers.
- Article 49 derogations are narrow and generally for occasional, non-systematic transfers; repeated routine transfers need an Article 45, 46 or 47 mechanism.
- Subprocessor changes: give notice as promised, allow the contractual objection window, and flow down the same obligations in the subprocessor contract; the processor remains liable.
- Audit clauses can include practical safeguards (confidentiality, scope, auditor independence, security), but cannot give the processor an unfettered veto over Article 28(3)(h) audits.
- A processor that uses personal data for its own purposes (beyond documented instructions) may be a controller for that processing under Article 28(10); review the contract and transfers accordingly.

## Verification

```sql
-- Active DPAs with a transfer mechanism but no documented assessment or decision reference
SELECT id, counterparty, transfer_mechanism, tia_ref, adequacy_decision_ref
FROM gdpr_dpa_register
WHERE status = 'active'
  AND transfer_mechanism = 'sccs'
  AND (trim(tia_ref) = '' OR scc_module IS NULL);

-- Active DPAs relying on prima facie adequacy without a decision reference
SELECT id, counterparty, adequacy_decision_ref
FROM gdpr_dpa_register
WHERE status = 'active'
  AND transfer_mechanism = 'adequacy'
  AND trim(adequacy_decision_ref) = '';

-- Processor DPAs without verified audit rights
SELECT id, counterparty, role
FROM gdpr_dpa_register
WHERE role IN ('processor', 'subprocessor') AND audit_rights_verified = 0;

-- SCC DPAs without a completed annex
SELECT d.id, d.counterparty
FROM gdpr_dpa_register d
WHERE d.status = 'active'
  AND d.transfer_mechanism = 'sccs'
  AND NOT EXISTS (
    SELECT 1 FROM gdpr_dpa_scc_annex a
    WHERE a.dpa_id = d.id AND a.completed = 1
  );

-- Transfer assessments missing laws or safeguards
SELECT id, dpa_id, destination_country
FROM gdpr_dpa_transfer_assessment
WHERE trim(laws_assessed) = '' OR trim(safeguards) = '';

-- High residual risk transfer assessments without supplementary measures
SELECT id, dpa_id, destination_country, residual_risk
FROM gdpr_dpa_transfer_assessment
WHERE residual_risk = 'high' AND trim(supplementary_measures) = '';

-- Non-EEA subprocessors without a valid transfer mechanism
SELECT id, dpa_id, name, country, transfer_mechanism
FROM gdpr_dpa_subprocessor
WHERE country != 'EEA' AND transfer_mechanism = 'none';

-- Active DPAs overdue for review
SELECT id, counterparty, review_on
FROM gdpr_dpa_register
WHERE status = 'active' AND julianday(review_on) < julianday('now');

-- Subprocessors with an objection deadline passed and no resolution
SELECT id, dpa_id, name, status, objection_deadline
FROM gdpr_dpa_subprocessor
WHERE status = 'notified'
  AND objection_deadline IS NOT NULL
  AND julianday(objection_deadline) < julianday('now');
```

```bash
# List active DPAs and their transfer mechanisms
npx wrangler d1 execute DPA_DB --command \
  "SELECT counterparty, role, transfer_mechanism, scc_module, review_on FROM gdpr_dpa_register WHERE status = 'active' ORDER BY review_on"
```

## Related

- [GDPR International Transfers Schrems II](gdpr-international-transfers-schrems2.md)
- [GDPR Data Processor Agreement Audit with D1 Evidence Store](gdpr-data-processor-agreement-audit-d1.md)
- [Cross-Border Data Transfer Mechanisms](cross-border-data-transfer-mechanisms.md)
- [Vendor Security Assessment](vendor-security-assessment.md)
- [Data Classification Policy](data-classification-policy.md)
- [GDPR Article 30 RoPA Automation](gdpr-article-30-ropa-automation.md)
- [GDPR Data Subject Rights API](gdpr-data-subject-rights-api.md)
- [GDPR Article 17 Erasure](gdpr-article-17-erasure.md)

## Sources

- Regulation (EU) 2016/679 (GDPR), official consolidated text: https://eur-lex.europa.eu/eli/reg/2016/679/oj
- Commission Implementing Decision (EU) 2021/914 on standard contractual clauses for international transfers: https://eur-lex.europa.eu/eli/dec_impl/2021/914/oj
- Commission Implementing Decision (EU) 2023/1795 on the adequate level of protection of personal data under the EU-US Data Privacy Framework: https://eur-lex.europa.eu/eli/dec_impl/2023/1795/oj
- European Commission, standard contractual clauses for international transfers: https://commission.europa.eu/law/law-topic/data-protection/international-dimension-data-protection/standard-contractual-clauses-scc_en
- European Commission, adequacy decisions: https://commission.europa.eu/law/law-topic/data-protection/international-dimension-data-protection/adequacy-decisions_en
- European Commission, EU-US data transfers: https://commission.europa.eu/law/law-topic/data-protection/international-dimension-data-protection/eu-us-data-transfers_en
- Data Privacy Framework List: https://www.dataprivacyframework.gov/
- Cloudflare D1 documentation: https://developers.cloudflare.com/d1/
