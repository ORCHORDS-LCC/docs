# gdpr-consent-management

**Issue:** Capturing, storing, and withdrawing GDPR-compliant consent in a SaaS product
**Date:** 2026-08-11
**Status:** documented

## Status correction

Corrected on 2026-12-26 against Regulation (EU) 2016/679 (GDPR) Articles 4(11), 5(1)(e), 6(1)(a) and (f), 7, 8, 12(1) and 13, and EDPB Guidelines 05/2020 on consent (version 1.1, adopted 4 May 2020).

Earlier revisions used a PostgreSQL schema with UUID, INET and JSONB types, a Python withdrawal function, and gotchas that said children are "under 16 in most EU member states, 13 in some", that legitimate interest is not a substitute for consent whenever processing is high-risk or unexpected, and that a consent wall voids the "freely given" requirement. Corrected positions:

- **Valid consent (§ 4(11))**: consent is any freely given, specific, informed and unambiguous indication of the data subject's wishes by a statement or by a clear affirmative action signifying agreement to processing. Silence, pre-ticked boxes and inactivity do not constitute consent. Consent must be distinguishable from other matters, intelligible and easily accessible, in clear and plain language (§ 7(2)).
- **Demonstrable consent (§ 7(1))**: the controller must be able to demonstrate that the data subject consented. Record the purpose, the statement shown, the policy and purpose version, the date and time, the affirmative action and the subject key.
- **Withdrawal (§ 7(3))**: withdrawal must be as easy as giving consent; the data subject must be informed of the right to withdraw before giving consent; withdrawal does not affect the lawfulness of processing before withdrawal. Withdrawal must be free, immediate and available without an account or extra information beyond what is needed to identify the consent.
- **Conditionality (§ 7(4))**: when assessing whether consent is freely given, utmost account is taken of whether performance of a contract, including provision of a service, is conditional on consent to processing that is not necessary for performance. There is no automatic "consent wall is void" rule; assess necessity, granularity and detriment consistently with EDPB Guidelines 05/2020 (in particular its cookie-wall analysis).
- **Children (§ 8)**: where Article 6(1)(a) applies to an offer of information society services made directly to a child, processing is lawful from age 16. Below 16 it is lawful only if and to the extent that consent is given or authorised by the holder of parental responsibility; Member States may set a lower age not below 13. Ages therefore differ by country (for example, 13 in Belgium, Finland, Portugal and Sweden; 14 in Italy and Spain; 15 in France; 16 in Germany, Ireland and the Netherlands). The controller must make reasonable efforts to verify parental consent taking account of available technology (§ 8(2)). The earlier "16 in most, 13 in some" statement is withdrawn.
- **Legitimate interest is a separate basis (§ 6(1)(f))**: it is not a fallback that validates invalid consent, and it is not blocked merely because processing is described as high-risk or unexpected. It requires a three-part assessment (legitimate interest, necessity, balancing) and remains subject to the Article 21 right to object. Where consent is withdrawn and no other lawful basis applies, processing must stop for that purpose.
- **Re-consent**: a new consent is needed when the purpose changes beyond what the original consent covered; EDPB Guidelines 05/2020 recommends refreshing consent at appropriate intervals, and national regulators set their own re-ask periods for cookies and similar technologies; there is no fixed GDPR-wide expiry date.
- **Storage limitation (§ 5(1)(e))**: keep consent evidence only for as long as necessary to demonstrate compliance; do not keep it indefinitely. A retention date belongs in the record.
- **Code and links**: rebuilt the schema for D1/SQLite with TypeScript validation, consent events, withdrawal propagation tasks and child-consent checks; replaced non-existent related pages with existing compliance cards; cited official GDPR and EDPB texts.

## Symptom / Use-case

A SaaS product asks for marketing and analytics consent in one pre-ticked box, stores a boolean on the user row, and has no record of what wording was shown. When a user withdraws by replying to an email, the flag is cleared only in the primary database, while a CRM, email provider and analytics processor keep using the data. The company cannot show which purpose or policy version the user agreed to, cannot show that withdrawal was as easy as consent, and has EU minors signing up without an age check. The team needs a purpose-versioned record, proof of the statement shown, an immediate withdrawal path with processor tasks, and a country-aware child-consent check.

## Context

Requirements in force on 26 December 2026:

- **Instrument**: Regulation (EU) 2016/679 (GDPR). The Digital Omnibus Regulation (COM(2025) 837) remains a proposal and does not change Articles 7 or 8.
- **Consent standard**: freely given, specific, informed and unambiguous; clear affirmative action; separate from other matters; plain language (§ 4(11), 7(1)–(2), 12(1)).
- **Withdrawal**: at any time, as easy as giving, prior notice of the right, no retroactive effect (§ 7(3)).
- **Conditionality**: contract or service conditional on unnecessary consent is a factor weighing against freely given consent (§ 7(4)).
- **Children**: default 16 for information society services; Member States may lower to no less than 13; reasonable efforts to verify parental consent; national schedules must be checked (illustrative ages above) (§ 8).
- **Other lawful bases**: consent is only one of six bases; contract, legal obligation, vital interests, public task and legitimate interests each have their own conditions (§ 6(1)).
- **Transparency**: Articles 12–14 information duties apply where personal data is collected; the record should link to the privacy notice version.

---

## 1. Consent Record Model and Validation

```typescript
// src/gdpr/consent.ts
export type LawfulBasis =
  | 'consent'
  | 'contract'
  | 'legal_obligation'
  | 'vital_interests'
  | 'public_task'
  | 'legitimate_interests';

export interface ConsentRecord {
  id: string;
  subjectKey: string;              // opaque account key or pseudonymous identifier
  purposeKey: string;
  purposeVersion: string;
  policyVersion: string;
  grantedAt: string;
  granted: boolean;
  statementShown: string;
  optInAction: 'checkbox_click' | 'button_click' | 'tcf_signal' | 'signed_form';
  granular: boolean;
  withdrawnAt?: string;
  retentionUntil: string;
}

export interface ConsentDefect { field: string; reason: string; }

export function validateConsent(record: ConsentRecord): ConsentDefect[] {
  const defects: ConsentDefect[] = [];
  if (!record.statementShown.trim()) {
    defects.push({ field: 'statementShown', reason: 'Art. 7(1): proof of wording shown' });
  }
  if (!record.granular) {
    defects.push({ field: 'granular', reason: 'Art. 4(11): specific, separate purpose' });
  }
  if (!record.grantedAt.trim()) {
    defects.push({ field: 'grantedAt', reason: 'Art. 7(1): date of consent' });
  }
  if (!record.purposeVersion.trim() || !record.policyVersion.trim()) {
    defects.push({ field: 'versions', reason: 'Art. 7(1): demonstrated scope' });
  }
  if (record.withdrawnAt && record.retentionUntil < record.withdrawnAt) {
    defects.push({ field: 'retentionUntil', reason: 'Art. 5(1)(e): keep withdrawal evidence' });
  }
  return defects;
}

export interface NationalAgeRule {
  country: string;
  age: number;       // 13, 14, 15 or 16, as set in national law
  source: string;
}

export function minimumConsentAge(rules: NationalAgeRule[], country: string): number {
  const rule = rules.find((r) => r.country === country);
  // Art. 8(1): default 16; Member States may lower to not below 13.
  // The default applies only after confirming the country has not set a lower age.
  return rule ? rule.age : 16;
}

export function requiresParentalConsent(
  rules: NationalAgeRule[],
  country: string,
  age: number,
  reliesOnConsentForInformationSocietyService: boolean,
): boolean {
  if (!reliesOnConsentForInformationSocietyService) return false;
  return age < minimumConsentAge(rules, country);
}
```

```sql
CREATE TABLE IF NOT EXISTS gdpr_consent_purpose (
  purpose_key TEXT PRIMARY KEY,
  description TEXT NOT NULL,
  current_version TEXT NOT NULL,
  lawful_basis TEXT NOT NULL CHECK (
    lawful_basis IN ('consent', 'contract', 'legal_obligation', 'vital_interests', 'public_task', 'legitimate_interests')
  ),
  requires_consent INTEGER NOT NULL CHECK (requires_consent IN (0, 1))
);

CREATE TABLE IF NOT EXISTS gdpr_consent_record (
  id TEXT PRIMARY KEY,
  subject_key TEXT NOT NULL,
  purpose_key TEXT NOT NULL,
  purpose_version TEXT NOT NULL,
  policy_version TEXT NOT NULL,
  granted_at TEXT NOT NULL,
  granted INTEGER NOT NULL CHECK (granted IN (0, 1)),
  statement_shown TEXT NOT NULL,
  opt_in_action TEXT NOT NULL CHECK (opt_in_action IN ('checkbox_click', 'button_click', 'tcf_signal', 'signed_form')),
  granular INTEGER NOT NULL CHECK (granular IN (0, 1)),
  withdrawn_at TEXT,
  retention_until TEXT NOT NULL,
  FOREIGN KEY (purpose_key) REFERENCES gdpr_consent_purpose(purpose_key)
);

CREATE TABLE IF NOT EXISTS gdpr_consent_event (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  consent_id TEXT NOT NULL,
  event_type TEXT NOT NULL CHECK (event_type IN ('granted', 'withdrawn', 'refused', 'reconsent_requested')),
  occurred_at TEXT NOT NULL,
  channel TEXT NOT NULL,
  FOREIGN KEY (consent_id) REFERENCES gdpr_consent_record(id)
);

CREATE TABLE IF NOT EXISTS gdpr_consent_withdrawal_task (
  id TEXT PRIMARY KEY,
  consent_id TEXT NOT NULL,
  processor_name TEXT NOT NULL,
  directed_at TEXT NOT NULL,
  acknowledged_at TEXT,
  status TEXT NOT NULL CHECK (status IN ('pending', 'sent', 'acknowledged', 'failed')),
  FOREIGN KEY (consent_id) REFERENCES gdpr_consent_record(id)
);

CREATE TABLE IF NOT EXISTS gdpr_child_consent_check (
  id TEXT PRIMARY KEY,
  consent_id TEXT NOT NULL,
  country TEXT NOT NULL,
  national_consent_age INTEGER NOT NULL CHECK (national_consent_age BETWEEN 13 AND 16),
  subject_age INTEGER NOT NULL,
  parental_consent_required INTEGER NOT NULL CHECK (parental_consent_required IN (0, 1)),
  parental_consent_verified INTEGER NOT NULL CHECK (parental_consent_verified IN (0, 1)),
  verification_method TEXT,
  checked_on TEXT NOT NULL,
  FOREIGN KEY (consent_id) REFERENCES gdpr_consent_record(id)
);
```

Create one `gdpr_consent_record` per subject and purpose. Do not store a single boolean for all purposes; a "marketing" bundle that also covers analytics, personalisation and sharing with third parties fails the specific and granular requirements of Articles 4(11) and 7(2).

## 2. Capturing Valid Consent

- **Granular by purpose**: separate purposes (for example analytics, personalised advertising, email marketing, sharing with named third parties) each need their own opt-in; separate consent from acceptance of terms and conditions.
- **Clear affirmative action**: an unticked checkbox or a clearly labelled opt-in button; pre-ticked boxes, silence or continued scrolling are not consent. Record `statement_shown` verbatim (or by immutable version identifier) and store the policy and purpose versions.
- **Informed**: link the privacy notice version current at the time; identify the controller and any third parties relying on the consent; state the right to withdraw before consent is given.
- **No unnecessary extra data**: capture only what is needed to operate and prove consent; do not add IP addresses, device fingerprints or user-agent strings to the proof unless a specific legal need requires it, and document retention if you do.
- **Minors**: where the service is an information society service offered directly to a child and you rely on consent, apply the Article 8 age threshold for the child's country. Store the age band or verified age, the national age applied, whether parental consent was required and the verification method. Do not infer age from appearance or device data alone.
- **Record the refusal too**: a refusal is useful evidence that no pre-ticked consent was assumed; record the event without treating refusal as consent.

## 3. Withdrawal and Propagation

Withdrawal must be as easy as giving consent: provide a direct control in the same interface (a settings toggle, link or one-click form), accept a request sent by email or other free channel, and never require an account, paid plan or extra information beyond what is needed to locate the consent. On withdrawal, immediately stop the processing for that purpose, record an event, and direct each processor and third party that received the data for that purpose to stop and delete or return it as applicable. Update the consent record (`granted = 0`, `withdrawn_at`) and create one `gdpr_consent_withdrawal_task` per recipient; keep working the tasks until acknowledged.

Do not delete the withdrawal record when the task is complete: it is evidence of when processing stopped and is subject to the storage-limitation principle and the retention date in `retention_until`.

## 4. Re-Consent, Retention and Evidence

- **Re-consent**: when the purpose changes beyond the scope of the original consent, or the statement shown changes materially, request fresh consent and link the new record to the new purpose version; never treat a stale `purpose_version` as covering a new purpose.
- **Refresh cadence**: EDPB Guidelines 05/2020 recommends refreshing consent at appropriate intervals; sector-specific national rules may set periods (for example for cookies). Schedule a reminder based on the applicable rule rather than inventing a universal expiry.
- **Retention**: keep consent evidence for as long as the processing continues and the limitation period for complaints or enforcement; set `retention_until` and purge or anonymize after that. Keep the record when processing continues for a different lawful basis that does not require consent.

## Anti-patterns

- **A single "I agree" checkbox for all purposes**: fails specific and granular consent under Articles 4(11) and 7(2).
- **Pre-ticked boxes, silence or "by continuing to browse"**: not consent; requires a clear affirmative action.
- **Storing only a boolean**: no proof of wording, version, action or timestamp under Article 7(1).
- **Making withdrawal harder than consent**: hidden settings, extra verification or a paid plan fails Article 7(3).
- **Bundling consent with contract performance**: weigh Article 7(4); do not condition a core service on unnecessary consent.
- **Using legitimate interest to rescue invalid consent**: it is a separate basis with its own assessment and the Article 21 objection right.
- **Treating a 13–16 age table as universal**: the threshold is set by the Member State and must be checked; verification of parental consent is required where Article 8 applies.
- **Keeping consent records forever**: storage limitation still applies; set a retention date.

## Gotchas

- **Withdrawal does not unwind prior lawful processing (§ 7(3))**; it stops future processing on that basis.
- **The statement shown is the evidence**: keep the exact wording or an immutable version id, not a paraphrase.
- **Consent for a new purpose needs a new record**: an old purpose version does not carry over.
- **Legitimate interest is not a consent fallback**: document the three-part test and the objection route under Article 21; direct marketing objections are absolute.
- **A refusal event is not a withdrawal**: include it in the audit trail but do not mark it as consent.
- **Children's ages vary by Member State**: examples include 13, 14, 15 and 16; confirm the rule for the child's country and record the source.
- **Processor propagation is part of withdrawal**: stopping the primary database alone leaves the purpose running at processors.
- **Consent walls need an assessment**: Article 7(4) and EDPB Guidelines 05/2020 focus on necessity, granularity and detriment; do not assume automatic validity or automatic invalidity.

## Verification

```sql
-- Granted consents missing proof, version or granularity
SELECT id, purpose_key, granted_at
FROM gdpr_consent_record
WHERE granted = 1
  AND (statement_shown = '' OR purpose_version = '' OR policy_version = '' OR granular = 0);

-- Consents whose purpose version is behind the current purpose version
SELECT c.id, c.purpose_key, c.purpose_version, p.current_version
FROM gdpr_consent_record c
JOIN gdpr_consent_purpose p ON p.purpose_key = c.purpose_key
WHERE c.granted = 1 AND c.purpose_version <> p.current_version;

-- Withdrawals with no processor tasks or unacknowledged tasks
SELECT c.id, c.withdrawn_at
FROM gdpr_consent_record c
LEFT JOIN gdpr_consent_withdrawal_task t ON t.consent_id = c.id
WHERE c.withdrawn_at IS NOT NULL
  AND (t.id IS NULL OR t.status <> 'acknowledged');

-- Child-consent checks where parental consent was required but not verified
SELECT id, consent_id, country, national_consent_age, subject_age
FROM gdpr_child_consent_check
WHERE parental_consent_required = 1 AND parental_consent_verified = 0;

-- Consents kept past their retention date
SELECT id, purpose_key, retention_until
FROM gdpr_consent_record
WHERE julianday(retention_until) < julianday('now');

-- Consents with no event row recording the grant
SELECT c.id
FROM gdpr_consent_record c
WHERE c.granted = 1
  AND NOT EXISTS (
    SELECT 1 FROM gdpr_consent_event e
    WHERE e.consent_id = c.id AND e.event_type = 'granted'
  );
```

```bash
# Count active consents by purpose for one subject
npx wrangler d1 execute DB --command \
  "SELECT purpose_key, COUNT(*) AS active FROM gdpr_consent_record WHERE subject_key = 'subject-key' AND granted = 1 AND withdrawn_at IS NULL GROUP BY purpose_key"
```

## Related

- [GDPR Consent Management on Cloudflare Workers](gdpr-consent-management-cloudflare-workers.md)
- [GDPR Consent Withdrawal Cascade D1 Workers](gdpr-consent-withdrawal-cascade-d1-workers.md)
- [GDPR Cookie Consent Implementation](gdpr-cookie-consent-implementation.md)
- [TCF 2.2 Consent String Parsing Enforcement](tcf-2-2-consent-string-parsing-enforcement.md)
- [GDPR Children Data COPPA](gdpr-children-data-coppa.md)
- [GDPR Legitimate Interest Balancing Test Workers](gdpr-legitimate-interest-balancing-test-workers.md)
- [GDPR Article 17 Erasure](gdpr-article-17-erasure.md)
- [GDPR Data Subject Rights API](gdpr-data-subject-rights-api.md)

## Sources

- Regulation (EU) 2016/679 (GDPR), official consolidated text: https://eur-lex.europa.eu/eli/reg/2016/679/oj
- EDPB Guidelines 05/2020 on consent under Regulation 2016/679: https://www.edpb.europa.eu/documents/guideline/guidelines-052020-on-consent-under-regulation-2016679_en
- EDPB Guidelines 05/2020 on consent (version 1.1, PDF): https://www.edpb.europa.eu/system/files/documents/files/file1/edpb_guidelines_202005_consent_en.pdf
- EDPB endorsed WP29 guidelines: https://www.edpb.europa.eu/endorsed-wp29-guidelines_en
- Cloudflare D1 documentation: https://developers.cloudflare.com/d1/
- Cloudflare Workers documentation: https://developers.cloudflare.com/workers/
