# gdpr-privacy-notice-template

**Issue:** Structuring GDPR-compliant privacy notices under Articles 13 and 14
**Date:** 2026-08-11
**Status:** documented

## Status correction

Corrected on 2026-12-26 against Regulation (EU) 2016/679 (GDPR), in particular Articles 12, 13 and 14, and Article 29 Working Party Guidelines on transparency under Regulation 2016/679 (WP260 rev.01, endorsed by the EDPB).

Earlier revisions omitted several Article 13(1)/(2) and 14(1)/(2) items (legitimate interests, recipients, transfer safeguards, statutory or contractual requirement and consequences, automated decision-making logic and consequences, and the Article 14 source disclosure), reduced Article 14 timing to "within 1 month or first communication", omitted the first-disclosure branch and Article 14(5) exceptions, gave an invented three-year retention example as template text, and linked non-existent pages. Corrected positions:

- **Transparency standard (§ 12(1)–(3))**: information must be provided in a concise, transparent, intelligible and easily accessible form, using clear and plain language, in particular for information addressed to a child; in writing or by other means including electronic; orally on request where identity is proven by other means. Where a request is made electronically, the information must be provided electronically where possible, unless otherwise requested (§ 12(3)).
- **Article 13(1)(a)–(f) — direct collection**: at the time data are obtained, state (a) identity and contact details of the controller and, where applicable, the controller's representative; (b) DPO contact details where applicable; (c) purposes and the legal basis; (d) where Article 6(1)(f) applies, the legitimate interests pursued by the controller or a third party; (e) recipients or categories of recipients; (f) any intended third-country or international-organisation transfer, the existence or absence of an adequacy decision, or reference to the appropriate safeguards under Article 46/47, or Article 49(1) second subparagraph, and the means to obtain a copy.
- **Article 13(2)(a)–(f) — further information**: retention period or the criteria used to determine it; existence of the rights to access, rectification, erasure, restriction, objection and data portability; where processing is based on Article 6(1)(a) or 9(2)(a), the right to withdraw consent at any time without affecting lawfulness before withdrawal; the right to lodge a complaint with a supervisory authority; whether provision is a statutory or contractual requirement, or a requirement necessary to enter into a contract, and the consequences of failure to provide the data; the existence of automated decision-making, including profiling under Article 22(1) and (4), and meaningful information about the logic involved, the significance and the envisaged consequences.
- **Article 13(3)–(4)**: where the controller intends to process the data for a new purpose, it must provide prior notice of that other purpose and any relevant further information before the further processing. Paragraphs 1–3 do not apply where and insofar as the data subject already has the information.
- **Article 14(1)(a)–(f) — third-party sources**: state the Article 13(1)-style contents plus the categories of personal data concerned and, under Article 14(2)(g), the source from which the personal data originate and whether it came from publicly accessible sources. Article 14(2) also includes legitimate interests, rights, withdrawal, complaint, retention and automated decision-making.
- **Article 14(3)(a)–(c) timing**: within a reasonable period after obtaining the data, but at the latest within one month, having regard to the specific circumstances; if the data are to be used for communication with the data subject, at the latest at the time of the first communication; if disclosure to another recipient is envisaged, at the latest when the data are first disclosed. The applicable deadline is the earliest relevant event, not simply "one month or first communication".
- **Article 14(4)–(5)**: further processing for a new purpose requires prior notice of that purpose and relevant further information. Paragraphs 1–4 do not apply where the data subject already has the information; where provision would be impossible or involve a disproportionate effort (in particular for archiving in the public interest, scientific or historical research or statistical purposes under Article 89(1) or where notice would render those objectives impossible or seriously impair them), subject to appropriate measures including making the information publicly available; where obtaining or disclosure is expressly laid down by Union or Member State law which provides appropriate measures; or where the data must remain confidential subject to a legal obligation of professional secrecy.
- **No invented retention period**: a template must not state an arbitrary "3 years post-last-purchase" period; it must either state the actual retention period for that processing or the criteria used to determine it.
- **Automated decisions**: Article 13(2)(f) and 14(2)(g) require the existence of automated decision-making, including profiling under Article 22(1) and (4), and at least in those cases meaningful information about the logic involved, the significance and the envisaged consequences. Article 22 contains the substantive rights; a one-line "we use AI" is not meaningful information.
- **Updating does not create a basis**: updating a privacy notice does not itself supply a lawful basis for a new purpose. Where further processing is not based on consent or a compatible Union/Member State law, Article 6(4) compatibility factors must be assessed; where the basis is consent, a new consent may be required, and where Article 13(3)/14(4) applies, prior notice of the new purpose is required.
- **Cookies are separate (ePrivacy)**: Article 5(3) of Directive 2002/58/EC governs consent for storing or accessing information on terminal equipment, with its own exceptions; a cookie banner does not replace the Article 13/14 notice, and the two should link clearly.
- **Icons and language (§ 12(7)–(8))**: standardised icons may give an easily visible, intelligible and clearly legible overview of intended processing; where presented electronically, they must be machine-readable. Notices must be clear and plain language for children, and Member State law may add requirements.
- **Code and links**: replaced the placeholder template text and dead references with a versioned D1 notice schema, a TypeScript completeness validator and Article 14 timing function, relative links to existing cards and official sources.

## Symptom / Use-case

A product team copies a competitor's privacy policy, adds "we may share data with partners" and "we use AI", and links it from a cookie banner. Later, a customer asks where the company got their data, why a retention period is undefined, and which legitimate interest supports a new marketing use. The notice was updated without re-consent and without prior notice of the new purpose. The team needs a versioned notice model with required Article 13/14 items, purpose-level legal basis and retention, automated decision-making details, delivery timing by trigger, and a change log for prior-notice duties.

## Context

Key requirements in force on 26 December 2026:

- **Instrument**: Regulation (EU) 2016/679 (GDPR), Articles 12, 13 and 14; Directive 2002/58/EC (ePrivacy Directive) Article 5(3) for terminal-equipment storage and access; WP260 rev.01 for transparency guidance.
- **Direct collection (§ 13)**: notice at the time data are obtained with the § 13(1)(a)–(f) and § 13(2)(a)–(f) contents; further processing notice under § 13(3).
- **Third-party collection (§ 14)**: the § 14(1)(a)–(f) and § 14(2)(a)–(g) contents; timing under § 14(3)(a)–(c); further processing notice under § 14(4); exceptions under § 14(5)(a)–(d).
- **Format (§ 12)**: concise, transparent, intelligible, easily accessible, clear and plain language; electronic where requested electronically and possible; icons under § 12(7)–(8).
- **Evidence**: approved notice versions, item-level completeness checks, purpose-level basis and retention, delivery records with due dates, change history.

---

## 1. Notice Model, Required Items and Completeness Validation

```typescript
// src/gdpr/privacy-notice.ts
export type LawfulBasis =
  | 'consent'
  | 'contract'
  | 'legal_obligation'
  | 'vital_interests'
  | 'public_task'
  | 'legitimate_interest';

export type SourceMode = 'direct' | 'third_party';

export const ARTICLE_13_1_ITEMS = [
  'controller_identity_contact',
  'representative_contact',
  'dpo_contact',
  'purposes_and_basis',
  'legitimate_interests',
  'recipients',
  'third_country_transfer',
] as const;

export const ARTICLE_13_2_ITEMS = [
  'retention',
  'rights',
  'withdraw_consent',
  'complaint_right',
  'statutory_or_contractual_requirement',
  'automated_decision_making',
] as const;

export const ARTICLE_14_EXTRA_ITEMS = ['data_categories', 'sources'] as const;

export interface PurposeDisclosure {
  purpose: string;
  basis: LawfulBasis;
  legitimateInterest?: string;
  retentionPeriod?: string;
  retentionCriteria?: string;
  automatedDecision: boolean;
  logicSummary?: string;
  significance?: string;
  consequences?: string;
}

export interface NoticeDraft {
  sourceMode: SourceMode;
  controllerIdentityContact: string;
  euRepresentativeAppointed: boolean;
  representativeContact?: string;
  dpoDesignated: boolean;
  dpoContact?: string;
  recipients: string;
  thirdCountryTransfer: boolean;
  transferSafeguards?: string;
  purposes: PurposeDisclosure[];
  rightsSummary: string;
  withdrawConsentStatement?: string;
  complaintRight: string;
  statutoryOrContractualRequirement: string;
  dataCategories?: string;
  sources?: string;
  childFacing: boolean;
  plainLanguageChecked: boolean;
}

export interface NoticeDefect {
  field: string;
  message: string;
}

export function validateNoticeDraft(draft: NoticeDraft): NoticeDefect[] {
  const defects: NoticeDefect[] = [];
  const requireText = (field: string, value: string | undefined) => {
    if (!value || value.trim().length === 0) defects.push({ field, message: 'Required disclosure is missing' });
  };

  requireText('controllerIdentityContact', draft.controllerIdentityContact);
  requireText('recipients', draft.recipients);
  requireText('rightsSummary', draft.rightsSummary);
  requireText('complaintRight', draft.complaintRight);
  requireText('statutoryOrContractualRequirement', draft.statutoryOrContractualRequirement);
  if (draft.euRepresentativeAppointed) requireText('representativeContact', draft.representativeContact);
  if (draft.dpoDesignated) requireText('dpoContact', draft.dpoContact);
  if (draft.thirdCountryTransfer) requireText('transferSafeguards', draft.transferSafeguards);
  if (draft.sourceMode === 'third_party') {
    requireText('dataCategories', draft.dataCategories);
    requireText('sources', draft.sources);
  }
  if (!draft.plainLanguageChecked) {
    defects.push({ field: 'plainLanguageChecked', message: 'Record the plain-language review' });
  }
  if (draft.purposes.length === 0) {
    defects.push({ field: 'purposes', message: 'At least one purpose disclosure is required' });
  }

  for (const [index, purpose] of draft.purposes.entries()) {
    const prefix = `purposes[${index}]`;
    requireText(`${prefix}.purpose`, purpose.purpose);
    if (!purpose.retentionPeriod?.trim() && !purpose.retentionCriteria?.trim()) {
      defects.push({ field: `${prefix}.retention`, message: 'State the retention period or the criteria used' });
    }
    if (purpose.basis === 'legitimate_interest') {
      requireText(`${prefix}.legitimateInterest`, purpose.legitimateInterest);
    }
    if (purpose.automatedDecision) {
      requireText(`${prefix}.logicSummary`, purpose.logicSummary);
      requireText(`${prefix}.significance`, purpose.significance);
      requireText(`${prefix}.consequences`, purpose.consequences);
    }
  }

  if (draft.purposes.some((purpose) => purpose.basis === 'consent')) {
    requireText('withdrawConsentStatement', draft.withdrawConsentStatement);
  }

  return defects;
}
```

```sql
-- migrations/0001_gdpr_privacy_notice.sql
CREATE TABLE IF NOT EXISTS gdpr_privacy_notice (
  id TEXT PRIMARY KEY,
  version_label TEXT NOT NULL,
  locale TEXT NOT NULL,
  controller_contact TEXT NOT NULL,
  eu_representative_contact TEXT NOT NULL DEFAULT '',
  dpo_contact TEXT NOT NULL DEFAULT '',
  source_mode TEXT NOT NULL CHECK (source_mode IN ('direct', 'third_party')),
  effective_from TEXT NOT NULL,
  review_on TEXT NOT NULL,
  status TEXT NOT NULL DEFAULT 'draft' CHECK (status IN ('draft', 'published', 'retired')),
  plain_language_checked INTEGER NOT NULL DEFAULT 0 CHECK (plain_language_checked IN (0, 1)),
  created_at TEXT NOT NULL DEFAULT (datetime('now'))
);

CREATE TABLE IF NOT EXISTS gdpr_privacy_notice_item (
  id TEXT PRIMARY KEY,
  notice_id TEXT NOT NULL REFERENCES gdpr_privacy_notice(id),
  item_key TEXT NOT NULL,
  applicable INTEGER NOT NULL DEFAULT 1 CHECK (applicable IN (0, 1)),
  present INTEGER NOT NULL DEFAULT 0 CHECK (present IN (0, 1)),
  content_ref TEXT NOT NULL DEFAULT ''
);

CREATE TABLE IF NOT EXISTS gdpr_privacy_notice_purpose (
  id TEXT PRIMARY KEY,
  notice_id TEXT NOT NULL REFERENCES gdpr_privacy_notice(id),
  purpose TEXT NOT NULL,
  lawful_basis TEXT NOT NULL CHECK (
    lawful_basis IN ('consent', 'contract', 'legal_obligation', 'vital_interests', 'public_task', 'legitimate_interest')
  ),
  legitimate_interest TEXT NOT NULL DEFAULT '',
  retention_period TEXT NOT NULL DEFAULT '',
  retention_criteria TEXT NOT NULL DEFAULT '',
  automated_decision INTEGER NOT NULL DEFAULT 0 CHECK (automated_decision IN (0, 1)),
  logic_summary TEXT NOT NULL DEFAULT '',
  significance TEXT NOT NULL DEFAULT '',
  consequences TEXT NOT NULL DEFAULT ''
);

CREATE INDEX IF NOT EXISTS idx_gdpr_privacy_notice_status ON gdpr_privacy_notice(status);
CREATE INDEX IF NOT EXISTS idx_gdpr_privacy_notice_item_notice ON gdpr_privacy_notice_item(notice_id);
CREATE INDEX IF NOT EXISTS idx_gdpr_privacy_notice_purpose_notice ON gdpr_privacy_notice_purpose(notice_id);
```

## 2. Publishing a Version and Persisting Purpose Disclosures

```typescript
// src/gdpr/privacy-notice-publish.ts
import {
  ARTICLE_13_1_ITEMS,
  ARTICLE_13_2_ITEMS,
  ARTICLE_14_EXTRA_ITEMS,
  validateNoticeDraft,
  type NoticeDraft,
} from './privacy-notice';

export interface PublishNoticeInput {
  versionLabel: string;
  locale: string;
  effectiveFrom: string;
  reviewOn: string;
  draft: NoticeDraft;
}

export async function publishNotice(
  input: PublishNoticeInput,
  db: D1Database,
): Promise<{ id: string; defects: number }> {
  const defects = validateNoticeDraft(input.draft);
  if (defects.length > 0) {
    throw new Error(`Privacy notice has ${defects.length} validation defect(s): ${defects[0].field}`);
  }

  const id = crypto.randomUUID();
  const draft = input.draft;
  const items: Array<{ key: string; applicable: boolean }> = [
    ...ARTICLE_13_1_ITEMS.map((key) => ({
      key,
      applicable: key === 'dpo_contact'
        ? draft.dpoDesignated
        : key === 'representative_contact'
          ? draft.euRepresentativeAppointed
          : key === 'legitimate_interests'
            ? draft.purposes.some((p) => p.basis === 'legitimate_interest')
            : key === 'third_country_transfer'
              ? draft.thirdCountryTransfer
              : true,
    })),
    ...ARTICLE_13_2_ITEMS.map((key) => ({
      key,
      applicable: key === 'withdraw_consent'
        ? draft.purposes.some((p) => p.basis === 'consent')
        : key === 'automated_decision_making'
          ? draft.purposes.some((p) => p.automatedDecision)
          : true,
    })),
    ...(draft.sourceMode === 'third_party'
      ? ARTICLE_14_EXTRA_ITEMS.map((key) => ({ key, applicable: true }))
      : []),
  ];

  const statements = [
    db.prepare(`
      INSERT INTO gdpr_privacy_notice
        (id, version_label, locale, controller_contact,
         eu_representative_contact, dpo_contact, source_mode, effective_from,
         review_on, status, plain_language_checked)
      VALUES (?1, ?2, ?3, ?4, ?5, ?6, ?7, ?8, ?9, 'published', ?10)
    `).bind(
      id,
      input.versionLabel,
      input.locale,
      draft.controllerIdentityContact,
      draft.euRepresentativeAppointed ? (draft.representativeContact ?? '') : '',
      draft.dpoDesignated ? (draft.dpoContact ?? '') : '',
      draft.sourceMode,
      input.effectiveFrom,
      input.reviewOn,
      draft.plainLanguageChecked ? 1 : 0,
    ),
    ...items.map((item) =>
      db.prepare(`
        INSERT INTO gdpr_privacy_notice_item
          (id, notice_id, item_key, applicable, present, content_ref)
        VALUES (?1, ?2, ?3, ?4, 1, ?5)
      `).bind(crypto.randomUUID(), id, item.key, item.applicable ? 1 : 0, `notice:${input.versionLabel}#${item.key}`),
    ),
    ...draft.purposes.map((purpose) =>
      db.prepare(`
        INSERT INTO gdpr_privacy_notice_purpose
          (id, notice_id, purpose, lawful_basis, legitimate_interest,
           retention_period, retention_criteria, automated_decision,
           logic_summary, significance, consequences)
        VALUES (?1, ?2, ?3, ?4, ?5, ?6, ?7, ?8, ?9, ?10, ?11)
      `).bind(
        crypto.randomUUID(),
        id,
        purpose.purpose.trim(),
        purpose.basis,
        purpose.legitimateInterest?.trim() ?? '',
        purpose.retentionPeriod?.trim() ?? '',
        purpose.retentionCriteria?.trim() ?? '',
        purpose.automatedDecision ? 1 : 0,
        purpose.logicSummary?.trim() ?? '',
        purpose.significance?.trim() ?? '',
        purpose.consequences?.trim() ?? '',
      ),
    ),
  ];

  await db.batch(statements);
  return { id, defects: defects.length };
}
```

## 3. Delivery Timing for Direct and Third-Party Collection

```typescript
// src/gdpr/privacy-notice-delivery.ts
export function addUtcMonths(iso: string, months: number): string {
  const date = new Date(iso);
  date.setUTCMonth(date.getUTCMonth() + months);
  return date.toISOString();
}

export interface Article14TimingInput {
  obtainedAt: string;
  usedForCommunication: boolean;
  firstCommunicationAt?: string;
  disclosureEnvisaged: boolean;
  firstDisclosureAt?: string;
}

export function article14NoticeDeadline(input: Article14TimingInput): string {
  const deadlines: string[] = [addUtcMonths(input.obtainedAt, 1)];
  if (input.usedForCommunication) {
    if (!input.firstCommunicationAt) throw new Error('Record firstCommunicationAt for communication use');
    deadlines.push(input.firstCommunicationAt);
  }
  if (input.disclosureEnvisaged) {
    if (!input.firstDisclosureAt) throw new Error('Record firstDisclosureAt for envisaged disclosure');
    deadlines.push(input.firstDisclosureAt);
  }
  return deadlines.reduce((earliest, current) =>
    new Date(current) < new Date(earliest) ? current : earliest,
  );
}

export interface DeliveryInput {
  noticeId: string;
  subjectKey: string;
  sourceMode: 'direct' | 'third_party';
  trigger: 'at_collection' | 'reasonable_period' | 'first_communication' | 'first_disclosure' | 'further_processing';
  deliveredAt: string;
  dueOn: string;
  channel: 'web' | 'email' | 'app' | 'post' | 'oral';
  proofRef: string;
}

export async function recordNoticeDelivery(input: DeliveryInput, db: D1Database): Promise<void> {
  if (new Date(input.deliveredAt) > new Date(input.dueOn)) {
    throw new Error('Privacy notice was delivered after the applicable deadline');
  }
  if (!input.proofRef.trim()) throw new Error('Record delivery evidence');
  await db.prepare(`
    INSERT INTO gdpr_privacy_notice_delivery
      (id, notice_id, subject_key, source_mode, trigger, delivered_at, due_on, channel, proof_ref)
    VALUES (?1, ?2, ?3, ?4, ?5, ?6, ?7, ?8, ?9)
  `).bind(
    crypto.randomUUID(),
    input.noticeId,
    input.subjectKey,
    input.sourceMode,
    input.trigger,
    input.deliveredAt,
    input.dueOn,
    input.channel,
    input.proofRef.trim(),
  ).run();
}

export interface ChangeInput {
  noticeId: string;
  changeType: 'new_purpose' | 'new_recipient' | 'new_retention' | 'new_controller' | 'correction';
  priorNoticeRequired: boolean;
  priorNoticeSentAt?: string;
  changeSummary: string;
}

export async function recordNoticeChange(input: ChangeInput, db: D1Database): Promise<void> {
  if (input.priorNoticeRequired && !input.priorNoticeSentAt) {
    throw new Error('Prior notice is required before the change takes effect');
  }
  await db.prepare(`
    INSERT INTO gdpr_privacy_notice_change
      (id, notice_id, change_type, prior_notice_required, prior_notice_sent_at, change_summary)
    VALUES (?1, ?2, ?3, ?4, ?5, ?6)
  `).bind(
    crypto.randomUUID(),
    input.noticeId,
    input.changeType,
    input.priorNoticeRequired ? 1 : 0,
    input.priorNoticeSentAt ?? null,
    input.changeSummary.trim(),
  ).run();
}
```

```sql
CREATE TABLE IF NOT EXISTS gdpr_privacy_notice_delivery (
  id TEXT PRIMARY KEY,
  notice_id TEXT NOT NULL REFERENCES gdpr_privacy_notice(id),
  subject_key TEXT NOT NULL,
  source_mode TEXT NOT NULL CHECK (source_mode IN ('direct', 'third_party')),
  trigger TEXT NOT NULL CHECK (
    trigger IN ('at_collection', 'reasonable_period', 'first_communication', 'first_disclosure', 'further_processing')
  ),
  delivered_at TEXT NOT NULL,
  due_on TEXT NOT NULL,
  channel TEXT NOT NULL CHECK (channel IN ('web', 'email', 'app', 'post', 'oral')),
  proof_ref TEXT NOT NULL DEFAULT ''
);

CREATE TABLE IF NOT EXISTS gdpr_privacy_notice_change (
  id TEXT PRIMARY KEY,
  notice_id TEXT NOT NULL REFERENCES gdpr_privacy_notice(id),
  change_type TEXT NOT NULL CHECK (
    change_type IN ('new_purpose', 'new_recipient', 'new_retention', 'new_controller', 'correction')
  ),
  prior_notice_required INTEGER NOT NULL DEFAULT 1 CHECK (prior_notice_required IN (0, 1)),
  prior_notice_sent_at TEXT,
  change_summary TEXT NOT NULL
);

CREATE INDEX IF NOT EXISTS idx_gdpr_privacy_notice_delivery_notice ON gdpr_privacy_notice_delivery(notice_id);
CREATE INDEX IF NOT EXISTS idx_gdpr_privacy_notice_change_notice ON gdpr_privacy_notice_change(notice_id);
```

## Anti-patterns

- Publishing a general wall of legal text that omits the Article 13/14 item-level disclosures, especially legitimate interests, recipients, transfer safeguards, statutory/contractual requirement or automated decision-making details.
- Putting an invented retention period such as "3 years post-last-purchase" in a template; state the actual period or the criteria used to determine it.
- Claiming "we use AI" without meaningful information about the logic involved, significance and envisaged consequences where Article 22(1)/(4) automated decision-making exists.
- Treating an Article 14 notice as due only "within one month or at first communication": a first disclosure can make notice due earlier.
- Updating a published notice for a new purpose without prior notice under Article 13(3)/14(4), or assuming a notice update itself provides a lawful basis or consent.
- Using a cookie banner as the privacy notice or a privacy notice as the ePrivacy consent mechanism; they serve different rules.
- Ignoring Article 14(5) exceptions by silently collecting third-party data without notice; exceptions require the stated conditions and, where relevant, public measures.
- Leaving notices unreviewed after purposes, recipients, transfers or retention rules change.

## Gotchas

- Article 13 notice is due at the time the data are obtained; Article 14 timing is the earliest of the reasonable-period/one-month cap, first communication and first disclosure.
- Where the data subject already has the information, Article 13(4) or 14(5)(a) may remove the duty, but record how and when the information was previously provided.
- Article 14(5)(b) "impossible or disproportionate effort" requires appropriate measures to protect rights and freedoms, including making the information publicly available; it is not a blanket excuse.
- Controller identity and contact details include a controller representative in the Union where Article 27 applies, and DPO contact details where a DPO is designated.
- Third-country transfers require either the adequacy-decision statement or reference to appropriate safeguards and the means to obtain a copy; a bare "may transfer internationally" is incomplete.
- Consent-based purposes require the withdrawal statement and the fact that withdrawal does not affect prior processing.
- Automated decision-making under Article 22(1) and (4) needs the logic, significance and consequences; recursively "we use algorithms" is not meaningful information.
- Privacy notice content must be tested for plain language and child accessibility; WP260 rev.01 recommends layered notices, with the full notice accessible.
- Icons under Article 12(7) must be clearly legible and machine-readable where electronic; icons do not replace the text disclosures.
- The notice is not a consent form; for ePrivacy Article 5(3) cookies and non-essential storage, a separate consent mechanism is needed unless an exception applies.

## Verification

```sql
-- Published notices with an applicable item missing
SELECT n.id, n.version_label, i.item_key
FROM gdpr_privacy_notice n
JOIN gdpr_privacy_notice_item i ON i.notice_id = n.id
WHERE n.status = 'published' AND i.applicable = 1 AND i.present = 0;

-- Purposes with neither a retention period nor criteria
SELECT n.id, n.version_label, p.purpose
FROM gdpr_privacy_notice_purpose p
JOIN gdpr_privacy_notice n ON n.id = p.notice_id
WHERE trim(p.retention_period) = '' AND trim(p.retention_criteria) = '';

-- Legitimate-interest purposes without the legitimate interest statement
SELECT p.notice_id, p.purpose
FROM gdpr_privacy_notice_purpose p
WHERE p.lawful_basis = 'legitimate_interest' AND trim(p.legitimate_interest) = '';

-- Automated decision-making disclosures missing logic, significance or consequences
SELECT p.notice_id, p.purpose
FROM gdpr_privacy_notice_purpose p
WHERE p.automated_decision = 1
  AND (trim(p.logic_summary) = '' OR trim(p.significance) = '' OR trim(p.consequences) = '');

-- Third-party source notices without data categories or sources items
SELECT n.id, n.version_label
FROM gdpr_privacy_notice n
WHERE n.source_mode = 'third_party'
  AND NOT EXISTS (
    SELECT 1 FROM gdpr_privacy_notice_item i
    WHERE i.notice_id = n.id AND i.item_key IN ('data_categories', 'sources') AND i.present = 1
  );

-- Notice deliveries recorded after the due date
SELECT id, notice_id, subject_key, trigger, delivered_at, due_on
FROM gdpr_privacy_notice_delivery
WHERE julianday(delivered_at) > julianday(due_on);

-- Changes requiring prior notice without a sent timestamp
SELECT id, notice_id, change_type
FROM gdpr_privacy_notice_change
WHERE prior_notice_required = 1 AND prior_notice_sent_at IS NULL;

-- Published notices overdue for review
SELECT id, version_label, review_on
FROM gdpr_privacy_notice
WHERE status = 'published' AND julianday(review_on) < julianday('now');
```

```bash
# Show the current published notice versions and review dates
npx wrangler d1 execute NOTICE_DB --command \
  "SELECT id, version_label, locale, effective_from, review_on FROM gdpr_privacy_notice WHERE status = 'published' ORDER BY effective_from DESC"
```

## Related

- [GDPR Consent Management](gdpr-consent-management.md)
- [GDPR DPO Role Requirements](gdpr-dpo-role-requirements.md)
- [GDPR Article 30 RoPA Automation](gdpr-article-30-ropa-automation.md)
- [GDPR Article 35 DPIA High-Risk Processing Workers](gdpr-article-35-dpia-high-risk-processing-workers.md)
- [GDPR Data Subject Rights API](gdpr-data-subject-rights-api.md)
- [GDPR Data Retention Policy](gdpr-data-retention-policy.md)
- [GDPR Legitimate Interest Assessment](gdpr-legitimate-interest-assessment.md)
- [Automated Decision-Making and Profiling — Transparency Obligations (GDPR Art. 22 + EU AI Act)](automated-decision-making-profiling-transparency.md)

## Sources

- Regulation (EU) 2016/679 (GDPR), official consolidated text: https://eur-lex.europa.eu/eli/reg/2016/679/oj
- WP260 rev.01, Article 29 Working Party Guidelines on transparency under Regulation 2016/679: https://ec.europa.eu/newsroom/article29/items/622227
- EDPB endorsed WP29 guidelines: https://www.edpb.europa.eu/endorsed-wp29-guidelines_en
- Directive 2002/58/EC (ePrivacy Directive), consolidated text: https://eur-lex.europa.eu/eli/dir/2002/58/oj
- Cloudflare Workers documentation: https://developers.cloudflare.com/workers/
- Cloudflare D1 documentation: https://developers.cloudflare.com/d1/
