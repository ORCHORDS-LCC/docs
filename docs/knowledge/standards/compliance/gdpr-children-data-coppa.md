# gdpr-children-data-coppa

**Issue:** Overlapping obligations for children data under GDPR Article 8 and US COPPA
**Date:** 2026-08-11
**Status:** documented

## Status correction

Corrected on 2026-12-26 against Regulation (EU) 2016/679 (GDPR), in particular Articles 6(1)(a), 6(1)(f), 8, 12 and 35 and Recital 38, and the US Children's Online Privacy Protection Rule (16 CFR Part 312) as amended by the FTC final rule published at 90 FR 16918 on 22 April 2025 (effective 23 June 2025, compliance date 22 April 2026 except specified § 312.11 provisions).

Earlier revisions misstated the EU Member State age matrix (for example listing Belgium and France with the 16-age group while omitting Ireland, Italy, Spain and Portugal, and presenting the list as complete), treated parental consent as required for all processing of under-13s and for all bases, described under-13 parental consent as required "in all jurisdictions", and listed parental consent methods as an exhaustive statutory list. Corrected positions:

- **Article 8 scope**: Article 8(1) applies where consent under Article 6(1)(a) is relied on for an offer of information society services made directly to a child. Processing is lawful from age 16; Member State law may provide for a lower age, but not below 13. Where a Member State has not lowered the age, the default is 16; where it has, the national age (13, 14 or 15) applies. Article 8 is not a general prohibition on processing children's data under other lawful bases: contract, legal obligation, vital interests, public task or legitimate interest still require an Article 6 condition and heightened protection for children, including Article 6(1)(f) ("in particular where the data subject is a child"), Article 35 DPIA screening, and child-friendly transparency under Article 12(1).
- **National age examples**: verified illustrative ages are 13 in Belgium, Finland, Portugal and Sweden; 14 in Italy and Spain; 15 in France; and 16 in Germany, Ireland and the Netherlands. Treat these as examples only; verify the current national law of every Member State where the service is offered. Member States cannot lower the age below 13.
- **Under 13**: because Member States cannot lower the Article 8 age below 13, consent-based information society services offered directly to a child under 13 require consent of the holder of parental responsibility in every Member State. That rule does not convert every processing activity involving a child under 13 into a parental-consent requirement; the lawful basis and sector rules still determine the condition, and national law may add requirements. US COPPA separately requires verifiable parental consent for covered operators collecting personal information from children under 13.
- **Verification (§ 8(2))**: the controller must make reasonable efforts to verify that consent is given or authorised by the holder of parental responsibility, taking into account available technology. Article 8(3) preserves general Member State contract law on the validity, formation and effect of contracts with children. An age checkbox or self-declared "I am over 13" is weak evidence, especially for services directed at children; use a neutral age gate or date-of-birth flow and risk-appropriate verification.
- **COPPA 2025 amendments**: the FTC's final rule published at 90 FR 16918 on 22 April 2025 became effective on 23 June 2025, with a 22 April 2026 compliance date for most provisions (earlier dates apply to certain § 312.11 Safe Harbor provisions). The amendments expand the definition of personal information to include biometric identifiers and government-issued identifiers, require separate verifiable parental consent before disclosing children's personal information to third-party companies for targeted advertising or other purposes, limit retention to as long as reasonably necessary to fulfil a specific purpose (expressly prohibiting indefinite retention), and increase Safe Harbor transparency and reporting.
- **COPPA scope**: 16 CFR Part 312 applies to operators of commercial websites and online services directed to children under 13, or with actual knowledge of collecting personal information from a child under 13, and to operators with actual knowledge of children's data in mixed-audience services; the rule covers collection, use and disclosure of personal information, parental review and deletion rights, data minimisation and security obligations, and verifiable parental consent under § 312.7 or an FTC-approved Safe Harbor program. The 2025 FTC press release notes that proposed push-notification limits and certain educational-technology changes were not finalised.
- **Parental consent methods**: the old list (signed form, credit card verification, video call, government ID scan) is not an exhaustive statement of COPPA methods; 16 CFR 312.7(b) sets out verifiable parental consent mechanisms (and Safe Harbor programs may provide their own) and the adequacy depends on the risk and type of disclosure. For GDPR Article 8(2), the controller must make reasonable efforts taking available technology into account; do not collect more identity data than necessary under Article 5(1)(c).
- **Targeted advertising and tracking**: COPPA now requires separate verifiable parental consent for third-party targeted advertising and other third-party disclosures; under GDPR/ePrivacy, non-essential cookies and tracking require prior ePrivacy consent (and valid GDPR consent where consent is the basis), and profiling children triggers DPIA screening as a vulnerable-data-subject indicator. Do not treat a single "accept all" or the service terms as consent to advertising.
- **Data minimisation and retention**: collect only what is necessary for the specific service, do not condition access on unnecessary data collection, set a retention period or criteria under GDPR Article 5(1)(e), and apply the COPPA rule's "as long as reasonably necessary for a specific purpose" limit. Do not retain children's data indefinitely for analytics or model training.
- **Public exposure and sharing**: design defaults that limit public display and sharing of children's personal data, restrict contact by strangers, and require consent/authorisation for disclosures; national child-safety law and platform rules may impose additional duties (for example age-appropriate design codes and state child privacy laws), which should be mapped separately per market.
- **Global product policy**: treating under-16 as requiring parental consent is a conservative global default and a lawful product policy, not a claim that every EU Member State sets the age at 16. Where a service is offered without consent (for example a contract basis), document the Article 6 basis, the child-specific safeguards and any national restrictions rather than forcing a parental-consent flow that does not fit the basis.
- **Code and links**: replaced the inaccurate age matrix and unchecked references with a jurisdiction-aware age rule table, child-processing assessment TypeScript, age-check/parental-consent/inventory D1 tables, relative links to existing cards and official sources.

## Symptom / Use-case

A social app launches in the EU and US with a single checkbox "I am 13 or older", shows behavioural ads to all accounts, and keeps child data forever for analytics. A 12-year-old in France and a 12-year-old in the US sign up; the French account needed parental consent under Article 8 if consent was the basis, and the US account needed verifiable parental consent under COPPA; behavioural ads require separate consent. A regulator requests the age determination, parental consent evidence, retention schedule and data inventory. The team needs a country-aware age rule set, an age-verification record, separated consent purposes (service and third-party advertising), retention limits and a DPIA screening for children.

## Context

Key requirements in force on 26 December 2026:

- **EU/GDPR**: Article 8(1) consent age default 16 with Member State lowering to not below 13 for information society services offered directly to a child based on Article 6(1)(a); Article 8(2) reasonable efforts to verify parental consent; Article 8(3) contract-law preservation; Article 6 conditions for other bases; Article 12(1) child-friendly transparency; Article 35 DPIA screening for high-risk processing; Article 5 minimisation and storage limitation.
- **US/COPPA**: 16 CFR Part 312 as amended by 90 FR 16918 (22 April 2025), effective 23 June 2025, compliance 22 April 2026 for most amendments; under-13 threshold; directed-to-children or actual-knowledge scope; verifiable parental consent; separate consent for third-party disclosures including targeted advertising; retention limits; Safe Harbor transparency.
- **Consent and advertising**: ePrivacy Directive Article 5(3) consent for non-essential storage/access; GDPR Article 7 conditions; COPPA separate VPC for third-party advertising disclosures; age-appropriate design and national child safety laws may add requirements.
- **Evidence**: jurisdiction age rule source, age gate/verification record, parental consent (GDPR and COPPA) with scope, retention limits, data inventory and DPIA screening.

---

## 1. Jurisdiction Age Rules and Child Processing Assessment

```typescript
// src/gdpr/children.ts
export type Jurisdiction = 'EU' | 'BE' | 'FI' | 'PT' | 'SE' | 'IT' | 'ES' | 'FR' | 'DE' | 'IE' | 'NL' | 'US';
export type LawfulBasis = 'consent' | 'contract' | 'legitimate_interest' | 'legal_obligation' | 'vital_interests' | 'public_task';

export interface AgeRule {
  jurisdiction: Jurisdiction;
  consentAge: number;
  sourceRef: string;
  verifiedOn: string;
}

export const NATIONAL_CONSENT_AGE_RULES: AgeRule[] = [
  { jurisdiction: 'BE', consentAge: 13, sourceRef: 'Belgian national implementation of GDPR Art. 8', verifiedOn: '2026-12-26' },
  { jurisdiction: 'FI', consentAge: 13, sourceRef: 'Finnish national implementation of GDPR Art. 8', verifiedOn: '2026-12-26' },
  { jurisdiction: 'PT', consentAge: 13, sourceRef: 'Portuguese national implementation of GDPR Art. 8', verifiedOn: '2026-12-26' },
  { jurisdiction: 'SE', consentAge: 13, sourceRef: 'Swedish national implementation of GDPR Art. 8', verifiedOn: '2026-12-26' },
  { jurisdiction: 'IT', consentAge: 14, sourceRef: 'Italian national implementation of GDPR Art. 8', verifiedOn: '2026-12-26' },
  { jurisdiction: 'ES', consentAge: 14, sourceRef: 'Spanish national implementation of GDPR Art. 8', verifiedOn: '2026-12-26' },
  { jurisdiction: 'FR', consentAge: 15, sourceRef: 'French national implementation of GDPR Art. 8', verifiedOn: '2026-12-26' },
  { jurisdiction: 'DE', consentAge: 16, sourceRef: 'German national implementation of GDPR Art. 8', verifiedOn: '2026-12-26' },
  { jurisdiction: 'IE', consentAge: 16, sourceRef: 'Irish national implementation of GDPR Art. 8', verifiedOn: '2026-12-26' },
  { jurisdiction: 'NL', consentAge: 16, sourceRef: 'Dutch national implementation of GDPR Art. 8', verifiedOn: '2026-12-26' },
];

export function euConsentAge(jurisdiction: Jurisdiction, rules: AgeRule[] = NATIONAL_CONSENT_AGE_RULES): number {
  if (jurisdiction === 'EU' || jurisdiction === 'US') return 16;
  const rule = rules.find((item) => item.jurisdiction === jurisdiction);
  return rule ? rule.consentAge : 16;
}

export interface ChildProcessingInput {
  jurisdiction: Jurisdiction;
  age: number;
  basis: LawfulBasis;
  informationSocietyService: boolean;
  offeredDirectlyToChild: boolean;
  coppaCoveredOperator: boolean;
  coppaDirectedOrActualKnowledge: boolean;
}

export interface ChildProcessingResult {
  euParentalConsentRequired: boolean;
  coppaVerifiableParentalConsentRequired: boolean;
  coppaSeparateAdvertisingConsentRequired: boolean;
  dpiaScreeningRecommended: boolean;
  consentAge: number;
  rationale: string;
}

export function assessChildProcessing(input: ChildProcessingInput): ChildProcessingResult {
  if (!Number.isInteger(input.age) || input.age < 0 || input.age > 120) {
    throw new Error('Provide a valid age');
  }
  const consentAge = euConsentAge(input.jurisdiction);
  const euScope =
    input.jurisdiction !== 'US' &&
    input.basis === 'consent' &&
    input.informationSocietyService &&
    input.offeredDirectlyToChild;
  const euParentalConsentRequired = euScope && input.age < consentAge;

  const coppaChild = input.jurisdiction === 'US' &&
    input.coppaCoveredOperator &&
    input.coppaDirectedOrActualKnowledge &&
    input.age < 13;
  const coppaVerifiableParentalConsentRequired = coppaChild;
  const coppaSeparateAdvertisingConsentRequired = coppaChild;

  const childPresent = input.age < 18;
  return {
    euParentalConsentRequired,
    coppaVerifiableParentalConsentRequired,
    coppaSeparateAdvertisingConsentRequired,
    dpiaScreeningRecommended: childPresent,
    consentAge: input.jurisdiction === 'US' ? 13 : consentAge,
    rationale: euParentalConsentRequired
      ? `Article 8 parental consent required: under ${consentAge} in ${input.jurisdiction} for consent-based information society services offered directly to the child`
      : coppaChild
        ? 'COPPA verifiable parental consent and separate third-party advertising consent required for a child under 13'
        : 'No Article 8/COPPA parental-consent trigger recorded; document the basis, child safeguards and any national rules',
  };
}
```

```sql
-- migrations/0001_gdpr_children.sql
CREATE TABLE IF NOT EXISTS gdpr_child_age_rule (
  id TEXT PRIMARY KEY,
  jurisdiction TEXT NOT NULL,
  service_scope TEXT NOT NULL CHECK (service_scope IN ('information_society_service')),
  consent_age INTEGER NOT NULL CHECK (consent_age BETWEEN 13 AND 16),
  source_ref TEXT NOT NULL,
  verified_on TEXT NOT NULL,
  UNIQUE (jurisdiction, service_scope)
);

CREATE TABLE IF NOT EXISTS gdpr_child_age_check (
  id TEXT PRIMARY KEY,
  subject_key TEXT NOT NULL,
  jurisdiction TEXT NOT NULL,
  age_band TEXT NOT NULL CHECK (age_band IN ('under_13', '13_15', '16_17', '18_plus')),
  verification_method TEXT NOT NULL CHECK (
    verification_method IN ('date_of_birth_declaration', 'neutral_age_gate', 'parent_attestation', 'document_check', 'other')
  ),
  eu_parental_consent_required INTEGER NOT NULL DEFAULT 0 CHECK (eu_parental_consent_required IN (0, 1)),
  coppa_verifiable_consent_required INTEGER NOT NULL DEFAULT 0 CHECK (coppa_verifiable_consent_required IN (0, 1)),
  assessed_at TEXT NOT NULL,
  outcome TEXT NOT NULL CHECK (outcome IN ('allowed', 'parental_consent_pending', 'blocked'))
);

CREATE INDEX IF NOT EXISTS idx_gdpr_child_age_check_subject ON gdpr_child_age_check(subject_key);
CREATE INDEX IF NOT EXISTS idx_gdpr_child_age_check_outcome ON gdpr_child_age_check(outcome);
```

## 2. Age Verification, Parental Consent and Separate Advertising Consent

```typescript
// src/gdpr/children-consent.ts
import { assessChildProcessing, type LawfulBasis, type Jurisdiction } from './children';

export interface AgeCheckInput {
  subjectKey: string;
  jurisdiction: Jurisdiction;
  age: number;
  basis: LawfulBasis;
  informationSocietyService: boolean;
  offeredDirectlyToChild: boolean;
  verificationMethod: 'date_of_birth_declaration' | 'neutral_age_gate' | 'parent_attestation' | 'document_check' | 'other';
  coppaCoveredOperator: boolean;
  coppaDirectedOrActualKnowledge: boolean;
  assessedAt: string;
}

function ageBand(age: number): 'under_13' | '13_15' | '16_17' | '18_plus' {
  if (age < 13) return 'under_13';
  if (age < 16) return '13_15';
  if (age < 18) return '16_17';
  return '18_plus';
}

export async function recordAgeCheck(
  input: AgeCheckInput,
  db: D1Database,
): Promise<{ id: string; outcome: string }> {
  const assessment = assessChildProcessing({
    jurisdiction: input.jurisdiction,
    age: input.age,
    basis: input.basis,
    informationSocietyService: input.informationSocietyService,
    offeredDirectlyToChild: input.offeredDirectlyToChild,
    coppaCoveredOperator: input.coppaCoveredOperator,
    coppaDirectedOrActualKnowledge: input.coppaDirectedOrActualKnowledge,
  });

  const consentRequired =
    assessment.euParentalConsentRequired || assessment.coppaVerifiableParentalConsentRequired;
  const method = input.verificationMethod;
  const weakForCoppa = assessment.coppaVerifiableParentalConsentRequired &&
    (method === 'date_of_birth_declaration' || method === 'neutral_age_gate');
  const outcome = weakForCoppa
    ? 'parental_consent_pending'
    : consentRequired
      ? 'parental_consent_pending'
      : 'allowed';

  const id = crypto.randomUUID();
  await db.prepare(`
    INSERT INTO gdpr_child_age_check
      (id, subject_key, jurisdiction, age_band, verification_method,
       eu_parental_consent_required, coppa_verifiable_consent_required, assessed_at, outcome)
    VALUES (?1, ?2, ?3, ?4, ?5, ?6, ?7, ?8, ?9)
  `).bind(
    id,
    input.subjectKey,
    input.jurisdiction,
    ageBand(input.age),
    method,
    assessment.euParentalConsentRequired ? 1 : 0,
    assessment.coppaVerifiableParentalConsentRequired ? 1 : 0,
    input.assessedAt,
    outcome,
  ).run();

  return { id, outcome };
}

export interface ParentalConsentInput {
  subjectKey: string;
  jurisdiction: Jurisdiction;
  standard: 'gdpr_parental_responsibility' | 'coppa_vpc';
  scope: 'service' | 'third_party_disclosure' | 'targeted_advertising';
  parentContactRef: string;
  method: string;
  grantedAt: string;
  evidenceRef: string;
}

export async function recordParentalConsent(
  input: ParentalConsentInput,
  db: D1Database,
): Promise<string> {
  if (!input.parentContactRef.trim() || !input.method.trim() || !input.evidenceRef.trim()) {
    throw new Error('Record the parent contact reference, verification method and evidence');
  }
  if (input.standard === 'coppa_vpc' &&
      (input.scope === 'third_party_disclosure' || input.scope === 'targeted_advertising') &&
      input.method === 'date_of_birth_declaration') {
    throw new Error('A date-of-birth declaration is not verifiable parental consent for COPPA third-party disclosures');
  }
  const id = crypto.randomUUID();
  await db.prepare(`
    INSERT INTO gdpr_child_parental_consent
      (id, subject_key, jurisdiction, standard, scope, parent_contact_ref, method, evidence_ref, granted_at)
    VALUES (?1, ?2, ?3, ?4, ?5, ?6, ?7, ?8, ?9)
  `).bind(
    id,
    input.subjectKey,
    input.jurisdiction,
    input.standard,
    input.scope,
    input.parentContactRef.trim(),
    input.method.trim(),
    input.evidenceRef.trim(),
    input.grantedAt,
  ).run();
  return id;
}

export async function withdrawParentalConsent(
  consentId: string,
  withdrawnAt: string,
  db: D1Database,
): Promise<void> {
  await db.prepare(`
    UPDATE gdpr_child_parental_consent
    SET withdrawn_at = ?1
    WHERE id = ?2 AND withdrawn_at IS NULL
  `).bind(withdrawnAt, consentId).run();
}
```

```sql
CREATE TABLE IF NOT EXISTS gdpr_child_parental_consent (
  id TEXT PRIMARY KEY,
  subject_key TEXT NOT NULL,
  jurisdiction TEXT NOT NULL,
  standard TEXT NOT NULL CHECK (standard IN ('gdpr_parental_responsibility', 'coppa_vpc')),
  scope TEXT NOT NULL CHECK (scope IN ('service', 'third_party_disclosure', 'targeted_advertising')),
  parent_contact_ref TEXT NOT NULL,
  method TEXT NOT NULL,
  evidence_ref TEXT NOT NULL,
  granted_at TEXT NOT NULL,
  withdrawn_at TEXT
);

CREATE INDEX IF NOT EXISTS idx_gdpr_child_parental_consent_subject ON gdpr_child_parental_consent(subject_key);
CREATE INDEX IF NOT EXISTS idx_gdpr_child_parental_consent_scope ON gdpr_child_parental_consent(subject_key, scope);
```

## 3. Child Data Inventory, Retention and Sharing Controls

```typescript
// src/gdpr/children-inventory.ts
export interface ChildDataInventoryInput {
  subjectKey: string;
  dataCategory: string;
  purpose: string;
  lawfulBasis: 'consent' | 'contract' | 'legitimate_interest' | 'legal_obligation' | 'vital_interests' | 'public_task';
  retentionDays: number;
  retentionCriteria: string;
  sharingRecipient: string;
  sharingPurpose: 'service' | 'third_party_disclosure' | 'targeted_advertising' | 'none';
  minimizationReviewOn: string;
}

export async function recordChildDataInventory(
  input: ChildDataInventoryInput,
  db: D1Database,
): Promise<string> {
  if (input.retentionDays <= 0 && input.retentionCriteria.trim().length < 10) {
    throw new Error('State a retention period or criteria for child data');
  }
  if (input.sharingPurpose === 'targeted_advertising' && input.lawfulBasis === 'legitimate_interest') {
    throw new Error('Targeted advertising to children requires a specific consent or authorisation, not legitimate interest');
  }
  const id = crypto.randomUUID();
  await db.prepare(`
    INSERT INTO gdpr_child_data_inventory
      (id, subject_key, data_category, purpose, lawful_basis, retention_days,
       retention_criteria, sharing_recipient, sharing_purpose, minimization_review_on)
    VALUES (?1, ?2, ?3, ?4, ?5, ?6, ?7, ?8, ?9, ?10)
  `).bind(
    id,
    input.subjectKey,
    input.dataCategory.trim(),
    input.purpose.trim(),
    input.lawfulBasis,
    input.retentionDays,
    input.retentionCriteria.trim(),
    input.sharingRecipient.trim(),
    input.sharingPurpose,
    input.minimizationReviewOn,
  ).run();
  return id;
}
```

```sql
CREATE TABLE IF NOT EXISTS gdpr_child_data_inventory (
  id TEXT PRIMARY KEY,
  subject_key TEXT NOT NULL,
  data_category TEXT NOT NULL,
  purpose TEXT NOT NULL,
  lawful_basis TEXT NOT NULL CHECK (
    lawful_basis IN ('consent', 'contract', 'legitimate_interest', 'legal_obligation', 'vital_interests', 'public_task')
  ),
  retention_days INTEGER NOT NULL CHECK (retention_days >= 0),
  retention_criteria TEXT NOT NULL DEFAULT '',
  sharing_recipient TEXT NOT NULL DEFAULT '',
  sharing_purpose TEXT NOT NULL CHECK (
    sharing_purpose IN ('service', 'third_party_disclosure', 'targeted_advertising', 'none')
  ),
  minimization_review_on TEXT NOT NULL
);

CREATE INDEX IF NOT EXISTS idx_gdpr_child_data_inventory_subject ON gdpr_child_data_inventory(subject_key);
```

## Anti-patterns

- Treating a single jurisdiction's age of consent as universal or forcing every user under 16 through parental consent when the processing is not consent-based information society services; check national law and the actual basis.
- Using a checkbox "I am over 13" or a self-declared age as sufficient verification for a service directed at children or for COPPA-covered collection.
- Allowing behavioural advertising, third-party disclosure or sharing of children's data under the general terms of service or a single "accept all" banner.
- Retaining children's data indefinitely for analytics, model training or engagement loops; COPPA requires retention only as long as reasonably necessary for a specific purpose and GDPR Article 5(1)(e) sets a parallel limit.
- Listing parental consent methods as an exhaustive universal list or treating government ID or credit-card verification as mandatory in every case; match the method to the risk, jurisdiction and applicable rule.
- Applying one lawful-basis analysis to all processing: Article 8 only governs consent-based information society services offered directly to a child; other bases need their own Article 6 condition, child-specific safeguards and DPIA screening.
- Installing non-essential tracking or targeted advertising without ePrivacy consent and, under COPPA, separate verifiable parental consent.
- Ignoring the 2025 COPPA amendments' biometric identifier and government identifier definition, retention limit, Safe Harbor transparency or compliance date.

## Gotchas

- Article 8(1) default age is 16 unless the Member State has lowered it to not below 13; verified illustrative ages in this card are 13 in Belgium, Finland, Portugal and Sweden; 14 in Italy and Spain; 15 in France; 16 in Germany, Ireland and the Netherlands. Verify every market before launch.
- Article 8(2) requires reasonable efforts to verify parental consent taking available technology into account; Article 8(3) preserves national contract law rules, so check local law for contract capacity too.
- Article 8 applies only where Article 6(1)(a) consent is the basis for an information society service offered directly to a child; contract, legal obligation, legitimate interest and other bases require their own assessment and child-specific safeguards (Article 6(1)(f) explicitly highlights children in the balancing test).
- COPPA's 2025 amendments were published at 90 FR 16918 on 22 April 2025, became effective 23 June 2025, and most provisions have a compliance date of 22 April 2026; earlier compliance dates apply to certain § 312.11 Safe Harbor provisions. Biometric identifiers and government-issued identifiers are now within "personal information", and separate verifiable parental consent is required for third-party disclosures including targeted advertising.
- COPPA Safe Harbor programs may be used for verifiable parental consent and compliance; the 2025 amendments increase their public disclosure and FTC reporting obligations.
- Under-16 conservative global policy is a product choice, not a substitute for the legal analysis; US under-13 COPPA applies independently of the EU age matrix.
- Children's data is a WP248 vulnerable-data-subject indicator and large-scale profiling or monitoring is likely high risk; screen for a DPIA under Article 35 and consider Article 9 special-category rules for biometric data used for unique identification.
- A neutral age gate may deter but not conclusively verify age; where a service has actual knowledge of child users or is directed at children, apply the full COPPA and GDPR child safeguards regardless of the gate result.
- Parental consent withdrawal must be as easy as giving consent (GDPR Article 7(3)) and must stop the covered processing; update or delete child data as required by the applicable retention rules.
- Use child-friendly, clear and plain language notices (GDPR Article 12(1)) and keep the notice version shown to parents and children.

## Verification

```sql
-- Member State consent ages outside the lawful 13-16 range
SELECT jurisdiction, consent_age
FROM gdpr_child_age_rule
WHERE consent_age < 13 OR consent_age > 16;

-- Age checks requiring parental consent but still pending
SELECT id, subject_key, jurisdiction, eu_parental_consent_required, coppa_verifiable_consent_required, outcome
FROM gdpr_child_age_check
WHERE outcome = 'parental_consent_pending';

-- COPPA-required children without a COPPA verifiable parental consent record
SELECT c.subject_key, c.jurisdiction
FROM gdpr_child_age_check c
WHERE c.coppa_verifiable_consent_required = 1
  AND NOT EXISTS (
    SELECT 1 FROM gdpr_child_parental_consent p
    WHERE p.subject_key = c.subject_key AND p.standard = 'coppa_vpc' AND p.withdrawn_at IS NULL
  );

-- EU Article 8 parental consent required but no active parental responsibility consent
SELECT c.subject_key, c.jurisdiction
FROM gdpr_child_age_check c
WHERE c.eu_parental_consent_required = 1
  AND NOT EXISTS (
    SELECT 1 FROM gdpr_child_parental_consent p
    WHERE p.subject_key = c.subject_key AND p.standard = 'gdpr_parental_responsibility' AND p.withdrawn_at IS NULL
  );

-- Child data shared for targeted advertising without a separate consent record
SELECT i.subject_key, i.data_category, i.sharing_recipient
FROM gdpr_child_data_inventory i
WHERE i.sharing_purpose = 'targeted_advertising'
  AND NOT EXISTS (
    SELECT 1 FROM gdpr_child_parental_consent p
    WHERE p.subject_key = i.subject_key
      AND p.scope = 'targeted_advertising'
      AND p.withdrawn_at IS NULL
  );

-- Child data inventory with no retention limit and no criteria
SELECT subject_key, data_category
FROM gdpr_child_data_inventory
WHERE retention_days = 0 AND trim(retention_criteria) = '';

-- Child inventory reviews overdue
SELECT subject_key, data_category, minimization_review_on
FROM gdpr_child_data_inventory
WHERE julianday(minimization_review_on) < julianday('now');

-- Parental consents withdrawn but still used for any child inventory item's subject
SELECT p.id, p.subject_key, p.scope, p.withdrawn_at
FROM gdpr_child_parental_consent p
WHERE p.withdrawn_at IS NOT NULL
  AND EXISTS (
    SELECT 1 FROM gdpr_child_age_check c
    WHERE c.subject_key = p.subject_key AND c.outcome = 'allowed'
  );
```

```bash
# Count child age checks by jurisdiction and outcome
npx wrangler d1 execute CHILD_DB --command \
  "SELECT jurisdiction, outcome, COUNT(*) AS checks FROM gdpr_child_age_check GROUP BY jurisdiction, outcome"
```

## Related

- [GDPR Consent Management](gdpr-consent-management.md)
- [GDPR Privacy Notice Template](gdpr-privacy-notice-template.md)
- [GDPR Article 35 DPIA High-Risk Processing Workers](gdpr-article-35-dpia-high-risk-processing-workers.md)
- [GDPR Cookie Consent Implementation](gdpr-cookie-consent-implementation.md)
- [GDPR Legitimate Interest Assessment](gdpr-legitimate-interest-assessment.md)
- [Children's Privacy 2026 COPPA 2 State Laws](childrens-privacy-2026-coppa-2-state-laws.md)
- [Age-Appropriate Design Codes Children Privacy](age-appropriate-design-codes-children-privacy.md)
- [GDPR Data Retention Policy](gdpr-data-retention-policy.md)

## Sources

- Regulation (EU) 2016/679 (GDPR), official consolidated text: https://eur-lex.europa.eu/eli/reg/2016/679/oj
- Children's Online Privacy Protection Rule, final rule amendments, 90 FR 16918 (22 April 2025): https://www.federalregister.gov/documents/2025/04/22/2025-05904/childrens-online-privacy-protection-rule
- FTC press release, 16 January 2025, on the COPPA Rule amendments: https://www.ftc.gov/news-events/news/press-releases/2025/01/ftc-finalizes-changes-childrens-privacy-rule-limiting-companies-ability-monetize-kids-data
- EDPB Guidelines 05/2020 on consent under Regulation 2016/679: https://www.edpb.europa.eu/documents/guideline/guidelines-052020-on-consent-under-regulation-2016679_en
- Directive 2002/58/EC (ePrivacy Directive), consolidated text: https://eur-lex.europa.eu/eli/dir/2002/58/oj
- Cloudflare Workers documentation: https://developers.cloudflare.com/workers/
- Cloudflare D1 documentation: https://developers.cloudflare.com/d1/
