# Nevada SB 220 / SB 260 Consumer Privacy — Cloudflare Workers + D1

Date: 2026-08-23 / Author: example.com / Status: production

## Status correction

Corrected on 2026-12-25 against the Nevada Revised Statutes chapter 603A (revision 4/15/2026, 2025 statutes), SB 220 (2019), SB 260 (2021, chapter 292, effective 1 October 2021), SB 370 (2023, chapter 525, effective 31 March 2024) and the Nevada Attorney General's Senate Bill 220 page.

Earlier revisions said SB 260 expanded "sale" to include non-monetary consideration and introduced a consumer request portal requirement; listed date of birth, financial account numbers, medical information, and passport numbers as covered information; said operators must designate an email address or web form and that an email address is legally required; said an extension requires written notice; said covered information may never be sold for children under 13; said Nevada has no sensitive-data category or cure period; suppressed sale only after an opt-out reached `completed`; and cited NRS 603A.340 as the opt-out-completion audit reference. Corrected positions:

- **SB 220 and SB 260**: SB 220 (2019) took effect 1 October 2019 and created the online opt-out-of-sale regime for operators. SB 260 (2021, chapter 292, approved 2 June 2021, effective 1 October 2021) added data-broker definitions and duties and first-failure remedies. It did not expand "sale" beyond monetary consideration, and it did not create a portal requirement beyond the designated request address in NRS 603A.325.
- **Scope (§§ 603A.300 to .360)**: the online privacy provisions regulate an operator (a person who owns or operates a website or online service for commercial purposes, collects and maintains covered information from Nevada consumers, and purposefully directs activity at Nevada or otherwise has a nexus) and a data broker (a person whose primary business is purchasing covered information about consumers with whom the person has no direct relationship and who reside in Nevada from operators or other data brokers and making sales of that information). Section 603A.320 defines covered information as first and last name; home or other street address, including street and city or town; email address; telephone number; Social Security number; an identifier allowing physical or online contact; and other information collected through the site or service and maintained with an identifier in personally identifiable form. The earlier date-of-birth, financial-account, medical, and passport list is withdrawn.
- **Designated request address (§ 603A.325)**: the operator or data broker must establish an electronic mail address, a toll-free telephone number, or an internet website through which consumers may submit requests. It is not an email-only requirement, and a website mechanism is permitted.
- **Sale (§ 603A.333)**: the exchange of covered information for monetary consideration by an operator or data broker to another person. Exclusions include a processor, information necessary to provide a product or service the consumer requested, information transferred consistently with the consumer's reasonable expectations, an affiliate (as defined in NRS 686A.620), and information transferred as part of a merger, acquisition, or bankruptcy asset sale. Non-monetary barter is not a "sale" under this definition.
- **Exclusions (§ 603A.338)**: consumer reporting agencies and FCRA data, fraud-prevention activity, publicly available information, DPPA data, consumer health data subject to NRS 603A.400 to .550, and financial institutions, affiliates, and data subject to GLBA. Section 603A.340(2) separately exempts an in-state operator deriving revenue primarily from a non-internet source with fewer than 20,000 unique visitors per year.
- **Privacy notice (§ 603A.340)**: the notice must state the categories of covered information collected, the categories of third parties with whom it is shared, the process for reviewing and requesting a change, the process for notice of material changes, whether a third party may collect covered information about a consumer's online activity over time and across websites, and the effective date of the notice.
- **Verified opt-out (§§ 603A.337, .345, .346)**: a consumer may submit a verified request at any time through the designated request address directing an operator not to sell covered information collected or to be collected, or a data broker not to sell covered information purchased or to be purchased. A verified request is one whose authenticity and identity the operator or data broker can reasonably verify using commercially reasonable means. The entity must not sell the covered information and must respond within 60 days after receipt of the verified request; it may extend the response period by not more than 30 days if reasonably necessary and must notify the consumer of the extension. The statute requires notice of the extension, not written notice.
- **First-failure remedy (§§ 603A.347 to .349)**: a data broker's first failure to comply with § 603A.346, an operator's first failure to post the § 603A.340 notice, and an operator's first failure to comply with a verified request under § 603A.345 may be remedied within 30 days after the entity is informed. If the entity cures within 30 days, there is no violation for purposes of § 603A.360.
- **Unlawful acts and enforcement (§§ 603A.350, .360)**: a knowing failure to remedy a notice violation within 30 days when the first failure, a knowing failure after a prior failure, or a knowing material misrepresentation or omission in the notice is unlawful. The Attorney General enforces §§ 603A.300 to .360; a court may issue an injunction and impose a civil penalty up to $5,000 per violation (operator violations of § 603A.340 or .345; data broker violations of § 603A.346). There is no private right of action against an operator, and the remedies are not exclusive. The earlier claim that covered information of children under 13 may never be sold is withdrawn; no such prohibition appears in SB 220, SB 260, or NRS 603A.300 to .360.
- **Consumer health data regime (SB 370, NRS 603A.400 to .550)**: separate from the SB 220 opt-out regime, SB 370 (2023, chapter 525, approved 15 June 2023, effective 31 March 2024) regulates "consumer health data" — personally identifiable information linked or reasonably capable of being linked to a consumer and used to identify past, present, or future physical or mental health status. The definition includes health conditions, status, disease, or diagnosis; interventions, surgeries, medication, bodily functions, vital signs, symptoms, reproductive or sexual health care, and gender-affirming care; related biometric and genetic data; precise geolocation used to indicate an attempt to receive health care; and derived, inferred, or extrapolated data. It excludes video game access or gameplay and shopping habits not used to identify health status.
- **Health-data entities and scope (§§ 603A.425, .465, .490)**: a regulated entity conducts business in Nevada or produces or provides products or services targeted to Nevada consumers and, alone or with others, determines the purpose and means of processing, sharing, or selling consumer health data; there is no size threshold. A consumer is a natural person who requested a product or service from the regulated entity and resides in Nevada, or whose consumer health data was collected in Nevada; employment-context and government-agent data are excluded. Section 603A.490 excludes HIPAA entities, GLBA financial institutions and data, 42 C.F.R. Part 2 patient identifying information, patient safety work product, 45 C.F.R. Part 46 research, public health data, Part C of Title XI, FCRA, FERPA, Health Care Quality Improvement Act data, collection or sharing expressly authorised by law, government and tribal entities, restricted gaming licensees and affiliates, law enforcement, and deidentified data under 45 C.F.R. 164.514. A successor in a merger or acquisition assumes the obligations.
- **Health-data privacy policy (§ 603A.495)**: a regulated entity must post a privacy policy with eleven required items: categories collected and used, sources, categories shared, third parties and affiliates shared with, purposes, manner processed, the § 603A.505 request procedure, the review and change process, the material-change notice process, whether a third party may collect data over time, and the effective date. The policy must be conspicuously hyperlinked on the main website or otherwise provided. It may not collect, use, or share categories of data, third parties, or purposes outside the policy without additional disclosure and affirmative voluntary consent, and processor contracts must be consistent with the policy.
- **Health-data collection, sharing, and consent (§ 603A.500)**: a regulated entity may not collect consumer health data except with affirmative voluntary consent or to the extent necessary to provide a product or service the consumer requested, and may not share it except with separate and distinct affirmative voluntary consent, as necessary to provide the requested product or service, or as required by law. Consent must precede collection or sharing, and the request must clearly and conspicuously disclose the categories collected, the purpose including how the data will be used, the categories of recipients if shared, and how to withdraw consent and request cessation under § 603A.505.
- **Health-data requests, timing, and deletion (§§ 603A.505, .510, .515, .520)**: a consumer may confirm collection, sharing, or sale; list all third parties with whom the data was shared or sold; request cessation of collection, sharing, or sale; and request deletion, through a secure and reliable method considering safe communication and authentication. The regulated entity must respond without undue delay and no later than 45 days after authenticating the request, extendable once by up to 45 additional days where reasonably necessary based on complexity or number, with notice and reasons within the initial 45 days after authentication. If authentication fails after commercially reasonable efforts, the entity need not comply and may request additional information. Requests are free at least twice each year and for additional requests that are not manifestly unfounded, excessive, or repetitive; a reasonable fee may be charged for manifestly unfounded, excessive, or repetitive requests, with the burden on the entity by a preponderance of the evidence. A deletion request must be executed within 30 days after authentication, with notice to each affiliate, processor, contractor, or third party that received the data, each of which must delete within 30 days; backup or archived systems may delay deletion for up to two years after authentication as necessary to restore the backup. Appeals must be conspicuously available on the website, similar to the request process, and answered in writing within 45 days with the action or decision, reasons, and, if denied, Attorney General contact information.
- **Health-data access, security, processors, and sale (§§ 603A.525, .530, .535)**: employees and processors may access consumer health data only where reasonably necessary to further the consented purpose or provide the requested product or service; the entity must maintain administrative, technical, and physical security policies satisfying the industry standard of care, complying with NRS 603A.010 to .290 where applicable and reasonable for the volume and nature of the data. Processors may process only under a contract with processing instructions and specific authorised actions, must assist the regulated entity as practicable, and a processor acting outside or inconsistently with the contract is not guilty of a deceptive trade practice solely for that violation but is deemed a regulated entity for its actions and omissions. A person may not sell or offer to sell consumer health data without a written authorization, or outside or inconsistently with its scope, and may not condition goods or services on the authorization. The authorization must be in plain language, give the seller's and purchaser's names and contact information, describe the specific data and the purpose including how it was gathered and how the purchaser intends to use it, state that goods or services are not conditioned on it, state that it is revocable at any time with the means to revoke, state that data may be disclosed to additional persons and no longer protected, include an expiration date, and be signed by the consumer. The seller must establish a revocation method; the authorization expires one year after it is given; the seller must give a copy to the consumer and purchaser; and both must retain a copy for at least six years after expiration.
- **Health-data geofence and enforcement (§§ 603A.540, .545, .550)**: a person may not implement a geofence within 1,750 feet of a medical facility, a facility for a dependent, or any other person or entity providing in-person health care services or products for the purpose of identifying or tracking consumers seeking in-person care, collecting consumer health data, or sending notifications, messages, or advertisements related to consumer health data or health care services or products. A geofence is technology using GPS, cell towers, cellular data, radio frequency identification, wireless internet, or other location detection to establish a virtual boundary with a radius of 1,750 feet or less. The regime includes nondiscrimination rules (§ 603A.545) and is enforced through the deceptive trade practices provisions in NRS 598.0903 to .0999 with no private right of action; other law is unaffected.

## Symptom / Use-case

Your service collects personal information from Nevada residents. Nevada has two separate privacy regimes in NRS chapter 603A: the SB 220 / SB 260 opt-out-of-sale regime for operators and data brokers (NRS 603A.300 to .360), and the SB 370 consumer health data regime (NRS 603A.400 to .550), effective 31 March 2024. A privacy review asks whether the Workers / D1 stack correctly verifies and suppresses opt-out requests within 60 days, handles first-failure remedies and Attorney General enforcement, and separately gates consumer health data, geofences, and health-data sales.

## Context

**SB 220 / SB 260 online opt-out regime (NRS 603A.300 to .360)**

- **Covered information (§ 603A.320)**: name, home or other street address including street and city or town, email, telephone, Social Security number, contact-enabling identifier, and other information collected through a website or online service and maintained in personally identifiable form.
- **Designated request address (§ 603A.325)**: an email address, a toll-free telephone number, or an internet website.
- **Sale (§ 603A.333)**: exchange for **monetary consideration only**; processor, requested-service, reasonable-expectations, affiliate, and merger/acquisition/bankruptcy exclusions.
- **Verified opt-out (§§ 603A.337, .345, .346)**: operator or data broker must stop selling covered information and respond within **60 days**; one extension of no more than **30 days** with notice to the consumer.
- **First-failure remedy (§§ 603A.347 to .349)**: 30 days after being informed to cure a first failure; cure removes liability under § 603A.360.
- **Unlawful acts and penalties (§§ 603A.350, .360)**: knowing failure to remedy, repeat failure, or knowing material misrepresentation in the notice; Attorney General enforcement with injunction and civil penalty up to **$5,000 per violation**; no private right against an operator.

**SB 370 consumer health data regime (NRS 603A.400 to .550)**

- **Consumer health data (§ 603A.430)**: data linked or reasonably linkable to an identified consumer and used to identify past, present, or future health status, including reproductive and gender-affirming care, related biometric and genetic data, health-purpose precise geolocation, and derived or inferred data.
- **Regulated entity (§§ 603A.465, .490)**: determines purposes and means of processing consumer health data in the Nevada market, with no size threshold and limited exclusions.
- **Consent (§ 603A.500)**: affirmative voluntary consent before collection, or necessity for a requested product or service; separate and distinct consent before sharing, or necessity, or legal requirement.
- **Requests and timing (§§ 603A.505, .510, .515, .520)**: respond within **45 days** after authentication, extendable by **45 additional days**; deletion executed within **30 days** after authentication and propagated to recipients within 30 days; backup deletion may be delayed up to **2 years**; appeal response within **45 days**.
- **Sale authorization (§ 603A.535)**: written, signed, plain-language authorization, expires after **1 year**, revocation at any time, copies retained **6 years** after expiration.
- **Geofence (§ 603A.540)**: prohibited within **1,750 feet** of medical facilities, facilities for dependents, and in-person health care providers for covered purposes.
- **Enforcement (§ 603A.550)**: deceptive trade practice under NRS 598.0903 to .0999; no private right.

---

## 1. Opt-Out Intake Supporting All Three Request Channels

The designated request address may be email, toll-free telephone, or website. Verify identity and authenticity using commercially reasonable means, start the response clock on receipt, and suppress sale as soon as the request is verified rather than waiting for a `completed` status.

```typescript
// workers/nevada-optout.ts
export interface Env {
  DB: D1Database;
}

export type NevadaChannel = 'email' | 'toll_free' | 'website';

interface NevadaOptOutIntake {
  requestId: string;
  channel: NevadaChannel;
  subjectKey: string;        // normalized consumer identifier
  entityType: 'operator' | 'data_broker';
  receivedAt: string;
}

export async function receiveNevadaOptOut(
  env: Env,
  input: NevadaOptOutIntake
): Promise<{ respondBy: string }> {
  const respondBy = new Date(
    new Date(input.receivedAt).getTime() + 60 * 86_400_000
  ).toISOString();

  await env.DB.prepare(
    `INSERT INTO nevada_optouts
       (request_id, channel, subject_key, entity_type, received_at,
        respond_by, status)
     VALUES (?, ?, ?, ?, ?, ?, 'received')`
  ).bind(
    input.requestId,
    input.channel,
    input.subjectKey,
    input.entityType,
    input.receivedAt,
    respondBy
  ).run();

  return { respondBy };
}

export async function verifyNevadaOptOut(
  env: Env,
  requestId: string
): Promise<void> {
  await env.DB.prepare(
    `UPDATE nevada_optouts
     SET status = 'verified', verified_at = CURRENT_TIMESTAMP
     WHERE request_id = ? AND status = 'received'`
  ).bind(requestId).run();
}

export async function extendNevadaOptOut(
  env: Env,
  requestId: string,
  reason: string
): Promise<{ extendedRespondBy: string }> {
  const extendedRespondBy = new Date(Date.now() + 30 * 86_400_000).toISOString();
  await env.DB.prepare(
    `UPDATE nevada_optouts
     SET extended_respond_by = ?, extension_reason = ?,
         extension_notice_sent_at = CURRENT_TIMESTAMP
     WHERE request_id = ?
       AND extended_respond_by IS NULL
       AND status IN ('received', 'verified')`
  ).bind(extendedRespondBy, reason, requestId).run();

  return { extendedRespondBy };
}
```

```sql
CREATE TABLE IF NOT EXISTS nevada_optouts (
  request_id            TEXT PRIMARY KEY,
  channel               TEXT NOT NULL CHECK (channel IN ('email', 'toll_free', 'website')),
  subject_key           TEXT NOT NULL,
  entity_type           TEXT NOT NULL CHECK (entity_type IN ('operator', 'data_broker')),
  status                TEXT NOT NULL DEFAULT 'received' CHECK (
    status IN ('received', 'verified', 'suppressed', 'rejected')
  ),
  received_at           TEXT NOT NULL,
  respond_by            TEXT NOT NULL,
  verified_at           TEXT,
  extension_notice_sent_at TEXT,
  extension_reason      TEXT,
  extended_respond_by   TEXT,
  suppressed_at         TEXT
);
```

The extension is limited to 30 additional days and requires that the entity notify the consumer; do not treat a written-notice requirement as part of § 603A.345 or § 603A.346.

## 2. Sale Guard and Suppression

```typescript
// workers/nevada-sale-guard.ts
export interface NevadaSaleCheck {
  entityIsOperatorOrDataBroker: boolean;
  exchangeForMonetaryConsideration: boolean;
  coveredInformation: boolean;
  processorTransfer: boolean;
  necessaryForRequestedService: boolean;
  consistentWithReasonableExpectations: boolean;
  affiliateTransfer: boolean;
  mergerAcquisitionOrBankruptcyTransfer: boolean;
}

export function isNevadaSale(input: NevadaSaleCheck): boolean {
  if (!input.entityIsOperatorOrDataBroker || !input.coveredInformation) return false;
  if (!input.exchangeForMonetaryConsideration) return false; // non-monetary barter excluded
  if (
    input.processorTransfer ||
    input.necessaryForRequestedService ||
    input.consistentWithReasonableExpectations ||
    input.affiliateTransfer ||
    input.mergerAcquisitionOrBankruptcyTransfer
  ) {
    return false;
  }
  return true;
}

export async function isNevadaSaleSuppressed(
  subjectKey: string,
  db: D1Database
): Promise<boolean> {
  // A verified request directs the entity not to sell immediately;
  // do not wait for a separate "completed" state.
  const row = await db.prepare(
    `SELECT 1 FROM nevada_optouts
     WHERE subject_key = ?
       AND verified_at IS NOT NULL
       AND status IN ('verified', 'suppressed')
     LIMIT 1`
  ).bind(subjectKey).first<{ 1: number }>();
  return row !== null;
}
```

When suppressing a sale, log the exact statutory basis for the entity type: `NRS 603A.345` for an operator and `NRS 603A.346` for a data broker. NRS 603A.340 is the privacy-notice provision, not the opt-out-completion reference. Also check whether the transaction is a sale at all: if consideration is non-monetary, NRS 603A.333 does not treat it as a sale even though CCPA might.

## 3. First-Failure Remedy and Enforcement Records

Sections 603A.347 to .349 give a 30-day cure window after the entity is informed of a first failure. A second knowing failure, or a knowing failure to remedy a notice violation within 30 days, is unlawful under § 603A.350. The Attorney General enforces with a civil penalty up to $5,000 per violation under § 603A.360.

```sql
CREATE TABLE IF NOT EXISTS nevada_remediation (
  remediation_id TEXT PRIMARY KEY,
  subject_key    TEXT NOT NULL,
  violation_type TEXT NOT NULL CHECK (
    violation_type IN ('operator_notice', 'operator_verified_request', 'data_broker_verified_request')
  ),
  informed_at    TEXT NOT NULL,
  remedy_by      TEXT NOT NULL, -- informed_at + 30 days
  remedied_at    TEXT,
  prior_failure  INTEGER NOT NULL DEFAULT 0,
  knowing        INTEGER NOT NULL DEFAULT 0,
  notes          TEXT
);
```

```typescript
// workers/nevada-remediation.ts
export function nevadaRemedyBy(informedAt: string): string {
  return new Date(new Date(informedAt).getTime() + 30 * 86_400_000).toISOString();
}

export function isNevadaRemedyEffective(input: {
  firstFailure: boolean;
  informedAt: string;
  remediedAt: string | null;
  knownViolation: boolean;
}): boolean {
  if (!input.firstFailure || !input.remediedAt || !input.knownViolation) return false;
  const informed = new Date(input.informedAt).getTime();
  const remedied = new Date(input.remediedAt).getTime();
  return remedied - informed <= 30 * 86_400_000;
}
```

The first-failure remedy is statutory, not a general grace period: a knowing failure after a prior failure is unlawful even if the later failure is cured. Preserve dates, notices, and evidence in the remediation table.

## 4. Consumer Health Data (SB 370) Gate

Apply the consumer health data regime separately from the opt-out regime. It has its own definitions, consent rules, request deadlines, sale authorization, and geofence prohibition.

```typescript
// workers/nevada-health.ts
export interface NevadaHealthUse {
  affirmativeVoluntaryConsent: boolean;
  necessaryForRequestedProductOrService: boolean;
  separateAndDistinctConsentToShare: boolean;
  legallyRequiredSharing: boolean;
  lawfulPurposeOnly: boolean;
}

export function mayCollectNevadaHealthData(input: NevadaHealthUse): boolean {
  if (!input.lawfulPurposeOnly) return false;
  return input.affirmativeVoluntaryConsent || input.necessaryForRequestedProductOrService;
}

export function mayShareNevadaHealthData(input: NevadaHealthUse): boolean {
  if (!input.lawfulPurposeOnly) return false;
  return (
    input.separateAndDistinctConsentToShare ||
    input.necessaryForRequestedProductOrService ||
    input.legallyRequiredSharing
  );
}

export const NEVADA_HEALTH_GEOFENCE_RADIUS_FEET = 1_750;

export function isProhibitedNevadaHealthGeofence(input: {
  radiusFeet: number;
  facilityType: 'medical_facility' | 'facility_for_dependent' | 'in_person_health_care_provider';
  purpose: 'identify_or_track' | 'collect_health_data' | 'send_notification_or_ad';
}): boolean {
  return input.radiusFeet <= NEVADA_HEALTH_GEOFENCE_RADIUS_FEET;
}
```

```sql
CREATE TABLE IF NOT EXISTS nevada_health_consent (
  consent_id    TEXT PRIMARY KEY,
  consumer_id   TEXT NOT NULL,
  scope         TEXT NOT NULL CHECK (scope IN ('collect', 'share')),
  categories    TEXT NOT NULL,
  purpose       TEXT NOT NULL,
  recipients    TEXT,
  granted_at    TEXT NOT NULL,
  revoked_at    TEXT,
  withdrawal_method TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS nevada_health_sale_authorization (
  authorization_id TEXT PRIMARY KEY,
  consumer_id      TEXT NOT NULL,
  seller_name      TEXT NOT NULL,
  seller_contact   TEXT NOT NULL,
  data_categories  TEXT NOT NULL,
  purchaser_name   TEXT NOT NULL,
  purchaser_contact TEXT NOT NULL,
  purpose          TEXT NOT NULL,
  expiration_date  TEXT NOT NULL,
  signed_at        TEXT NOT NULL,
  revoked_at       TEXT,
  consumer_copy_sent_at   TEXT,
  purchaser_copy_sent_at  TEXT,
  retain_until     TEXT NOT NULL -- expiration_date + 6 years
);
```

The privacy policy must include all eleven items in § 603A.495 before the entity collects or uses a new category, third party, or purpose. A request response is due 45 days after authentication, extendable once by 45 additional days with notice and reasons within the initial 45 days after authentication. Deletion must be executed within 30 days after authentication and propagated to recipients, each of which must delete within 30 days; backups may be delayed up to two years only as necessary to restore them. Sale authorizations expire one year after signing, are revocable at any time, and the seller and purchaser must each keep a copy for at least six years after expiration.

## 5. Health-Data Requests and Appeals

```typescript
// workers/nevada-health-requests.ts
export type NevadaHealthRequestType =
  | 'confirm'
  | 'list_third_parties'
  | 'cease'
  | 'delete';

export const NEVADA_HEALTH_RESPONSE_DAYS = 45;
export const NEVADA_HEALTH_EXTENSION_DAYS = 45;
export const NEVADA_HEALTH_DELETION_DAYS = 30;
export const NEVADA_HEALTH_BACKUP_DELAY_YEARS = 2;
export const NEVADA_HEALTH_APPEAL_RESPONSE_DAYS = 45;

export async function openNevadaHealthRequest(
  env: Env,
  input: {
    requestId: string;
    consumerId: string;
    requestType: NevadaHealthRequestType;
  }
): Promise<{ requestId: string }> {
  await env.DB.prepare(
    `INSERT INTO nevada_health_request
       (request_id, consumer_id, request_type, received_at, status)
     VALUES (?, ?, ?, CURRENT_TIMESTAMP, 'authenticating')`
  ).bind(input.requestId, input.consumerId, input.requestType).run();

  return { requestId: input.requestId };
}

export async function authenticateNevadaHealthRequest(
  env: Env,
  requestId: string
): Promise<{ respondBy: string }> {
  const respondBy = new Date(
    Date.now() + NEVADA_HEALTH_RESPONSE_DAYS * 86_400_000
  ).toISOString();

  await env.DB.prepare(
    `UPDATE nevada_health_request
     SET authenticated_at = CURRENT_TIMESTAMP, respond_by = ?, status = 'open'
     WHERE request_id = ? AND status = 'authenticating'`
  ).bind(respondBy, requestId).run();

  return { respondBy };
}
```

```sql
CREATE TABLE IF NOT EXISTS nevada_health_request (
  request_id        TEXT PRIMARY KEY,
  consumer_id       TEXT NOT NULL,
  request_type      TEXT NOT NULL,
  received_at       TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
  authenticated_at  TEXT,
  respond_by        TEXT,
  extended_respond_by TEXT,
  status            TEXT NOT NULL DEFAULT 'authenticating',
  appeal_filed_at   TEXT,
  appeal_respond_by TEXT
);
```

The 45-day response clock in § 603A.510 runs from authentication, not from the raw submission. Record `authenticated_at` and compute both the initial and extended deadlines from it. Free requests include at least two per year plus additional non-manifestly-unfounded, non-excessive, non-repetitive requests; a fee is available only for manifestly unfounded, excessive, or repetitive requests, and the entity bears the burden by a preponderance of the evidence in a civil proceeding challenging the fee. Appeals require a conspicuous process similar to the request process and a written response within 45 days with reasons and Attorney General contact information if denied.

## Anti-patterns

- **Treating an email address as the only valid designated request address** — § 603A.325 permits email, toll-free telephone, or an internet website.
- **Waiting for an opt-out to reach a `completed` status before suppressing sale** — a verified request under § 603A.345 or .346 directs the entity not to sell; suppress as soon as verification occurs.
- **Citing NRS 603A.340 as the opt-out completion authority** — .340 is the privacy notice; the operator and data broker opt-out duties are .345 and .346.
- **Requiring written notice for a 30-day extension** — the statute requires notice to the consumer, not written notice, and the extension is capped at 30 days.
- **Using a non-monetary barter check for Nevada "sale"** — § 603A.333 requires monetary consideration; do not import CCPA's broader definition.
- **Saying Nevada has no sensitive-data regime or cure period** — SB 370 regulates consumer health data, and §§ 603A.347 to .349 provide first-failure 30-day remedies.
- **Treating SB 260 as a consumer portal mandate or a sale expansion** — it added data-broker duties and first-failure remedies; the request-address rule remains § 603A.325.
- **Relying on the withdrawn under-13 sale ban** — SB 220, SB 260, and NRS 603A.300 to .360 contain no such ban.

## Gotchas

- **Two regimes, two clocks**: the SB 220 opt-out regime uses 60 days plus one 30-day extension; SB 370 health-data requests use 45 days after authentication plus one 45-day extension.
- **Sale is monetary only** under § 603A.333; a data swap may fall outside Nevada "sale" but still be a CCPA sale or share.
- **A geofence radius of 1,750 feet or less** around a medical facility, facility for a dependent, or in-person health care provider triggers § 603A.540 for the covered purposes. Convert units carefully.
- **Health-data sale authorizations expire after one year** and require six-year retention of copies after expiration; a perpetual consent flag will fail.
- **Backup deletion can be delayed up to two years** under § 603A.515 only as necessary to restore the backup; do not treat that as a general two-year retention right for live systems.
- **Health-data privacy policy must cover all eleven § 603A.495 items** and processor contracts must be consistent with it; a generic privacy notice may be insufficient.
- **First-failure cure is not a repeat safe harbour** — a knowing failure after a prior failure is unlawful under § 603A.350 regardless of a later fix.
- **No private right for either regime**; the Attorney General enforces SB 220/SB 260 under § 603A.360 and SB 370 as a deceptive trade practice under § 603A.550.

## Verification

```sql
-- Verified opt-outs where sale suppression is not yet recorded
SELECT request_id, entity_type, verified_at, respond_by
FROM nevada_optouts
WHERE verified_at IS NOT NULL
  AND status = 'verified'
  AND suppressed_at IS NULL;

-- Opt-outs approaching the 60-day or extended response deadline
SELECT request_id, respond_by, extended_respond_by
FROM nevada_optouts
WHERE status IN ('received', 'verified')
  AND COALESCE(extended_respond_by, respond_by) < datetime('now', '+7 days');

-- First-failure remediation windows still open
SELECT remediation_id, violation_type, remedy_by
FROM nevada_remediation
WHERE remedied_at IS NULL
  AND remedy_by < datetime('now');

-- Health-data requests authenticated and past the 45-day initial response date
SELECT request_id, request_type, authenticated_at, respond_by
FROM nevada_health_request
WHERE status = 'open'
  AND authenticated_at IS NOT NULL
  AND respond_by < datetime('now');

-- Health-data sale authorizations expiring within 30 days or past retention
SELECT authorization_id, expiration_date, retain_until
FROM nevada_health_sale_authorization
WHERE revoked_at IS NULL
  AND expiration_date < datetime('now', '+30 days');
```

## Related

- [CCPA Opt-Out — Cloudflare Workers](ccpa-opt-out.md)
- [Data Retention and Automated Deletion on Cloudflare Workers](data-retention-automated-deletion-workers.md)
- [Audit Log Mandatory — Cloudflare Workers](audit-log-mandatory.md)
- [US State Privacy Laws 2026 — Multi-State Compliance for Developers](us-state-privacy-laws-2026-multi-state-compliance.md)
- [Workers CCPA Opt-Out GPC Header — Cloudflare](workers-ccpa-opt-out-gpc-header.md)
- [Maryland Online Data Privacy Act — Workers & D1 Compliance](maryland-modpa-workers-d1.md)

## Sources

- Nevada Revised Statutes chapter 603A (revision 4/15/2026): https://www.leg.state.nv.us/NRS/NRS-603A.html
- Nevada Revised Statutes chapter 603A (archived copy): https://web.archive.org/web/2026/https://www.leg.state.nv.us/NRS/NRS-603A.html
- Nevada SB 220 (2019): https://www.leg.state.nv.us/Session/80th2019/Bills/SB/SB220_EN.pdf
- Nevada SB 260 (2021): https://www.leg.state.nv.us/Session/81st2021/Bills/SB/SB260_EN.pdf
- Nevada SB 370 (2023), chaptered bill: https://archive.leg.state.nv.us/Session/82nd2023/Bills/SB/SB370.pdf
- Nevada Legislature NELIS — SB 370 (2023) overview: https://www.leg.state.nv.us/App/NELIS/REL/82nd2023/Bill/SB370/Overview
- Nevada Attorney General — Senate Bill 220: https://www.ag.nv.gov/ag-topics/senate-bill-220/
- Cloudflare D1 documentation: https://developers.cloudflare.com/d1/
