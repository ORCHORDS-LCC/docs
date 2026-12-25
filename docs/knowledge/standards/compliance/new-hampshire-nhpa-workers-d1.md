# New Hampshire Privacy Act (NHPA) — Cloudflare Workers D1

- **Date**: 2026-08-23
- **Author**: example.com
- **Status**: production

## Status correction

Corrected on 2026-12-25 against RSA chapter 507-H (Expectation of Privacy, Title LII), 2024 Laws ch. 5 (SB 255) and ch. 229, 2026 Laws ch. 168 (HB 1460), RSA 358-A:4, and the New Hampshire General Court chaptered bills and dockets.

Earlier revisions called the law HB 1091; applied the thresholds "per calendar year"; cited sensitive data as RSA 507-H:1 XVII and omitted sex life; expired sensitive-data consent after 365 days; described portability as a "structured, commonly used, machine-readable" copy; treated opt-out sending via "gpc" as optional and allowed an authorized-agent proof framework without the statutory technology route; said data protection assessments were required before four activities plus "other processing with heightened risk"; and said the cure period expired on 31 December 2025 so the Attorney General could proceed without prior notice. Corrected positions:

- **Citation, enactment and amendments**: the New Hampshire Privacy Act is RSA chapter 507-H (Title LII, Actions, Process, and Service of Process), §§ 507-H:1 to 507-H:12, enacted by 2024 Laws ch. 5 (SB 255, approved 6 March 2024), effective 1 January 2025. It was amended by 2024 Laws ch. 229 (definitions, application, rights and controller duties, effective 1 January 2025 at 12:01 a.m.). The earlier HB 1091 reference is withdrawn.
- **2026 amendment (HB 1460)**: 2026 Laws ch. 168 (HB 1460, approved 19 June 2026) adds RSA 507-H:6, I(e-1), prohibiting the sale of a child's personal data, effective 1 January 2027. It is not yet in force as of 25 December 2026.
- **Scope (RSA 507-H:2)**: a person that conducts business in New Hampshire or produces products or services targeted to New Hampshire residents that during a one-year period (a) controlled or processed the personal data of at least 35,000 unique consumers, excluding personal data controlled or processed solely for the purpose of completing a payment transaction, or (b) controlled or processed the personal data of at least 10,000 unique consumers and derived more than 25% of gross revenue from the sale of personal data. The period is a one-year period, not a calendar year.
- **Exclusions (RSA 507-H:3)**: bodies, authorities, boards, bureaus, commissions, districts or agencies of the State or a political subdivision; nonprofit organizations (Internal Revenue Code § 501(c)(3), (4), (6) or (12)); institutions of higher education; national securities associations; financial institutions and GLBA Title V data; and HIPAA covered entities and business associates. Data exemptions include HIPAA protected health information, 42 U.S.C. 290dd-2, human-subjects research, Health Care Quality Improvement Act information, patient safety work product, deidentified health information, public health information, FCRA, DPPA, FERPA, Farm Credit, employee, applicant, agent and independent-contractor role data, emergency contacts, benefits administration, airline data, controlled-substances chemical records, and limited data sets. COPPA-compliant verifiable parental consent satisfies the chapter's parental-consent requirements.
- **Sensitive data (RSA 507-H:1 XXVIII, not XVII)**: personal data revealing racial or ethnic origin, religious beliefs, mental or physical health condition or diagnosis, sex life, sexual orientation, or citizenship or immigration status; genetic or biometric data processed for the purpose of uniquely identifying an individual; personal data collected from a known child (a child has the meaning given in COPPA); or precise geolocation data. Precise geolocation is information identifying a specific location with precision and accuracy within a radius of 1,750 feet (RSA 507-H:1 XX). Sex life and the precise-geolocation definition are added.
- **Consent and revocation (RSA 507-H:1 VII; 507-H:6 I(d), (f))**: consent is a clear affirmative act signifying a freely given, specific, informed, and unambiguous agreement; acceptance of general or broad terms, hovering over, muting, pausing, closing content, and dark-pattern agreements do not qualify. A controller may not process sensitive data without consent, or a known child's sensitive data without COPPA-compliant processing. The controller must provide an effective revocation mechanism at least as easy as giving consent and cease processing as soon as practicable but not later than 15 days after receipt of the request. There is no statutory consent expiry or annual re-consent; the earlier 365-day `expires_at` logic is withdrawn.
- **Minors (RSA 507-H:6 I(g))**: a controller may not process personal data for targeted advertising or sell it where the controller has actual knowledge and willfully disregards that the consumer is at least 13 years of age but younger than 16, without the consumer's consent. From 1 January 2027, § 507-H:6 I(e-1) bans the sale of a child's personal data.
- **Consumer rights (RSA 507-H:4 I)**: confirm whether a controller is processing personal data and access it (trade-secret exception); correct inaccuracies; delete personal data provided by or obtained about the consumer; obtain a copy of personal data in a portable and, to the extent technically feasible, readily usable format where processing is automated (trade-secret exception); and opt out of targeted advertising, sale of personal data (except as provided in RSA 507-H:6), or profiling in furtherance of solely automated decisions that produce legal or similarly significant effects. The "structured, commonly used, machine-readable" portability wording is withdrawn.
- **Exercising rights and deadlines (RSA 507-H:4 II–III)**: a consumer may use any secure and reliable means described in the controller's privacy notice; a parent or legal guardian may act for a known child, and a guardian or conservator for a consumer under a protective arrangement. The controller must respond without undue delay and within 45 days after receipt, extendable once by 45 additional days where reasonably necessary with notice and the reason given within the initial 45 days; a denial within 45 days with justification and appeal instructions. Information is free once per consumer during any 12-month period; manifestly unfounded, excessive, or repetitive requests may be charged a reasonable fee or declined, with the burden on the controller. No authentication is required for an opt-out, but the controller may deny an opt-out on a good-faith, reasonable, documented belief that it is fraudulent, with notice stating the belief, its reasons, and that the controller will not comply. For data obtained from another source, deletion may be satisfied by retaining a deletion request record and minimum data or by opting the consumer out.
- **Appeals (RSA 507-H:4 IV)**: the controller must establish an appeal process for a refusal to act, available within a reasonable period after the consumer's receipt of the decision, conspicuously available and similar to the request process. The controller must respond in writing within 60 days after receipt of the appeal with an explanation of the reasons; a denied appeal must provide an online mechanism, if available, or other method to contact the Attorney General to submit a complaint.
- **Authorized agents and opt-out signals (RSA 507-H:5; 507-H:6 V)**: a consumer may designate an authorized agent to opt out for one or more purposes in RSA 507-H:4 I(e) through an internet link, browser setting or extension, global device setting, or similar technology, and the controller must comply if it can verify the consumer's identity and the agent's authority with commercially reasonable effort. Request means must include a clear and conspicuous website link enabling opt-out of targeted advertising or sale and, by no later than 1 January 2025, allow opt-out of targeted advertising or sale through an opt-out preference signal sent with the consumer's consent. The signal must not unfairly disadvantage another controller, must not use a default setting but require an affirmative, freely given, unambiguous choice, must be consumer-friendly and easy to use, must be as consistent as possible with similar legal mechanisms, and must let the controller accurately determine New Hampshire residency and the legitimacy of the request. If the signal conflicts with a controller-specific setting or bona fide loyalty, rewards, premium features, discounts, or club card programme, the controller must comply with the signal but may notify the consumer and offer a choice. The statute does not name Global Privacy Control, and the signal mechanism covers targeted advertising and sale only, not profiling. The earlier "no GPC mandate" summary is refined accordingly, and a general proof-of-authority framework is not a substitute for the statutory technology route.
- **Controller duties (RSA 507-H:6)**: limit collection to what is adequate, relevant, and reasonably necessary; do not process for incompatible purposes without consent; maintain reasonable administrative, technical, and physical security; obtain consent before sensitive-data processing; avoid unlawful discrimination; provide the 15-day revocation mechanism; apply the 13-16 consent rule; avoid retaliation; provide a clear and meaningful privacy notice in a reasonably accessible format (online, mobile app, or device, accessible to consumers with disabilities) listing the categories of personal data processed, the purpose, how to exercise rights including appeal, categories of personal data shared with third parties, categories of third parties, an active email or online contact mechanism, and the last-updated date; disclose sale and targeted advertising and the opt-out manner; establish and describe one or more secure and reliable request means; not require a new account (existing account permitted); and, if charging for a product or service in response to an opt-out, present the terms of any financial incentive offered under § 507-H:6 II.
- **Processors (RSA 507-H:7)**: processors must adhere to controller instructions and assist with rights requests, security and breach notification, and assessments; the contract must address processing instructions, nature and purpose, data type, duration, rights and obligations, confidentiality, deletion or return, compliance information, written subcontractor terms, and assessment cooperation (including a qualified independent assessor option). The controller/processor determination depends on who determines purposes and means.
- **Data protection assessments (RSA 507-H:8)**: conduct and document an assessment for each processing activity that presents a heightened risk of harm, including targeted advertising; sale; profiling where the profiling presents a reasonably foreseeable risk of unfair or deceptive treatment or unlawful disparate impact, financial, physical, or reputational injury, physical or other intrusion on solitude, seclusion, or private affairs offensive to a reasonable person, or other substantial injury; and sensitive data. Weigh benefits against risks and factor deidentified data, reasonable expectations, context, and the relationship. The Attorney General may require disclosure of a relevant assessment in an investigation and evaluate it; assessments are confidential and exempt from RSA 91-A; privilege is preserved; one assessment may cover comparable processing; an assessment under other law of reasonably similar scope and effect satisfies the section. The requirements apply to processing activities created or generated after 1 July 2024 and are not retroactive. The earlier claim that assessments must be completed "before" processing, or trigger on unenumerated "other heightened risk" processing, is withdrawn.
- **Deidentified data, exemptions and other law (RSA 507-H:9, :10, :12)**: controllers in possession of deidentified data must take reasonable measures against association, publicly commit not to reidentify, and contractually bind recipients; pseudonymous and deidentified data are not required to be reidentified for rights requests, subject to statutory limits; § 507-H:10 lists permitted processing and exceptions; § 507-H:12 requires compliance with both this chapter and other applicable law, resolving direct conflicts in favour of greater privacy protection and treating opt-in as greater protection than opt-out.
- **Enforcement and penalties (RSA 507-H:11; RSA 358-A:4)**: the Attorney General has exclusive enforcement authority and no private right of action exists. During 1 January 2025 to 31 December 2025, the Attorney General shall, before initiating an action and if a cure is possible, issue a notice of violation, and the controller may cure within 60 days of receipt. From 1 January 2026, the Attorney General may issue such a notice if a cure is possible and may consider six listed factors in deciding whether to allow a cure; a 60-day cure period applies after notice. The earlier statement that the cure period expired on 31 December 2025 and that the Attorney General may proceed without notice is withdrawn: the cure is discretionary, not abolished. A violation is an unfair method of competition or unfair or deceptive act or practice under RSA 358-A:2 enforced by the Attorney General; under RSA 358-A:4 III(b) the court may award civil penalties up to $10,000 per violation, plus injunctive relief and restitution.

## Symptom / Use-case

Your service processes personal data of New Hampshire residents and meets at least one threshold of the New Hampshire Privacy Act (RSA chapter 507-H, effective 1 January 2025): (a) during a one-year period, control or process personal data of at least 35,000 unique New Hampshire consumers (excluding payment-only data), or (b) control or process personal data of at least 10,000 unique consumers while deriving more than 25% of gross revenue from the sale of personal data. A review finds the Worker still uses the wrong citation or thresholds, an expiring consent flag, an incomplete authorized-agent/signal flow, or no appeal and assessment records.

## Context

Key NHPA provisions:

- **Scope (RSA 507-H:2)**: 35,000 unique consumers or 10,000 unique consumers plus more than 25% of gross revenue from sale of personal data, measured during a one-year period; payment-only data excluded from the first count.
- **Exclusions (RSA 507-H:3)**: government bodies, nonprofits, higher education, national securities associations, financial institutions/GLBA, HIPAA covered entities and business associates, and listed data exemptions including employee role data; COPPA compliance satisfies parental consent.
- **Sensitive data (RSA 507-H:1 XXVIII)**: race or ethnicity, religious beliefs, mental or physical health condition or diagnosis, sex life, sexual orientation, citizenship or immigration status, genetic or biometric data for unique identification, known child data, and precise geolocation within 1,750 feet.
- **Consent and minors (RSA 507-H:6 I(d), (f), (g))**: consent before sensitive processing; 15-day cessation after revocation; 13-16 consent for targeted advertising and sale; child-data sale ban from 1 January 2027.
- **Rights and appeals (RSA 507-H:4)**: access, correction, deletion, automated portability, opt-out of targeted advertising, sale, and qualifying profiling; 45 days plus one 45-day extension; free once per 12 months; appeal response within 60 days of receipt; no private right.
- **Agents and signals (RSA 507-H:5; 507-H:6 V)**: authorized-agent technology route; website link plus consent-based opt-out preference signal required by 1 January 2025 for targeted advertising and sale only; loyalty conflict resolved in favour of the signal.
- **Assessments (RSA 507-H:8)**: four triggers including qualifying-risk profiling and sensitive data; apply to processing created or generated after 1 July 2024; confidential and RSA 91-A-exempt.
- **Enforcement (RSA 507-H:11; RSA 358-A:4)**: Attorney General exclusively; mandatory notice/cure in 2025, discretionary notice/cure from 2026 with six factors; 60 days to cure after notice; civil penalty up to $10,000 per violation.

---

## 1. Scope Check for a One-Year Period

```typescript
// src/new-hampshire/scope.ts
export interface NewHampshireScopeInput {
  conductsBusinessInStateOrTargetsResidents: boolean;
  uniqueConsumersInOneYear: number; // excluding payment-transaction-only data
  saleRevenueShare: number;         // 0..1 share of gross revenue from sale of personal data
}

export function isNewHampshireNHPAScope(input: NewHampshireScopeInput): boolean {
  if (!input.conductsBusinessInStateOrTargetsResidents) return false;
  if (input.uniqueConsumersInOneYear >= 35_000) return true;
  return (
    input.uniqueConsumersInOneYear >= 10_000 &&
    input.saleRevenueShare > 0.25
  );
}
```

Count unique consumers and exclude personal data controlled or processed solely to complete a payment transaction. Check the exclusions in RSA 507-H:3 before treating an entity as covered.

## 2. Sensitive-Data Consent, Revocation and Minors

RSA 507-H:6 I(d) requires consent before processing sensitive data. Consent has no statutory expiry, and revocation must stop processing within 15 days.

```typescript
// src/new-hampshire/sensitive.ts
export const NEW_HAMPSHIRE_SENSITIVE = new Set([
  'racial_or_ethnic_origin',
  'religious_beliefs',
  'mental_or_physical_health_condition_or_diagnosis',
  'sex_life',
  'sexual_orientation',
  'citizenship_or_immigration_status',
  'genetic_data',
  'biometric_data',
  'known_child',
  'precise_geolocation_1750ft',
]);

export async function hasNewHampshireSensitiveConsent(
  env: Env,
  consumerId: string,
  category: string
): Promise<boolean> {
  if (!NEW_HAMPSHIRE_SENSITIVE.has(category)) return true;
  const row = await env.DB.prepare(
    `SELECT 1 FROM nh_sensitive_consent
     WHERE consumer_id = ? AND category = ? AND revoked_at IS NULL
     LIMIT 1`
  ).bind(consumerId, category).first();
  return row !== null;
}

export async function revokeNewHampshireSensitiveConsent(
  env: Env,
  consumerId: string,
  category: string
): Promise<void> {
  await env.DB.prepare(
    `UPDATE nh_sensitive_consent
     SET revoked_at = CURRENT_TIMESTAMP,
         stop_by = datetime('now', '+15 days')
     WHERE consumer_id = ? AND category = ? AND revoked_at IS NULL`
  ).bind(consumerId, category).run();
}

export function mayTargetOrSellToNewHampshireTeen(input: {
  actualKnowledgeAndWillfulDisregard: boolean;
  age: number | null;
  consentObtained: boolean;
}): boolean {
  if (!input.actualKnowledgeAndWillfulDisregard || input.age === null) return true;
  if (input.age >= 13 && input.age < 16) return input.consentObtained;
  return true;
}

export const NEW_HAMPSHIRE_CHILD_SALE_BAN_DATE = '2027-01-01';
```

```sql
CREATE TABLE IF NOT EXISTS nh_sensitive_consent (
  id           TEXT PRIMARY KEY,
  consumer_id  TEXT NOT NULL,
  category     TEXT NOT NULL,
  consent_text TEXT NOT NULL,
  granted_at   TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
  revoked_at   TEXT,
  stop_by      TEXT,
  UNIQUE (consumer_id, category)
);
```

For a known child's sensitive data, process in accordance with COPPA rather than relying on the child's consent. From 1 January 2027, do not sell a child's personal data (§ 507-H:6 I(e-1)). Biometric data does not include a digital or physical photograph, audio, or video recording unless the data is generated to identify a specific individual (§ 507-H:1 IV).

## 3. Opt-Out Signals and Authorized Agents

RSA 507-H:6 V(a)(1) requires both a clear and conspicuous website link and, from 1 January 2025, an opt-out preference signal sent with the consumer's consent for targeted advertising and sale. The statute does not name Global Privacy Control. The signal does not cover profiling. Authorized agents under RSA 507-H:5 may act for any opt-out under RSA 507-H:4 I(e).

```typescript
// src/new-hampshire/opt-out.ts
export type NewHampshireOptOutScope = 'sale' | 'targeted_advertising' | 'profiling';

export function readNewHampshirePreferenceSignal(
  request: Request
): Array<'sale' | 'targeted_advertising'> | null {
  if (request.headers.get('Sec-GPC') !== '1') return null;
  return ['sale', 'targeted_advertising'];
}

export function shouldHonorNewHampshireAgentOptOut(input: {
  usesRecognisedTechnology: boolean;
  consumerIdentityVerified: boolean;
  agentAuthorityVerified: boolean;
}): boolean {
  return (
    input.usesRecognisedTechnology &&
    input.consumerIdentityVerified &&
    input.agentAuthorityVerified
  );
}
```

```sql
CREATE TABLE IF NOT EXISTS nh_opt_out (
  consumer_id TEXT NOT NULL,
  scope       TEXT NOT NULL CHECK (
    scope IN ('sale', 'targeted_advertising', 'profiling')
  ),
  source      TEXT NOT NULL CHECK (
    source IN ('preference_signal', 'website_link', 'authorized_agent')
  ),
  recorded_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
  PRIMARY KEY (consumer_id, scope)
);
```

Keep the preference-signal scope separate from profiling. When a signal conflicts with a controller-specific privacy setting or a bona fide loyalty, rewards, premium features, discounts, or club card programme, comply with the signal but you may notify the consumer and offer a choice. If you inform the consumer of a charge for a product or service in response to an opt-out, present the terms of any financial incentive offered under § 507-H:6 II.

## 4. Consumer Rights and Appeals

```typescript
// src/new-hampshire/rights.ts
export const NEW_HAMPSHIRE_RESPONSE_DAYS = 45;
export const NEW_HAMPSHIRE_EXTENSION_DAYS = 45;
export const NEW_HAMPSHIRE_APPEAL_RESPONSE_DAYS = 60;

export async function fileNewHampshireAppeal(
  env: Env,
  requestId: string
): Promise<{ appealId: string; respondBy: string }> {
  const appealId = crypto.randomUUID();
  const respondBy = new Date(
    Date.now() + NEW_HAMPSHIRE_APPEAL_RESPONSE_DAYS * 86_400_000
  ).toISOString();

  await env.DB.prepare(
    `INSERT INTO nh_appeal (appeal_id, request_id, filed_at, respond_by)
     VALUES (?, ?, CURRENT_TIMESTAMP, ?)`
  ).bind(appealId, requestId, respondBy).run();

  return { appealId, respondBy };
}
```

```sql
CREATE TABLE IF NOT EXISTS nh_rights_request (
  request_id  TEXT PRIMARY KEY,
  consumer_id TEXT NOT NULL,
  right_type  TEXT NOT NULL CHECK (
    right_type IN ('confirm', 'access', 'correct', 'delete', 'portability', 'opt_out')
  ),
  status      TEXT NOT NULL DEFAULT 'open',
  received_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
  respond_by  TEXT NOT NULL,
  extended_respond_by TEXT,
  denial_reason TEXT
);

CREATE TABLE IF NOT EXISTS nh_appeal (
  appeal_id   TEXT PRIMARY KEY,
  request_id  TEXT NOT NULL,
  filed_at    TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
  respond_by  TEXT NOT NULL,
  outcome     TEXT,
  responded_at TEXT
);
```

The consumer may appeal within a reasonable period after receipt of the controller's decision; the 60-day clock runs from receipt of the appeal. A denial of the original request must give the justification and appeal instructions within 45 days. On a denied appeal, provide an online mechanism, if available, or another method for contacting the Attorney General to submit a complaint.

## 5. Data Protection Assessments

RSA 507-H:8 requires a documented assessment for each processing activity presenting a heightened risk of harm, with four enumerated triggers. Assessments apply only to processing activities created or generated after 1 July 2024 and are not retroactive.

```typescript
// src/new-hampshire/assessments.ts
export type NewHampshireAssessmentTrigger =
  | 'targeted_advertising'
  | 'sale_of_personal_data'
  | 'profiling_qualifying_risk'
  | 'sensitive_data';

export async function registerNewHampshireAssessment(
  env: Env,
  input: {
    assessmentId: string;
    activity: NewHampshireAssessmentTrigger;
    summary: string;
    approvedBy: string;
  }
): Promise<void> {
  await env.DB.prepare(
    `INSERT OR REPLACE INTO nh_assessment
       (assessment_id, activity, summary, approved_by, assessed_at)
     VALUES (?, ?, ?, ?, CURRENT_TIMESTAMP)`
  ).bind(
    input.assessmentId,
    input.activity,
    input.summary,
    input.approvedBy
  ).run();
}
```

```sql
CREATE TABLE IF NOT EXISTS nh_assessment (
  assessment_id TEXT PRIMARY KEY,
  activity      TEXT NOT NULL,
  summary       TEXT NOT NULL,
  approved_by   TEXT NOT NULL,
  assessed_at   TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
);
```

Assessments are confidential and exempt from disclosure under RSA 91-A, but the Attorney General may require disclosure of a relevant assessment in an investigation and evaluate it. Attorney-client privilege and work-product protection are not waived by that disclosure.

## 6. Enforcement and Cure Records

From 1 January 2026 the Attorney General may issue a notice of violation if a cure is possible, considering the number of violations; the size and complexity of the controller or processor; the nature and extent of processing; the substantial likelihood of injury to the public; the safety of persons or property; and whether the alleged violation was likely caused by human or technical error. If the controller does not cure within 60 days of receipt, the Attorney General may bring an action.

```sql
CREATE TABLE IF NOT EXISTS nh_violation_notice (
  notice_id    TEXT PRIMARY KEY,
  received_at  TEXT NOT NULL,
  cure_due_by  TEXT NOT NULL, -- received_at + 60 days
  provisions   TEXT NOT NULL,
  cured_at     TEXT,
  factors      TEXT,
  penalty_exposure_usd INTEGER NOT NULL DEFAULT 0
);
```

A violation is an unfair or deceptive act or practice under RSA 358-A:2. Under RSA 358-A:4 III(b), the court may award civil penalties up to $10,000 per violation, plus injunctive relief and restitution; no private right of action exists under RSA 507-H:11 IV.

## Anti-patterns

- **Citing HB 1091 or RSA 507-H:1 XVII** — the act is 2024 Laws ch. 5 (SB 255), codified at RSA chapter 507-H, and sensitive data is defined in § 507-H:1 XXVIII.
- **Using "per calendar year" for the scope clock** — RSA 507-H:2 measures the thresholds during a one-year period.
- **Expiring sensitive-data consent after 365 days** — the statute sets no consent lifetime; it requires a revocation mechanism with a 15-day stop.
- **Omitting sex life from sensitive data** — § 507-H:1 XXVIII includes sex life, health condition or diagnosis, and precise geolocation within 1,750 feet.
- **Treating the opt-out preference signal as optional or GPC-only** — § 507-H:6 V requires the signal mechanism from 1 January 2025 alongside the clear website link, and does not name GPC.
- **Using a preference signal to suppress profiling** — the signal mechanism covers targeted advertising and sale; profiling is a separate opt-out under § 507-H:4 I(e).
- **Saying the cure ended on 31 December 2025** — from 1 January 2026 the Attorney General may issue a notice of violation and allow a 60-day cure after weighing six statutory factors.
- **Requiring an assessment "before launch" or for every unenumerated "heightened risk" activity** — § 507-H:8 lists four triggers and applies only to processing created or generated after 1 July 2024.
- **Treating photos, audio or video as biometric data automatically** — § 507-H:1 IV excludes them unless the data is generated to identify a specific individual.

## Gotchas

- **Chapter placement**: RSA 507-H is in Title LII (Actions, Process, and Service of Process), not Title XXXI; the bill was SB 255, not HB 1091.
- **2024 Laws ch. 229** amended the definitions, application, rights and controller duties effective 1 January 2025 at 12:01 a.m.; the online text reflects those amendments.
- **2026 Laws ch. 168 (HB 1460)** takes effect 1 January 2027 and bans selling a child's personal data. Code the date; do not treat the ban as operative in 2026.
- **Revocation stop is 15 days** — calendar days from receipt of the revocation request.
- **Appeal response is 60 days after receipt of the appeal**, not 60 days after the original denial, and the consumer has a reasonable period after the decision to file it.
- **Free requests are once per 12 months**, not twice; manifestly unfounded, excessive or repetitive requests may be charged or declined with the burden on the controller.
- **The Attorney General's cure decision is discretionary from 2026** and subject to six statutory factors; do not assume an automatic notice or an automatic lawsuit.
- **`CF-IPCountry` identifies country, not New Hampshire residency** — verify state residency through a defensible method.

## Verification

```sql
-- Open requests past the 45-day initial deadline
SELECT request_id, right_type, respond_by
FROM nh_rights_request
WHERE status = 'open'
  AND respond_by < datetime('now');

-- Appeals approaching the 60-day response deadline
SELECT appeal_id, request_id, respond_by
FROM nh_appeal
WHERE responded_at IS NULL
  AND respond_by < datetime('now', '+7 days');

-- Active sensitive consents (no expiry filter)
SELECT consumer_id, category, granted_at
FROM nh_sensitive_consent
WHERE revoked_at IS NULL
ORDER BY granted_at DESC
LIMIT 20;

-- Revocations past the 15-day stop deadline
SELECT consumer_id, category, stop_by
FROM nh_sensitive_consent
WHERE revoked_at IS NOT NULL
  AND stop_by < datetime('now');

-- Open violation notices whose 60-day cure window has ended
SELECT notice_id, provisions, cure_due_by
FROM nh_violation_notice
WHERE cured_at IS NULL
  AND cure_due_by < datetime('now');
```

## Related

- [Delaware Personal Data Privacy Act — Cloudflare Workers D1](delaware-dpdpa-workers-d1.md)
- [Nebraska Data Privacy Act — Cloudflare Workers D1](nebraska-ndpa-workers-d1.md)
- [Connecticut CTDPA Data Rights — Cloudflare Workers](connecticut-ctdpa-data-rights-workers.md)
- [US State Privacy Laws 2026 — Multi-State Compliance for Developers](us-state-privacy-laws-2026-multi-state-compliance.md)
- [GDPR Right to Erasure — D1 and R2 Pipeline](gdpr-right-to-erasure-d1-r2-pipeline.md)
- [Maryland Online Data Privacy Act — Workers & D1 Compliance](maryland-modpa-workers-d1.md)

## Sources

- New Hampshire RSA chapter 507-H — Expectation of Privacy (official chapter text): https://gc.nh.gov/rsa/html/LII/507-H/507-H-mrg.htm
- RSA 507-H:1 (definitions): https://gc.nh.gov/rsa/html/LII/507-H/507-H-1.htm
- RSA 507-H:2 (application): https://gc.nh.gov/rsa/html/LII/507-H/507-H-2.htm
- RSA 507-H:3 (exclusions): https://gc.nh.gov/rsa/html/LII/507-H/507-H-3.htm
- RSA 507-H:4 (consumer rights and appeals): https://gc.nh.gov/rsa/html/LII/507-H/507-H-4.htm
- RSA 507-H:5 (authorized agents): https://gc.nh.gov/rsa/html/LII/507-H/507-H-5.htm
- RSA 507-H:6 (controller responsibilities): https://gc.nh.gov/rsa/html/LII/507-H/507-H-6.htm
- RSA 507-H:8 (data protection assessments): https://gc.nh.gov/rsa/html/LII/507-H/507-H-8.htm
- RSA 507-H:11 (notice and enforcement): https://gc.nh.gov/rsa/html/LII/507-H/507-H-11.htm
- New Hampshire SB 255 (2024), chaptered final version (2024 Laws ch. 5): https://gc.nh.gov/bill_status/legacy/bs2016/billText.aspx?id=8572024&sy=2024&txtFormat=html
- New Hampshire HB 1460 (2026), chaptered final version (2026 Laws ch. 168): https://gc.nh.gov/bill_status/legacy/bs2016/billText.aspx?id=32312026&sy=2026&txtFormat=html
- RSA 358-A:4 (consumer protection enforcement and civil penalties): https://gc.nh.gov/rsa/html/XXXI/358-A/358-A-4.htm
- New Hampshire Attorney General — Consumer Protection: https://www.doj.nh.gov/consumer-protection
- Cloudflare D1 documentation: https://developers.cloudflare.com/d1/
