# ccpa-opt-out

**Issue:** California Consumer Privacy Act opt-out implementation
**Date:** 2026-08-09
**Status:** documented

## Status correction

Corrected on 2026-12-25 against the California Consumer Privacy Act (Civ. Code §§ 1798.100–1798.199.100) as effective 1 January 2026, the CCPA regulations (Cal. Code Regs. tit. 11, §§ 7000–7304) as effective 29 October 2026, CalPrivacy's 2026 and 2027 monetary-threshold tables, SB 923 (Stats. 2026 ch. 482), AB 566 (Stats. 2025 ch. 465, the California Opt Me Out Act) and the CPPA's 4 December 2026 opt-out preference signal rulemaking proposal.

Earlier revisions reduced the CCPA to three rights; treated the GPC header as expressly named in the current regulation; said the 15-business-day clock starts when a signal is detected in logs; put the "Do Not Sell or Share" link only in the website footer and required it on every page; allowed a 12-month opt-out expiry with re-consent; used $25,000,000 / 50,000 thresholds; omitted the 2026 and 2027 CPI adjustments; conflated sale and sharing; omitted the Alternative Opt-out Link and frictionless route; and pointed at a non-existent region-matrix card and an outdated Attorney General page. Corrected positions:

- **Rights and scope**: the CCPA grants the rights to know (categories and specific pieces), delete, correct, opt out of sale or sharing, limit the use and disclosure of sensitive personal information, and be free from retaliation, plus ADMT access and opt-out where Article 11 applies. Thresholds are $26,625,000 gross revenue for 2025–2026 ($28,488,750 from 1 January 2027), buying/selling/sharing personal information of 100,000 or more consumers or households annually, or deriving 50% or more of annual revenue from selling or sharing; a for-profit entity must also do business in California and collect personal information or set purposes and means.
- **Opt-out clock and verification (§ 7026)**: a business must cease selling and sharing as soon as feasibly possible and no later than 15 business days from the date it receives the request; the count runs from receipt, not from a later log import or batch detection. No account, no verifiable consumer request and no information beyond what is necessary to direct the business to stop selling or sharing may be required; if the request needs identifying information, the business may ask, but must comply without it where possible. A good-faith, reasonable and documented belief that the request is fraudulent allows denial only with an explanation of why. A business must notify all third parties to whom it sold or shared the information after the request was submitted and before compliance, directing them to comply and forward the request (§ 7026(f)(2)), and must provide a way for the consumer to confirm processing (§ 7026(g)).
- **Opt-out preference signals (§ 7025)**: a business that sells or shares must process any signal meeting § 7025(b): a format commonly used and recognized by businesses (the example is an HTTP header field or JavaScript object), sent by a platform, technology or mechanism that makes the opt-out purpose clear in its configuration or public disclosures (the disclosure need not be California-tailored). The signal is a valid opt-out for that browser or device and any associated consumer profile, including pseudonymous profiles; if the consumer is known, it also applies to the consumer. No additional information beyond what is necessary to send the signal may be required, optional information may be offered solely to facilitate the request, and any information provided may not be used, disclosed or retained for another purpose. The business and the signal provider may not use, disclose or retain information collected with the signal for any purpose other than sending or processing the signal. The current regulation does not expressly name GPC; GPC is a commonly deployed signal that meets § 7025(b) and CPPA treats it as a valid opt-out preference signal. CPPA's December 2026 proposal would expressly identify GPC, pseudonymous profiles, cookie syncing and browser features, and would require honoring signals before deploying tracking used for sale or sharing; it is not final on 25 December 2026.
- **Frictionless processing and links (§ 7025(e)–(g); § 7013)**: a business chooses either (1) processing opt-out preference signals and providing the "Do Not Sell or Share My Personal Information" and "Limit the Use of My Sensitive Personal Information" links or the Alternative Opt-out Link, or (2) frictionless signal processing without those links if the privacy policy contains the right description, frictionless statement, implementation instructions and other-method instructions, and the signal fully effectuates the request. Frictionless means no fee or valuable consideration, no change to the product or service experience, and no notification, pop-up, text, graphic, animation, sound, video or interstitial content in response; displaying that the signal was honored is allowed. The "Do Not Sell or Share My Personal Information" link is conspicuous at the header or footer of the business's homepage(s), leads to the Notice of Right to Opt-out or directly effectuates opt-out; the Alternative Opt-out Link is titled "Your Privacy Choices" or "Your California Privacy Choices" with the opt-out icon adjacent, at the header or footer of the homepage(s), and covers both opt-out and limit rights. A business that neither sells nor shares need not post the notice or link if its privacy policy says so (§ 7013(g)); it must still post a Notice of Right to Opt-out when it sells or shares.
- **No opt-out expiry**: a 12-month lifetime for an opt-out is wrong. The request remains effective until the consumer affirmatively consents again; the business must wait at least 12 months from the date of the opt-out request before asking an opted-out consumer to consent to sale or sharing (§ 7026(k)). The 24-month period in § 7101 is the minimum retention period for request records, not an opt-out lifetime.
- **Sensitive PI and minors**: sensitive personal information is governed by the right to limit, not a general opt-in. The statutory categories include government identifiers, account credentials, precise geolocation, protected characteristics, communications contents, genetic data, neural data, biometric data used for unique identification, health data and sex-life or sexual-orientation data, plus the personal information of consumers the business has actual knowledge are under 16 (wilful disregard is deemed actual knowledge). A business that uses or discloses SPI only for § 7027(m) purposes, or only without inferring characteristics, and says so in its privacy policy need not post the limit notice or link (§ 7014(g)). Sale or sharing of a consumer under 16 requires affirmative authorization from a consumer aged 13–16 or a parent or guardian for a consumer under 13; the business may not sell or share if it wilfully disregards age.
- **Enforcement and 2027 laws**: CPPA and the Attorney General both enforce; there is no mandatory 30-day cure and no private right of action except the § 1798.150 data breach action. Penalties are $2,663 per violation and $7,988 for an intentional violation or one involving a consumer the violator knows is under 16 for 2025–2026, rising to $2,849 and $8,547 from 1 January 2027. SB 923 from 1 January 2027 expands deletion to information collected "from or about" a consumer and adds an online request method for exclusively online businesses with a direct relationship. AB 566, operative 1 January 2027, requires a business that develops or maintains a browser to include consumer-configurable opt-out preference signal functionality and public disclosures about how it works.
- **Code and links**: replaced the IP-keyed opt-out write and 12-month assumptions with a profile-keyed D1 schema that has no expiry, records third-party notices and OOPS decisions, and models link/frictionless configuration; fixed the broken region-matrix link; expanded official sources to the current statute, regulations, W3C specification and CPPA rulemaking page.

## Symptom / Use-case

A California consumer clicks "Do Not Sell or Share My Personal Information", opens an account preference, or arrives with `Sec-GPC: 1`. You need to apply the opt-out to the browser or device and any associated pseudonymous profile (and the known consumer, if known), stop sale and sharing across downstream tags and third parties within 15 business days, confirm the status without a pop-up, and keep the choice until the consumer affirmatively consents after at least 12 months. A review finds a 12-month expiry, a footer link on every page that does not match § 7013, an IP-keyed opt-out store, or a privacy policy that omits the required signal-processing explanation.

## Context

Key 2026 requirements in force on 25 December 2026:

- **Trigger**: the business sells or shares personal information, even if no money changes hands and the sharing is for cross-context behavioral advertising.
- **Honor**: as soon as feasible and no later than 15 business days from receipt; no account or identity verification; minimal extra information; status confirmation available.
- **Signals**: process § 7025(b)-compliant opt-out preference signals for the browser or device, associated pseudonymous profiles and, if known, the consumer; GPC is a common HTTP-header signal and the current rule text describes header or JavaScript formats without naming it.
- **Links**: "Do Not Sell or Share My Personal Information" or "Your Privacy Choices" / "Your California Privacy Choices" with icon, at the header or footer of homepage(s); frictionless route may omit links only with the full privacy-policy disclosures.
- **Persistence**: no expiry; wait at least 12 months before asking to opt back in; keep § 7101 request records at least 24 months.
- **2027**: AB 566 browser signal functionality becomes operative 1 January 2027; SB 923 expands deletion and intake methods.

---

## 1. Scope, Thresholds and Opt-Out Clock

```typescript
// src/california/opt-out-scope.ts
export interface BusinessThresholdFacts {
  forProfit: boolean;
  doesBusinessInCalifornia: boolean;
  collectsPiOrDeterminesPurposesAndMeans: boolean;
  annualGrossRevenueUsd: number;
  annualConsumersOrHouseholdsPiVolume: number;
  annualRevenueShareFromSaleOrSharing: number;
}

export function isCcpaBusiness2026(facts: BusinessThresholdFacts): boolean {
  if (!facts.forProfit || !facts.doesBusinessInCalifornia) return false;
  if (!facts.collectsPiOrDeterminesPurposesAndMeans) return false;
  return (
    facts.annualGrossRevenueUsd > 26_625_000 ||
    facts.annualConsumersOrHouseholdsPiVolume >= 100_000 ||
    facts.annualRevenueShareFromSaleOrSharing >= 0.5
  );
}

export function addDays(date: string, days: number): string {
  const value = new Date(`${date}T00:00:00Z`);
  value.setUTCDate(value.getUTCDate() + days);
  return value.toISOString().slice(0, 10);
}

export function addBusinessDays(
  date: string,
  days: number,
  holidays: ReadonlySet<string> = new Set<string>(),
): string {
  let remaining = days;
  let current = date;
  while (remaining > 0) {
    current = addDays(current, 1);
    const weekday = new Date(`${current}T00:00:00Z`).getUTCDay();
    if (weekday !== 0 && weekday !== 6 && !holidays.has(current)) {
      remaining -= 1;
    }
  }
  return current;
}

export function optOutComplianceDeadline(
  receivedAt: string,
  holidays: ReadonlySet<string> = new Set<string>(),
): string {
  return addBusinessDays(receivedAt, 15, holidays);
}

export function addMonths(date: string, months: number): string {
  const [year, month, day] = date.split('-').map(Number);
  const targetMonthIndex = month - 1 + months;
  const targetYear = year + Math.floor(targetMonthIndex / 12);
  const normalizedMonth = ((targetMonthIndex % 12) + 12) % 12;
  const lastDay = new Date(Date.UTC(targetYear, normalizedMonth + 1, 0)).getUTCDate();
  const clampedDay = Math.min(day, lastDay);
  return `${targetYear}-${String(normalizedMonth + 1).padStart(2, '0')}-${String(clampedDay).padStart(2, '0')}`;
}

export function reaskDateForOptOut(requestDate: string): string {
  return addMonths(requestDate, 12);
}

export function mayAskToOptBackIn(requestDate: string, askDate: string): boolean {
  return askDate >= reaskDateForOptOut(requestDate);
}
```

The deadline helper counts business days from the date the request is received; supply the California and federal holiday set used by your operation. The 12-month date is the earliest date on which the business may ask an opted-out consumer to consent; it does not expire or clear the opt-out record.

## 2. Required Links, Notice and Frictionless Route

```typescript
// src/california/opt-out-links.ts
export type LinkMode =
  | 'do_not_sell_or_share_link'
  | 'alternative_opt_out_link'
  | 'frictionless_no_link';

export interface LinkConfiguration {
  sellsOrShares: boolean;
  statesNoSaleOrShareInPrivacyPolicy: boolean;
  preferredLink: 'do_not_sell_or_share_link' | 'alternative_opt_out_link';
  privacyPolicyHasRightDescription: boolean;
  privacyPolicyHasFrictionlessStatement: boolean;
  privacyPolicyHasImplementationInstructions: boolean;
  privacyPolicyHasOtherMethodInstructions: boolean;
  signalFullyEffectuatesRequest: boolean;
  noticeOfRightToOptOutPosted: boolean;
  premiumOrChangedExperienceForSignalUsers: boolean;
  popupShownForSignal: boolean;
}

export function requiredLinkMode(config: LinkConfiguration): {
  linkRequired: boolean;
  mode: LinkMode | null;
  gaps: string[];
} {
  const gaps: string[] = [];
  if (!config.sellsOrShares) {
    if (!config.statesNoSaleOrShareInPrivacyPolicy) {
      gaps.push('privacy policy must state that the business does not sell or share');
    }
    return { linkRequired: false, mode: null, gaps };
  }
  if (!config.noticeOfRightToOptOutPosted) {
    gaps.push('Notice of Right to Opt-out of Sale/Sharing must be posted');
  }
  const frictionlessOk =
    config.privacyPolicyHasRightDescription &&
    config.privacyPolicyHasFrictionlessStatement &&
    config.privacyPolicyHasImplementationInstructions &&
    config.privacyPolicyHasOtherMethodInstructions &&
    config.signalFullyEffectuatesRequest &&
    !config.premiumOrChangedExperienceForSignalUsers &&
    !config.popupShownForSignal;
  if (frictionlessOk) {
    return { linkRequired: false, mode: 'frictionless_no_link', gaps };
  }
  return { linkRequired: true, mode: config.preferredLink, gaps };
}
```

The "Do Not Sell or Share My Personal Information" link carries that exact title, is conspicuous at the header or footer of the business's homepage(s), and either opens the Notice of Right to Opt-out of Sale/Sharing or immediately effectuates opt-out. The Alternative Opt-out Link is the only permissible substitute for the two separate links: title "Your Privacy Choices" or "Your California Privacy Choices", opt-out icon adjacent, header or footer of homepage(s), and a page covering both opt-out and limit. If clicking the main link immediately effectuates opt-out, or the business processes signals frictionlessly without a link, § 7013(e)(1) requires the Notice of Right to Opt-out to appear in the privacy policy. A business that neither sells nor shares and says so in its privacy policy need not post the notice or link (§ 7013(g)).

## 3. OOPS and Global Privacy Control Handling

```typescript
// src/california/opt-out-signal.ts
export interface OopsObservation {
  secGpcHeader: string | null;
  globalPrivacyControlJs: boolean | null;
  otherRecognizedSignal: boolean;
  senderDisclosesOptOutEffect: boolean;
  knownConsumerRef: string | null;
  existingPseudonymousProfileRef: string | null;
  businessSpecificSettingAllowsSale: boolean;
  consumerConsentedAfterConflict: boolean;
}

export interface OopsDecision {
  validSignal: boolean;
  appliesToBrowserOrDevice: boolean;
  appliesToPseudonymousProfile: boolean;
  appliesToKnownConsumer: boolean;
  mayIgnoreForKnownConsumer: boolean;
  mustDisplayHonoredStatus: boolean;
  mustNotShowPopup: boolean;
}

export function decideOops(observation: OopsObservation): OopsDecision {
  const gpc = observation.secGpcHeader === '1' || observation.globalPrivacyControlJs === true;
  const signalPresent = gpc || observation.otherRecognizedSignal;
  const validSignal = signalPresent && observation.senderDisclosesOptOutEffect;
  const conflictConsent =
    observation.businessSpecificSettingAllowsSale &&
    observation.consumerConsentedAfterConflict &&
    observation.knownConsumerRef !== null;
  return {
    validSignal,
    appliesToBrowserOrDevice: validSignal,
    appliesToPseudonymousProfile:
      validSignal && observation.existingPseudonymousProfileRef !== null,
    appliesToKnownConsumer:
      validSignal && observation.knownConsumerRef !== null && !conflictConsent,
    mayIgnoreForKnownConsumer: validSignal && conflictConsent,
    mustDisplayHonoredStatus: validSignal,
    mustNotShowPopup: true,
  };
}

export function optOutSourceForSignal(observation: OopsObservation): 'gpc' | 'other_oops' {
  return observation.secGpcHeader === '1' || observation.globalPrivacyControlJs === true
    ? 'gpc'
    : 'other_oops';
}
```

GPC is sent by browsers and extensions as `Sec-GPC: 1` and exposed in page script as `navigator.globalPrivacyControl`; the W3C specification is the reference implementation. Current § 7025(b) requires a commonly used and recognized format and describes an HTTP header field or JavaScript object as examples; CPPA treats GPC as a valid opt-out preference signal, and its 4 December 2026 notice proposes to name GPC expressly. Do not treat Do Not Track as an equivalent signal: § 7025(b)(2) requires the sender to make clear in its configuration or public disclosures that using the signal is meant to opt the consumer out of sale and sharing. Do not condition processing on the consumer's IP country or state; the sender disclosure need not be California-tailored.

If the signal conflicts with a business-specific setting that allows sale or sharing, § 7025(c)(3) still requires processing the signal; the business may notify the consumer and seek consent under § 7004, and if the consumer consents it may ignore the signal for as long as the consumer is known while displaying the choice status. For a known consumer, the later absence of a signal is not consent to opt back in. Never require an account, never persist raw IP or derive an identifier from IP plus User-Agent fingerprinting, and never use information collected through the signal for any purpose other than processing it.

## 4. Request Persistence, Third-Party Notice and Records

```sql
CREATE TABLE IF NOT EXISTS ca_opt_out_request (
  id TEXT PRIMARY KEY,
  profile_ref TEXT NOT NULL,
  request_date TEXT NOT NULL,
  received_at TEXT NOT NULL,
  source TEXT NOT NULL CHECK (
    source IN (
      'do_not_sell_or_share_link', 'alternative_opt_out_link',
      'privacy_policy_form', 'gpc', 'other_oops', 'account_setting',
      'email', 'phone', 'mail', 'in_person'
    )
  ),
  comply_due_at TEXT NOT NULL,
  ceased_sale_share_at TEXT,
  status TEXT NOT NULL CHECK (status IN ('pending', 'honored', 'fraud_denied')),
  fraud_explanation TEXT,
  reask_eligible_at TEXT,
  opt_in_at TEXT,
  updated_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX IF NOT EXISTS idx_ca_opt_out_request_profile
  ON ca_opt_out_request(profile_ref, status);

CREATE TABLE IF NOT EXISTS ca_opt_out_third_party_notice (
  id TEXT PRIMARY KEY,
  request_id TEXT NOT NULL REFERENCES ca_opt_out_request(id),
  third_party_ref TEXT NOT NULL,
  sold_or_shared_between_request_and_compliance INTEGER NOT NULL CHECK (
    sold_or_shared_between_request_and_compliance IN (0, 1)
  ),
  noticed_at TEXT,
  forwarded_to_other_recipients INTEGER NOT NULL DEFAULT 0 CHECK (
    forwarded_to_other_recipients IN (0, 1)
  ),
  acknowledged_at TEXT
);

CREATE TABLE IF NOT EXISTS ca_opt_out_signal_observation (
  id TEXT PRIMARY KEY,
  observed_at TEXT NOT NULL,
  signal_kind TEXT NOT NULL CHECK (
    signal_kind IN ('gpc_header', 'gpc_js_api', 'other_oops')
  ),
  decision TEXT NOT NULL CHECK (
    decision IN (
      'honored', 'not_applicable_no_sale_share',
      'conflict_consent_exception', 'invalid_sender_disclosure'
    )
  ),
  pseudonymous_profile_ref TEXT,
  known_consumer_ref TEXT,
  popup_or_banner_shown INTEGER NOT NULL DEFAULT 0 CHECK (popup_or_banner_shown = 0),
  fee_charged INTEGER NOT NULL DEFAULT 0 CHECK (fee_charged = 0)
);

CREATE TABLE IF NOT EXISTS ca_opt_out_link_config (
  id INTEGER PRIMARY KEY CHECK (id = 1),
  sells_or_shares INTEGER NOT NULL CHECK (sells_or_shares IN (0, 1)),
  states_no_sale_or_share_in_privacy_policy INTEGER NOT NULL CHECK (
    states_no_sale_or_share_in_privacy_policy IN (0, 1)
  ),
  link_mode TEXT NOT NULL CHECK (
    link_mode IN (
      'do_not_sell_or_share_link', 'alternative_opt_out_link',
      'frictionless_no_link', 'no_link_no_sale'
    )
  ),
  do_not_sell_link_present INTEGER NOT NULL CHECK (do_not_sell_link_present IN (0, 1)),
  alternative_link_present INTEGER NOT NULL CHECK (alternative_link_present IN (0, 1)),
  notice_right_to_opt_out_posted INTEGER NOT NULL CHECK (notice_right_to_opt_out_posted IN (0, 1)),
  frictionless_conditions_met INTEGER NOT NULL CHECK (frictionless_conditions_met IN (0, 1)),
  updated_at TEXT NOT NULL
);
```

```typescript
// src/california/opt-out-persist.ts
export interface Env {
  DB: D1Database;
}

export interface OptOutRecordInput {
  profileRef: string;
  requestDate: string;
  receivedAt: string;
  complyDueAt: string;
  source: string;
}

export async function upsertOptOut(
  env: Env,
  input: OptOutRecordInput,
): Promise<void> {
  const id = crypto.randomUUID();
  await env.DB.prepare(
    `INSERT INTO ca_opt_out_request
       (id, profile_ref, request_date, received_at, source, comply_due_at,
        reask_eligible_at, status, updated_at)
     VALUES (?, ?, ?, ?, ?, ?, ?, 'pending', datetime('now'))`,
  ).bind(
    id,
    input.profileRef,
    input.requestDate,
    input.receivedAt,
    input.source,
    input.complyDueAt,
    reaskDateForOptOut(input.requestDate),
  ).run();
}

export async function markHonored(
  env: Env,
  requestId: string,
  ceasedAt: string,
): Promise<void> {
  await env.DB.prepare(
    `UPDATE ca_opt_out_request
     SET status = 'honored', ceased_sale_share_at = ?, updated_at = datetime('now')
     WHERE id = ? AND status = 'pending'`,
  ).bind(ceasedAt, requestId).run();
}

export async function recordThirdPartyNotice(
  env: Env,
  notice: {
    requestId: string;
    thirdPartyRef: string;
    soldOrSharedBetweenRequestAndCompliance: boolean;
    noticedAt: string;
    forwardedToOtherRecipients: boolean;
  },
): Promise<void> {
  await env.DB.prepare(
    `INSERT INTO ca_opt_out_third_party_notice
       (id, request_id, third_party_ref,
        sold_or_shared_between_request_and_compliance, noticed_at,
        forwarded_to_other_recipients)
     VALUES (?, ?, ?, ?, ?, ?)`,
  ).bind(
    crypto.randomUUID(),
    notice.requestId,
    notice.thirdPartyRef,
    notice.soldOrSharedBetweenRequestAndCompliance ? 1 : 0,
    notice.noticedAt,
    notice.forwardedToOtherRecipients ? 1 : 0,
  ).run();
}

export async function optOutStatus(
  env: Env,
  profileRef: string,
): Promise<{ optedOut: boolean; honoredAt: string | null; reaskEligibleAt: string | null }> {
  const row = await env.DB.prepare(
    `SELECT ceased_sale_share_at, reask_eligible_at
     FROM ca_opt_out_request
     WHERE profile_ref = ? AND status = 'honored' AND opt_in_at IS NULL
     ORDER BY received_at DESC
     LIMIT 1`,
  ).bind(profileRef).first<{
    ceased_sale_share_at: string | null;
    reask_eligible_at: string | null;
  }>();
  return {
    optedOut: row !== null,
    honoredAt: row?.ceased_sale_share_at ?? null,
    reaskEligibleAt: row?.reask_eligible_at ?? null,
  };
}
```

There is no expiry column and no TTL cleanup. An opt-out stays honored until the consumer affirmatively opts in again through a documented consent flow with a null `opt_in_at` cleared only after that event. The re-ask date controls when a solicitation is permitted; it does not reopen sale or sharing. Under § 7026(f)(2), notice must go to every third party that received the consumer's information after the request was submitted and before compliance, and the notice must direct the third party to comply and forward the request to anyone to whom it made the information available during that period. Under § 7026(e), a fraudulent-request denial requires a good-faith, reasonable and documented belief and an explanation to the requester.

## 5. Sensitive PI, Minors and Non-Retaliation

```typescript
// src/california/opt-out-other-rights.ts
export interface SpiProcessingDecision {
  categoryIsSpi: boolean;
  purposePermittedUnder7027m: boolean;
  infersCharacteristics: boolean;
}

export function spiLimitLinkNeeded(input: SpiProcessingDecision): boolean {
  if (!input.categoryIsSpi) return false;
  return !(input.purposePermittedUnder7027m || !input.infersCharacteristics);
}

export interface MinorSaleRequest {
  consumerAge: number | null;
  knowsUnder16: boolean;
  wilfullyDisregardsAge: boolean;
  consumerAffirmativeAuthorization: boolean;
  parentOrGuardianAuthorization: boolean;
}

export function canSellOrShareMinorPi(input: MinorSaleRequest): boolean {
  if (!input.knowsUnder16 && !input.wilfullyDisregardsAge) return true;
  if (input.consumerAge === null) return false;
  if (input.consumerAge >= 16) return true;
  if (input.consumerAge >= 13) return input.consumerAffirmativeAuthorization;
  return input.parentOrGuardianAuthorization;
}

export function retaliatoryPriceChangeAllowed(
  exercisedRight: boolean,
): boolean {
  return !exercisedRight;
}
```

The opt-out flow must never require an account or verification, must not charge a fee or change the service experience for signal users in the frictionless route, and must not retaliate against a consumer for exercising any CCPA right. Sensitive personal information is not an opt-in right: limit use and disclosure to the purposes necessary to provide requested goods or services and the § 7027(m) exceptions, post the limit link or Alternative Opt-out Link when the business uses or discloses SPI for other purposes, and state the exemptions in the privacy policy when § 7014(g) applies. If the business also uses ADMT to make significant decisions, implement the separate Article 11 notice, opt-out and access flows.

## Anti-patterns

- **Using a 12-month opt-out TTL** — the choice has no expiration; the 12 months is a waiting period before asking the consumer to opt back in.
- **Setting a cookie on GPC and relying on it alone** — process the signal on each request for the browser or device and any associated pseudonymous profile, and do not require a cookie for the signal to work.
- **Deriving a user ID from IP plus User-Agent** — fingerprinting from the signal creates a new tracking identifier and conflicts with the § 7025(c)(2)/(d) minimal-use rule.
- **Injecting the opt-out link on every page footer** — § 7013(c) requires a conspicuous link at the header or footer of the homepage(s), not an arbitrary every-page footer.
- **Putting only "Do Not Sell My Personal Information"** — the required title is "Do Not Sell or Share My Personal Information" (or the Alternative Opt-out Link with its exact titles and icon).
- **Showing a cookie banner or discount pop-up in response to GPC** — the frictionless route prohibits notifications, pop-ups or changed experience; a status display is permitted.
- **Ignoring a signal because the visitor is outside California** — do not gate signal processing on IP geolocation; comply with the § 7025(b) signal criteria and sender disclosures.
- **Using the old $25,000,000 / 50,000 thresholds** — apply the 2025–2026 and 2027 CPI-adjusted figures and the 50%-revenue test.

## Gotchas

- **The notice must still exist under frictionless processing** — § 7013(d) dispenses with the link, not the Notice of Right to Opt-out of Sale/Sharing.
- **A business-specific setting does not defeat the signal** — process it first, then notify the conflict and seek consent under § 7004 if the business wants to rely on the consumer's choice.
- **A known consumer's silence is not consent** — after a prior opt-out signal, the absence of a signal does not permit sale or sharing.
- **Third-party notice is time-bound but broad** — notify recipients who received the information after the request and before compliance, including the duty to forward.
- **Status confirmation is required** — § 7026(g) requires a way for the consumer to confirm the request was processed; "Opt-Out Request Honored" and a settings toggle are examples.
- **The 2027 changes are not optional preparation** — AB 566 makes browser opt-out functionality operative 1 January 2027; SB 923 changes deletion and intake methods from that date.
- **Records are not a backdoor to sale** — the § 7101 request record must be kept at least 24 months, must not be used for other purposes and must not be shared except to comply with a legal obligation.
- **The January 2027 GPC proposal is not law yet** — the current rule is § 7025(b) plus CPPA's existing position on GPC; track the rulemaking separately.

## Verification

```sql
-- Opt-out requests still pending beyond the 15-business-day deadline
SELECT id, profile_ref, source, received_at, comply_due_at, status
FROM ca_opt_out_request
WHERE status = 'pending'
  AND date('now') > comply_due_at
ORDER BY received_at;

-- Opt-outs that were given a re-ask date earlier than 12 months after the request
SELECT id, request_date, reask_eligible_at
FROM ca_opt_out_request
WHERE reask_eligible_at < date(request_date, '+12 months');

-- Third parties that received data in the interim and were not noticed
SELECT n.request_id, n.third_party_ref, n.noticed_at
FROM ca_opt_out_third_party_notice n
JOIN ca_opt_out_request r ON r.id = n.request_id
WHERE n.sold_or_shared_between_request_and_compliance = 1
  AND n.noticed_at IS NULL
  AND r.status = 'honored';

-- Signal observations showing a pop-up, banner or fee in response to a signal
SELECT id, observed_at, signal_kind, decision, popup_or_banner_shown, fee_charged
FROM ca_opt_out_signal_observation
WHERE popup_or_banner_shown = 1 OR fee_charged = 1;

-- Link configuration that claims frictionless mode without the conditions met
SELECT link_mode, sells_or_shares, notice_right_to_opt_out_posted, frictionless_conditions_met
FROM ca_opt_out_link_config
WHERE link_mode = 'frictionless_no_link'
  AND frictionless_conditions_met = 0;

-- Effective opt-out status for a profile (honored and not re-opted-in)
SELECT profile_ref, request_date, ceased_sale_share_at, reask_eligible_at, opt_in_at
FROM ca_opt_out_request
WHERE status = 'honored' AND opt_in_at IS NULL
ORDER BY request_date DESC;
```

## Related

- [CCPA/CPRA Consumer Rights Operations](ccpa-cpra-consumer-rights-operations.md)
- [CCPA Privacy Policy Requirements](ccpa-privacy-policy-requirements.md)
- [Workers CCPA GPC Header Opt-Out](workers-ccpa-opt-out-gpc-header.md)
- [Workers CCPA Opt-Out Handler](workers-ccpa-opt-out-handler.md)
- [California Opt-Out Preference Signal Processing Evidence](california-opt-out-preference-signal-processing-evidence.md)
- [California DROP Data-Broker Deletion Operations](california-drop-data-broker-deletion-operations.md)
- [CCPA Data Broker Registration](ccpa-data-broker-registration.md)
- [GDPR Article 17 Erasure](gdpr-article-17-erasure.md)

## Sources

- California Consumer Privacy Act statute effective 1 January 2026: https://cppa.ca.gov/pdf/20260101_ccpa_statute.pdf
- California Consumer Privacy Act statute effective 1 January 2027: https://cppa.ca.gov/regulations/pdf/20270101_ccpa_statute.pdf
- CCPA regulations effective 29 October 2026: https://privacy.ca.gov/wp-content/uploads/sites/357/2026/03/ccpa_regulations_eff_20260101-1.pdf
- 2025 CCPA updates, cyber, risk, ADMT and insurance regulations: https://cppa.ca.gov/regulations/pdf/ccpa_updates_cyber_risk_admt_appr_text.pdf
- CalPrivacy monetary thresholds in the CCPA: https://privacy.ca.gov/laws-and-regulations/monetary-thresholds-in-the-ccpa/
- CalPrivacy 2027 increases for CCPA fines and penalties: https://privacy.ca.gov/2026/12/california-privacy-protection-agency-announces-2027-increases-for-ccpa-fines-and-penalties/
- W3C Global Privacy Control specification: https://www.w3.org/TR/gpc/
- Global Privacy Control project: https://globalprivacycontrol.org/
- CalPrivacy opt-out preference signals rulemaking: https://privacy.ca.gov/laws-and-regulations/oops/
- CPPA notice of proposed rulemaking for OOPS: https://cppa.ca.gov/regulations/pdf/nopa_oops.pdf
- CalPrivacy OOPS announcement, 4 December 2026: https://privacy.ca.gov/2026/12/calprivacy-releases-notice-of-proposed-regulatory-action-for-opt-out-preference-signals-oops/
- AB 566 California Opt Me Out Act, Civil Code § 1798.136: https://leginfo.legislature.ca.gov/faces/codes_displaySection.xhtml?lawCode=CIV&sectionNum=1798.136
- AB 566 bill information: https://leginfo.legislature.ca.gov/faces/billNavClient.xhtml?bill_id=202520260AB566
- SB 923 bill information: https://leginfo.legislature.ca.gov/faces/billNavClient.xhtml?bill_id=202520260SB923
- CPPA general notices guide: https://cppa.ca.gov/pdf/general_notices.pdf
- California Legislative Information, Civil Code Title 1.81.5: https://leginfo.legislature.ca.gov/faces/codes_displayText.xhtml?article=&chapter=&division=3.&lawCode=CIV&part=4.&title=1.81.5
