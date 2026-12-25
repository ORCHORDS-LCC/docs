# California Opt-Out Preference Signal Processing Evidence

**Issue:** A business can expose a manual opt-out while failing to detect or consistently honor browser-based opt-out preference signals across domains, devices, and downstream recipients.

**Date:** 2026-08-18
**Author:** ORCHORDS
**Status:** draft

## Status correction

Corrected on 2026-12-25 against the California Consumer Privacy Act (Civ. Code §§ 1798.100–1798.199.100) as effective 1 January 2026, the CCPA regulations (Cal. Code Regs. tit. 11, §§ 7000–7304) as effective 29 October 2026, the W3C Global Privacy Control specification, AB 566 (Stats. 2025 ch. 465, the California Opt Me Out Act) and the CPPA's 4 December 2026 opt-out preference signal rulemaking proposal.

Earlier revisions listed four generic controls and two gotchas, did not state the § 7025(b) qualification criteria, the browser/device and pseudonymous-profile scope, the minimal-data and no-other-purpose limits, the link-versus-frictionless choice, the § 7026 timing/no-account/third-party/status rules, the no-expiry rule, the §§ 7051–7053 contract requirements, the § 7101 record-keeping rule, the § 7102 metrics rule, AB 566, or the pending CPPA proposal, and cited an outdated Attorney General page. Corrected positions:

- **Signal qualification (§ 7025(b))**: a business that sells or shares must process any opt-out preference signal in a format commonly used and recognized by businesses (the regulation's example is an HTTP header field or JavaScript object), sent by a platform, technology or mechanism that makes the opt-out purpose clear in its configuration or public disclosures, and processed in the required manner. The sender's disclosures need not be California-tailored. The current text does not expressly name Global Privacy Control; GPC is a common header-based signal that meets § 7025(b) and CalPrivacy treats it as valid. CPPA's December 2026 proposal would expressly name GPC and related browser and pseudonymous-profile mechanics; it is not final on 25 December 2026. Do Not Track is not a qualifying opt-out preference signal.
- **Scope and minimal data (§ 7025(c))**: a qualifying signal is a valid opt-out of sale and sharing for that browser or device and any consumer profile associated with it, including pseudonymous profiles; if the consumer is known, it also applies to the consumer. A business may not require information beyond what is needed to send the signal; optional information may be offered only to facilitate the request; and information provided may not be used, disclosed or retained for any other purpose. A business may inform a consumer whose settings differ from the signal and offer an opportunity to consent, but must still process the opt-out unless the consumer instructs otherwise, and must wait at least 12 months before asking the consumer to opt in.
- **Signal data and pass-through (§ 7025(d))**: the business and the platform, technology or mechanism sending the signal may not use, disclose or retain personal information collected in connection with sending or processing the signal for any purpose other than sending or processing the signal.
- **Links and frictionless mode (§ 7025(e)–(g), § 7013)**: a business chooses either (1) signal processing plus the "Do Not Sell or Share My Personal Information" link or the Alternative Opt-out Link and/or the limit link as applicable, or (2) frictionless signal processing without those links if the privacy policy contains the right description, frictionless statement, implementation information and other-method information and the signal fully effectuates the request. Frictionless means no fee or valuable consideration, no change to the product or service experience, and no notification, pop-up, text, graphic, animation, sound, video or interstitial content in response; displaying that the signal was honored is allowed. A business using frictionless mode must still post the Notice of Right to Opt-out when it sells or shares; a business that neither sells nor shares need not post it if its privacy policy says so (§ 7013(g)).
- **Requests without accounts or verification (§ 7026(c)–(e))**: no account, no verifiable consumer request and no information beyond what is necessary to direct the business to stop selling or sharing may be required. If identifying information is needed, the business may ask for it but must comply without it where possible. A denial based on a good-faith, reasonable and documented belief that the request is fraudulent requires an explanation of why.
- **Timing, third parties and confirmation (§ 7026(f)–(g))**: cease sale and sharing as soon as feasibly possible and no later than 15 business days from the date the request is received, not from a later log import. Notify third parties to whom the business sold or shared after the request was submitted and before compliance, direct them to comply and forward the request, and provide a way for the consumer to confirm processing.
- **No expiry and records (§ 7026(k), § 7101)**: an opt-out does not expire after 12 or 24 months; the business must wait at least 12 months from the request before asking the consumer to consent to sale or sharing again. The 24-month period in § 7101 is the minimum period for keeping request records, which must include the request date, nature, manner, response date, response nature and denial basis if denied, and may not be used or shared for other purposes except compliance or legal obligation.
- **Contracts (§§ 7051–7053)**: service-provider/contractor and third-party contracts must identify the limited and specified purpose, require the same level of privacy protection as the CCPA, give the business rights to ensure compliance and to stop and remediate unauthorized use, and require notice if the recipient can no longer meet its obligations. A third party that receives a forwarded opt-out must comply and stop retaining, using or disclosing the personal information unless it becomes a compliant service provider or contractor.
- **Large-scale metrics (§ 7102)**: a business that buys, receives for commercial purposes, sells, shares or otherwise makes available the personal information of 10,000,000 or more consumers in a calendar year must compile the previous year's metrics for delete, correct, know, access ADMT, opt out of sale/sharing, limit and opt out of ADMT requests, and median or mean response days for delete, correct, know, opt out of sale/sharing and limit, and disclose them by 1 July in the privacy policy or a linked website page. The December 2026 proposal would add OOPS-specific and broader metrics; it is not final.
- **2027 browser duty (AB 566)**: operative 1 January 2027, a business that develops or maintains a browser must include consumer-configurable opt-out preference signal functionality that is easy to locate and configure, and make the required public disclosures. It is not in force on 25 December 2026.
- **Sources, schema and verification**: replaced the generic controls and outdated Attorney General link with an evidence, qualification, decision, third-party-notice and policy-attestation schema, verification queries and current CalPrivacy, statute and W3C sources.

## Symptom / Use-case

A business shows a manual "Do Not Sell or Share My Personal Information" form, but sends `Sec-GPC: 1` traffic to the same analytics tags and ad pixels as other visitors on a subdomain, a mobile web path and a tag-manager container. The privacy team cannot prove which signal was received, how it was interpreted, whether it applied to pseudonymous profiles and a known account, when sale/sharing stopped, whether interim third parties were notified, or whether a pop-up or verification prompt appeared. A consumer sends Do Not Track and receives inconsistent treatment. The team needs privacy-preserving evidence that each qualifying signal was honored without extra data collection, account requirements or friction, and that downstream recipients stopped covered processing.

## Context

Key 2026 requirements in force on 25 December 2026:

- **Who**: a business that sells or shares personal information, including cross-context behavioral advertising without money changing hands; it must process qualifying signals.
- **Qualification**: § 7025(b) format and sender-disclosure criteria; sender disclosures need not be California-tailored; GPC is treated as valid by CalPrivacy; DNT is not a qualifying signal.
- **Scope**: the browser or device and any associated consumer profile, including pseudonymous profiles; the known consumer if known.
- **Data limits**: no extra information beyond what is needed to send the signal; no other use, disclosure or retention by the business or the sender.
- **UX**: frictionless processing with no fee, experience change, pop-up, notification, animation, sound, video or interstitial; status display allowed; links or the § 7025(g) frictionless link-omission route with full policy disclosures.
- **Timing**: stop sale/sharing as soon as feasible and no later than 15 business days from receipt; notify and forward to interim third parties; provide status confirmation.
- **Records**: at least 24 months under § 7101; no opt-out expiry; wait at least 12 months before asking to opt in; metrics by 1 July if § 7102 applies.
- **Contracts**: §§ 7051 and 7053 require specified-purpose contracts, equivalent privacy protection, rights to ensure compliance and stop/remediate unauthorized use, and notice if the recipient cannot meet obligations.
- **2027**: AB 566 browser functionality becomes operative 1 January 2027; CPPA's December 2026 OOPS proposal remains pending.

---

## 1. Signal Qualification and Scope

```typescript
// src/california/oops-evidence.ts
export type SignalSurface =
  | 'web'
  | 'mobile_web'
  | 'subdomain'
  | 'api'
  | 'tag_manager'
  | 'other';

export interface OopsObservation {
  observedAt: string;
  requestHost: string;
  surface: SignalSurface;
  format: 'http_header' | 'javascript_object' | 'other';
  formatCommonlyUsedAndRecognized: boolean;
  signalName: string;
  isDoNotTrack: boolean;
  optOutPurposeClearInSenderConfigurationOrPublicDisclosure: boolean;
  senderDisclosureRef: string;
  appliesToBrowserOrDevice: boolean;
  associatedPseudonymousProfileRefs: string[];
  knownConsumerRef: string | null;
  requestsSaleShareStop: boolean;
}

export interface OopsDecision {
  qualified: boolean;
  reason: string;
  scope: {
    browserOrDevice: boolean;
    pseudonymousProfileRefs: string[];
    knownConsumerRef: string | null;
  };
}

export function evaluateOops(observation: OopsObservation): OopsDecision {
  if (observation.isDoNotTrack) {
    return {
      qualified: false,
      reason: 'do_not_track_is_not_an_opt_out_preference_signal',
      scope: { browserOrDevice: false, pseudonymousProfileRefs: [], knownConsumerRef: null },
    };
  }
  if (!observation.requestsSaleShareStop) {
    return {
      qualified: false,
      reason: 'does_not_request_sale_share_stop',
      scope: { browserOrDevice: false, pseudonymousProfileRefs: [], knownConsumerRef: null },
    };
  }
  if (!observation.formatCommonlyUsedAndRecognized) {
    return {
      qualified: false,
      reason: 'format_not_commonly_used_and_recognized',
      scope: { browserOrDevice: false, pseudonymousProfileRefs: [], knownConsumerRef: null },
    };
  }
  if (
    !observation.optOutPurposeClearInSenderConfigurationOrPublicDisclosure ||
    !observation.senderDisclosureRef.trim()
  ) {
    return {
      qualified: false,
      reason: 'sender_opt_out_purpose_not_documented',
      scope: { browserOrDevice: false, pseudonymousProfileRefs: [], knownConsumerRef: null },
    };
  }
  return {
    qualified: true,
    reason: observation.isDoNotTrack ? 'not_reached' : 'meets_7025_b',
    scope: {
      browserOrDevice: observation.appliesToBrowserOrDevice,
      pseudonymousProfileRefs: [...new Set(observation.associatedPseudonymousProfileRefs)],
      knownConsumerRef: observation.knownConsumerRef,
    },
  };
}

export interface ResponsePractice {
  accountRequired: boolean;
  verificationRequired: boolean;
  extraInformationRequested: boolean;
  popupShown: boolean;
  notificationShown: boolean;
  interstitialShown: boolean;
  feeCharged: boolean;
  experienceChanged: boolean;
  statusDisplayShown: boolean;
}

export function frictionlessDefects(practice: ResponsePractice): string[] {
  const defects: string[] = [];
  if (practice.accountRequired) defects.push('account_required');
  if (practice.verificationRequired) defects.push('verification_required');
  if (practice.extraInformationRequested) defects.push('extra_information_requested');
  if (practice.popupShown) defects.push('popup');
  if (practice.notificationShown) defects.push('notification');
  if (practice.interstitialShown) defects.push('interstitial');
  if (practice.feeCharged) defects.push('fee');
  if (practice.experienceChanged) defects.push('experience_change');
  // statusDisplayShown is permitted under § 7025(f) and is intentionally not a defect.
  return defects;
}

export function isGpcHeader(name: string, value: string): boolean {
  return name.toLowerCase() === 'sec-gpc' && value.trim() === '1';
}
```

```sql
CREATE TABLE IF NOT EXISTS ca_oops_signal_evidence (
  id TEXT PRIMARY KEY,
  observed_at TEXT NOT NULL,
  request_host TEXT NOT NULL,
  surface TEXT NOT NULL CHECK (
    surface IN ('web', 'mobile_web', 'subdomain', 'api', 'tag_manager', 'other')
  ),
  source_format TEXT NOT NULL CHECK (
    source_format IN ('http_header', 'javascript_object', 'other')
  ),
  format_recognized INTEGER NOT NULL CHECK (format_recognized IN (0, 1)),
  signal_name TEXT NOT NULL,
  is_do_not_track INTEGER NOT NULL CHECK (is_do_not_track IN (0, 1)),
  opt_out_purpose_clear INTEGER NOT NULL CHECK (opt_out_purpose_clear IN (0, 1)),
  sender_disclosure_ref TEXT,
  browser_device_ref TEXT,
  associated_profile_refs TEXT,
  known_consumer_ref TEXT,
  qualified INTEGER NOT NULL CHECK (qualified IN (0, 1)),
  qualification_reason TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS ca_oops_decision (
  id TEXT PRIMARY KEY,
  signal_evidence_id TEXT NOT NULL,
  decided_at TEXT NOT NULL,
  decision TEXT NOT NULL CHECK (
    decision IN ('honored', 'not_qualified', 'already_opted_out', 'denied_fraud')
  ),
  scope_browser_device INTEGER NOT NULL CHECK (scope_browser_device IN (0, 1)),
  scope_pseudonymous_profiles INTEGER NOT NULL CHECK (scope_pseudonymous_profiles IN (0, 1)),
  scope_known_consumer INTEGER NOT NULL CHECK (scope_known_consumer IN (0, 1)),
  extra_info_requested INTEGER NOT NULL DEFAULT 0 CHECK (extra_info_requested = 0),
  verification_required INTEGER NOT NULL DEFAULT 0 CHECK (verification_required = 0),
  account_required INTEGER NOT NULL DEFAULT 0 CHECK (account_required = 0),
  popup_shown INTEGER NOT NULL DEFAULT 0 CHECK (popup_shown = 0),
  interstitial_shown INTEGER NOT NULL DEFAULT 0 CHECK (interstitial_shown = 0),
  fee_charged INTEGER NOT NULL DEFAULT 0 CHECK (fee_charged = 0),
  experience_changed INTEGER NOT NULL DEFAULT 0 CHECK (experience_changed = 0),
  status_display_allowed INTEGER NOT NULL DEFAULT 1 CHECK (status_display_allowed IN (0, 1)),
  sale_share_stopped_at TEXT,
  compliance_due_on TEXT NOT NULL,
  denial_explanation TEXT,
  FOREIGN KEY (signal_evidence_id) REFERENCES ca_oops_signal_evidence(id)
);

CREATE TABLE IF NOT EXISTS ca_oops_third_party_notice (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  decision_id TEXT NOT NULL,
  third_party TEXT NOT NULL,
  sold_or_shared_between_receipt_and_compliance INTEGER NOT NULL CHECK (
    sold_or_shared_between_receipt_and_compliance IN (0, 1)
  ),
  noticed_at TEXT,
  forwarded_instruction INTEGER NOT NULL DEFAULT 0 CHECK (forwarded_instruction IN (0, 1)),
  status TEXT NOT NULL CHECK (status IN ('pending', 'sent', 'failed')),
  created_at TEXT NOT NULL,
  FOREIGN KEY (decision_id) REFERENCES ca_oops_decision(id)
);

CREATE TABLE IF NOT EXISTS ca_oops_policy_attestation (
  id TEXT PRIMARY KEY,
  policy_version TEXT NOT NULL,
  attested_on TEXT NOT NULL,
  explains_signal_processing INTEGER NOT NULL CHECK (explains_signal_processing IN (0, 1)),
  explains_frictionless_implementation INTEGER NOT NULL CHECK (
    explains_frictionless_implementation IN (0, 1)
  ),
  frictionless_link_omission INTEGER NOT NULL CHECK (frictionless_link_omission IN (0, 1)),
  policy_states_right_to_opt_out INTEGER NOT NULL CHECK (policy_states_right_to_opt_out IN (0, 1)),
  policy_states_frictionless_processing INTEGER NOT NULL CHECK (
    policy_states_frictionless_processing IN (0, 1)
  ),
  policy_has_implementation_info INTEGER NOT NULL CHECK (policy_has_implementation_info IN (0, 1)),
  notice_of_right_to_opt_out_posted INTEGER NOT NULL CHECK (
    notice_of_right_to_opt_out_posted IN (0, 1)
  ),
  retains_24_month_records INTEGER NOT NULL CHECK (retains_24_month_records IN (0, 1)),
  metrics_required INTEGER NOT NULL CHECK (metrics_required IN (0, 1)),
  metrics_disclosed_by_july_first INTEGER NOT NULL CHECK (
    metrics_disclosed_by_july_first IN (0, 1)
  )
);
```

## 2. Evidence Collection and Downstream Boundary

Capture minimal evidence of the signal at the request boundary across web, mobile web, subdomains, APIs and tag-manager containers: when the request arrived, which host and surface received it, the format and signal name, the sender's public disclosure reference, the decision and scope (browser/device, associated pseudonymous profiles, known consumer if any), and the enforcement result. Do not store raw IP addresses, full cookie headers or full request logs as "evidence"; do not reuse signal data for analytics, advertising or any purpose other than sending or processing the request. Record only the opaque internal references needed to show that the signal reached the browser/device and associated profiles; do not create a new persistent identifier just because a signal arrived.

Apply the decision per request and before sale/share tags fire. A signal that qualifies must be honored on the browser or device and any associated pseudonymous profile, and for the known consumer if known. Propagate the sale/share stop to tag managers, server-side conversion APIs, pixels and downstream recipients, not only to a client-side banner state. Under §§ 7051 and 7053, contracts with service providers, contractors and third parties must identify the limited and specified purposes, require the same level of privacy protection as the CCPA, give the business rights to ensure compliance and stop and remediate unauthorized use, and require notice if the recipient can no longer meet its obligations. Under § 7026(f)(2), notify third parties to whom the business sold or shared after the request and before compliance, direct them to comply and forward the request, and record the notice in `ca_oops_third_party_notice`.

Do not block unrelated CDN, security or layout assets; suppress only the sale/share tags and data flows covered by the opt-out. Do not require an account, a verifiable consumer request or extra information; do not show a pop-up, interstitial, fee or degraded service; status display that the signal was honored is allowed. A denial based on a good-faith, reasonable and documented fraud belief must include an explanation in the decision record.

## 3. Timing, Policy, Contracts and Metrics

```typescript
// src/california/oops-timing.ts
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

export function saleShareStopDeadline(receivedOn: string): string {
  return addBusinessDays(receivedOn, 15);
}

export function reaskEligibleOn(receivedOn: string): string {
  const date = new Date(`${receivedOn}T00:00:00Z`);
  date.setUTCFullYear(date.getUTCFullYear() + 1);
  return date.toISOString().slice(0, 10);
}

export interface NoticeWindow {
  receivedOn: string;
  complianceDueOn: string;
  reaskEligibleOn: string;
  optOutExpires: false;
  recordRetentionMonths: 24;
}

export function noticeWindow(receivedOn: string): NoticeWindow {
  return {
    receivedOn,
    complianceDueOn: saleShareStopDeadline(receivedOn),
    reaskEligibleOn: reaskEligibleOn(receivedOn),
    optOutExpires: false,
    recordRetentionMonths: 24,
  };
}
```

The policy must explain how the business processes opt-out preference signals and, if frictionless, how consumers can implement them for frictionless processing. If the business uses the § 7025(g) route to omit the "Do Not Sell or Share My Personal Information" link and Alternative Opt-out Link, the policy must contain the right-to-opt-out description, the frictionless statement, implementation information and other-method information; it must still post the Notice of Right to Opt-out when it sells or shares. A business that only collects or controls collection through a third party and neither sells nor shares may be excused from the Notice at Collection under § 7012(h), but it must still honor signals if it sells or shares.

The § 7101 request record (at least 24 months) must allow reconstruction of the date of request, nature of request, manner made, response date, response nature and denial basis; do not use or share it for other purposes except compliance or legal obligation. If the business meets the 10,000,000-consumer threshold in § 7102, compile the previous calendar year's metrics for delete, correct, know, access ADMT, opt out of sale/sharing, limit and opt out of ADMT requests (received, complied in whole or part, denied), plus median or mean days to substantively respond for delete, correct, know, opt out of sale/sharing and limit, and disclose them by 1 July in the policy or a linked page. Do not import the December 2026 proposed metrics expansion into current compliance claims; it is not final.

## Anti-patterns

- **Treating Do Not Track as a qualifying opt-out preference signal**: DNT is not an opt-out preference signal; GPC is a common qualifying signal that CalPrivacy treats as valid.
- **Rejecting a signal because the sender's disclosures are not California-specific**: the sender's disclosures need not be tailored to California.
- **Requiring an account, login, verification or extra form fields**: honor the signal without an account or verification and with no information beyond what is needed to direct the business to stop.
- **Showing a pop-up, banner, fee, upsell or degraded experience**: § 7025(f) requires frictionless processing; status display is allowed.
- **Applying the signal only to a cookie or a logged-in account**: it also covers the browser or device and associated pseudonymous profiles, and the known consumer if known.
- **Gating signal processing by IP country or region**: process the signal on every request; sender disclosures need not be California-tailored.
- **Storing raw IP addresses or full request headers as "evidence"**: that is extra collection and may be used only to send or process the signal.
- **Reusing signal data for analytics, attribution or advertising**: § 7025(d) limits both the business and the signal sender to sending or processing the signal.
- **Treating absence of a later GPC header as consent or expiring the opt-out after 12 months**: the opt-out does not expire; wait at least 12 months before asking to opt in.
- **Relying on a banner acknowledgment as proof of enforcement**: evidence must show the server-side and downstream tag/recipient stop.
- **Stopping at the tag manager**: update server-side conversions, pixels, exports and recipient contracts; notify interim third parties and forward the request.

## Gotchas

- Current § 7025 does not expressly name GPC; it states format and sender-disclosure criteria, and CalPrivacy treats GPC as valid. The 4 December 2026 proposal would expressly name GPC and address pseudonymous profiles, cookie syncing and browser features; it is not final.
- A qualifying signal may be an HTTP header field or JavaScript object; record the recognized format and the sender configuration/public disclosure that makes the opt-out purpose clear.
- The conflict rule in § 7025(c): if the signal differs from the consumer's current privacy settings, the business may inform the consumer of the difference and offer an opportunity to consent, but must process the opt-out unless the consumer instructs otherwise and must wait at least 12 months before asking the consumer to opt in.
- Optional information may be offered only to facilitate the request; it may not be used, disclosed or retained for another purpose.
- The 15-business-day deadline runs from receipt of the signal, not from a later log import, batch job or tag-audit meeting; stop as soon as feasible.
- Status confirmation is allowed and should be a plain status display; it does not require an account or a pop-up.
- Frictionless link omission requires the full § 7025(g) policy content and still requires the Notice of Right to Opt-out when the business sells or shares; § 7013(g) allows no notice/link only when the business does not sell or share and its policy says so.
- Third-party contracts under §§ 7051 and 7053 must give the business the right to stop and remediate unauthorized use and require notice if the recipient can no longer meet its obligations; due diligence affects whether the business can rely on a good-faith defense.
- § 7101 records are covered by security duties and purpose limits; keep evidence of processing separate from marketing analytics.
- § 7102 metrics are due by 1 July for the previous calendar year when the 10,000,000-consumer threshold is met; the December 2026 OOPS proposal would expand the metrics and add OOPS-specific reporting, but it is not final.
- AB 566 is operative 1 January 2027, not 25 December 2026; it requires a business that develops or maintains a browser to include consumer-configurable OOPS functionality and public disclosures.

## Verification

```sql
-- Do Not Track incorrectly treated as qualified
SELECT id, signal_name, qualified
FROM ca_oops_signal_evidence
WHERE is_do_not_track = 1 AND qualified = 1;

-- Qualified signals with no decision or a non-honored decision
SELECT e.id, e.observed_at, e.request_host, d.decision
FROM ca_oops_signal_evidence e
LEFT JOIN ca_oops_decision d ON d.signal_evidence_id = e.id
WHERE e.qualified = 1
  AND (d.id IS NULL OR d.decision = 'not_qualified');

-- Decisions that required account, verification, extra information or friction
SELECT id, decided_at, extra_info_requested, verification_required, account_required,
       popup_shown, interstitial_shown, fee_charged, experience_changed
FROM ca_oops_decision
WHERE extra_info_requested = 1
   OR verification_required = 1
   OR account_required = 1
   OR popup_shown = 1
   OR interstitial_shown = 1
   OR fee_charged = 1
   OR experience_changed = 1;

-- Honored decisions that failed to apply the browser/device scope or miss a known consumer
SELECT d.id, d.decided_at, e.known_consumer_ref, d.scope_known_consumer
FROM ca_oops_decision d
JOIN ca_oops_signal_evidence e ON e.id = d.signal_evidence_id
WHERE d.decision = 'honored'
  AND (
    d.scope_browser_device = 0
    OR (e.known_consumer_ref IS NOT NULL AND d.scope_known_consumer = 0)
    OR (e.associated_profile_refs IS NOT NULL AND e.associated_profile_refs <> ''
        AND d.scope_pseudonymous_profiles = 0)
  );

-- Decisions whose compliance deadline is earlier than 15 calendar days or past due without a stop
SELECT id, decided_at, compliance_due_on, sale_share_stopped_at
FROM ca_oops_decision
WHERE julianday(compliance_due_on) - julianday(decided_at) < 15
   OR (decision = 'honored'
       AND (sale_share_stopped_at IS NULL OR sale_share_stopped_at > compliance_due_on));

-- Interim third parties not noticed or not told to forward the request
SELECT n.id, n.decision_id, n.third_party, n.status
FROM ca_oops_third_party_notice n
JOIN ca_oops_decision d ON d.id = n.decision_id
WHERE n.sold_or_shared_between_receipt_and_compliance = 1
  AND d.decision = 'honored'
  AND (n.noticed_at IS NULL OR n.forwarded_instruction = 0 OR n.status <> 'sent');

-- Fraud denials without a documented explanation
SELECT id, decided_at
FROM ca_oops_decision
WHERE decision = 'denied_fraud'
  AND (denial_explanation IS NULL OR trim(denial_explanation) = '');

-- Frictionless link omission without the required privacy-policy content
SELECT policy_version, attested_on
FROM ca_oops_policy_attestation
WHERE frictionless_link_omission = 1
  AND (
    policy_states_right_to_opt_out = 0
    OR policy_states_frictionless_processing = 0
    OR policy_has_implementation_info = 0
  );

-- Frictionless-mode businesses that failed to post the Notice of Right to Opt-out
SELECT policy_version, attested_on
FROM ca_oops_policy_attestation
WHERE frictionless_link_omission = 1 AND notice_of_right_to_opt_out_posted = 0;

-- Policy attestations missing signal-processing explanation or 24-month records
SELECT policy_version, attested_on
FROM ca_oops_policy_attestation
WHERE explains_signal_processing = 0 OR retains_24_month_records = 0;

-- Metrics-required attestations not disclosed by 1 July
SELECT policy_version, attested_on
FROM ca_oops_policy_attestation
WHERE metrics_required = 1 AND metrics_disclosed_by_july_first = 0;

-- Qualified signals with no recorded sender disclosure reference
SELECT id, observed_at, signal_name
FROM ca_oops_signal_evidence
WHERE qualified = 1
  AND (sender_disclosure_ref IS NULL OR trim(sender_disclosure_ref) = '');
```

```bash
# Verify the evidence and decision counts
npx wrangler d1 execute DB --command \
  "SELECT qualified, COUNT(*) AS signals FROM ca_oops_signal_evidence GROUP BY qualified"
npx wrangler d1 execute DB --command \
  "SELECT decision, COUNT(*) AS decisions FROM ca_oops_decision GROUP BY decision"

# Run the signal evaluation tests
npx vitest run src/california/oops.test.ts
```

## Related

- [CCPA Opt-Out](ccpa-opt-out.md)
- [Workers CCPA GPC Header Opt-Out](workers-ccpa-opt-out-gpc-header.md)
- [Workers CCPA Opt-Out Handler](workers-ccpa-opt-out-handler.md)
- [CCPA/CPRA Consumer Rights Operations](ccpa-cpra-consumer-rights-operations.md)
- [CCPA Privacy Policy Requirements](ccpa-privacy-policy-requirements.md)
- [California CPPA Cybersecurity-Audit Evidence Boundary](california-cppa-cybersecurity-audit-evidence-boundary.md)
- [Cookie Consent Management Platform](cookie-consent-management-platform.md)
- [US State Privacy Laws 2026 Multi-State Compliance](us-state-privacy-laws-2026-multi-state-compliance.md)

## Sources

- California Consumer Privacy Act statute effective 1 January 2026: https://cppa.ca.gov/pdf/20260101_ccpa_statute.pdf
- California Consumer Privacy Act statute effective 1 January 2027: https://cppa.ca.gov/regulations/pdf/20270101_ccpa_statute.pdf
- CCPA regulations effective 29 October 2026: https://privacy.ca.gov/wp-content/uploads/sites/357/2026/03/ccpa_regulations_eff_20260101-1.pdf
- 2025 CCPA updates, cyber, risk, ADMT and insurance regulations: https://cppa.ca.gov/regulations/pdf/ccpa_updates_cyber_risk_admt_appr_text.pdf
- W3C Global Privacy Control specification: https://www.w3.org/TR/gpc/
- Global Privacy Control project: https://globalprivacycontrol.org/
- CalPrivacy opt-out preference signals rulemaking: https://privacy.ca.gov/laws-and-regulations/oops/
- CPPA notice of proposed rulemaking for OOPS: https://cppa.ca.gov/regulations/pdf/nopa_oops.pdf
- CalPrivacy OOPS announcement, 4 December 2026: https://privacy.ca.gov/2026/12/calprivacy-releases-notice-of-proposed-regulatory-action-for-opt-out-preference-signals-oops/
- AB 566 California Opt Me Out Act, Civil Code § 1798.136: https://leginfo.legislature.ca.gov/faces/codes_displaySection.xhtml?lawCode=CIV&sectionNum=1798.136
- AB 566 bill information: https://leginfo.legislature.ca.gov/faces/billNavClient.xhtml?bill_id=202520260AB566
- CPPA general notices guide: https://cppa.ca.gov/pdf/general_notices.pdf
- CalPrivacy monetary thresholds in the CCPA: https://privacy.ca.gov/laws-and-regulations/monetary-thresholds-in-the-ccpa/
- CalPrivacy 2027 increases for CCPA fines and penalties: https://privacy.ca.gov/2026/12/california-privacy-protection-agency-announces-2027-increases-for-ccpa-fines-and-penalties/
- California Legislative Information, Civil Code Title 1.81.5: https://leginfo.legislature.ca.gov/faces/codes_displayText.xhtml?article=&chapter=&division=3.&lawCode=CIV&part=4.&title=1.81.5
- Cloudflare D1: https://developers.cloudflare.com/d1/
