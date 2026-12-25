# VCDPA Virginia Consumer Data Protection Act — Cloudflare Workers

Date: 2026-08-23
Author: example.com
Status: production

## Status correction

Corrected on 2026-12-25 against the Code of Virginia, Title 59.1, chapter 53, §§ 59.1-575 to 59.1-585 (§ 59.1-585 repealed by 2022 cc. 451 and 452), as amended through 2024, 2025 and 2026, including § 59.1-577.1 (social media platforms and minors) and 2026 c. 820.

Earlier revisions cited §§ 59.1-571 to 59.1-581 as the chapter range; placed consumer rights in § 59.1-574, sensitive data in § 59.1-571 and assessments in § 59.1-577; claimed § 59.1-574(B) required Global Privacy Control or universal opt-out signals from 1 January 2025; defined sale to include "other valuable consideration"; said genetic and biometric data were sensitive without the unique-identification purpose; said the privacy notice need not list data categories; set a 45-day consumer appeal deadline; claimed assessments were required "before" processing and on every "continuing material change"; and warned that the 30-day cure or employment-data exemption might sunset. Corrected positions:

- **Chapter range, citation and amendments**: the Virginia Consumer Data Protection Act is Code of Virginia Title 59.1, chapter 53, §§ 59.1-575 to 59.1-585; § 59.1-585 was repealed by 2022 cc. 451 and 452. Definitions are in § 59.1-575, scope and exemptions in § 59.1-576, rights in § 59.1-577, responsibilities in § 59.1-578, processor contracts in § 59.1-579, assessments in § 59.1-580, and enforcement in § 59.1-584. Section 59.1-577.1 (social media platform duties for minors) was added in 2025 (c. 703), and the current text reflects 2024 cc. 840 and 844 known-child amendments and 2026 c. 820 (approved 13 April 2026, amending § 59.1-578, including the precise-geolocation sale ban and the known-child collection signal).
- **Scope and exclusions (§ 59.1-576)**: applies to a controller that conducts business in Virginia or produces products or services targeted to Virginia residents and, during a calendar year, either controls or processes personal data of at least 100,000 consumers, or controls or processes personal data of at least 25,000 consumers and derives over 50% of gross revenue from the sale of personal data. Exclusions include state and local bodies, GLBA financial institutions and data, HIPAA covered entities and business associates, nonprofit organizations, institutions of higher education, and listed data exemptions including § 59.1-576(C)(14) employment, applicant, agent and independent-contractor role data, emergency contacts and benefits administration. COPPA-compliant verifiable parental consent satisfies the chapter's parental-consent requirements. The employment and business-context exclusions are explicit and have no 1 January 2025 sunset.
- **"Sale" is monetary consideration only (§ 59.1-575)**: sale means the exchange of personal data for monetary consideration by a controller to a third party. The earlier "monetary or other valuable consideration" wording and barter example are withdrawn.
- **Sensitive data (§ 59.1-575)**: personal data revealing racial or ethnic origin, religious beliefs, mental or physical health diagnosis, sexual orientation, or citizenship or immigration status; genetic or biometric data processed for the purpose of uniquely identifying a natural person; personal data collected from a known child (a child under 13); and precise geolocation data. Precise geolocation directly identifies a specific location with precision and accuracy within a radius of 1,750 feet and excludes communication content and utility metering data. Biometric data excludes photographs, videos, audio recordings and HIPAA health care data. The unique-identification purpose for genetic and biometric data is restored.
- **Consumer rights and appeals (§ 59.1-577)**: confirmation and access; correction; deletion of personal data provided by or obtained about the consumer; a portable and, to the extent technically feasible, readily usable copy of data previously provided where processing is automated; and opt-out of targeted advertising, sale, or profiling in furtherance of decisions that produce legal or similarly significant effects. A parent may act for a known child. The controller must respond within 45 days after receipt, extend once by 45 additional days where reasonably necessary with notice and reason given within the initial 45-day period, and refuse within 45 days with justification and appeal instructions. Requests are free twice annually; manifestly unfounded, excessive or repetitive requests may be charged or declined with the burden on the controller. A consumer may appeal within a reasonable period after the decision through a conspicuously available process similar to the request process; the controller must respond in writing within 60 days after receipt of the appeal with reasons, and a denied appeal must provide the Attorney General's online complaint mechanism. The earlier 45-day consumer appeal deadline is withdrawn, and withdrawal of consent is not a listed VCDPA right.
- **No Global Privacy Control or universal opt-out signal mandate**: chapter 53 contains no requirement to recognize Global Privacy Control or any other universal opt-out signal, and no 1 January 2025 signal deadline. The earlier § 59.1-574(B) GPC/UOOM claim and the "GPC is mandatory" anti-pattern are withdrawn. Controllers must provide secure and reliable means for consumers to submit opt-out requests and describe those means in the privacy notice.
- **Controller duties and privacy notice (§ 59.1-578)**: limit collection to what is adequate, relevant and reasonably necessary; obtain consent before processing for a new or incompatible purpose; maintain reasonable administrative, technical and physical security; do not unlawfully discriminate and do not discriminate for exercising rights (with loyalty and opt-out exceptions); do not process sensitive data without the consumer's consent, or a known child's data contrary to COPPA; do not sell or offer for sale precise geolocation data; provide a clear privacy notice listing the categories of personal data processed, the purposes, how to exercise rights including appeal, the categories shared with third parties and the categories of third parties; if selling personal data or using targeted advertising, disclose that and the opt-out manner; provide secure and reliable request means without requiring a new account; and comply with the known-child restrictions in § 59.1-578(F), including no targeted advertising, sale or profiling of a known child, no processing or retention beyond what is necessary, and parental consent through COPPA. The earlier claim that the notice need not list data categories is withdrawn.
- **Data protection assessments (§ 59.1-580)**: conduct and document an assessment for targeted advertising; sale; profiling where the profiling presents a reasonably foreseeable risk of (i) unfair or deceptive treatment or unlawful disparate impact, (ii) financial, physical or reputational injury, (iii) physical or other intrusion on solitude, seclusion or private affairs offensive to a reasonable person, or (iv) other substantial injury; sensitive data; any processing presenting a heightened risk; and an online service, product or feature directed to consumers whom the controller has actual knowledge are children, assessing the purpose, categories of known children's data and processing purposes. Weigh benefits against risks, considering deidentified data, reasonable expectations, context and the consumer relationship. The Attorney General may request a relevant assessment through a civil investigative demand and the controller must make it available; assessments are confidential and exempt from the Virginia Freedom of Information Act, and disclosure does not waive privilege. One assessment may cover comparable operations, and an assessment under other law of comparable scope and effect satisfies the section. The requirements apply only to processing activities created or generated after 1 January 2023 and are not retroactive; there is no statutory "before launch" or "continuing material change" rule.
- **Processor contracts (§ 59.1-579)**: the contract must clearly set forth the processing instructions, nature and purpose, type of personal data, duration, and rights and obligations of both parties; require confidentiality; require deletion or return at the controller's direction at the end of service unless law requires retention; require the processor to make available information necessary to demonstrate compliance on reasonable request; allow and cooperate with reasonable controller assessments or an independent assessor; and impose the same obligations in written subcontracts. Processors must assist with consumer rights, security and breach notice, and assessment information, and controller/processor status is a fact-based determination.
- **Enforcement (§ 59.1-584)**: the Attorney General has exclusive enforcement authority and there is no private right of action. Before an action, the Attorney General must give 30 days' written notice identifying the provisions alleged to have been violated. No action may be brought if the controller cures within 30 days and provides an express written statement that the violation is cured and no further violations will occur. Otherwise the Attorney General may seek an injunction and civil penalties up to $7,500 per violation, plus reasonable expenses and attorney fees, with penalties paid to the state treasury. The 30-day cure provision has not sunset; the earlier speculation about a future sunset is withdrawn.
- **Code, schema and links**: rewrote the code and D1 schemas around scope, sensitive-data consent, the precise-geolocation sale ban, rights and appeals, opt-out requests without a GPC mandate, assessments and processor contracts; converted Related entries to relative Markdown links and expanded official sources.

## Symptom / Use-case

Your Worker processes personal data of Virginia residents and you need to confirm whether the VCDPA applies, obtain consent before sensitive-data processing, honour the 45-day rights and 60-day appeal response clocks, block sale or offers to sell precise geolocation data, and keep assessment and processor-contract records. A review finds the old card still citing §§ 59.1-571 to 59.1-581, requiring GPC recognition that the statute does not impose, or treating data barter as a sale.

## Context

Key VCDPA provisions:

- **Scope (§ 59.1-576)**: conducts business in Virginia or targets residents; at least 100,000 consumers in a calendar year, or at least 25,000 consumers while deriving over 50% of gross revenue from the sale of personal data; entity and data exclusions apply.
- **Definitions (§ 59.1-575)**: "consumer" is a Virginia resident acting in an individual or household context; "sale" is exchange for monetary consideration only; sensitive data includes race or ethnicity, religious beliefs, mental or physical health diagnosis, sexual orientation, citizenship or immigration status, genetic or biometric data for unique identification, known child under 13 data and precise geolocation within 1,750 feet.
- **Rights and appeals (§ 59.1-577)**: confirm/access, correct, delete, portable copy, opt out of targeted advertising, sale and qualifying profiling; 45 days after receipt plus one 45-day extension; denial within 45 days with appeal instructions; appeal response within 60 days after receipt of the appeal; free twice annually.
- **No GPC/UOOM mandate**: controllers must offer secure and reliable opt-out request means, but chapter 53 does not mandate Global Privacy Control or another universal opt-out signal.
- **Controller duties (§ 59.1-578)**: data minimisation, purpose consent, security, non-discrimination, sensitive-data consent, no sale or offer for sale of precise geolocation data, known-child restrictions, and the full privacy notice contents.
- **Assessments (§ 59.1-580)**: targeted advertising, sale, qualifying-risk profiling, sensitive data, heightened-risk processing and known-child online services; non-retroactive before 1 January 2023; confidential and privilege-preserving.
- **Enforcement (§ 59.1-584)**: Attorney General only, 30-day notice and cure with express written statement, civil penalty up to $7,500 per violation, no private right.

---

## 1. Scope and Exclusions

```typescript
// src/virginia/scope.ts
export interface Env {
  DB: D1Database;
}

export interface VcdpaScopeInput {
  conductsBusinessInVirginiaOrTargetsResidents: boolean;
  consumersInCalendarYear: number;
  grossRevenueShareFromSale: number;
}

export function isVcdpaScope(input: VcdpaScopeInput): boolean {
  if (!input.conductsBusinessInVirginiaOrTargetsResidents) return false;
  if (input.consumersInCalendarYear >= 100_000) return true;
  return (
    input.consumersInCalendarYear >= 25_000 &&
    input.grossRevenueShareFromSale > 0.5
  );
}

export async function recordVcdpaScopeAssessment(
  env: Env,
  input: {
    assessmentId: string;
    consumersInCalendarYear: number;
    grossRevenueShareFromSale: number;
    applicable: boolean;
    assessedBy: string;
  }
): Promise<void> {
  await env.DB.prepare(
    `INSERT OR REPLACE INTO vcdpa_scope_assessment
       (assessment_id, consumers_in_calendar_year,
        gross_revenue_share_from_sale, applicable, assessed_by, assessed_at)
     VALUES (?, ?, ?, ?, ?, datetime('now'))`
  ).bind(
    input.assessmentId,
    input.consumersInCalendarYear,
    input.grossRevenueShareFromSale,
    input.applicable ? 1 : 0,
    input.assessedBy,
  ).run();
}
```

```sql
CREATE TABLE IF NOT EXISTS vcdpa_scope_assessment (
  assessment_id TEXT PRIMARY KEY,
  consumers_in_calendar_year INTEGER NOT NULL,
  gross_revenue_share_from_sale REAL NOT NULL,
  applicable INTEGER NOT NULL CHECK (applicable IN (0, 1)),
  assessed_by TEXT NOT NULL,
  assessed_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
);
```

The VCDPA has no revenue floor; the 25,000-consumer alternative requires deriving over 50% of gross revenue from the sale of personal data, where "sale" means exchange for monetary consideration only. Check the § 59.1-576 exclusions, including nonprofits, institutions of higher education, GLBA financial institutions and HIPAA covered entities and business associates, and the definition of "consumer" as a Virginia resident acting in an individual or household context.

## 2. Sensitive-Data Consent and Precise-Geolocation Sale Ban

```typescript
// src/virginia/sensitive.ts
export const VCDPA_SENSITIVE_CATEGORIES = [
  'racial_or_ethnic_origin',
  'religious_beliefs',
  'mental_or_physical_health_diagnosis',
  'sexual_orientation',
  'citizenship_or_immigration_status',
  'genetic_data_for_unique_identification',
  'biometric_data_for_unique_identification',
  'known_child_under_13_personal_data',
  'precise_geolocation_1750ft',
] as const;

export type VcdpaSensitiveCategory =
  (typeof VCDPA_SENSITIVE_CATEGORIES)[number];

export async function grantVcdpaSensitiveConsent(
  env: Env,
  consumerId: string,
  categories: VcdpaSensitiveCategory[],
  purpose: string,
  consentText: string,
): Promise<string> {
  const id = crypto.randomUUID();
  await env.DB.prepare(
    `INSERT INTO vcdpa_sensitive_consent
       (id, consumer_id, categories_json, purpose, consent_text, granted_at)
     VALUES (?, ?, ?, ?, ?, datetime('now'))`
  ).bind(
    id,
    consumerId,
    JSON.stringify(categories),
    purpose,
    consentText,
  ).run();
  return id;
}

export async function hasVcdpaSensitiveConsent(
  env: Env,
  consumerId: string,
  category: VcdpaSensitiveCategory,
): Promise<boolean> {
  const row = await env.DB.prepare(
    `SELECT 1
     FROM vcdpa_sensitive_consent, json_each(vcdpa_sensitive_consent.categories_json)
     WHERE vcdpa_sensitive_consent.consumer_id = ?
       AND vcdpa_sensitive_consent.revoked_at IS NULL
       AND json_each.value = ?
     LIMIT 1`
  ).bind(consumerId, category).first();
  return row !== null;
}

export function assertVcdpaSaleAllowed(input: {
  includesPreciseGeolocation: boolean;
  consumerIsKnownChild: boolean;
}): void {
  if (input.includesPreciseGeolocation) {
    throw new Error('Section 59.1-578 prohibits the sale or offer for sale of precise geolocation data.');
  }
  if (input.consumerIsKnownChild) {
    throw new Error('A known child under 13 cannot be subject to sale or targeted advertising under section 59.1-578(F).');
  }
}
```

```sql
CREATE TABLE IF NOT EXISTS vcdpa_sensitive_consent (
  id TEXT PRIMARY KEY,
  consumer_id TEXT NOT NULL,
  categories_json TEXT NOT NULL,
  purpose TEXT NOT NULL,
  consent_text TEXT NOT NULL,
  granted_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
  revoked_at TEXT
);
```

Section 59.1-578 requires the consumer's consent before processing sensitive data, and a known child's data is processed in accordance with COPPA. Genetic and biometric data are sensitive only when processed for the purpose of uniquely identifying a natural person. Precise geolocation is information identifying a specific location within a radius of 1,750 feet, excluding communication content and utility metering data. There is no standalone withdrawal-of-consent right in § 59.1-577.

## 3. Consumer Rights and Appeals

```typescript
// src/virginia/rights.ts
export const VCDPA_RESPONSE_DAYS = 45;
export const VCDPA_EXTENSION_DAYS = 45;
export const VCDPA_APPEAL_RESPONSE_DAYS = 60;

export type VcdpaRight =
  | 'confirm'
  | 'access'
  | 'correct'
  | 'delete'
  | 'portability'
  | 'opt_out_sale'
  | 'opt_out_targeted_advertising'
  | 'opt_out_profiling';

export async function openVcdpaRequest(
  env: Env,
  consumerId: string,
  rightType: VcdpaRight,
): Promise<string> {
  const requestId = crypto.randomUUID();
  await env.DB.prepare(
    `INSERT INTO vcdpa_rights_request
       (request_id, consumer_id, right_type, status, received_at, respond_by)
     VALUES (?, ?, ?, 'open', datetime('now'), datetime('now', '+45 days'))`
  ).bind(requestId, consumerId, rightType).run();
  return requestId;
}

export async function extendVcdpaRequest(
  env: Env,
  requestId: string,
): Promise<void> {
  const result = await env.DB.prepare(
    `UPDATE vcdpa_rights_request
     SET status = 'extended',
         extended_respond_by = datetime(received_at, '+90 days'),
         extension_notice_sent_at = datetime('now')
     WHERE request_id = ?
       AND status = 'open'
       AND datetime('now') <= respond_by`
  ).bind(requestId).run();
  if ((result.meta?.changes ?? 0) !== 1) {
    throw new Error('Extension notice and reason must be given within the initial 45-day period.');
  }
}

export async function denyVcdpaRequest(
  env: Env,
  requestId: string,
  reason: string,
): Promise<void> {
  await env.DB.prepare(
    `UPDATE vcdpa_rights_request
     SET status = 'denied',
         denial_reason = ?,
         appeal_notice_sent_at = datetime('now')
     WHERE request_id = ?
       AND datetime('now') <= respond_by`
  ).bind(reason, requestId).run();
}

export async function fileVcdpaAppeal(
  env: Env,
  requestId: string,
): Promise<{ appealId: string; respondBy: string }> {
  const appealId = crypto.randomUUID();
  const row = await env.DB.prepare(
    `INSERT INTO vcdpa_appeal
       (appeal_id, request_id, filed_at, respond_by)
     VALUES (?, ?, datetime('now'), datetime('now', '+60 days'))
     RETURNING respond_by`
  ).bind(appealId, requestId).first<{ respond_by: string }>();
  if (!row) throw new Error('Appeal could not be created');
  return { appealId, respondBy: row.respond_by };
}
```

```sql
CREATE TABLE IF NOT EXISTS vcdpa_rights_request (
  request_id TEXT PRIMARY KEY,
  consumer_id TEXT NOT NULL,
  right_type TEXT NOT NULL CHECK (
    right_type IN (
      'confirm', 'access', 'correct', 'delete', 'portability',
      'opt_out_sale', 'opt_out_targeted_advertising', 'opt_out_profiling'
    )
  ),
  status TEXT NOT NULL DEFAULT 'open' CHECK (
    status IN ('open', 'extended', 'denied', 'completed')
  ),
  received_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
  respond_by TEXT NOT NULL,
  extended_respond_by TEXT,
  extension_notice_sent_at TEXT,
  denial_reason TEXT,
  appeal_notice_sent_at TEXT
);

CREATE TABLE IF NOT EXISTS vcdpa_appeal (
  appeal_id TEXT PRIMARY KEY,
  request_id TEXT NOT NULL REFERENCES vcdpa_rights_request(request_id),
  filed_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
  respond_by TEXT NOT NULL,
  outcome TEXT,
  responded_at TEXT
);
```

The controller must respond within 45 days after receipt, may extend once by 45 additional days where reasonably necessary with notice and reason within the initial 45 days, and must refuse within 45 days with justification and appeal instructions. The consumer has a reasonable period after the decision to appeal through a conspicuously available process similar to the request process; the controller must respond in writing within 60 days after receipt of the appeal with reasons, and a denied appeal must provide an online mechanism to contact the Attorney General. Requests are free twice annually; manifestly unfounded, excessive or repetitive requests may be charged or declined with the burden on the controller. The earlier 45-day appeal deadline is withdrawn.

## 4. Opt-Out Requests Without a GPC Mandate

```typescript
// src/virginia/opt-out.ts
export type VcdpaOptOutScope =
  | 'sale'
  | 'targeted_advertising'
  | 'profiling';

export async function recordVcdpaOptOut(
  env: Env,
  consumerId: string,
  scope: VcdpaOptOutScope,
  source: 'website' | 'email' | 'api' | 'written_request',
): Promise<void> {
  await env.DB.prepare(
    `INSERT OR REPLACE INTO vcdpa_opt_out
       (consumer_id, scope, source, recorded_at)
     VALUES (?, ?, ?, datetime('now'))`
  ).bind(consumerId, scope, source).run();
}

export function vcdpaPrivacyNotice(input: {
  optOutUrl: string;
  appealUrl: string;
  sellsPersonalData: boolean;
  usesTargetedAdvertising: boolean;
}): string {
  const lines = [
    'Categories of personal data processed.',
    'Purposes of processing.',
    `How to exercise rights, including appeal: ${input.appealUrl}`,
    'Categories of personal data shared with third parties.',
    'Categories of third parties with whom personal data is shared.',
    `Opt-out request means: ${input.optOutUrl}`,
  ];
  if (input.sellsPersonalData) {
    lines.push('Sale of personal data and how to opt out.');
  }
  if (input.usesTargetedAdvertising) {
    lines.push('Targeted advertising and how to opt out.');
  }
  return lines.join('\n');
}
```

```sql
CREATE TABLE IF NOT EXISTS vcdpa_opt_out (
  consumer_id TEXT NOT NULL,
  scope TEXT NOT NULL CHECK (
    scope IN ('sale', 'targeted_advertising', 'profiling')
  ),
  source TEXT NOT NULL CHECK (
    source IN ('website', 'email', 'api', 'written_request')
  ),
  recorded_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
  PRIMARY KEY (consumer_id, scope)
);
```

The VCDPA does not require recognition of Global Privacy Control, a `Sec-GPC` header, or any universal opt-out mechanism. Section 59.1-578 requires the controller to establish secure and reliable means for consumers to submit requests, without requiring a new account, and § 59.1-577 rights include opt-out of sale, targeted advertising and qualifying profiling. If you support a preference signal for other jurisdictions, do not present it as a VCDPA mandate.

## 5. Data Protection Assessments

```typescript
// src/virginia/assessments.ts
export type VcdpaAssessmentTrigger =
  | 'targeted_advertising'
  | 'sale'
  | 'profiling_unfair_or_deceptive_treatment_or_disparate_impact'
  | 'profiling_financial_physical_or_reputational_injury'
  | 'profiling_intrusion_on_solitude_seclusion_or_private_affairs'
  | 'profiling_other_substantial_injury'
  | 'sensitive_data'
  | 'heightened_risk'
  | 'known_child_online_service';

export async function registerVcdpaAssessment(
  env: Env,
  input: {
    assessmentId: string;
    trigger: VcdpaAssessmentTrigger;
    purpose: string;
    benefitsAssessed: string;
    risksIdentified: string;
    mitigationsApplied: string;
    approvedBy: string;
    processingCreatedAt: string;
  }
): Promise<void> {
  await env.DB.prepare(
    `INSERT OR REPLACE INTO vcdpa_dpa_registry
       (assessment_id, trigger_type, purpose, benefits_assessed,
        risks_identified, mitigations_applied, approved_by,
        processing_created_at, assessed_at)
     VALUES (?, ?, ?, ?, ?, ?, ?, ?, datetime('now'))`
  ).bind(
    input.assessmentId,
    input.trigger,
    input.purpose,
    input.benefitsAssessed,
    input.risksIdentified,
    input.mitigationsApplied,
    input.approvedBy,
    input.processingCreatedAt,
  ).run();
}

export function vcdpaAssessmentRequired(processingCreatedAt: string): boolean {
  return processingCreatedAt > '2023-01-01';
}
```

```sql
CREATE TABLE IF NOT EXISTS vcdpa_dpa_registry (
  assessment_id TEXT PRIMARY KEY,
  trigger_type TEXT NOT NULL,
  purpose TEXT NOT NULL,
  benefits_assessed TEXT NOT NULL,
  risks_identified TEXT NOT NULL,
  mitigations_applied TEXT NOT NULL,
  approved_by TEXT NOT NULL,
  processing_created_at TEXT NOT NULL,
  assessed_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
);
```

Assessments apply only to processing activities created or generated after 1 January 2023 and are not retroactive. The known-child trigger covers an online service, product or feature directed to consumers whom the controller has actual knowledge are children and requires assessing the purpose, categories of known children's data and processing purposes. The Attorney General may request a relevant assessment through a civil investigative demand and the controller must make it available; assessments are confidential and exempt from the Virginia Freedom of Information Act, and disclosure does not waive privilege. One assessment may cover comparable processing, and an assessment under other law of comparable scope and effect satisfies § 59.1-580.

## 6. Processor Contracts

```typescript
// src/virginia/processor-contracts.ts
export interface VcdpaProcessorContractInput {
  contractId: string;
  processorName: string;
  instructionsSet: boolean;
  natureAndPurposeSet: boolean;
  dataTypeSet: boolean;
  durationSet: boolean;
  rightsAndObligationsSet: boolean;
  confidentialitySet: boolean;
  deletionOrReturnSet: boolean;
  complianceInfoOnRequestSet: boolean;
  assessmentCooperationSet: boolean;
  writtenSubcontractsSet: boolean;
}

export function isVcdpaProcessorContractComplete(
  input: VcdpaProcessorContractInput,
): boolean {
  return (
    input.instructionsSet &&
    input.natureAndPurposeSet &&
    input.dataTypeSet &&
    input.durationSet &&
    input.rightsAndObligationsSet &&
    input.confidentialitySet &&
    input.deletionOrReturnSet &&
    input.complianceInfoOnRequestSet &&
    input.assessmentCooperationSet &&
    input.writtenSubcontractsSet
  );
}

export async function recordVcdpaProcessorContract(
  env: Env,
  input: VcdpaProcessorContractInput & { signedAt: string },
): Promise<{ contractId: string; compliant: boolean }> {
  const compliant = isVcdpaProcessorContractComplete(input);
  await env.DB.prepare(
    `INSERT OR REPLACE INTO vcdpa_processor_contracts
       (contract_id, processor_name, instructions_set,
        nature_and_purpose_set, data_type_set, duration_set,
        rights_and_obligations_set, confidentiality_set,
        deletion_or_return_set, compliance_info_on_request_set,
        assessment_cooperation_set, written_subcontracts_set,
        signed_at, compliant)
     VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)`
  ).bind(
    input.contractId,
    input.processorName,
    input.instructionsSet ? 1 : 0,
    input.natureAndPurposeSet ? 1 : 0,
    input.dataTypeSet ? 1 : 0,
    input.durationSet ? 1 : 0,
    input.rightsAndObligationsSet ? 1 : 0,
    input.confidentialitySet ? 1 : 0,
    input.deletionOrReturnSet ? 1 : 0,
    input.complianceInfoOnRequestSet ? 1 : 0,
    input.assessmentCooperationSet ? 1 : 0,
    input.writtenSubcontractsSet ? 1 : 0,
    input.signedAt,
    compliant ? 1 : 0,
  ).run();
  return { contractId: input.contractId, compliant };
}
```

```sql
CREATE TABLE IF NOT EXISTS vcdpa_processor_contracts (
  contract_id TEXT PRIMARY KEY,
  processor_name TEXT NOT NULL,
  instructions_set INTEGER NOT NULL CHECK (instructions_set IN (0, 1)),
  nature_and_purpose_set INTEGER NOT NULL CHECK (nature_and_purpose_set IN (0, 1)),
  data_type_set INTEGER NOT NULL CHECK (data_type_set IN (0, 1)),
  duration_set INTEGER NOT NULL CHECK (duration_set IN (0, 1)),
  rights_and_obligations_set INTEGER NOT NULL CHECK (rights_and_obligations_set IN (0, 1)),
  confidentiality_set INTEGER NOT NULL CHECK (confidentiality_set IN (0, 1)),
  deletion_or_return_set INTEGER NOT NULL CHECK (deletion_or_return_set IN (0, 1)),
  compliance_info_on_request_set INTEGER NOT NULL CHECK (compliance_info_on_request_set IN (0, 1)),
  assessment_cooperation_set INTEGER NOT NULL CHECK (assessment_cooperation_set IN (0, 1)),
  written_subcontracts_set INTEGER NOT NULL CHECK (written_subcontracts_set IN (0, 1)),
  signed_at TEXT NOT NULL,
  compliant INTEGER NOT NULL CHECK (compliant IN (0, 1))
);
```

Section 59.1-579 requires the contract to clearly set forth instructions, nature and purpose, data type, duration, and the rights and obligations of both parties; confidentiality; deletion or return at the controller's direction at the end of service unless law requires retention; information necessary to demonstrate compliance on reasonable request; reasonable controller or independent-assessor assessment cooperation; and written subcontracts with the same obligations. Processors must also assist with consumer rights requests, security and breach notice, and assessment information. Whether a party is a controller or processor is a fact-based determination.

## 7. Enforcement and Cure Records

```sql
CREATE TABLE IF NOT EXISTS vcdpa_cure_notice (
  notice_id TEXT PRIMARY KEY,
  received_at TEXT NOT NULL,
  cure_due_by TEXT NOT NULL,
  provisions TEXT NOT NULL,
  cured_at TEXT,
  express_written_statement_at TEXT
);
```

The Attorney General has exclusive enforcement authority and there is no private right of action. Before an action, the Attorney General must give 30 days' written notice identifying the provisions alleged to have been violated. No action may be brought if the controller cures within 30 days and provides an express written statement that the violation is cured and no further violations will occur. Otherwise the Attorney General may seek an injunction and civil penalties up to $7,500 per violation, plus reasonable expenses and attorney fees, with penalties paid to the state treasury. The 30-day cure provision remains in the current text; it has not sunset.

## Anti-patterns

- **Treating GPC as mandatory** — chapter 53 contains no Global Privacy Control or universal opt-out signal mandate; the earlier § 59.1-574(B) claim is withdrawn.
- **Citing §§ 59.1-571 to 59.1-581 or the wrong section numbers** — the chapter is §§ 59.1-575 to 59.1-585; rights are § 59.1-577, responsibilities § 59.1-578, processor contracts § 59.1-579, assessments § 59.1-580 and enforcement § 59.1-584.
- **Defining sale to include "other valuable consideration"** — § 59.1-575 requires monetary consideration.
- **Forgetting the appeal right or setting a 45-day consumer appeal deadline** — the consumer has a reasonable period after the decision; the controller responds in writing within 60 days after receipt of the appeal.
- **Skipping DPAs or applying them retroactively** — § 59.1-580 lists the triggers and applies only to processing created or generated after 1 January 2023; there is no "before launch" or material-change rule.
- **Treating sensitive genetic or biometric data as unrestricted** — they are sensitive only when processed for the purpose of uniquely identifying a natural person, and then require consent.
- **Selling or offering for sale precise geolocation data** — § 59.1-578 prohibits it.
- **Assuming the cure period or employment exclusion sunsets** — both remain in the current text; the earlier 1 January 2025 sunset claim is withdrawn.
- **Omitting required privacy-notice categories** — § 59.1-578 requires the categories processed, purposes, rights and appeal information, categories shared and categories of third parties.

## Gotchas

- **No revenue floor** — the 100,000-consumer threshold stands alone; the 25,000-consumer alternative requires over 50% of gross revenue from the sale of personal data.
- **"Sale" is monetary only** — barter-for-data arrangements are outside the VCDPA sale definition.
- **Precise geolocation is sensitive data and cannot be sold** — a radius of 1,750 feet triggers the sensitive-data rule, and § 59.1-578 separately bans sale or offers to sell it.
- **Known child means under 13** — processing a known child's data requires COPPA-compliant parental consent and the § 59.1-578(F) restrictions apply.
- **Appeal clock runs from receipt of the appeal** — the 60 days is not measured from the original denial, and the consumer's time to appeal is a reasonable period.
- **Free requests are twice annually** — manifestly unfounded, excessive or repetitive requests may be charged or declined with the burden on the controller.
- **Assessments are confidential and FOIA-exempt** — but the Attorney General may request a relevant assessment through a civil investigative demand, and disclosure does not waive privilege.
- **Personal or household context only** — employees, B2B contacts and independent contractors acting in those roles are outside "consumer" and § 59.1-576(C)(14) exempts that role data; there is no 1 January 2025 sunset.
- **Virginia has no data-residency mandate** — Cloudflare's default PoP routing is acceptable.

## Verification

```sql
-- Open rights requests past the initial or extended deadline
SELECT request_id, consumer_id, right_type,
       COALESCE(extended_respond_by, respond_by) AS effective_due
FROM vcdpa_rights_request
WHERE status IN ('open', 'extended')
  AND COALESCE(extended_respond_by, respond_by) < datetime('now');

-- Appeals past the 60-day response deadline
SELECT appeal_id, request_id, respond_by
FROM vcdpa_appeal
WHERE responded_at IS NULL
  AND respond_by < datetime('now');

-- Denied requests still lacking appeal instructions
SELECT request_id, right_type, denial_reason
FROM vcdpa_rights_request
WHERE status = 'denied'
  AND appeal_notice_sent_at IS NULL;

-- Active opt-outs by scope (no GPC-specific signal)
SELECT scope, COUNT(*) AS total
FROM vcdpa_opt_out
GROUP BY scope;

-- Assessments registered for post-1 January 2023 processing
SELECT trigger_type, COUNT(*) AS assessments
FROM vcdpa_dpa_registry
WHERE processing_created_at > '2023-01-01'
GROUP BY trigger_type;

-- Non-compliant processor contracts
SELECT contract_id, processor_name
FROM vcdpa_processor_contracts
WHERE compliant = 0;

-- Cure notices past 30 days without an express written statement
SELECT notice_id, provisions, cure_due_by
FROM vcdpa_cure_notice
WHERE express_written_statement_at IS NULL
  AND cure_due_by < datetime('now');
```

## Related

- [CCPA/CPRA Consumer Rights Operations](ccpa-cpra-consumer-rights-operations.md)
- [CCPA Opt-Out](ccpa-opt-out.md)
- [US State Privacy Laws 2026 — Multi-State Compliance for Developers](us-state-privacy-laws-2026-multi-state-compliance.md)
- [Colorado CPA — Cloudflare Workers D1](colorado-cpa-workers-d1.md)
- [Cookie Consent Management Platform](cookie-consent-management-platform.md)

## Sources

- Code of Virginia Title 59.1, chapter 53 — Virginia Consumer Data Protection Act (official chapter text): https://law.lis.virginia.gov/vacodefull/title59.1/chapter53/
- Code of Virginia § 59.1-575 (definitions): https://law.lis.virginia.gov/vacode/59.1-575/
- Code of Virginia § 59.1-576 (scope and exclusions): https://law.lis.virginia.gov/vacode/59.1-576/
- Code of Virginia § 59.1-577 (consumer rights): https://law.lis.virginia.gov/vacode/59.1-577/
- Code of Virginia § 59.1-577.1 (social media platforms and minors): https://law.lis.virginia.gov/vacode/59.1-577.1/
- Code of Virginia § 59.1-578 (controller responsibilities): https://law.lis.virginia.gov/vacode/59.1-578/
- Code of Virginia § 59.1-579 (processor contracts): https://law.lis.virginia.gov/vacode/59.1-579/
- Code of Virginia § 59.1-580 (data protection assessments): https://law.lis.virginia.gov/vacode/59.1-580/
- Code of Virginia § 59.1-584 (enforcement): https://law.lis.virginia.gov/vacode/59.1-584/
- Cloudflare Workers documentation: https://developers.cloudflare.com/workers/
