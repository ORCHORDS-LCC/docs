# Montana MCDPA Consumer Rights — Cloudflare Workers

Date: 2026-08-23
Author: example.com
Status: production

## Status correction

Corrected on 2026-12-25 against the Montana Code Annotated 2025, Title 30, chapter 14, part 28, §§ 30-14-2801 to 30-14-2820, chaptered by Chapter 681, Laws of 2023 (SB 384) and amended by Chapter 567, Laws of 2025 (SB 297).

Earlier revisions cited §§ 30-14-3401 through 30-14-3412; stated thresholds of 50,000 consumers or 25,000 consumers plus 25% revenue; described the Global Privacy Control signal as the mandated mechanism without noting the consent-based preference-signal criteria or the 1 January 2025 implementation date; omitted the 2025 minors duties and minors assessments; described a 60-day consumer appeal window starting at denial; said data protection assessments must be completed before processing begins; and said employees and B2B contacts are excluded from consumer rights. Corrected positions:

- **Codification and amendments**: the Montana Consumer Data Privacy Act is Mont. Code Ann. §§ 30-14-2801 to 30-14-2820 (Title 30, chapter 14, part 28). It was enacted by Chapter 681, Laws of 2023 (SB 384), effective 1 October 2024, and amended by Chapter 567, Laws of 2025 (SB 297), effective 1 October 2025. The 2025 amendments lowered the thresholds, narrowed the nonprofit and financial exclusions, restructured controller duties, added minors provisions, and removed the former cure.
- **Scope (§ 30-14-2803(1))**: a person that conducts business in Montana or produces products or services targeted to Montana residents and (a) controls or processes the personal data of at least 25,000 consumers, excluding personal data controlled or processed solely for the purpose of completing a payment transaction, or (b) controls or processes the personal data of at least 15,000 consumers and derives more than 25% of gross revenue from the sale of personal data. The earlier 50,000 / 25,000 thresholds are withdrawn.
- **Minors provisions without a numeric threshold (§ 30-14-2803(2))**: §§ 30-14-2811, 30-14-2818 and 30-14-2819 apply to persons that conduct business in Montana or deliver commercial products or services intentionally targeted to Montana residents, whether or not the person meets the § 2803(1) thresholds.
- **Exclusions (§ 30-14-2804)**: state and political subdivision bodies; a nonprofit organisation established to detect and prevent fraudulent acts in connection with insurance (the exemption is now limited to that nonprofit); institutions of higher education; national securities associations; state or federally chartered banks, credit unions and affiliates principally engaged in financial activities; data subject to GLBA Title V; HIPAA covered entities and business associates; insurers, insurance producers, third-party administrators and affiliates principally engaged in financial activities; and the listed data exemptions, including HIPAA protected health information, 42 U.S.C. 290dd-2, human-subjects research, patient safety work product, public health, FCRA, DPPA, FERPA, Farm Credit, employee, applicant, agent and independent-contractor role data, emergency contacts, benefits administration and airline data. Compliance with COPPA satisfies parental consent (§ 30-14-2804).
- **Sensitive data (§ 30-14-2802(28))**: personal data revealing racial or ethnic origin, religious beliefs, a mental or physical health condition or diagnosis, information about a person's sex life, sexual orientation, or citizenship or immigration status; genetic or biometric data processed for the purpose of uniquely identifying an individual; personal data collected from a known child (a child is under 13, § 30-14-2802); or precise geolocation data (within a 1,750-foot radius, § 30-14-2802(20)). "Minor" means under 18. Consent must be a clear affirmative act that is freely given, specific, informed, and unambiguous; broad terms, hovering, muting, pausing, closing a prompt, and dark patterns do not establish consent.
- **Sensitive-data consent and revocation (§ 30-14-2812(1)(c), (2)(b))**: a controller may not process sensitive data without the consumer's consent, or sensitive data of a known child without processing it in accordance with COPPA. The consumer must have an effective revocation mechanism at least as easy as the consent mechanism; on revocation the controller must cease processing as soon as practicable but not later than 45 days after receipt of the request.
- **13- to 15-year-olds (§ 30-14-2812(2)(d))**: a controller may not process personal data for targeted advertising or sell personal data where it has actual knowledge or willfully disregards that the consumer is at least 13 years of age but younger than 16, without the consumer's consent.
- **Minors duty of care (§ 30-14-2811)**: a controller offering an online service, product, or feature to a consumer it actually knows or willfully disregards is a minor must use reasonable care to avoid a heightened risk of harm; compliance creates a rebuttable presumption of reasonable care in Attorney General enforcement. Without consent (the minor's consent, or for a child the parent's or legal guardian's consent, with COPPA compliance deemed sufficient), the controller may not: process a minor's personal data for targeted advertising, sale, or profiling in furtherance of decisions producing legal or similarly significant effects; process for undisclosed or incompatible purposes; retain data longer than reasonably necessary to provide the service; use a design feature to significantly increase, sustain, or extend a minor's use; or collect precise geolocation unless reasonably necessary, retained only as necessary, and accompanied by a signal to the minor for the duration of collection (with an exception for a ski area operator). A controller may not use a dark-pattern consent mechanism, and must provide safeguards against unsolicited adult direct messaging except for email and basic private direct messaging. Subsections (2)(a)-(b) do not apply to a service or application used by and under the direction of an educational entity, such as a learning management system.
- **Consumer rights (§ 30-14-2808)**: confirm and access personal data (trade secret exception); correct inaccuracies; delete personal data; obtain a portable, readily usable copy of data previously provided when processing is automated (trade secret exception); opt out of targeted advertising, sale (except as provided in § 30-14-2812(2)), and profiling in furtherance of automated decisions producing legal or similarly significant effects; use a secure and reliable request method described in the privacy notice; act through an authorized agent for opt-outs (§ 30-14-2809), a parent or legal guardian for a known child, or a guardian or conservator. The controller must respond without undue delay and within 45 days, extendable once by 45 additional days with notice and reasons within the initial 45 days; a denial within 45 days with justification and appeal instructions; free once per 12 months; manifestly unfounded, excessive, technically infeasible, or repetitive requests may be charged or declined with the burden on the controller. No authentication is required for an opt-out, but an opt-out may be denied on a good-faith, reasonable, documented belief that it is fraudulent, with notice. Deletion of data obtained from another source may be satisfied by a deletion record and minimum data or by opting the consumer out. A controller may not disclose Social Security numbers, driver's licence or government identification numbers, financial account numbers, health insurance or medical identification numbers, passwords or security questions and answers, or biometric data, but must state that it collected them.
- **Appeals (§ 30-14-2808(5))**: the consumer may appeal within a reasonable period after receiving the decision, through a conspicuously available process like the request process. The controller must respond in writing within 60 days after receipt of the appeal, explaining the decision; a denied appeal must give the consumer an online mechanism, if available, or another method to contact the Attorney General. The 60 days is the controller's response deadline after an appeal is received, not a consumer filing window; the earlier code that treated it as an appeal-filing deadline is withdrawn.
- **Opt-out signals (§ 30-14-2809(3)-(4))**: opt-out methods must include a clear and conspicuous website link to a page enabling opt-out of targeted advertising or sale, and by no later than 1 January 2025 must allow opt-out of targeted advertising or sale through an opt-out preference signal sent with the consumer's consent. The signal must not unfairly disadvantage another controller, must not use a default setting but require an affirmative, freely given, unambiguous choice, must be consumer-friendly and easy to use, must be consistent with law, and must allow the controller to accurately determine Montana residency and the legitimacy of the request. If the signal conflicts with a controller-specific setting or a bona fide loyalty, rewards, premium features, discounts, or club card programme, the controller must comply with the signal but may notify the consumer and offer a choice. The statute does not name Global Privacy Control, and the signal mechanism does not cover profiling; the earlier GPC-mandate and profiling wording is withdrawn.
- **Controller duties (§ 30-14-2812)**: limit collection to what is adequate, relevant, and reasonably necessary for the disclosed purposes; maintain reasonable administrative, technical, and physical security; provide the consent-revocation mechanism with 45-day cessation; obtain consent for incompatible purposes; avoid unlawful discrimination and retaliation for exercising rights; apply the 13-15 consent rule; provide a privacy notice with the seven required items, in each language offered, accessible, with notice of material changes and an opportunity to withdraw consent, no separate Montana-specific notice if the general notice covers it, a "privacy" hyperlink on the homepage or app store/download page and in app settings; establish one or more secure and reliable request methods; and not require a new account.
- **Processors (§ 30-14-2813)**: a binding written contract must address instructions, the nature and purpose of processing, data type, duration, rights and obligations, confidentiality, deletion or return, compliance information, assessment cooperation, and written subcontractor terms. The role determination follows who determines the purposes and means.
- **Data protection assessments (§ 30-14-2814)**: conduct and document an assessment for each processing activity presenting a heightened risk of harm, including targeted advertising; sale; profiling with a reasonably foreseeable risk of unfair or deceptive treatment or unlawful disparate impact, financial, physical, or reputational injury, physical or other intrusion on solitude, seclusion, or private affairs offensive to a reasonable person, or other substantial injury; and sensitive data. Weigh benefits against risks and factor deidentified data, reasonable expectations, context, and the relationship. The Attorney General may require production in an investigation; assessments are confidential and exempt from FOIA (5 U.S.C. 552) and privilege is preserved; one assessment may cover comparable operations; an assessment under other law of reasonably similar scope and effect satisfies the section. The requirements apply to processing activities created or generated after 1 January 2025 and are not retroactive. The earlier claim that assessments must be completed "before" processing begins is withdrawn.
- **Minors assessments (§ 30-14-2819)**: a controller offering an online service, product, or feature on or after 1 October 2025 to a consumer it actually knows or willfully disregards is a minor, where the service presents a heightened risk of harm, must conduct and document an assessment addressing the purpose, categories of minor data, processing purposes, and reasonably foreseeable heightened risks; review it on a material change; retain it for the longer of three years after processing ceases or after ceasing to offer the service; implement a mitigation or elimination plan if heightened risk is found; and make it available to the Attorney General. Confidentiality, FOIA exemption, privilege, comparable-set, and other-law assessment rules apply, and the requirement covers activities after 1 October 2025.
- **Enforcement and penalties (§§ 30-14-2817, 30-14-2820)**: the Attorney General has exclusive authority and enforces through Title 30, chapter 14, parts 1 and 2; posts controller, processor, and consumer-rights information and an online complaint mechanism; may issue a civil investigative demand under § 30-14-113 and request assessments; actions are subject to the statute of limitations in § 27-2-231; there is no private right of action. A violation is a violation of Title 30, chapter 14, parts 1 and 2; the Attorney General may recover a civil penalty up to $7,500 per violation, seek an injunction, and recover reasonable attorney fees and expenses; penalties go to a special revenue account. Section 2820(2) cross-references a "30-day period described in 30-14-2817(3)", but § 2817(3) is the civil-investigative-demand provision and the 2025 amendment removed the former cure; there is no operative 30-day cure in the current text.

## Symptom / Use-case

Your service processes personal data of Montana residents and meets at least one threshold of the Montana Consumer Data Privacy Act (Mont. Code Ann. §§ 30-14-2801 to 30-14-2820): (a) during a calendar year, control or process personal data of at least 25,000 Montana consumers (excluding payment-only data), or (b) control or process personal data of at least 15,000 consumers while deriving more than 25% of gross revenue from the sale of personal data. The act was enacted by SB 384 (Chapter 681, Laws of 2023), effective 1 October 2024, and amended by SB 297 (Chapter 567, Laws of 2025), effective 1 October 2025. A review finds gaps in the sensitive-data consent gate, opt-out signal handling, minors duty of care, appeal process, or assessment records in the Cloudflare Workers / D1 stack.

## Context

Key MCDPA provisions:

- **Applicability (§ 30-14-2803)**: 25,000 consumers, or 15,000 consumers plus more than 25% of gross revenue from data sales; payment-only data excluded from the first count. Minors provisions §§ 30-14-2811, 30-14-2818 and 30-14-2819 apply without a numeric threshold to persons doing business in or intentionally targeting Montana residents.
- **Sensitive data (§ 30-14-2802(28))**: race or ethnicity, religious beliefs, mental or physical health condition or diagnosis, sex life, sexual orientation, citizenship or immigration status, genetic or biometric data for unique identification, data of a known child under 13, and precise geolocation within 1,750 feet.
- **Consent (§ 30-14-2812(2)(b))**: consent is required before sensitive-data processing, with COPPA compliance for a known child; revocation must be at least as easy as giving consent and processing must stop within 45 days.
- **Minors (§§ 30-14-2811, 30-14-2812(2)(d))**: a 13-15 consent rule for targeted advertising and sale; reasonable-care duty for online services offered to known minors, with restrictions on advertising, sale, qualifying profiling, retention, design features, geolocation, dark patterns, and adult direct messaging.
- **Rights and appeals (§ 30-14-2808)**: 45 days plus one 45-day extension, free once every 12 months, denial within 45 days with justification and appeal instructions, written appeal response within 60 days of receipt of the appeal, and a route to the Attorney General on denial.
- **Opt-out signals (§ 30-14-2809)**: preference signal route required by 1 January 2025 for targeted advertising and sale, subject to consent-based criteria; loyalty-programme conflict resolved in favour of the signal.
- **Assessments (§§ 30-14-2814, 30-14-2819)**: general heightened-risk assessments covering processing created after 1 January 2025; separate minors assessments from 1 October 2025 with a three-year minimum retention and a mitigation plan.
- **Enforcement (§§ 30-14-2817, 30-14-2820)**: Attorney General exclusively; civil penalty up to $7,500 per violation plus injunction and fees; no private right; no operative 30-day cure.

---

## 1. Applicability Check at the Edge

```typescript
// src/montana/scope.ts
export interface MontanaScopeInput {
  conductsBusinessInStateOrTargetsResidents: boolean;
  consumersInCalendarYear: number; // excluding payment-only data
  saleRevenueShare: number;        // 0..1 share of gross revenue from sale of personal data
}

export function isMontanaMCDPAScope(input: MontanaScopeInput): boolean {
  if (!input.conductsBusinessInStateOrTargetsResidents) return false;
  if (input.consumersInCalendarYear >= 25_000) return true;
  return (
    input.consumersInCalendarYear >= 15_000 &&
    input.saleRevenueShare > 0.25
  );
}

export function isMontanaMinorsDutyScope(input: {
  conductsBusinessInStateOrDeliversTargetedCommercialProducts: boolean;
}): boolean {
  // §§ 30-14-2811, 30-14-2818 and 30-14-2819 apply without a numeric threshold.
  return input.conductsBusinessInStateOrDeliversTargetedCommercialProducts;
}
```

## 2. Sensitive-Data Consent Gate and Revocation

Montana requires affirmative consent before processing sensitive data. Store consent per category, not as a JSON blob queried with `LIKE`, so revocation and audit are exact. Revocation must stop processing within 45 days.

```typescript
// src/montana/sensitive.ts
export const MONTANA_SENSITIVE_CATEGORIES = new Set([
  'racial_or_ethnic_origin',
  'religious_beliefs',
  'mental_or_physical_health_condition_or_diagnosis',
  'sex_life',
  'sexual_orientation',
  'citizenship_or_immigration_status',
  'genetic_data',
  'biometric_data',
  'known_child_under_13',
  'precise_geolocation_1750ft',
]);

export async function hasMontanaSensitiveConsent(
  env: Env,
  consumerId: string,
  category: string
): Promise<boolean> {
  if (!MONTANA_SENSITIVE_CATEGORIES.has(category)) return true;
  const row = await env.DB.prepare(
    `SELECT 1 FROM montana_sensitive_consent
     WHERE consumer_id = ? AND category = ? AND revoked_at IS NULL
       AND (stop_by IS NULL OR stop_by > datetime('now'))
     LIMIT 1`
  ).bind(consumerId, category).first();
  return row !== null;
}

export async function revokeMontanaSensitiveConsent(
  env: Env,
  consumerId: string,
  category: string
): Promise<void> {
  await env.DB.prepare(
    `UPDATE montana_sensitive_consent
     SET revoked_at = datetime('now'),
         stop_by = datetime('now', '+45 days')
     WHERE consumer_id = ? AND category = ? AND revoked_at IS NULL`
  ).bind(consumerId, category).run();
}
```

```sql
CREATE TABLE IF NOT EXISTS montana_sensitive_consent (
  id           TEXT PRIMARY KEY,
  consumer_id  TEXT NOT NULL,
  category     TEXT NOT NULL,
  purpose      TEXT NOT NULL,
  consent_text TEXT NOT NULL,
  granted_at   TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
  revoked_at   TEXT,
  stop_by      TEXT,
  UNIQUE (consumer_id, category)
);
```

For a known child's sensitive data, use COPPA-compliant verifiable parental consent instead of the consumer's own consent. Consent obtained through a dark pattern is invalid, and the revocation mechanism must be at least as easy to use as the consent mechanism.

## 3. Minors: 13-15 Rule and Duty of Care

```typescript
// src/montana/minors.ts
export function mayTargetOrSellToMontanaTeen(input: {
  actualKnowledgeOrWillfulDisregard: boolean;
  age: number | null;
  consentObtained: boolean;
}): boolean {
  if (!input.actualKnowledgeOrWillfulDisregard || input.age === null) return true;
  // § 30-14-2812(2)(d): at least 13 but younger than 16 requires consent.
  if (input.age >= 13 && input.age < 16) return input.consentObtained;
  return true;
}

export function mayProcessMontanaMinorForAdsSaleOrProfiling(input: {
  knownOrWillfullyDisregardedMinor: boolean;
  consentObtained: boolean;
}): boolean {
  // § 30-14-2811(2)(a): without consent, no targeted advertising,
  // sale, or qualifying profiling of a known minor.
  return !input.knownOrWillfullyDisregardedMinor || input.consentObtained;
}

export const MONTANA_MINORS_ASSESSMENT_EFFECTIVE = '2025-10-01';
```

Also gate precise-geolocation collection from a known minor on necessity, minimum retention, and a collection signal visible to the minor for the duration of collection. Review any design feature that significantly increases, sustains, or extends a minor's use, and provide safeguards against unsolicited adult direct messages (excluding email and basic private direct messaging). The ad/sale/profiling limitations do not apply to a service used by and under the direction of an educational entity, such as a learning management system.

## 4. Opt-Out Signals and Authorized Agents

Section 30-14-2809(3)(b) requires the preference-signal route by 1 January 2025 for targeted advertising and sale, sent with the consumer's consent and meeting the listed criteria. The statute does not name Global Privacy Control; if you accept `Sec-GPC: 1`, treat it as one preference signal. The signal does not cover profiling.

```typescript
// src/montana/opt-out.ts
export type MontanaOptOutScope = 'sale' | 'targeted_advertising';

export function readMontanaOptOutSignal(
  request: Request
): MontanaOptOutScope[] | null {
  if (request.headers.get('Sec-GPC') !== '1') return null;
  return ['sale', 'targeted_advertising'];
}

export async function isMontanaOptedOut(
  env: Env,
  consumerId: string,
  scope: MontanaOptOutScope
): Promise<boolean> {
  const row = await env.DB.prepare(
    `SELECT 1 FROM montana_opt_out
     WHERE consumer_id = ? AND scope = ?
     LIMIT 1`
  ).bind(consumerId, scope).first();
  return row !== null;
}
```

```sql
CREATE TABLE IF NOT EXISTS montana_opt_out (
  consumer_id TEXT NOT NULL,
  scope       TEXT NOT NULL CHECK (scope IN ('sale', 'targeted_advertising')),
  source      TEXT NOT NULL,
  recorded_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
  PRIMARY KEY (consumer_id, scope)
);
```

Do not store a combined `sale_and_targeted_advertising` scope or treat it as a profiling opt-out. If a signal conflicts with a controller-specific setting or a bona fide loyalty programme, comply with the signal; the controller may notify the consumer and offer a choice. Authorized agents under § 30-14-2809(1)-(2) may submit opt-outs for any purpose in § 30-14-2808(1)(e), and the controller must comply if it can verify the consumer's identity and the agent's authority with commercially reasonable effort.

## 5. Consumer Rights and Appeals

```typescript
// src/montana/rights.ts
export const MONTANA_RESPONSE_DAYS = 45;
export const MONTANA_EXTENSION_DAYS = 45;
export const MONTANA_APPEAL_RESPONSE_DAYS = 60;

export async function fileMontanaAppeal(
  env: Env,
  requestId: string,
  explanation: string
): Promise<{ appealId: string; respondBy: string }> {
  const appealId = crypto.randomUUID();
  const respondBy = new Date(
    Date.now() + MONTANA_APPEAL_RESPONSE_DAYS * 86_400_000
  ).toISOString();

  await env.DB.prepare(
    `INSERT INTO montana_appeal
       (appeal_id, request_id, explanation, filed_at, respond_by)
     VALUES (?, ?, ?, CURRENT_TIMESTAMP, ?)`
  ).bind(appealId, requestId, explanation, respondBy).run();

  return { appealId, respondBy };
}
```

```sql
CREATE TABLE IF NOT EXISTS montana_dsr (
  request_id  TEXT PRIMARY KEY,
  consumer_id TEXT NOT NULL,
  right       TEXT NOT NULL,
  status      TEXT NOT NULL DEFAULT 'open',
  received_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
  respond_by  TEXT NOT NULL,
  extended_by TEXT,
  denial_reason TEXT
);

CREATE TABLE IF NOT EXISTS montana_appeal (
  appeal_id   TEXT PRIMARY KEY,
  request_id  TEXT NOT NULL,
  explanation TEXT NOT NULL,
  filed_at    TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
  respond_by  TEXT NOT NULL,
  outcome     TEXT,
  responded_at TEXT
);
```

There is no fixed filing deadline for the consumer: § 30-14-2808(5) allows an appeal "within a reasonable period after" receipt of the decision. Once an appeal is received, the 60-day response clock starts. A denial must give the justification and appeal instructions within 45 days of the request. Do not disclose the information listed in § 30-14-2808(6); state that the controller collected that type of information instead.

## 6. Data Protection and Minors Assessments

```typescript
// src/montana/assessments.ts
export type MontanaAssessmentKind = 'general' | 'minors';

export type MontanaAssessmentTrigger =
  | 'targeted_advertising'
  | 'sale_of_personal_data'
  | 'profiling_qualifying_risk'
  | 'sensitive_data'
  | 'minors_heightened_risk';

export async function registerMontanaAssessment(
  env: Env,
  input: {
    assessmentId: string;
    kind: MontanaAssessmentKind;
    activity: MontanaAssessmentTrigger;
    purpose: string;
    risks: string;
    mitigations: string;
    netBenefitPositive: boolean;
    approvedBy: string;
    activityStartedAt: string;
  }
): Promise<void> {
  await env.DB.prepare(
    `INSERT OR REPLACE INTO montana_assessment
       (assessment_id, kind, activity, purpose, risks_identified,
        mitigations_applied, net_benefit_positive, approved_by,
        activity_started_at, completed_at)
     VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, CURRENT_TIMESTAMP)`
  ).bind(
    input.assessmentId,
    input.kind,
    input.activity,
    input.purpose,
    input.risks,
    input.mitigations,
    input.netBenefitPositive ? 1 : 0,
    input.approvedBy,
    input.activityStartedAt
  ).run();
}
```

```sql
CREATE TABLE IF NOT EXISTS montana_assessment (
  assessment_id        TEXT PRIMARY KEY,
  kind                 TEXT NOT NULL CHECK (kind IN ('general', 'minors')),
  activity             TEXT NOT NULL,
  purpose              TEXT NOT NULL,
  risks_identified     TEXT NOT NULL,
  mitigations_applied  TEXT NOT NULL,
  net_benefit_positive INTEGER NOT NULL,
  approved_by          TEXT NOT NULL,
  activity_started_at  TEXT NOT NULL,
  completed_at         TEXT NOT NULL
);
```

A general assessment under § 30-14-2814 applies only to processing activities created or generated after 1 January 2025. A minors assessment under § 30-14-2819 applies to activities on or after 1 October 2025, must be reviewed on a material change, must be retained for the longer of three years after processing ceases or after the controller stops offering the service, and must be accompanied by a mitigation or elimination plan if it finds a heightened risk. Both are confidential and exempt from FOIA but must be produced to the Attorney General in an investigation.

## Anti-patterns

- **Using 50,000 or 25,000 as the applicability threshold** — SB 297 lowered the thresholds to 25,000 consumers or 15,000 consumers plus more than 25% revenue on 1 October 2025.
- **Assuming the minors duties need a threshold** — §§ 30-14-2811, 30-14-2818 and 30-14-2819 apply to any person doing business in or intentionally targeting Montana residents.
- **Describing Global Privacy Control as the named statutory mechanism** — § 30-14-2809(3) requires a consent-based opt-out preference signal meeting statutory criteria and does not name GPC.
- **Storing one combined opt-out scope that also blocks profiling** — the signal covers targeted advertising and sale; profiling is a separate § 30-14-2808(1)(e)(iii) opt-out.
- **Treating the 60-day appeal deadline as a consumer filing window** — it is the controller's response deadline measured from receipt of the appeal; the consumer may appeal within a reasonable period after the decision.
- **Requiring proof that an assessment was completed before processing began** — § 30-14-2814 requires assessments for covered activities but does not state a "before processing" deadline; record completion and apply the non-retroactivity date.
- **Skipping a minors assessment because a general assessment exists** — § 30-14-2819 adds separate content, review, three-year retention, and mitigation-plan duties.
- **Claiming a 30-day cure** — the 2025 Act removed the former cure; the cross-reference in § 30-14-2820(2) is a drafting anomaly.

## Gotchas

- **Two commencement dates**: SB 384 on 1 October 2024 and SB 297 on 1 October 2025. The online MCA text is the 2025 version; old summaries may describe 2023 text.
- **Sensitive data includes sex life and data of a known child**, not just health/race/biometrics; precise geolocation uses a 1,750-foot radius.
- **Revocation has a hard 45-day stop**: storing a revocation timestamp without a `stop_by` deadline schedules the obligation out of existence in practice.
- **13- to 15-year-olds need consent for targeted advertising and sale**; separate § 30-14-2811 duties apply to known minors under 18.
- **The nonprofit exemption is narrow**: only a nonprofit established to detect and prevent insurance fraud. Do not reuse a generic nonprofit flag.
- **Employee, applicant, agent and independent-contractor role data is exempt** under § 30-14-2804; do not confuse consumer accounts with employment records.
- **No private right of action**: § 30-14-2817(5) leaves enforcement to the Attorney General under Title 30, chapter 14, parts 1 and 2.
- **Assessments are confidential and FOIA-exempt** but must be produced in an investigation; keep them in restricted storage.

## Verification

```sql
-- Active sensitive consents by category
SELECT consumer_id, category, granted_at
FROM montana_sensitive_consent
WHERE revoked_at IS NULL
ORDER BY granted_at DESC
LIMIT 20;

-- Revocations whose 45-day stop deadline has passed
SELECT consumer_id, category, revoked_at, stop_by
FROM montana_sensitive_consent
WHERE revoked_at IS NOT NULL
  AND stop_by < datetime('now')
  AND stop_by IS NOT NULL;

-- Open rights requests at or past the 45-day due date
SELECT request_id, right, respond_by
FROM montana_dsr
WHERE status = 'open'
  AND respond_by < datetime('now');

-- Appeals approaching the 60-day response date
SELECT appeal_id, request_id, respond_by
FROM montana_appeal
WHERE responded_at IS NULL
  AND respond_by < datetime('now', '+7 days');

-- Assessment coverage by kind and trigger
SELECT kind, activity, COUNT(*) AS total
FROM montana_assessment
GROUP BY kind, activity;
```

## Related

- [Connecticut CTDPA Data Rights — Cloudflare Workers](connecticut-ctdpa-data-rights-workers.md)
- [VCDPA Virginia Consumer Data Protection — Cloudflare Workers](vcdpa-virginia-consumer-data-protection-workers.md)
- [US State Privacy Laws 2026 — Multi-State Compliance for Developers](us-state-privacy-laws-2026-multi-state-compliance.md)
- [GDPR Consent Management on Cloudflare Workers — TCF 2.0 at the Edge](gdpr-consent-management-cloudflare-workers.md)
- [Cookie Consent Management Platform — Cloudflare Workers](cookie-consent-management-platform.md)
- [Maryland Online Data Privacy Act — Workers & D1 Compliance](maryland-modpa-workers-d1.md)
- [Minnesota Consumer Data Privacy Act — Workers & D1 Compliance](minnesota-mcdpa-workers-d1.md)

## Sources

- Montana Code Annotated, Title 30, chapter 14, part 28 — Consumer Data Privacy Act index: https://mca.legmt.gov/bills/mca/title_0300/chapter_0140/part_0280/sections_index.html
- Mont. Code Ann. § 30-14-2802 (definitions): https://mca.legmt.gov/bills/mca/title_0300/chapter_0140/part_0280/section_0020/0300-0140-0280-0020.html
- Mont. Code Ann. § 30-14-2803 (applicability): https://mca.legmt.gov/bills/mca/title_0300/chapter_0140/part_0280/section_0030/0300-0140-0280-0030.html
- Mont. Code Ann. § 30-14-2808 (consumer rights, appeals): https://mca.legmt.gov/bills/mca/title_0300/chapter_0140/part_0280/section_0080/0300-0140-0280-0080.html
- Mont. Code Ann. § 30-14-2809 (authorized agent, opt-out signals): https://mca.legmt.gov/bills/mca/title_0300/chapter_0140/part_0280/section_0090/0300-0140-0280-0090.html
- Mont. Code Ann. § 30-14-2811 (minors duty of care): https://mca.legmt.gov/bills/mca/title_0300/chapter_0140/part_0280/section_0110/0300-0140-0280-0110.html
- Mont. Code Ann. § 30-14-2812 (controller duties): https://mca.legmt.gov/bills/mca/title_0300/chapter_0140/part_0280/section_0120/0300-0140-0280-0120.html
- Mont. Code Ann. § 30-14-2814 (data protection assessments): https://mca.legmt.gov/bills/mca/title_0300/chapter_0140/part_0280/section_0140/0300-0140-0280-0140.html
- Mont. Code Ann. § 30-14-2817 (enforcement): https://mca.legmt.gov/bills/mca/title_0300/chapter_0140/part_0280/section_0170/0300-0140-0280-0170.html
- Mont. Code Ann. § 30-14-2819 (minors assessments): https://mca.legmt.gov/bills/mca/title_0300/chapter_0140/part_0280/section_0190/0300-0140-0280-0190.html
- Mont. Code Ann. § 30-14-2820 (civil penalty, injunction): https://mca.legmt.gov/bills/mca/title_0300/chapter_0140/part_0280/section_0200/0300-0140-0280-0200.html
- Cloudflare D1 documentation: https://developers.cloudflare.com/d1/
