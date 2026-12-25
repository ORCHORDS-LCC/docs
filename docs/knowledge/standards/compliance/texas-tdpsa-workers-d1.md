# Texas TDPSA Consumer Privacy — Cloudflare Workers D1

- **Date**: 2026-08-23
- **Author**: example.com
- **Status**: production

## Status correction

Corrected on 2026-12-25 against Tex. Bus. & Com. Code ch. 541 (Consumer Data Protection), HB 4 (88th Leg., R.S., 2023, Acts ch. 995), HB 149 (89th Leg., R.S., 2025, Acts ch. 1174 § 3), and the SBA size standards.

Earlier revisions described a full "small-business exemption" instead of the limited § 541.107 sensitive-data sale rule; listed "sex life/sexual orientation" and blanket biometric data instead of the § 541.001(29) sensitive-data definition; said the Act provides actual damages; described data protection assessments as required "before" processing; called a universal opt-out mechanism optional rather than setting out the § 541.055(e)-(f) authorized-agent technology route; gave denied requests a 45-day appeal deadline; and omitted the exact privacy-notice sale statements for sensitive and biometric data. Corrected positions:

- **Citation and amendments**: the Texas Data Privacy and Security Act is Tex. Bus. & Com. Code ch. 541, enacted by HB 4 (88th Leg., R.S., 2023, Acts ch. 995), effective 1 July 2024; the authorized-agent technology provision in § 541.055(e) took effect 1 January 2025. HB 149 (89th Leg., R.S., 2025, Acts ch. 1174 § 3), effective 1 January 2026, amended § 541.104(a)(2) so a processor must assist with security requirements for personal data collected, stored and processed by an artificial intelligence system (as defined by § 551.001) and with breach notification under Business & Commerce Code chapter 521.
- **Scope and the § 541.107 small-business rule**: § 541.002 applies to a person that conducts business in Texas or produces a product or service consumed by Texas residents, processes or engages in the sale of personal data, and is not a small business as defined by the U.S. Small Business Administration. A small business is excluded "except to the extent Section 541.107 applies": § 541.107 prohibits a small business from selling sensitive personal data without the consumer's prior consent, and a violation is subject to the § 541.155 penalty. It is not a blanket exemption. The Act excludes listed entities and data under §§ 541.002-541.005, including government bodies, GLBA financial institutions and data, HIPAA covered entities and business associates, nonprofits, institutions of higher education, electric utilities, employment and applicant data, and COPPA-compliant parental consent.
- **Sensitive data (§ 541.001(29))**: personal data revealing racial or ethnic origin, religious beliefs, mental or physical health diagnosis, sexuality, or citizenship or immigration status; genetic or biometric data processed for the purpose of uniquely identifying an individual; personal data collected from a known child; or precise geolocation. "Sex life" and "sexual orientation" as separate categories are withdrawn; the statutory word is "sexuality." Genetic and biometric data are sensitive only when processed for unique identification. Biometric data excludes photographs, videos, audio recordings and HIPAA data. Precise geolocation identifies a location within a radius of 1,750 feet (§ 541.001(21)).
- **Consent and sensitive-data processing (§ 541.001(6); § 541.101)**: consent is a clear affirmative act signifying freely given, specific, informed and unambiguous agreement, and excludes acceptance of general or broad terms, hovering over or muting, pausing or closing content, and dark-pattern agreements. A controller may not process sensitive data without the consumer's consent, or a known child's data contrary to COPPA.
- **Consumer rights, deadlines and appeals (§§ 541.051-541.053)**: confirmation and access; correction; deletion of personal data provided by or obtained about the consumer; a portable and, to the extent technically feasible, readily usable copy of data previously provided where processing is automated and transmission without hindrance; opt-out of targeted advertising, sale, and profiling in furtherance of decisions that produce legal or similarly significant effects. A parent may act for a known child. The controller must respond without undue delay and no later than the 45th day after receipt, extend once by 45 additional days where reasonably necessary with notice and reason given within the initial 45 days, and deny within 45 days with justification and appeal instructions. Requests are free at least twice annually; manifestly unfounded, excessive or repetitive requests may be charged or declined with the burden on the controller. The consumer may appeal within a reasonable period after receipt of the decision; the controller must respond in writing within 60 days after receipt of the appeal with reasons, and a denied appeal must provide the Attorney General's online complaint mechanism. The earlier 45-day appeal deadline is withdrawn.
- **Opt-out methods and authorized agents (§ 541.055)**: controllers must provide two or more secure and reliable methods, no new account is required (an existing account is permitted), and a website mechanism is required unless the controller has an exclusively online direct relationship with the consumer, in which case an email address may be used. Under § 541.055(e)-(f), a consumer may designate an authorized agent to opt out of targeted advertising or sale under § 541.051(b)(5)(A)-(B) through technology such as an internet link, browser setting or extension, or global device setting; the controller must comply if it can verify the consumer's identity and the agent's authority with commercially reasonable effort, subject to four statutory exceptions. The technology must not unfairly disadvantage another controller, may not use a default setting, requires an affirmative, freely given and unambiguous choice, and must be consumer-friendly and easy to use. This is not a general Global Privacy Control or universal opt-out mechanism mandate, and it does not cover profiling.
- **Controller duties and privacy notice (§§ 541.101-541.103)**: limit collection to what is adequate, relevant and reasonably necessary; maintain reasonable administrative, technical and physical security; do not process for incompatible purposes without consent; do not unlawfully discriminate and do not discriminate for exercising rights (with loyalty and opt-out exceptions); do not process sensitive data without consent. The privacy notice must list the categories processed, including sensitive data, the purpose, how to exercise rights including appeal, the categories shared with third parties, the categories of third parties, and the § 541.055 methods. If selling sensitive data, the notice must include the exact statement "NOTICE: We may sell your sensitive personal data."; if selling biometric data, "NOTICE: We may sell your biometric personal data." The controller must disclose sale and targeted advertising and the opt-out manner.
- **Data protection assessments (§ 541.105)**: conduct and document an assessment for targeted advertising; sale; profiling where the profiling presents a reasonably foreseeable risk of (A) unfair or deceptive treatment or unlawful disparate impact, (B) financial, physical or reputational injury, (C) physical or other intrusion on solitude, seclusion or private affairs offensive to a reasonable person, or (D) other substantial injury; sensitive data; or any processing presenting a heightened risk. Weigh benefits against risks, considering deidentified data, reasonable expectations, context and the consumer relationship. Assessments are subject to Attorney General civil investigative demand under § 541.153(b), are confidential and exempt from public disclosure under Government Code chapter 552, and disclosure does not waive privilege. One assessment may cover comparable processing, and an assessment under other law of comparable scope and effect satisfies the section. The requirements apply only to processing activities created or generated after 1 July 2024 and are not retroactive; there is no statutory "before launch" mandate.
- **Enforcement (§§ 541.151-541.156)**: the Attorney General has exclusive enforcement authority and there is no private right of action. Before bringing an action, the Attorney General must give written notice not later than the 30th day before the action identifying the specific provisions alleged to have been violated. No action may be brought if the controller cures within 30 days of receipt and gives an express written statement that the alleged violation is cured and no further violation will occur, with supporting documentation and any necessary internal policy changes, and notifies consumers if contact information is available. Otherwise the Attorney General may seek injunctive relief and civil penalties up to $7,500 per violation, plus attorney fees and expenses. The earlier claim of actual damages is withdrawn.
- **Code, schema and links**: rewrote the code and D1 schemas around scope, sensitive-data consent, authorized-agent technology, rights and appeals, assessments, and cure records; converted Related entries to relative Markdown links and replaced placeholder content with official sources.

## Symptom / Use-case

Your Worker processes or sells personal data of Texas residents and you need to confirm whether the Texas Data Privacy and Security Act (Tex. Bus. & Com. Code ch. 541) applies, whether the SBA small-business carve-out in § 541.107 limits sensitive-data sales, how to collect sensitive-data consent, and how to run the 45-day rights and 60-day appeal clocks. A review finds outdated sensitive-data categories, a missing appeal response clock, or no record of assessment or cure notices.

## Context

Key TDPSA provisions:

- **Scope (§ 541.002)**: conducts business in Texas or produces a product or service consumed by Texas residents; processes or engages in the sale of personal data; is not an SBA small business, except to the extent § 541.107 applies.
- **Small-business rule (§ 541.107)**: a small business may not sell sensitive personal data without prior consumer consent; violations are subject to § 541.155 penalties.
- **Sensitive data (§ 541.001(29))**: race or ethnicity, religious beliefs, mental or physical health diagnosis, sexuality, citizenship or immigration status; genetic or biometric data processed for unique identification; personal data collected from a known child; precise geolocation within 1,750 feet.
- **Consumer rights (§ 541.051)**: confirm/access, correct, delete, portable copy, opt out of targeted advertising, sale, and qualifying profiling; parents may act for a known child.
- **Deadlines and appeals (§§ 541.052-541.053)**: 45 days after receipt plus one 45-day extension with notice and reason inside the initial period; denial within 45 days with justification and appeal instructions; appeal response within 60 days after receipt of the appeal; free at least twice annually.
- **Opt-outs (§ 541.055)**: two or more secure and reliable methods; authorized-agent technology for targeted advertising and sale under § 541.055(e)-(f), subject to verification and four exceptions; not a general GPC/UOM mandate.
- **Assessments (§ 541.105)**: six triggers, prospective application to processing created or generated after 1 July 2024, confidential and privilege-preserving.
- **Enforcement (§§ 541.151-541.156)**: Attorney General only, 30-day pre-suit notice, 30-day cure with express written statement, civil penalty up to $7,500 per violation, no actual damages and no private right.

---

## 1. Scope and the § 541.107 Small-Business Carve-Out

```typescript
// src/texas/scope.ts
export interface Env {
  DB: D1Database;
}

export interface TdpsaScopeInput {
  conductsBusinessInTexasOrServesTexasResidents: boolean;
  processesOrSellsPersonalData: boolean;
  qualifiesAsSbaSmallBusiness: boolean;
}

export function isTdpsaScope(input: TdpsaScopeInput): boolean {
  return (
    input.conductsBusinessInTexasOrServesTexasResidents &&
    input.processesOrSellsPersonalData &&
    !input.qualifiesAsSbaSmallBusiness
  );
}

export function smallBusinessMaySellSensitiveData(input: {
  qualifiesAsSbaSmallBusiness: boolean;
  hasPriorConsumerConsent: boolean;
}): boolean {
  if (!input.qualifiesAsSbaSmallBusiness) return true;
  return input.hasPriorConsumerConsent;
}

export async function recordTdpsaSmallBusinessDetermination(
  env: Env,
  record: {
    naicsCode: string;
    sbaEmployeeSizeStandard: number;
    sbaRevenueSizeStandardUsd: number;
    actualEmployeeCount: number;
    actualAnnualRevenueUsd: number;
    qualifiesAsSmallBusiness: boolean;
    determinedBy: string;
  }
): Promise<string> {
  const id = crypto.randomUUID();
  await env.DB.prepare(
    `INSERT INTO tdpsa_small_business_determination
       (id, naics_code, sba_employee_size_standard,
        sba_revenue_size_standard_usd, actual_employee_count,
        actual_annual_revenue_usd, qualifies_as_small_business,
        determined_by, determined_at)
     VALUES (?, ?, ?, ?, ?, ?, ?, ?, datetime('now'))`
  ).bind(
    id,
    record.naicsCode,
    record.sbaEmployeeSizeStandard,
    record.sbaRevenueSizeStandardUsd,
    record.actualEmployeeCount,
    record.actualAnnualRevenueUsd,
    record.qualifiesAsSmallBusiness ? 1 : 0,
    record.determinedBy,
  ).run();
  return id;
}
```

```sql
CREATE TABLE IF NOT EXISTS tdpsa_small_business_determination (
  id TEXT PRIMARY KEY,
  naics_code TEXT NOT NULL,
  sba_employee_size_standard INTEGER NOT NULL,
  sba_revenue_size_standard_usd INTEGER NOT NULL,
  actual_employee_count INTEGER NOT NULL,
  actual_annual_revenue_usd INTEGER NOT NULL,
  qualifies_as_small_business INTEGER NOT NULL CHECK (
    qualifies_as_small_business IN (0, 1)
  ),
  determined_by TEXT NOT NULL,
  determined_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
);
```

A small-business determination is an internal record, not a statutory exemption from the § 541.107 sensitive-data sale ban. Confirm the entity and data exclusions in §§ 541.002-541.005 before treating the Act as inapplicable.

## 2. Sensitive-Data Consent and Privacy Notice

```typescript
// src/texas/sensitive.ts
export const TDPSA_SENSITIVE_CATEGORIES = [
  'racial_or_ethnic_origin',
  'religious_beliefs',
  'mental_or_physical_health_diagnosis',
  'sexuality',
  'citizenship_or_immigration_status',
  'genetic_data_for_unique_identification',
  'biometric_data_for_unique_identification',
  'known_child_personal_data',
  'precise_geolocation_1750ft',
] as const;

export type TdpsaSensitiveCategory =
  (typeof TDPSA_SENSITIVE_CATEGORIES)[number];

export async function grantTdpsaSensitiveConsent(
  env: Env,
  consumerId: string,
  categories: TdpsaSensitiveCategory[],
  purpose: string,
  consentText: string,
): Promise<string> {
  const id = crypto.randomUUID();
  await env.DB.prepare(
    `INSERT INTO tdpsa_sensitive_consent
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

export async function hasTdpsaSensitiveConsent(
  env: Env,
  consumerId: string,
  category: TdpsaSensitiveCategory,
): Promise<boolean> {
  const row = await env.DB.prepare(
    `SELECT 1
     FROM tdpsa_sensitive_consent, json_each(tdpsa_sensitive_consent.categories_json)
     WHERE tdpsa_sensitive_consent.consumer_id = ?
       AND tdpsa_sensitive_consent.revoked_at IS NULL
       AND json_each.value = ?
     LIMIT 1`
  ).bind(consumerId, category).first();
  return row !== null;
}

export async function revokeTdpsaSensitiveConsent(
  env: Env,
  consumerId: string,
  categories: TdpsaSensitiveCategory[],
): Promise<void> {
  for (const category of categories) {
    await env.DB.prepare(
      `UPDATE tdpsa_sensitive_consent
       SET revoked_at = datetime('now')
       WHERE consumer_id = ? AND revoked_at IS NULL
         AND EXISTS (
           SELECT 1 FROM json_each(tdpsa_sensitive_consent.categories_json)
           WHERE json_each.value = ?
         )`
    ).bind(consumerId, category).run();
  }
}

export function tdpsaPrivacyNotice(input: {
  sellsSensitivePersonalData: boolean;
  sellsBiometricPersonalData: boolean;
  optOutMethods: string;
  exerciseRightsUrl: string;
}): string {
  const lines = [
    'Categories of personal data processed, including sensitive data.',
    'Purposes of processing.',
    `How to exercise rights, including appeal: ${input.exerciseRightsUrl}`,
    'Categories of personal data shared with third parties and the categories of those third parties.',
    `Opt-out methods: ${input.optOutMethods}`,
  ];
  if (input.sellsSensitivePersonalData) {
    lines.push('NOTICE: We may sell your sensitive personal data.');
  }
  if (input.sellsBiometricPersonalData) {
    lines.push('NOTICE: We may sell your biometric personal data.');
  }
  return lines.join('\n');
}
```

```sql
CREATE TABLE IF NOT EXISTS tdpsa_sensitive_consent (
  id TEXT PRIMARY KEY,
  consumer_id TEXT NOT NULL,
  categories_json TEXT NOT NULL,
  purpose TEXT NOT NULL,
  consent_text TEXT NOT NULL,
  granted_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
  revoked_at TEXT
);
```

Consent must be a clear affirmative act; do not treat acceptance of broad terms of use, hovering, muting, pausing, closing content or a dark-pattern agreement as consent. Genetic and biometric data are sensitive only when processed to uniquely identify an individual, and photographs, videos, audio recordings and HIPAA data are excluded from the biometric definition. For a known child, comply with COPPA. If selling sensitive or biometric data, the two quoted notice statements above must appear in the same location and manner as the privacy notice.

## 3. Opt-Out Methods and Authorized-Agent Technology

```typescript
// src/texas/opt-out.ts
export type TdpsaOptOutScope =
  | 'sale'
  | 'targeted_advertising'
  | 'profiling';

export type TdpsaOptOutSource =
  | 'website'
  | 'email'
  | 'authorized_agent_technology';

export function assertTdpsaOptOutRoute(input: {
  scopes: TdpsaOptOutScope[];
  source: TdpsaOptOutSource;
  exclusivelyOnlineDirectRelationship: boolean;
}): void {
  if (
    input.source === 'authorized_agent_technology' &&
    input.scopes.includes('profiling')
  ) {
    throw new Error(
      'Section 541.055(e)-(f) authorized-agent technology covers targeted advertising and sale only.'
    );
  }
  if (
    input.source === 'email' &&
    !input.exclusivelyOnlineDirectRelationship
  ) {
    throw new Error(
      'A website opt-out mechanism is required unless the controller has an exclusively online direct relationship with the consumer.'
    );
  }
}

export async function recordTdpsaOptOut(
  env: Env,
  consumerId: string,
  scope: TdpsaOptOutScope,
  source: TdpsaOptOutSource,
  agent: {
    usesRecognisedTechnology: boolean;
    consumerIdentityVerified: boolean;
    agentAuthorityVerified: boolean;
    exceptionApplies: boolean;
  } | null = null,
): Promise<void> {
  const agentCompliant =
    source !== 'authorized_agent_technology' ||
    (agent !== null &&
      agent.usesRecognisedTechnology &&
      (agent.exceptionApplies ||
        (agent.consumerIdentityVerified && agent.agentAuthorityVerified)));

  if (!agentCompliant) {
    throw new Error('Authorized-agent opt-out verification failed.');
  }

  await env.DB.prepare(
    `INSERT OR REPLACE INTO tdpsa_opt_out
       (consumer_id, scope, source, recorded_at)
     VALUES (?, ?, ?, datetime('now'))`
  ).bind(consumerId, scope, source).run();
}
```

```sql
CREATE TABLE IF NOT EXISTS tdpsa_opt_out (
  consumer_id TEXT NOT NULL,
  scope TEXT NOT NULL CHECK (
    scope IN ('sale', 'targeted_advertising', 'profiling')
  ),
  source TEXT NOT NULL CHECK (
    source IN ('website', 'email', 'authorized_agent_technology')
  ),
  recorded_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
  PRIMARY KEY (consumer_id, scope)
);
```

Section 541.055 requires two or more secure and reliable methods and does not require a new account (an existing account is permitted). The § 541.055(e)-(f) technology route applies to targeted advertising and sale under § 541.051(b)(5)(A)-(B) only; it is not a general mandate to recognize every browser signal for profiling. The technology must not unfairly disadvantage another controller, must require an affirmative, freely given and unambiguous choice rather than a default setting, and must be consumer-friendly and easy to use. The controller may rely on one of the four exceptions in § 541.055(e) if the request is unclear, residency cannot be verified, the controller lacks the ability to process it, or it does not process similar requests under another state law.

## 4. Consumer Rights, Deadlines and Appeals

```typescript
// src/texas/rights.ts
export const TDPSA_RESPONSE_DAYS = 45;
export const TDPSA_EXTENSION_DAYS = 45;
export const TDPSA_APPEAL_RESPONSE_DAYS = 60;

export type TdpsaRight =
  | 'confirm'
  | 'access'
  | 'correct'
  | 'delete'
  | 'portability'
  | 'opt_out_sale'
  | 'opt_out_targeted_advertising'
  | 'opt_out_profiling';

export async function openTdpsaRequest(
  env: Env,
  consumerId: string,
  right: TdpsaRight,
): Promise<string> {
  const requestId = crypto.randomUUID();
  await env.DB.prepare(
    `INSERT INTO tdpsa_rights_request
       (request_id, consumer_id, right_type, status, received_at, respond_by)
     VALUES (?, ?, ?, 'open', datetime('now'), datetime('now', '+45 days'))`
  ).bind(requestId, consumerId, right).run();
  return requestId;
}

export async function extendTdpsaRequest(
  env: Env,
  requestId: string,
): Promise<void> {
  const result = await env.DB.prepare(
    `UPDATE tdpsa_rights_request
     SET status = 'extended',
         extended_respond_by = datetime(received_at, '+90 days'),
         extension_notice_sent_at = datetime('now')
     WHERE request_id = ?
       AND status = 'open'
       AND datetime('now') <= respond_by`
  ).bind(requestId).run();
  if ((result.meta?.changes ?? 0) !== 1) {
    throw new Error(
      'Extension notice must be sent within the initial 45-day period.'
    );
  }
}

export async function denyTdpsaRequest(
  env: Env,
  requestId: string,
  reason: string,
): Promise<void> {
  await env.DB.prepare(
    `UPDATE tdpsa_rights_request
     SET status = 'denied',
         denial_reason = ?,
         appeal_notice_sent_at = datetime('now')
     WHERE request_id = ?
       AND datetime('now') <= COALESCE(extended_respond_by, respond_by)`
  ).bind(reason, requestId).run();
}

export async function fileTdpsaAppeal(
  env: Env,
  requestId: string,
): Promise<{ appealId: string; respondBy: string }> {
  const appealId = crypto.randomUUID();
  const row = await env.DB.prepare(
    `INSERT INTO tdpsa_appeal
       (appeal_id, request_id, filed_at, respond_by)
     VALUES (?, ?, datetime('now'), datetime('now', '+60 days'))
     RETURNING respond_by`
  ).bind(appealId, requestId).first<{ respond_by: string }>();
  if (!row) throw new Error('Appeal could not be created');
  return { appealId, respondBy: row.respond_by };
}
```

```sql
CREATE TABLE IF NOT EXISTS tdpsa_rights_request (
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

CREATE TABLE IF NOT EXISTS tdpsa_appeal (
  appeal_id TEXT PRIMARY KEY,
  request_id TEXT NOT NULL REFERENCES tdpsa_rights_request(request_id),
  filed_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
  respond_by TEXT NOT NULL,
  outcome TEXT,
  responded_at TEXT
);
```

The controller must respond no later than 45 days after receipt, may extend once by 45 additional days only where reasonably necessary with notice and the reason given within the initial 45-day period, and must deny within 45 days with a justification and appeal instructions. The consumer may appeal within a reasonable period after receipt of the decision; the 60-day clock runs from receipt of the appeal. A denial of the appeal must tell the consumer how to submit a complaint to the Attorney General online. Requests are free at least twice annually; manifestly unfounded, excessive or repetitive requests may be charged or declined with the burden on the controller.

## 5. Data Protection Assessments

```typescript
// src/texas/assessments.ts
export type TdpsaAssessmentTrigger =
  | 'targeted_advertising'
  | 'sale'
  | 'profiling_unfair_or_deceptive_treatment_or_disparate_impact'
  | 'profiling_financial_physical_or_reputational_injury'
  | 'profiling_intrusion_on_solitude_seclusion_or_private_affairs'
  | 'profiling_other_substantial_injury'
  | 'sensitive_data'
  | 'heightened_risk';

export function tdpsaAssessmentRequired(input: {
  trigger: TdpsaAssessmentTrigger;
  processingCreatedAt: string;
}): boolean {
  if (input.processingCreatedAt <= '2024-07-01') return false;
  return true;
}

export async function registerTdpsaAssessment(
  env: Env,
  input: {
    assessmentId: string;
    trigger: TdpsaAssessmentTrigger;
    purpose: string;
    benefitsAssessed: string;
    risksIdentified: string;
    mitigationsApplied: string;
    approvedBy: string;
    processingCreatedAt: string;
  }
): Promise<void> {
  await env.DB.prepare(
    `INSERT OR REPLACE INTO tdpsa_dpa_registry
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
```

```sql
CREATE TABLE IF NOT EXISTS tdpsa_dpa_registry (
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

Assessments apply only to processing activities created or generated after 1 July 2024 and are not retroactive. The Attorney General may require a relevant assessment through a civil investigative demand under § 541.153(b); assessments are confidential and exempt from disclosure under Government Code chapter 552, and disclosure does not waive attorney-client privilege or work-product protection.

## 6. Enforcement and Cure Records

```sql
CREATE TABLE IF NOT EXISTS tdpsa_cure_notice (
  notice_id TEXT PRIMARY KEY,
  received_at TEXT NOT NULL,
  cure_due_by TEXT NOT NULL,
  provisions TEXT NOT NULL,
  cured_at TEXT,
  express_written_statement_at TEXT,
  consumer_notified_at TEXT,
  internal_policy_changed INTEGER NOT NULL DEFAULT 0 CHECK (
    internal_policy_changed IN (0, 1)
  )
);
```

The Attorney General has exclusive enforcement authority and no private right of action. Before an action, the Attorney General must give written notice not later than the 30th day before the action identifying each provision alleged to have been violated. No action may be brought if the controller cures within 30 days of receipt and provides an express written statement that the alleged violation is cured and no further violation will occur, with supporting documentation and any necessary internal policy changes, and notifies the consumer if contact information is available. Once the cure period has ended without a compliant cure, the Attorney General may seek an injunction and a civil penalty of up to $7,500 per violation, plus attorney fees and expenses. The Act does not authorize an award of actual damages.

## Anti-patterns

- **Calling small businesses fully exempt** — § 541.002 excludes a small business except to the extent § 541.107 applies; a small business may not sell sensitive personal data without prior consumer consent.
- **Listing "sex life" or "sexual orientation" as Texas sensitive-data categories** — § 541.001(29) uses "sexuality"; genetic and biometric data are sensitive only when processed for unique identification.
- **Claiming TDPSA provides actual damages** — the Attorney General may recover civil penalties, injunctive relief, fees and expenses, not actual damages.
- **Requiring a "before launch" assessment or applying assessments retroactively** — § 541.105 lists the triggers and applies only to processing created or generated after 1 July 2024.
- **Treating § 541.055(e)-(f) as a general GPC/UOM mandate** — the authorized-agent technology route covers targeted advertising and sale only, subject to the four exceptions and technology criteria.
- **Setting a 45-day consumer appeal deadline** — the consumer has a reasonable period after the decision; the controller has 60 days after receipt of the appeal to respond in writing.
- **Giving an opt-out extension notice after the initial 45 days** — § 541.052 requires the notice and reason within the initial 45-day period.
- **Omitting the exact sale statements** — selling sensitive data requires "NOTICE: We may sell your sensitive personal data."; selling biometric data requires "NOTICE: We may sell your biometric personal data."

## Gotchas

- **SBA size standards are fact-specific** — use the current SBA table for the applicable NAICS code and document the determination; the Act is not a fixed consumer-count threshold.
- **Consumer context** — "consumer" is a Texas resident acting only in an individual or household context; commercial and employment contexts are excluded, and listed role data is exempt under § 541.003.
- **Precise geolocation is 1,750 feet** — a location identified with precision and accuracy within a radius of 1,750 feet is sensitive data.
- **Consent and opt-out are different** — consent under § 541.001(6) must be a clear affirmative act; do not infer it from broad terms, hovering, muting, pausing, closing or dark patterns.
- **Assessments can use another law or comparable set** — an assessment under other law with comparable scope and effect, or one assessment covering a comparable set of processing activities, satisfies § 541.105.
- **HB 149 amendment** — from 1 January 2026, § 541.104(a)(2) includes AI-system data and chapter 521 breach-notification assistance in processor duties.
- **`CF-IPCountry` identifies country, not Texas residency** — use a defensible residency verification method.
- **Appeal denial route** — a denied appeal must provide the Attorney General's online complaint mechanism, not merely an internal contact.

## Verification

```sql
-- Open rights requests past the initial 45-day deadline or extended deadline
SELECT request_id, consumer_id, right_type,
       COALESCE(extended_respond_by, respond_by) AS effective_due
FROM tdpsa_rights_request
WHERE status IN ('open', 'extended')
  AND COALESCE(extended_respond_by, respond_by) < datetime('now');

-- Appeals past the 60-day response deadline
SELECT appeal_id, request_id, respond_by
FROM tdpsa_appeal
WHERE responded_at IS NULL
  AND respond_by < datetime('now');

-- Denied requests that still lack appeal instructions
SELECT request_id, consumer_id, right_type, denial_reason
FROM tdpsa_rights_request
WHERE status = 'denied'
  AND appeal_notice_sent_at IS NULL;

-- Small-business sensitive-data sale guard
SELECT consumer_id, scope, source, recorded_at
FROM tdpsa_opt_out
WHERE scope = 'sale';

-- Assessments registered for post-1 July 2024 processing
SELECT trigger_type, COUNT(*) AS assessments
FROM tdpsa_dpa_registry
WHERE processing_created_at > '2024-07-01'
GROUP BY trigger_type;

-- Cure notices whose 30-day period has ended without an express written statement
SELECT notice_id, provisions, cure_due_by
FROM tdpsa_cure_notice
WHERE express_written_statement_at IS NULL
  AND cure_due_by < datetime('now');
```

## Related

- [Virginia Consumer Data Protection Act — Cloudflare Workers](vcdpa-virginia-consumer-data-protection-workers.md)
- [Connecticut CTDPA Data Rights — Cloudflare Workers](connecticut-ctdpa-data-rights-workers.md)
- [Tennessee Information Protection Act — Cloudflare Workers D1](tennessee-ipa-workers-d1.md)
- [US State Privacy Laws 2026 — Multi-State Compliance for Developers](us-state-privacy-laws-2026-multi-state-compliance.md)
- [CCPA/CPRA Consumer Rights Operations](ccpa-cpra-consumer-rights-operations.md)

## Sources

- Texas Business & Commerce Code chapter 541 — Consumer Data Protection (official chapter text): https://statutes.capitol.texas.gov/Docs/BC/htm/BC.541.htm
- Texas Business & Commerce Code § 541.052 (official section page): https://statutes.capitol.texas.gov/GetStatute.aspx?Code=BC&Value=541.052
- Texas HB 4 (88th Legislature, 2023) bill history: https://capitol.texas.gov/BillLookup/History.aspx?LegSess=88R&Bill=HB4
- Texas HB 4 enrolled text (88th Legislature, 2023): https://capitol.texas.gov/tlodocs/88R/billtext/html/HB00004F.HTM
- Texas HB 149 enrolled text (89th Legislature, 2025): https://capitol.texas.gov/tlodocs/89R/billtext/html/HB00149F.HTM
- Texas Attorney General — Consumer Protection: https://www.texasattorneygeneral.gov/consumer-protection
- U.S. Small Business Administration — Table of Size Standards: https://www.sba.gov/document/support--table-size-standards
