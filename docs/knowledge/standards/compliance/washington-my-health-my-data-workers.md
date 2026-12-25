# Washington My Health My Data Act: Compliance in Workers + D1

Date: 2026-08-23 / Author: example.com / Status: production

## Status correction

Corrected on 2026-12-25 against RCW chapter 19.373 (2023 c 191, ESHB 1155, approved 27 April 2023, effective 23 July 2023), RCW 19.86, and the Washington Attorney General's My Health My Data Act guidance.

Earlier revisions cited RCW 70.372 throughout and called the bill SB 1155; treated a "small business" as exempt; said the private right is enforceable by any Washington resident; conflated consent for collection and sharing with the signed valid authorization required to sell consumer health data; cited "WMHMDA §10", "§§20-30", "§60" and "§10(4)" and invented a statutory list of healthcare-facility tags; described the geofence rule as a blanket ban on geofences around healthcare facilities; hardcoded that health data is never sold or shared; and used placeholder contact addresses and missing-table schemas. Corrected positions:

- **Citation, enactment and effective dates**: the Washington My Health My Data Act is RCW chapter 19.373, enacted by 2023 c 191 (ESHB 1155), approved 27 April 2023, effective 23 July 2023. The earlier RCW 70.372 citation and "SB 1155" bill label are withdrawn. The geofence restriction in RCW 19.373.080 applies to any person from 23 July 2023. Sections 4-9 (RCW 19.373.020 through 19.373.070) apply from 31 March 2024 to regulated entities that are not small businesses and from 30 June 2024 to small businesses.
- **Definitions (RCW 19.373.010)**: "consumer" means a Washington resident or a person whose consumer health data is collected in Washington, acting in an individual or household context; employment-context data is excluded. "Consumer health data" means personal information linked or reasonably linkable to a consumer and identifying the consumer's past, present or future physical or mental health status, including health conditions, treatment, diagnoses, social, psychological, behavioral or medical interventions, surgeries and procedures, prescribed medication use or purchase, bodily functions, vital signs, symptoms and measurements, gender-affirming care information, reproductive or sexual health information, biometric data, genetic data, precise location information that could reasonably indicate an attempt to acquire or receive health services or supplies, data identifying a consumer seeking health care services, and information processed to associate or identify a consumer with any of these derived, extrapolated or inferred through proxy, derivative, inferred or emergent algorithms or machine learning. Public or peer-reviewed institutional review board-approved research information with safeguards is excluded. "Geofence" means a virtual boundary of 2,000 feet or less around a physical location using GPS, cellular, RFID, Wi-Fi or other spatial detection; "precise location" is a specific location within a radius of 1,750 feet, excluding communication content and utility metering data.
- **Small business is a delayed deadline, not an exemption (RCW 19.373.010(28))**: a regulated entity is a small business if it either collects, processes, sells or shares consumer health data of fewer than 100,000 consumers during a calendar year, or derives less than 50% of gross revenue from the collection, processing, sale or sharing of consumer health data and processes, sells or shares consumer health data of fewer than 25,000 consumers. The two tests are alternatives. A small business must still comply with the Act, with the later 30 June 2024 compliance date for RCW 19.373.020 through 19.373.070; the geofence rule applies to all persons.
- **Consent for collection and sharing (RCW 19.373.010(6); 19.373.030)**: consent is a clear affirmative act signifying freely given, specific, informed, opt-in, voluntary and unambiguous agreement, which may be written or electronic; acceptance of general or broad terms of use with unrelated information, hovering over, muting, pausing or closing content, or deceptive designs does not qualify. A regulated entity may not collect consumer health data except with consent for the specified purpose or to the extent necessary to provide a product or service the consumer requested, and may not share consumer health data except with consent separate and distinct from the consent to collect, or to the extent necessary to provide the requested product or service. The request must clearly and conspicuously disclose the categories collected or shared, the purpose including specific ways the data will be used, the categories of entities with whom it will be shared, and how to withdraw consent. A regulated entity may not discriminate against a consumer for exercising rights under the Act.
- **Sale requires a signed valid authorization (RCW 19.373.070)**: it is unlawful to sell or offer to sell consumer health data without the consumer's prior signed valid authorization, and the sale must be consistent with that authorization. The authorization must be separate and distinct from consent to collect or share, in plain language, and must state the specific data to be sold, the seller's name and contact information, the purchaser's name and contact information, a description of the purpose including how the data was gathered and how the purchaser will use it, that goods or services may not be conditioned on signing, the right to revoke at any time and how to revoke, that the data may be subject to redisclosure and no longer protected, an expiration date one year from signing, and the consumer's signature and date. An authorization is invalid if expired, missing required information, revoked, combined with other documents into a compound authorization, or conditioned on the provision of goods or services. A copy of the signed authorization must be provided to the consumer, and the seller and purchaser must retain a copy for six years from the signature date or the last effective date, whichever is later.
- **Privacy policy (RCW 19.373.020)**: by the applicable compliance date, maintain a consumer health data privacy policy that clearly and conspicuously discloses the categories of consumer health data collected and the purpose including how it is used, the categories of sources, the categories of consumer health data shared, the categories of third parties and specific affiliates with whom the data is shared, and how consumers may exercise their rights under RCW 19.373.040; prominently publish a link to the policy on the homepage. A regulated entity may not collect, use or share additional categories of consumer health data or additional purposes not disclosed without first disclosing the additional category or purpose and obtaining affirmative consent, and may not contract with a processor in a manner inconsistent with the policy. The earlier hardcoded "sold: false, shared: false" policy object is withdrawn.
- **Consumer rights (RCW 19.373.040)**: confirm whether the entity is collecting, sharing or selling consumer health data and access it, including a list of all third parties and affiliates with whom the entity has shared or sold the data and an active email address or online mechanism to contact each; withdraw consent; delete consumer health data, including from all parts of the network and archived or backup systems, notify affiliates, processors, contractors and other third parties to delete, and complete archived or backup deletion no later than six months after authenticating the deletion request. Requests must be made through secure and reliable means described in the policy, with no new account required (an existing account is permitted), with authentication. Requests are free up to twice annually; manifestly unfounded, excessive or repetitive requests may be charged for or declined with the burden on the entity. The entity must comply within 45 days of receipt and may extend once by 45 additional days where reasonably necessary with notice within the initial 45 days and a reason. A consumer may appeal within a reasonable period after receipt of the decision through a conspicuously available process similar to the request process; the entity must respond in writing within 45 days after receipt of the appeal with reasons, and a denial must provide an online mechanism or other method to contact the Attorney General.
- **Geofence restrictions (RCW 19.373.080)**: it is unlawful for any person to implement a geofence around an entity that provides in-person health care services where the geofence is used to (1) identify or track consumers seeking health care services, (2) collect consumer health data, or (3) send notifications, messages or advertisements to consumers related to their consumer health data or health care services. This is not a blanket ban on every geofence around a healthcare facility, and the statute contains no list of facility tags or facility types. The earlier fake "WMHMDA §10(4)" tag list and blanket-ban wording are withdrawn.
- **Security, processors and exemptions (RCW 19.373.050, .060, .100)**: restrict access to consumer health data to employees, processors and contractors necessary for the purposes or requested product or service; maintain administrative, technical and physical practices satisfying a reasonable industry standard of care appropriate to the volume and nature of the data; process consumer health data under a binding contract with instructions limiting the processor's actions, with assistance for rights and security, and treat a processor acting outside the instructions as a regulated entity for that data. RCW 19.373.100 exempts listed health, research, public health, financial, FCRA, FERPA, health-benefit-exchange and insurance data and permitted security or fraud processing. Small businesses are not exempt.
- **Enforcement (RCW 19.373.090; RCW 19.86)**: a violation affects the public interest, is not reasonable in relation to the development and preservation of business, and is an unfair or deceptive act or practice in trade or commerce and unfair competition under chapter 19.86 RCW. The Attorney General enforces the Consumer Protection Act, which also permits private actions by persons injured in their business or property. The Act does not create a standalone right for "any Washington resident" to sue; the earlier wording and the unverified treble-damages statement are withdrawn.
- **Code, schema and links**: rewrote the code and D1 schemas around scope and deadlines, the privacy policy, consent for collection and sharing, rights and appeals with the six-month backup limit, signed valid authorizations for sale, and the actual geofence uses; no placeholders remain; converted Related entries to relative Markdown links and expanded official sources.

## Symptom / Use-case

You process Washington consumers' health data and need to know whether your Worker is in scope, which compliance date applies, whether you have consent to collect or share or a signed valid authorization to sell, how to honor the 45-day rights and appeal clocks, and whether a geofence use is prohibited. A review finds the old card citing RCW 70.372, claiming a small-business exemption or a blanket geofence ban, or conflating consent with sale authorization.

## Context

Key RCW chapter 19.373 provisions:

- **Citation and dates**: RCW 19.373 (2023 c 191, ESHB 1155), effective 23 July 2023; geofence restriction in RCW 19.373.080 for any person from 23 July 2023; RCW 19.373.020-.070 from 31 March 2024 for non-small-business regulated entities and 30 June 2024 for small businesses.
- **Small business (RCW 19.373.010(28))**: fewer than 100,000 consumers in the calendar year, or less than 50% gross revenue from consumer health data and fewer than 25,000 consumers; this delays RCW 19.373.020-.070 to 30 June 2024, not an exemption.
- **Consent vs authorization**: consent under RCW 19.373.030 for collection and sharing; a separate, signed valid authorization under RCW 19.373.070 for any sale or offer to sell.
- **Policy (RCW 19.373.020)**: categories collected and purposes, sources, categories shared, third parties and specific affiliates, and how to exercise RCW 19.373.040 rights, with a homepage link.
- **Rights (RCW 19.373.040)**: confirm/access with recipient list and contacts, withdraw consent, delete with notification and a maximum six-month backup delay, free twice annually, 45+45-day response, 45-day appeal response from receipt of the appeal.
- **Geofence (RCW 19.373.080)**: 2,000 feet or less around an entity providing in-person health care services, for three prohibited uses only.
- **Enforcement (RCW 19.373.090)**: Consumer Protection Act, chapter 19.86 RCW; Attorney General and injured-person private actions.

---

## 1. Scope, Small-Business Test and Deadlines

```typescript
// src/washington/scope.ts
export interface Env {
  DB: D1Database;
}

export interface MhmdaScopeInput {
  doesBusinessInWashingtonOrTargetsResidents: boolean;
  isGovernmentOrTribe: boolean;
  providesInPersonHealthCareServices: boolean;
  consumersWhoseHealthDataProcessed: number;
  grossRevenueShareFromHealthData: number;
}

export function isMhmdaRegulatedEntity(input: MhmdaScopeInput): boolean {
  return (
    input.doesBusinessInWashingtonOrTargetsResidents &&
    !input.isGovernmentOrTribe
  );
}

export function isMhmdaSmallBusiness(input: {
  consumersWhoseHealthDataProcessed: number;
  grossRevenueShareFromHealthData: number;
}): boolean {
  if (input.consumersWhoseHealthDataProcessed < 100_000) return true;
  return (
    input.grossRevenueShareFromHealthData < 0.5 &&
    input.consumersWhoseHealthDataProcessed < 25_000
  );
}

export function mhmdaComplianceDates(input: {
  smallBusiness: boolean;
  geofenceUsesInPersonHealthCare: boolean;
}): {
  sections4To9EffectiveDate: string;
  geofenceEffectiveDate: string;
} {
  return {
    sections4To9EffectiveDate: input.smallBusiness
      ? '2024-06-30'
      : '2024-03-31',
    geofenceEffectiveDate: '2023-07-23',
  };
}

export async function recordMhmdaScopeAssessment(
  env: Env,
  input: {
    assessmentId: string;
    smallBusiness: boolean;
    consumersWhoseHealthDataProcessed: number;
    grossRevenueShareFromHealthData: number;
    assessedBy: string;
  }
): Promise<void> {
  const dates = mhmdaComplianceDates({
    smallBusiness: input.smallBusiness,
    geofenceUsesInPersonHealthCare: true,
  });
  await env.DB.prepare(
    `INSERT OR REPLACE INTO mhmda_scope_assessment
       (assessment_id, small_business, consumers_whose_health_data_processed,
        gross_revenue_share_from_health_data, sections_4_to_9_effective_date,
        geofence_effective_date, assessed_by, assessed_at)
     VALUES (?, ?, ?, ?, ?, ?, ?, datetime('now'))`
  ).bind(
    input.assessmentId,
    input.smallBusiness ? 1 : 0,
    input.consumersWhoseHealthDataProcessed,
    input.grossRevenueShareFromHealthData,
    dates.sections4To9EffectiveDate,
    dates.geofenceEffectiveDate,
    input.assessedBy,
  ).run();
}
```

```sql
CREATE TABLE IF NOT EXISTS mhmda_scope_assessment (
  assessment_id TEXT PRIMARY KEY,
  small_business INTEGER NOT NULL CHECK (small_business IN (0, 1)),
  consumers_whose_health_data_processed INTEGER NOT NULL,
  gross_revenue_share_from_health_data REAL NOT NULL,
  sections_4_to_9_effective_date TEXT NOT NULL,
  geofence_effective_date TEXT NOT NULL,
  assessed_by TEXT NOT NULL,
  assessed_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
);
```

The small-business test has two alternative prongs: fewer than 100,000 consumers whose consumer health data is collected, processed, sold or shared during the calendar year, or less than 50% of gross revenue from those activities and fewer than 25,000 consumers. Small businesses still must comply with RCW 19.373.020 through 19.373.070 after 30 June 2024 and with RCW 19.373.080 from 23 July 2023. Check the entity and data exclusions in RCW 19.373.100 before treating any data as outside the Act.

## 2. Consumer Health Data Privacy Policy (RCW 19.373.020)

```typescript
// src/washington/privacy-policy.ts
export interface MhmdaPolicyConfig {
  version: string;
  lastUpdated: string;
  categoriesCollected: string[];
  purposes: string[];
  categoriesOfSources: string[];
  categoriesShared: string[];
  thirdPartyCategories: string[];
  specificAffiliates: string[];
  rightsInstructions: string;
  contactPath: string;
  homepagePolicyUrl: string;
}

export function buildMhmdaPolicy(config: MhmdaPolicyConfig) {
  return {
    policyType: 'Consumer Health Data Privacy Policy',
    statute: 'RCW chapter 19.373',
    version: config.version,
    lastUpdated: config.lastUpdated,
    categoriesCollected: config.categoriesCollected,
    purposes: config.purposes,
    categoriesOfSources: config.categoriesOfSources,
    categoriesShared: config.categoriesShared,
    thirdPartyCategories: config.thirdPartyCategories,
    specificAffiliates: config.specificAffiliates,
    consumerRights: config.rightsInstructions,
    contact: config.contactPath,
    homepagePolicyUrl: config.homepagePolicyUrl,
  };
}

export function serveMhmdaPolicy(config: MhmdaPolicyConfig): Response {
  return Response.json(buildMhmdaPolicy(config), {
    headers: { 'Cache-Control': 'public, max-age=300' },
  });
}

export async function publishMhmdaPolicyVersion(
  env: Env,
  config: MhmdaPolicyConfig,
): Promise<void> {
  await env.DB.prepare(
    `INSERT OR REPLACE INTO mhmda_policy_version
       (version, last_updated, homepage_policy_url, categories_collected_json,
        purposes_json, categories_of_sources_json, categories_shared_json,
        third_party_categories_json, specific_affiliates_json, published_at)
     VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, datetime('now'))`
  ).bind(
    config.version,
    config.lastUpdated,
    config.homepagePolicyUrl,
    JSON.stringify(config.categoriesCollected),
    JSON.stringify(config.purposes),
    JSON.stringify(config.categoriesOfSources),
    JSON.stringify(config.categoriesShared),
    JSON.stringify(config.thirdPartyCategories),
    JSON.stringify(config.specificAffiliates),
  ).run();
}
```

```sql
CREATE TABLE IF NOT EXISTS mhmda_policy_version (
  version TEXT PRIMARY KEY,
  last_updated TEXT NOT NULL,
  homepage_policy_url TEXT NOT NULL,
  categories_collected_json TEXT NOT NULL,
  purposes_json TEXT NOT NULL,
  categories_of_sources_json TEXT NOT NULL,
  categories_shared_json TEXT NOT NULL,
  third_party_categories_json TEXT NOT NULL,
  specific_affiliates_json TEXT NOT NULL,
  published_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
);
```

The policy must disclose the categories collected and the purpose including how they are used, categories of sources, categories shared, categories of third parties and specific affiliates, and how to exercise RCW 19.373.040 rights, with a prominent link on the homepage. Do not collect, use or share additional categories or purposes not disclosed without first disclosing the additional category or purpose and obtaining affirmative consent. The policy must be consistent with processor contracts under RCW 19.373.060.

## 3. Consent for Collection and Sharing (RCW 19.373.030)

```typescript
// src/washington/consent.ts
export type MhmdaConsentScope = 'collect' | 'share';

export interface MhmdaConsentInput {
  consentId: string;
  consumerId: string;
  scope: MhmdaConsentScope;
  categories: string[];
  purpose: string;
  specificUseDescription: string;
  sharedWithCategories: string[];
  withdrawalMethod: string;
  consentText: string;
}

export async function recordMhmdaConsent(
  env: Env,
  input: MhmdaConsentInput,
): Promise<void> {
  if (
    input.scope === 'share' &&
    input.sharedWithCategories.length === 0
  ) {
    throw new Error(
      'Sharing consent must disclose the categories of entities with whom data will be shared.'
    );
  }
  await env.DB.prepare(
    `INSERT INTO mhmda_consent
       (consent_id, consumer_id, scope, categories_json, purpose,
        specific_use_description, shared_with_categories_json,
        withdrawal_method, consent_text, granted_at)
     VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, datetime('now'))`
  ).bind(
    input.consentId,
    input.consumerId,
    input.scope,
    JSON.stringify(input.categories),
    input.purpose,
    input.specificUseDescription,
    JSON.stringify(input.sharedWithCategories),
    input.withdrawalMethod,
    input.consentText,
  ).run();
}

export async function hasMhmdaConsent(
  env: Env,
  consumerId: string,
  scope: MhmdaConsentScope,
  category: string,
): Promise<boolean> {
  const row = await env.DB.prepare(
    `SELECT 1
     FROM mhmda_consent, json_each(mhmda_consent.categories_json)
     WHERE mhmda_consent.consumer_id = ?
       AND mhmda_consent.scope = ?
       AND mhmda_consent.withdrawn_at IS NULL
       AND json_each.value = ?
     LIMIT 1`
  ).bind(consumerId, scope, category).first();
  return row !== null;
}

export async function withdrawMhmdaConsent(
  env: Env,
  consumerId: string,
  scope: MhmdaConsentScope,
): Promise<void> {
  await env.DB.prepare(
    `UPDATE mhmda_consent
     SET withdrawn_at = datetime('now')
     WHERE consumer_id = ? AND scope = ? AND withdrawn_at IS NULL`
  ).bind(consumerId, scope).run();
}
```

```sql
CREATE TABLE IF NOT EXISTS mhmda_consent (
  consent_id TEXT PRIMARY KEY,
  consumer_id TEXT NOT NULL,
  scope TEXT NOT NULL CHECK (scope IN ('collect', 'share')),
  categories_json TEXT NOT NULL,
  purpose TEXT NOT NULL,
  specific_use_description TEXT NOT NULL,
  shared_with_categories_json TEXT NOT NULL,
  withdrawal_method TEXT NOT NULL,
  consent_text TEXT NOT NULL,
  granted_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
  withdrawn_at TEXT
);
```

Collection consent and sharing consent must be separate and distinct. A regulated entity may collect consumer health data only with consent for the specified purpose or to the extent necessary to provide a product or service the consumer requested, and may share only with separate and distinct consent or to the extent necessary to provide the requested product or service. Consent must be a clear affirmative act; broad terms of use, hovering, muting, pausing, closing content and deceptive designs do not qualify. The request must disclose the categories, purposes including specific uses, recipient categories and withdrawal method. Do not discriminate against a consumer for withdrawing consent or exercising rights. Selling is not permitted on consent alone; see section 5 for the signed valid authorization.

## 4. Consumer Rights, Deletion and Appeals (RCW 19.373.040)

```typescript
// src/washington/rights.ts
export const MHMDA_RESPONSE_DAYS = 45;
export const MHMDA_EXTENSION_DAYS = 45;
export const MHMDA_APPEAL_RESPONSE_DAYS = 45;
export const MHMDA_BACKUP_DELETION_MONTHS = 6;

export type MhmdaRight = 'confirm_access' | 'withdraw_consent' | 'delete';

export async function openMhmdaRequest(
  env: Env,
  consumerId: string,
  rightType: MhmdaRight,
): Promise<string> {
  const requestId = crypto.randomUUID();
  await env.DB.prepare(
    `INSERT INTO mhmda_rights_request
       (request_id, consumer_id, right_type, status, received_at, respond_by)
     VALUES (?, ?, ?, 'open', datetime('now'), datetime('now', '+45 days'))`
  ).bind(requestId, consumerId, rightType).run();
  return requestId;
}

export async function authenticateMhmdaDeletionRequest(
  env: Env,
  requestId: string,
): Promise<void> {
  await env.DB.prepare(
    `UPDATE mhmda_rights_request
     SET authenticated_at = datetime('now'),
         backup_delete_by = datetime('now', '+6 months')
     WHERE request_id = ? AND right_type = 'delete'`
  ).bind(requestId).run();
}

export async function extendMhmdaRequest(
  env: Env,
  requestId: string,
): Promise<void> {
  const result = await env.DB.prepare(
    `UPDATE mhmda_rights_request
     SET status = 'extended',
         extended_respond_by = datetime(received_at, '+90 days'),
         extension_notice_sent_at = datetime('now')
     WHERE request_id = ?
       AND status = 'open'
       AND datetime('now') <= respond_by`
  ).bind(requestId).run();
  if ((result.meta?.changes ?? 0) !== 1) {
    throw new Error('Extension notice must be given within the initial 45-day period.');
  }
}

export async function denyMhmdaRequest(
  env: Env,
  requestId: string,
  reason: string,
): Promise<void> {
  await env.DB.prepare(
    `UPDATE mhmda_rights_request
     SET status = 'denied',
         denial_reason = ?,
         appeal_notice_sent_at = datetime('now')
     WHERE request_id = ?
       AND datetime('now') <= respond_by`
  ).bind(reason, requestId).run();
}

export async function fileMhmdaAppeal(
  env: Env,
  requestId: string,
): Promise<{ appealId: string; respondBy: string }> {
  const appealId = crypto.randomUUID();
  const row = await env.DB.prepare(
    `INSERT INTO mhmda_appeal
       (appeal_id, request_id, filed_at, respond_by)
     VALUES (?, ?, datetime('now'), datetime('now', '+45 days'))
     RETURNING respond_by`
  ).bind(appealId, requestId).first<{ respond_by: string }>();
  if (!row) throw new Error('Appeal could not be created');
  return { appealId, respondBy: row.respond_by };
}
```

```sql
CREATE TABLE IF NOT EXISTS mhmda_rights_request (
  request_id TEXT PRIMARY KEY,
  consumer_id TEXT NOT NULL,
  right_type TEXT NOT NULL CHECK (
    right_type IN ('confirm_access', 'withdraw_consent', 'delete')
  ),
  status TEXT NOT NULL DEFAULT 'open' CHECK (
    status IN ('open', 'extended', 'denied', 'completed')
  ),
  received_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
  respond_by TEXT NOT NULL,
  extended_respond_by TEXT,
  extension_notice_sent_at TEXT,
  denial_reason TEXT,
  appeal_notice_sent_at TEXT,
  authenticated_at TEXT,
  backup_delete_by TEXT
);

CREATE TABLE IF NOT EXISTS mhmda_appeal (
  appeal_id TEXT PRIMARY KEY,
  request_id TEXT NOT NULL REFERENCES mhmda_rights_request(request_id),
  filed_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
  respond_by TEXT NOT NULL,
  outcome TEXT,
  responded_at TEXT
);
```

Access must include the list of all third parties and affiliates with whom the entity has shared or sold consumer health data, plus an active email address or online mechanism to contact each. A deletion request must cover all parts of the network and archived or backup systems, notify affiliates, processors, contractors and other third parties to delete, and complete backup deletion no later than six months after authentication. Requests must be accepted by secure and reliable means described in the policy without requiring a new account (an existing account is permitted). Requests are free up to twice annually; manifestly unfounded, excessive or repetitive requests may be charged for or declined with the burden on the entity. The response deadline is 45 days after receipt, extendable once by 45 additional days with notice and reason within the initial 45 days. The appeal response is due within 45 days after receipt of the appeal; the consumer has a reasonable period to appeal; a denial must provide an online mechanism or other method to contact the Attorney General.

## 5. Signed Valid Authorization for Sale (RCW 19.373.070)

```typescript
// src/washington/sale-authorization.ts
export interface MhmdaSaleAuthorizationInput {
  authorizationId: string;
  consumerId: string;
  dataCategories: string[];
  sellerName: string;
  sellerContact: string;
  purchaserName: string;
  purchaserContact: string;
  purposeDescription: string;
  collectionDescription: string;
  purchaserUseDescription: string;
  notConditionedStatement: string;
  revocationStatement: string;
  redisclosureStatement: string;
  consumerSignature: string;
  signedDate: string;
  expiresDate: string;
  copyProvidedAt: string;
  retainedUntil: string;
  isCompoundAuthorization: boolean;
  conditionedOnGoodsOrServices: boolean;
}

export function validateMhmdaSaleAuthorization(
  input: MhmdaSaleAuthorizationInput,
): void {
  const required = [
    input.dataCategories.length > 0,
    input.sellerName,
    input.sellerContact,
    input.purchaserName,
    input.purchaserContact,
    input.purposeDescription,
    input.collectionDescription,
    input.purchaserUseDescription,
    input.notConditionedStatement,
    input.revocationStatement,
    input.redisclosureStatement,
    input.consumerSignature,
    input.signedDate,
    input.expiresDate,
    input.copyProvidedAt,
    input.retainedUntil,
  ];
  if (required.some((value) => !value)) {
    throw new Error('Sale authorization is missing a required RCW 19.373.070 element.');
  }
  if (input.isCompoundAuthorization) {
    throw new Error('A compound authorization is invalid.');
  }
  if (input.conditionedOnGoodsOrServices) {
    throw new Error('Goods or services may not be conditioned on signing a sale authorization.');
  }
  const signed = new Date(input.signedDate).getTime();
  const expires = new Date(input.expiresDate).getTime();
  if (Number.isNaN(signed) || Number.isNaN(expires)) {
    throw new Error('The signature and expiration dates must be valid dates.');
  }
  const expectedExpires = new Date(signed);
  expectedExpires.setUTCFullYear(expectedExpires.getUTCFullYear() + 1);
  if (expires !== expectedExpires.getTime()) {
    throw new Error('The authorization must expire exactly one year from the date the consumer signs it.');
  }
  const lastEffective = Math.max(signed, expires);
  const minimumRetention = new Date(lastEffective);
  minimumRetention.setUTCFullYear(minimumRetention.getUTCFullYear() + 6);
  const retained = new Date(input.retainedUntil).getTime();
  if (Number.isNaN(retained) || retained < minimumRetention.getTime()) {
    throw new Error('The seller and purchaser must retain a copy for six years from signature or last effective date, whichever is later.');
  }
}

export async function recordMhmdaSaleAuthorization(
  env: Env,
  input: MhmdaSaleAuthorizationInput,
): Promise<void> {
  validateMhmdaSaleAuthorization(input);
  await env.DB.prepare(
    `INSERT INTO mhmda_sale_authorization
       (authorization_id, consumer_id, data_categories_json, seller_name,
        seller_contact, purchaser_name, purchaser_contact,
        purpose_description, collection_description, purchaser_use_description,
        not_conditioned_statement, revocation_statement, redisclosure_statement,
        consumer_signature, signed_date, expires_date, copy_provided_at,
        retained_until, is_compound_authorization, conditioned_on_goods_or_services)
     VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)`
  ).bind(
    input.authorizationId,
    input.consumerId,
    JSON.stringify(input.dataCategories),
    input.sellerName,
    input.sellerContact,
    input.purchaserName,
    input.purchaserContact,
    input.purposeDescription,
    input.collectionDescription,
    input.purchaserUseDescription,
    input.notConditionedStatement,
    input.revocationStatement,
    input.redisclosureStatement,
    input.consumerSignature,
    input.signedDate,
    input.expiresDate,
    input.copyProvidedAt,
    input.retainedUntil,
    input.isCompoundAuthorization ? 1 : 0,
    input.conditionedOnGoodsOrServices ? 1 : 0,
  ).run();
}
```

```sql
CREATE TABLE IF NOT EXISTS mhmda_sale_authorization (
  authorization_id TEXT PRIMARY KEY,
  consumer_id TEXT NOT NULL,
  data_categories_json TEXT NOT NULL,
  seller_name TEXT NOT NULL,
  seller_contact TEXT NOT NULL,
  purchaser_name TEXT NOT NULL,
  purchaser_contact TEXT NOT NULL,
  purpose_description TEXT NOT NULL,
  collection_description TEXT NOT NULL,
  purchaser_use_description TEXT NOT NULL,
  not_conditioned_statement TEXT NOT NULL,
  revocation_statement TEXT NOT NULL,
  redisclosure_statement TEXT NOT NULL,
  consumer_signature TEXT NOT NULL,
  signed_date TEXT NOT NULL,
  expires_date TEXT NOT NULL,
  copy_provided_at TEXT NOT NULL,
  retained_until TEXT NOT NULL,
  is_compound_authorization INTEGER NOT NULL CHECK (
    is_compound_authorization IN (0, 1)
  ),
  conditioned_on_goods_or_services INTEGER NOT NULL CHECK (
    conditioned_on_goods_or_services IN (0, 1)
  ),
  revoked_at TEXT,
  check (
    is_compound_authorization = 0
    and conditioned_on_goods_or_services = 0
  )
);
```

A sale or offer to sell consumer health data requires a prior signed valid authorization separate and distinct from any consent to collect or share, and the sale must be consistent with what the authorization covers. The authorization expires one year from when the consumer signs it, must be given to the consumer in copy, and must be retained by the seller and purchaser for six years from the signature date or last effective date, whichever is later. An authorization is invalid if expired, missing required information, revoked, combined into a compound authorization with other documents, or conditioned on goods or services.

## 6. Geofence Uses (RCW 19.373.080)

```typescript
// src/washington/geofence.ts
export type MhmdaGeofencePurpose =
  | 'identify_or_track_health_care_seekers'
  | 'collect_consumer_health_data'
  | 'send_health_related_notification_message_or_advertisement'
  | 'unrelated_operational_purpose';

export function mhmdaGeofenceAllowed(input: {
  radiusFeet: number;
  targetProvidesInPersonHealthCareServices: boolean;
  purpose: MhmdaGeofencePurpose;
}): boolean {
  const isGeofence = input.radiusFeet <= 2000;
  if (!isGeofence || !input.targetProvidesInPersonHealthCareServices) {
    return true;
  }
  return input.purpose === 'unrelated_operational_purpose';
}

export async function recordMhmdaGeofenceReview(
  env: Env,
  input: {
    reviewId: string;
    targetName: string;
    radiusFeet: number;
    targetProvidesInPersonHealthCareServices: boolean;
    purpose: MhmdaGeofencePurpose;
  }
): Promise<{ allowed: boolean; reason: string | null }> {
  const allowed = mhmdaGeofenceAllowed(input);
  const reason = allowed
    ? null
    : 'Geofence use is prohibited by RCW 19.373.080.';
  await env.DB.prepare(
    `INSERT INTO mhmda_geofence_review
       (review_id, target_name, radius_feet,
        target_provides_in_person_health_care, purpose, allowed,
        reason, reviewed_at)
     VALUES (?, ?, ?, ?, ?, ?, ?, datetime('now'))`
  ).bind(
    input.reviewId,
    input.targetName,
    input.radiusFeet,
    input.targetProvidesInPersonHealthCareServices ? 1 : 0,
    input.purpose,
    allowed ? 1 : 0,
    reason,
  ).run();
  return { allowed, reason };
}
```

```sql
CREATE TABLE IF NOT EXISTS mhmda_geofence_review (
  review_id TEXT PRIMARY KEY,
  target_name TEXT NOT NULL,
  radius_feet REAL NOT NULL CHECK (radius_feet > 0),
  target_provides_in_person_health_care INTEGER NOT NULL CHECK (
    target_provides_in_person_health_care IN (0, 1)
  ),
  purpose TEXT NOT NULL CHECK (
    purpose IN (
      'identify_or_track_health_care_seekers',
      'collect_consumer_health_data',
      'send_health_related_notification_message_or_advertisement',
      'unrelated_operational_purpose'
    )
  ),
  allowed INTEGER NOT NULL CHECK (allowed IN (0, 1)),
  reason TEXT,
  reviewed_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
);
```

The prohibition applies to any person implementing a geofence of 2,000 feet or less around an entity that provides in-person health care services, when used for one of the three specified purposes. It is not a blanket ban on all geofences around healthcare facilities and the statute does not contain a list of facility tags. Any tool that implements such a geofence for one of those purposes is covered, including conversion or remarketing code that uses the geofence to target health-related messages.

## 7. Security, Processors, Exemptions and Enforcement

```sql
CREATE TABLE IF NOT EXISTS mhmda_processor_contract (
  contract_id TEXT PRIMARY KEY,
  processor_name TEXT NOT NULL,
  binding_instructions INTEGER NOT NULL CHECK (binding_instructions IN (0, 1)),
  limits_processor_actions INTEGER NOT NULL CHECK (limits_processor_actions IN (0, 1)),
  assists_with_rights INTEGER NOT NULL CHECK (assists_with_rights IN (0, 1)),
  security_measures_set INTEGER NOT NULL CHECK (security_measures_set IN (0, 1)),
  consistent_with_policy INTEGER NOT NULL CHECK (consistent_with_policy IN (0, 1)),
  signed_at TEXT NOT NULL
);
```

RCW 19.373.050 requires reasonable administrative, technical and physical practices satisfying a reasonable industry standard of care appropriate to the volume and nature of consumer health data, and restricts access to those who need it for the purposes or requested product or service. RCW 19.373.060 requires a binding contract limiting the processor's actions to the controller's instructions, requiring assistance with consumer rights and security, and treating a processor acting outside the instructions as a regulated entity for that data. RCW 19.373.100 exempts listed HIPAA, health care information, 42 C.F.R. Part 2, research, health care quality, patient safety, deidentified health, public health, financial, FCRA, FERPA, health benefit exchange and insurance data and permitted security or fraud processing. Small businesses remain subject to the Act.

RCW 19.373.090 provides that a violation affects the public interest, is not reasonable in relation to the development and preservation of business, and is an unfair or deceptive act or practice in trade or commerce and unfair competition under chapter 19.86 RCW. The Attorney General may enforce the Consumer Protection Act, and chapter 19.86 RCW permits private actions by persons injured in their business or property; the Act does not create a standalone right for any Washington resident to sue.

## Anti-patterns

- **Citing RCW 70.372 or SB 1155** — the chapter is RCW 19.373 and the bill is ESHB 1155 (2023 c 191), effective 23 July 2023.
- **Treating small businesses as exempt** — the small-business definition delays RCW 19.373.020-.070 to 30 June 2024 for qualifying entities; it does not exempt them, and RCW 19.373.080 applies to all persons.
- **Using collection or sharing consent to sell health data** — RCW 19.373.070 requires a separate signed valid authorization with nine required elements, a one-year term from signing, a copy to the consumer and six-year retention.
- **Hardcoding that health data is never sold or shared** — the policy must disclose actual categories shared and the categories of third parties and specific affiliates; additional categories or purposes require new disclosure and affirmative consent.
- **Claiming a blanket geofence ban or citing a facility-tag list** — RCW 19.373.080 prohibits three specified uses around entities providing in-person health care services; there is no statutory tag list.
- **Saying any Washington resident can sue** — enforcement is through chapter 19.86 RCW, which permits Attorney General enforcement and private actions by injured persons.
- **Omitting the policy sources or homepage link** — RCW 19.373.020 requires categories of sources, third parties, specific affiliates and a prominent homepage link.
- **Using a general terms-of-service checkbox for collection or sharing consent** — consent must be a clear affirmative act, freely given, specific, informed, opt-in, voluntary and unambiguous.

## Gotchas

- **Two compliance schedules** — 31 March 2024 for non-small-business regulated entities and 30 June 2024 for small businesses for RCW 19.373.020-.070; RCW 19.373.080 from 23 July 2023 for any person.
- **Small-business test has two alternative prongs** — fewer than 100,000 consumers, or less than 50% gross revenue from consumer health data and fewer than 25,000 consumers.
- **Geofence size is 2,000 feet or less** — that is distinct from the 1,750-foot precise-location threshold used in the definitions.
- **Backup deletion has a six-month ceiling** — measured from authentication of the deletion request, not from receipt; deletion must cover archived and backup systems and trigger notices to affiliates, processors, contractors and other third parties.
- **Appeal response is 45 days from receipt of the appeal** — consumer appeal time is a reasonable period, and a denial must give an email or online method to contact the Attorney General.
- **Sale authorization is separate from consent** — a compound authorization or one conditioned on goods or services is invalid.
- **Policy versioning** — keep the published policy version consistent with actual categories and purposes; processor contracts must be consistent with the policy.
- **Private right is through the CPA** — do not describe it as a standalone cause of action for any Washington resident.

## Verification

```sql
-- Small-business and compliance date assessments
SELECT assessment_id, small_business, sections_4_to_9_effective_date,
       geofence_effective_date, assessed_at
FROM mhmda_scope_assessment
ORDER BY assessed_at DESC
LIMIT 5;

-- Published consumer health data privacy policy versions
SELECT version, last_updated, homepage_policy_url, published_at
FROM mhmda_policy_version
ORDER BY published_at DESC
LIMIT 5;

-- Active collection and sharing consents by scope
SELECT scope, COUNT(*) AS active_consents
FROM mhmda_consent
WHERE withdrawn_at IS NULL
GROUP BY scope;

-- Open rights requests past the 45-day or extended deadline
SELECT request_id, consumer_id, right_type,
       COALESCE(extended_respond_by, respond_by) AS effective_due
FROM mhmda_rights_request
WHERE status IN ('open', 'extended')
  AND COALESCE(extended_respond_by, respond_by) < datetime('now');

-- Deletion requests whose six-month backup window has expired
SELECT request_id, consumer_id, authenticated_at, backup_delete_by
FROM mhmda_rights_request
WHERE right_type = 'delete'
  AND authenticated_at IS NOT NULL
  AND backup_delete_by < datetime('now');

-- Appeals approaching the 45-day response deadline
SELECT appeal_id, request_id, respond_by
FROM mhmda_appeal
WHERE responded_at IS NULL
  AND respond_by < datetime('now', '+7 days');

-- Invalid or non-compliant sale authorizations
SELECT authorization_id, consumer_id, expires_date, retained_until
FROM mhmda_sale_authorization
WHERE is_compound_authorization = 1
   OR conditioned_on_goods_or_services = 1
   OR revoked_at IS NOT NULL
   OR expires_date < date('now');

-- Prohibited geofence uses
SELECT review_id, target_name, radius_feet, purpose, reason, reviewed_at
FROM mhmda_geofence_review
WHERE allowed = 0
ORDER BY reviewed_at DESC
LIMIT 20;

-- Processor contracts missing required terms
SELECT contract_id, processor_name
FROM mhmda_processor_contract
WHERE binding_instructions = 0
   OR limits_processor_actions = 0
   OR assists_with_rights = 0
   OR security_measures_set = 0
   OR consistent_with_policy = 0;
```

## Related

- [HIPAA Technical Safeguards — Web API](hipaa-technical-safeguards-web-api.md)
- [CCPA/CPRA Consumer Rights Operations](ccpa-cpra-consumer-rights-operations.md)
- [GDPR Right to Erasure — D1 and R2 Pipeline](gdpr-right-to-erasure-d1-r2-pipeline.md)
- [Location Data Privacy — Workers](location-data-privacy-workers.md)
- [Data Retention — Automated Deletion Workers](data-retention-automated-deletion-workers.md)
- [Age-Appropriate Design Codes — Children's Privacy](age-appropriate-design-codes-children-privacy.md)

## Sources

- Washington RCW chapter 19.373 — My Health My Data Act (official chapter text): https://app.leg.wa.gov/rcw/default.aspx?cite=19.373&full=true
- Washington 2023 c 191 (ESHB 1155) session law: https://lawfilesext.leg.wa.gov/biennium/2023-24/Htm/Bills/Session%20Laws/House/1155-S.SL.htm
- Washington Legislature bill summary — HB 1155 (2023): https://app.leg.wa.gov/billsummary/?billnumber=1155&year=2023
- Washington Attorney General — Protecting Washingtonians' personal health data and privacy: https://www.atg.wa.gov/protecting-washingtonians-personal-health-data-and-privacy
- Washington RCW chapter 19.86 — Consumer Protection Act: https://app.leg.wa.gov/rcw/default.aspx?cite=19.86&full=true
- Cloudflare D1 documentation: https://developers.cloudflare.com/d1/
- Cloudflare Workers documentation: https://developers.cloudflare.com/workers/
