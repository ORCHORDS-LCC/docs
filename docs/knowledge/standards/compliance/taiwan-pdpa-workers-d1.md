# Taiwan Personal Data Protection Act — Cloudflare Workers D1

Date: 2026-08-23
Author: example.com
Status: production

## Status correction

Corrected on 2026-12-25 against the Personal Data Protection Act (amended date 2025-11-11), its Enforcement Rules, the Laws & Regulations Database legislative history (recording that the 2025 amendments and Art. 1-1 are not yet in force), and the Personal Data Protection Commission Preparatory Office materials.

Earlier revisions said the PDPA was administered by a Personal Data Protection Commission (PDPC) established under the 2023 amendments; said a 2023 amendment required 72-hour breach notification to the PDPC and data subjects for sensitive-data breaches; listed disability and race/ethnicity as Art. 6 sensitive categories; allowed a 30-day response extendable to 60 days for all rights and included an objection right; treated an unlisted PDPC purpose code as a violation; called Arts. 47–48 civil fines; and described Art. 27 security without noting the 2025 amendment. Corrected positions:

- **In-force text vs promulgated 2025 amendments**: the Laws & Regulations Database shows the Act amended on 11 November 2025, but the Chinese legislative-history page records **"部分或全部條文尚未生效，最後生效日期：未定"** (not all or any of the provisions yet in force; final commencement date undetermined). Art. 1-1 (added 31 May 2023) also states that its commencement date is set by the Executive Yuan, and the PDPC Preparatory Office records it as not yet in force. The in-force Act is therefore the pre-2025 text (with the 2023 Art. 48 fine amendment in force since 31 May 2023). The 2025 amendments to Arts. 1-1, 12, 18, 21–26, 41, 47–49, 52, 53 and 55, the additions of Arts. 1-2, 20-1, 21-1 to 21-5, 51-1 and 53-1 and the Chapter 3-1 headings, and the deletion of Art. 27 take effect on the date or dates set by the Executive Yuan.
- **Regulator and PDPC status**: the Personal Data Protection Commission (PDPC) is not yet established. The **PDPC Preparatory Office** (個人資料保護委員會籌備處) operates; the organic law establishing the PDPC remains a draft in the Legislative Yuan, and the Preparatory Office's 17 October 2025 statement says formal establishment awaits it. Art. 1-1 (not in force) would transfer central-industry-authority and municipal matters and Arts. 53/55 to the PDPC from its establishment; since 1 January 2024 the Preparatory Office exercises the former National Development Council functions under Arts. 53/55. This card refers to the "competent authority" and does not treat the PDPC as the current regulator.
- **Purpose registry and lawful basis (Arts. 15, 19, 20, 53)**: Art. 53 provides that the competent authority prescribes specific purposes and categories of personal data and provides them to government and non-government agencies **for reference and use**; using an unlisted code is not itself an offence. For non-government agencies, Art. 19 (in force) requires a specific purpose plus one of eight bases: expressly required by law; contractual or quasi-contractual relationship with proper security measures; manifestly made public or legally publicized; statistics or academic research by an academic institution in the public interest (non-identifiable); consent; furthering public interests; publicly available sources unless the data subject has an overriding interest in prohibiting processing; or the data subject's rights and interests not being infringed. Art. 20 limits use to the necessary scope of the specific purpose; use for another purpose requires one of seven bases (law; public interest; preventing harm to life, body, freedom or property; preventing material harm to others' rights and interests; statistics/academic research; consent; or the data subject's rights and interests). Marketing use must cease on objection, and on first marketing use the agency must tell the data subject how to object and pay the related costs. The old `legitimate_interests` label and hardcoded purpose codes are withdrawn.
- **Special categories (Art. 6)**: medical records, healthcare, genetics, sex life, physical examination and criminal records — **not** disability or race/ethnicity. Collection, processing or use is prohibited unless on one of six bases: expressly required by law; necessary for a government agency's statutory duty or a non-government agency's statutory obligation with proper security and maintenance measures; manifestly made public by the data subject or legally publicized; statistics or academic research for healthcare, public health or crime prevention with non-identifiable processing; necessary to assist with statutory duties or obligations with security measures; or **written consent** (not beyond the necessary scope, not prohibited by law, freely given). Arts. 8 and 9 apply mutatis mutandis, and Art. 7(1), (2) and (4) govern consent.
- **Notice (Arts. 8–9)**: Art. 8 requires six items when collecting personal data (name of the agency; purpose of collection; categories of data; time period, territory, recipients and methods of use; Art. 3 rights and how to exercise them; rights and interests affected if the data subject does not provide the data), with waiver grounds. Art. 9 requires the source of the data and Art. 8 items 1–5 when data was not obtained from the data subject, with exemptions and the option to inform at first use. Enforcement Rules Art. 16 allows notice verbally, in writing, by telephone, SMS, email, fax, electronic documents or other effective means; Enforcement Rules Art. 14 permits electronic written consent under the Electronic Signatures Act.
- **Rights and deadlines (Arts. 3, 10, 11, 13, 14)**: Art. 3 rights are inquiry/review, copy, supplement or correct, cessation of collection/processing/use, and erasure; they cannot be waived or limited contractually in advance. There is **no general objection right** in Art. 3. Art. 13 sets two deadline tracks: requests under Art. 10 (inquiry/review/copy) — **15 days**, extendable by up to **15 days** with written reason notice; requests under Art. 11 (supplement/correct, cease, erase) — **30 days**, extendable by up to **30 days** with written notice. Art. 14 allows a fee for necessary costs. The earlier single 30+60-day deadline and the objection right are withdrawn.
- **Breach notification (Art. 12; Enforcement Rules Art. 22)**: the in-force Art. 12 (single paragraph) requires a government or non-government agency that becomes aware that the personal data it holds has been stolen, altered, damaged, lost or leaked to **notify the data subject**. Enforcement Rules Art. 22 (amended 2 March 2016) requires prompt notification by verbal, written, telephone, SMS, email, fax, electronic documents or other effective means; where the cost is disproportionate, Internet or media notice may be used; content includes the facts of the breach and the response measures adopted. There is **no 72-hour deadline and no regulator-notification duty in the in-force Act**. The 2025 amendment (not in force) would add multi-paragraph reporting to the competent authority and industry authorities, immediate countermeasures, documentation and record preservation, plus regulations on scope, content, method and time limits; those regulations are still in draft. The earlier "2023 amendment 72h to PDPC" claim is withdrawn.
- **Security (Arts. 27, 20-1)**: in-force Art. 27 requires security measures appropriate to the data; Enforcement Rules Art. 12 details personnel and resources, scope, risk management, breach prevention/notice/response, internal controls, data and personnel management, awareness and training, facility security, audit, logs and continuous improvement. The 2025 amendment (not in force) deletes Art. 27, adds Art. 20-1 (security and maintenance measures and regulations), and amends Art. 18 (government agency personal data protection officer, no adverse discipline, training).
- **Cross-border transfers (Art. 21)**: the competent authority may restrict a non-government agency's cross-border transfer where (1) major national interests are involved; (2) an international treaty or agreement so stipulates; (3) the recipient country lacks proper protection of personal data and the data subject's rights and interests may be harmed; or (4) the transfer to a third country is carried out to circumvent the PDPA. There is **no adequacy list**. The 2025 amendments (not in force) add Chapter 3-1 administrative supervision (Arts. 21-1 to 21-5) and related provisions.
- **Sanctions and civil liability (Arts. 28–30, 41–48, 50)**: criminal penalties: Art. 41 up to 5 years and/or a fine up to NT$1,000,000 for intentional violations of Art. 6(1), 15, 16, 19, 20(1) or an Art. 21 restriction order causing harm; Art. 42 up to 5 years' imprisonment or detention and/or NT$1,000,000 for illegal alteration or erasure; Art. 43 applies to nationals abroad; Art. 44 allows up to 50% enhancement for public officials; Art. 45 requires a complaint except for certain cases. Administrative fines (not "civil fines"): Art. 47 fines of NT$50,000–500,000 for violations of Art. 6(1), 19, 20(1) or an Art. 21 restriction order, with rectification orders and successive fines; Art. 48 (in-force text) orders rectification and then NT$20,000–200,000 successively for Arts. 8/9, 10/11/13, Art. 12 paragraph 1 or notice content/method/time regulations; for security violations under Art. 27, NT$20,000–2,000,000, then NT$150,000–15,000,000 successively if not rectified, or NT$150,000–15,000,000 for a material violation. Art. 50 fines representatives or managers unless due care is proved. Civil liability: Art. 28 government agencies (liable unless force majeure; non-pecuniary compensation; reputation corrective measures; NT$500–20,000 per incident per person where actual damage is hard to prove; aggregate cap NT$200,000,000 or the value of the interests if higher); Art. 29 non-government agencies (liable unless they prove no wilful act or negligence); Art. 30 two-year from knowledge / five-year from occurrence limitation; Arts. 31–40 civil procedure and class-action rules.
- **Enforcement status**: the 2025 amendments (including expanded Art. 12 reporting, Art. 20-1 security, Chapter 3-1 supervision and corresponding Art. 48 penalties) are not in force. This card separates current duties from promulgated future duties and does not claim PDPC enforcement.

---

## Symptom / Use-case

Your service collects, stores, or uses personal data of Taiwanese residents, or your entity is incorporated in Taiwan. The Taiwan Personal Data Protection Act (個人資料保護法, PDPA, 2010 as amended 2023) and its Enforcement Rules (施行細則) impose notice, consent, purpose-limitation, data-subject-rights, security and cross-border-transfer obligations. The 11 November 2025 amendments (including regulator reporting, Art. 20-1 security, and Chapter 3-1 supervision) are promulgated but **not yet in force**, and the PDPC has not been established; the PDPC Preparatory Office handles preparatory work. You need to implement these controls in Cloudflare Workers without a dedicated Taiwanese origin server.

---

## Context

The PDPA governs automated and non-automated processing of personal data by both public and non-government agencies. The **competent authority** is not yet the PDPC: the PDPC Preparatory Office operates pending the organic law and commencement of Art. 1-1. Key in-force obligations:
- **Collection (Art. 19)**: for non-government agencies (other than Art. 6(1) data), a specific purpose plus one of eight bases: law; contract or quasi-contract with security measures; manifestly public; academic research/statistics in the public interest (non-identifiable); consent; public interest; publicly available sources unless the data subject has an overriding interest; or the data subject's rights and interests not infringed.
- **Sensitive ("special") data (Art. 6)**: medical records, healthcare, genetics, sex life, physical examination and criminal records — collection requires one of six bases, including **written consent** or statutory authorisation.
- **Data-subject rights (Arts. 3, 10, 11, 13)**: inquiry/review, copy, supplement/correct, cessation of collection/processing/use and erasure; no objection right. Art. 10 requests: **15 days**, extendable up to 15 days; Art. 11 requests: **30 days**, extendable up to 30 days; written notice of any extension.
- **Notice (Arts. 8–9)**: six prescribed items at collection; source and items 1–5 for data not obtained from the data subject (with exemptions and first-use option).
- **International transfers (Art. 21)**: the competent authority may restrict a non-government agency's cross-border transfer on the four statutory grounds; no adequacy list.
- **Security (Art. 27)**: necessary security measures; Enforcement Rules Art. 12 details the measures. The 2025 amendment will replace Art. 27 with Art. 20-1 once in force.
- **Breach notification (Art. 12; Enforcement Rules Art.22)**: notify the data subject promptly when held data is stolen, altered, damaged, lost or leaked; no 72-hour regulator clock in the in-force Act.
- **Sanctions**: administrative fines under Arts. 47–48; criminal penalties under Arts. 41–44; civil liability under Arts. 28–30 (NT$500–20,000 per incident per person where damage is hard to prove; aggregate cap NT$200 million, or the value of the interests if higher).

---

## 1. Purpose Registry and Lawful Basis Enforcement

The PDPA ties non-government processing to a specific purpose. The competent authority's purpose list under Art. 53 is reference material, not a closed statutory allowlist.

```typescript
// workers/taiwan-pdpa-purpose-registry.ts
import { Env } from './types';

type TaiwanLawfulBasis =
  | 'law'
  | 'contract'
  | 'manifestly_public'
  | 'research_public_interest'
  | 'consent'
  | 'public_interest'
  | 'public_source'
  | 'no_infringement'; // Art. 19(1)–(8)

interface ProcessingRecord {
  id: string;
  dataSubjectId: string;
  purposeCode?: string;          // Art. 53 reference code (optional; not a whitelist)
  purposeDescription: string;
  lawfulBasis: TaiwanLawfulBasis;
  basisDetail?: string;          // e.g. security measures for contract/public-source basis
  dataCategories: string[];
  retentionDays: number;
  createdAt: string;
}

export async function registerProcessingActivity(
  env: Env,
  record: Omit<ProcessingRecord, 'createdAt'>,
): Promise<string> {
  if (!record.purposeDescription || !record.lawfulBasis || !record.dataSubjectId) {
    throw new Error('PDPA Art. 19: specific purpose, lawful basis and data subject are required');
  }

  const id = record.id || crypto.randomUUID();
  await env.DB.prepare(
    `INSERT INTO taiwan_processing_registry
     (id, data_subject_id, purpose_code, purpose_description, lawful_basis,
      basis_detail, data_categories, retention_days, created_at)
     VALUES (?, ?, ?, ?, ?, ?, ?, ?, datetime('now'))`,
  ).bind(
    id, record.dataSubjectId, record.purposeCode ?? null,
    record.purposeDescription, record.lawfulBasis,
    record.basisDetail ?? null,
    JSON.stringify(record.dataCategories), record.retentionDays,
  ).run();

  return id;
}
```

---

## 2. Consent Management for Sensitive (Special) Data

Art. 6 special-category data requires one of six bases; written consent is one of them, and Arts. 8 and 9 notices apply.

```typescript
// workers/taiwan-pdpa-consent.ts
type SensitiveCategory =
  | 'medical_record' | 'healthcare' | 'genetics'
  | 'sex_life' | 'physical_examination' | 'criminal_record';

type SensitiveBasis =
  | 'written_consent'
  | 'expressly_required_by_law'
  | 'statutory_duty'
  | 'manifestly_public'
  | 'research_public_interest'
  | 'statutory_assistance';

interface TaiwanConsentRecord {
  id: string;
  dataSubjectId: string;
  sensitiveCategories: SensitiveCategory[];
  basis: SensitiveBasis;       // Art. 6(1)(1)–(6)
  purposeCode?: string;
  purposeDescription: string;
  consentText: string;         // exact text shown when basis is written_consent
  grantedAt: string;
  revokedAt: string | null;
  collectionChannel: 'web_form' | 'api' | 'in_person' | 'paper';
  ipAddress: string;
}

export async function recordSpecialCategoryProcessing(
  env: Env,
  record: Omit<TaiwanConsentRecord, 'grantedAt' | 'revokedAt'>,
): Promise<string> {
  const id = record.id || crypto.randomUUID();

  if (record.basis === 'written_consent' && !record.consentText) {
    throw new Error('PDPA Art. 6(1)(6): written consent text is required');
  }

  await env.DB.prepare(
    `INSERT INTO taiwan_sensitive_consent
     (id, data_subject_id, sensitive_categories, basis, purpose_code,
      purpose_description, consent_text, granted_at, revoked_at,
      collection_channel, ip_address)
     VALUES (?, ?, ?, ?, ?, ?, ?, datetime('now'), NULL, ?, ?)`,
  ).bind(
    id, record.dataSubjectId, JSON.stringify(record.sensitiveCategories),
    record.basis, record.purposeCode ?? null, record.purposeDescription,
    record.consentText, record.collectionChannel, record.ipAddress,
  ).run();

  return id;
}

export async function revokeSensitiveConsent(env: Env, consentId: string): Promise<void> {
  await env.DB.prepare(
    `UPDATE taiwan_sensitive_consent
     SET revoked_at = datetime('now')
     WHERE id = ? AND revoked_at IS NULL`,
  ).bind(consentId).run();
}
```

---

## 3. Data Subject Rights — Two Deadline Tracks (Arts. 10, 11, 13)

Art. 3 gives inquiry/review, copy, supplement/correct, cessation and erasure rights (no objection right). Art. 13 sets 15+15 days for Art. 10 requests (inquiry/review/copy) and 30+30 days for Art. 11 requests (supplement/correct, cease, erase).

```typescript
// workers/taiwan-pdpa-dsr.ts
type TaiwanDSRType =
  | 'inquiry_review'   // Art. 10 -> 15 days, +15
  | 'copy'             // Art. 10 -> 15 days, +15
  | 'supplement_correct' // Art. 11 -> 30 days, +30
  | 'cease_processing'   // Art. 11 -> 30 days, +30
  | 'erasure';           // Art. 11 -> 30 days, +30

interface TaiwanDSRTicket {
  id: string;
  dataSubjectId: string;
  requestType: TaiwanDSRType;
  receivedAt: string;
  deadlineAt: string;
  extendedDeadlineAt: string | null;
  status: 'open' | 'extended' | 'completed' | 'denied';
  fee: number; // Art. 14 necessary costs
}

function trackDays(type: TaiwanDSRType): { initial: number; maximum: number } {
  return type === 'inquiry_review' || type === 'copy'
    ? { initial: 15, maximum: 30 }
    : { initial: 30, maximum: 60 };
}

export async function openTaiwanDSR(
  env: Env,
  dataSubjectId: string,
  requestType: TaiwanDSRType,
  fee: number = 0,
): Promise<TaiwanDSRTicket> {
  const id = crypto.randomUUID();
  const now = new Date();
  const { initial, maximum } = trackDays(requestType);
  const deadline = new Date(now);
  deadline.setDate(deadline.getDate() + initial);

  const ticket: TaiwanDSRTicket = {
    id, dataSubjectId, requestType,
    receivedAt: now.toISOString(),
    deadlineAt: deadline.toISOString(),
    extendedDeadlineAt: null,
    status: 'open',
    fee,
  };

  await env.DB.prepare(
    `INSERT INTO taiwan_dsr
     (id, data_subject_id, request_type, received_at, deadline_at,
      extended_deadline_at, status, fee)
     VALUES (?, ?, ?, ?, ?, NULL, 'open', ?)`,
  ).bind(
    id, dataSubjectId, requestType,
    ticket.receivedAt, ticket.deadlineAt, fee,
  ).run();

  return ticket;
}

export async function extendTaiwanDSR(
  env: Env,
  ticketId: string,
  writtenReasonNoticeSent: boolean,
): Promise<void> {
  if (!writtenReasonNoticeSent) {
    throw new Error('PDPA Art. 13: written notice of the reason is required for an extension');
  }

  const row = await env.DB.prepare(
    `SELECT received_at, request_type FROM taiwan_dsr WHERE id = ?`,
  ).bind(ticketId).first<{ received_at: string; request_type: TaiwanDSRType }>();

  if (!row) throw new Error('DSR not found');

  const { maximum } = trackDays(row.request_type);
  const extended = new Date(row.received_at);
  extended.setDate(extended.getDate() + maximum);

  await env.DB.prepare(
    `UPDATE taiwan_dsr
     SET status = 'extended', extended_deadline_at = ?
     WHERE id = ?`,
  ).bind(extended.toISOString(), ticketId).run();
}
```

---

## 4. Breach Notification (Art. 12 — Notify Data Subjects; Enforcement Rules Art. 22)

```typescript
// workers/taiwan-pdpa-breach.ts
interface TaiwanBreachRecord {
  incidentId: string;
  discoveredAt: string;
  affectedCount: number;
  dataCategories: string[];
  facts: string;               // facts of the breach
  responseMeasures: string;    // measures adopted
  subjectNotifiedAt: string | null;
  noticeMethod: string | null; // verbal, writing, phone, SMS, email, fax, electronic doc, media
}

export async function recordTaiwanBreach(
  env: Env,
  input: {
    affectedCount: number;
    dataCategories: string[];
    facts: string;
    responseMeasures: string;
  },
): Promise<TaiwanBreachRecord> {
  const record: TaiwanBreachRecord = {
    incidentId: crypto.randomUUID(),
    discoveredAt: new Date().toISOString(),
    affectedCount: input.affectedCount,
    dataCategories: input.dataCategories,
    facts: input.facts,
    responseMeasures: input.responseMeasures,
    subjectNotifiedAt: null,
    noticeMethod: null,
  };

  await env.DB.prepare(
    `INSERT INTO taiwan_breach_log
     (incident_id, discovered_at, affected_count, data_categories,
      facts, response_measures, subject_notified_at, notice_method)
     VALUES (?, ?, ?, ?, ?, ?, NULL, NULL)`,
  ).bind(
    record.incidentId, record.discoveredAt, record.affectedCount,
    JSON.stringify(record.dataCategories), record.facts, record.responseMeasures,
  ).run();

  return record;
}

// Art. 12 in force requires notifying the data subject; Enforcement Rules Art. 22
// requires prompt notice by an effective means and lists the facts and response
// measures as content. The 2025 amendment's regulator-reporting paragraphs and
// implementing regulations are not yet in force.
export async function markTaiwanSubjectNotified(
  env: Env,
  incidentId: string,
  noticeMethod: string,
): Promise<void> {
  await env.DB.prepare(
    `UPDATE taiwan_breach_log
     SET subject_notified_at = datetime('now'), notice_method = ?
     WHERE incident_id = ?`,
  ).bind(noticeMethod, incidentId).run();
}
```

---

## 5. International Transfer Restriction Guard

The competent authority may issue orders restricting transfers under Art. 21; no adequacy list is published. This guard checks a D1-maintained restriction list before allowing outbound flows.

```typescript
// workers/taiwan-pdpa-transfer.ts
interface TransferRestriction {
  country: string;
  restrictedAt: string;
  liftedAt: string | null;
  reason: string;
}

export async function isTransferAllowed(
  env: Env,
  destinationCountry: string,
): Promise<{ allowed: boolean; reason: string }> {
  const restriction = await env.DB.prepare(
    `SELECT country, reason FROM taiwan_transfer_restrictions
     WHERE country = ? AND lifted_at IS NULL`,
  ).bind(destinationCountry).first<Pick<TransferRestriction, 'country' | 'reason'>>();

  if (restriction) {
    return { allowed: false, reason: `Competent authority restriction: ${restriction.reason}` };
  }

  return { allowed: true, reason: 'no_active_restriction' };
}

export async function addTransferRestriction(
  env: Env,
  country: string,
  reason: string,
): Promise<void> {
  await env.DB.prepare(
    `INSERT OR REPLACE INTO taiwan_transfer_restrictions
     (country, restricted_at, lifted_at, reason)
     VALUES (?, datetime('now'), NULL, ?)`,
  ).bind(country, reason).run();
}

export async function liftTransferRestriction(env: Env, country: string): Promise<void> {
  await env.DB.prepare(
    `UPDATE taiwan_transfer_restrictions SET lifted_at = datetime('now') WHERE country = ? AND lifted_at IS NULL`,
  ).bind(country).run();
}
```

---

## Anti-patterns

- **Treating Art. 53 purpose codes as a closed statutory allowlist.** The competent authority prescribes purposes and data categories for reference and use; using an unlisted code is not itself a violation. Each processing activity must still have a specific purpose and a valid Art. 19 basis.
- **Assuming one 30+60-day deadline for all rights.** Art. 10 requests (inquiry/review/copy) are 15 days plus up to 15; Art. 11 requests (supplement/correct, cease, erase) are 30 days plus up to 30. There is no objection right in Art. 3.
- **Treating deletion as soft-delete only.** Art. 11 requires erasure or cessation when the specific purpose no longer exists or the retention period expires (subject to statutory/business exceptions); audit the retention pipeline.
- **Building a 72-hour breach-reporting flow to the PDPC.** There is no in-force 72-hour regulator clock; current Art. 12 requires prompt notice to affected data subjects under Enforcement Rules Art. 22. Monitor the commencement of the 2025 amendments, which add regulator reporting.

---

## Gotchas

- **2025 amendment status**: promulgated 11 November 2025, commencement date undetermined; Art. 1-1 is also not in force. The PDPC is not yet established — the PDPC Preparatory Office operates. The 2025 amendments add regulator reporting (Art. 12), Art. 20-1 security, Chapter 3-1 supervision and related Art. 48 penalties.
- **Civil liability vs administrative fines**: Art. 28 provides civil damages of NT$500–20,000 per incident per person where actual damage is hard to prove, with an aggregate cap of NT$200 million (or the value of the interests if higher); Art. 34 provides class actions; Arts. 47–48 are administrative fines, not civil fines.
- **No adequacy list**: Art. 21 allows the competent authority to restrict transfers on the four statutory grounds; there is no general data-localisation mandate in the in-force Act.
- **Cloudflare network**: Cloudflare may process Taiwanese users' data outside Taiwan. Check any Art. 21 restriction order before transfer; do not assume an automatic localisation requirement.
- **Purpose codes**: Art. 53 prescribes purposes and data categories for reference/use; no offence attaches merely to using an unlisted code.

---

## Verification

```bash
# 1. Check DSR tickets past their response deadline (15 or 30 days by track)
wrangler d1 execute DB --command \
  "SELECT id, request_type, deadline_at FROM taiwan_dsr
   WHERE status = 'open' AND deadline_at < datetime('now');"

# 2. Extended DSR tickets past the maximum extended deadline
wrangler d1 execute DB --command \
  "SELECT id, request_type, extended_deadline_at FROM taiwan_dsr
   WHERE status = 'extended' AND extended_deadline_at < datetime('now');"

# 3. Special-category records without written consent or a statutory basis
wrangler d1 execute DB --command \
  "SELECT id, data_subject_id, basis FROM taiwan_sensitive_consent
   WHERE basis = 'written_consent' AND (consent_text IS NULL OR consent_text = '');"

# 4. Breaches where the data subject has not been notified
wrangler d1 execute DB --command \
  "SELECT incident_id, discovered_at FROM taiwan_breach_log
   WHERE subject_notified_at IS NULL ORDER BY discovered_at;"

# 5. Active transfer restrictions
wrangler d1 execute DB --command \
  "SELECT country, reason, restricted_at FROM taiwan_transfer_restrictions WHERE lifted_at IS NULL;"
```

---

## Related

- [Cross-border data transfer mechanisms](cross-border-data-transfer-mechanisms.md)
- [GDPR data subject rights API](gdpr-data-subject-rights-api.md)
- [Singapore PDPA compliance on Workers / D1](singapore-pdpa-workers-d1.md)
- [Japan APPI compliance](appi-japan-compliance.md)
- [South Korea PIPA on Workers](south-korea-pipa-workers.md)

---

## Sources

- Taiwan Personal Data Protection Act (consolidated text showing the 2025-11-11 amendments, including provisions not yet in force): https://law.moj.gov.tw/ENG/LawClass/LawAll.aspx?pcode=I0050021
- Taiwan Personal Data Protection Act — legislative history and commencement status ("部分或全部條文尚未生效，最後生效日期：未定"): https://law.moj.gov.tw/LawClass/LawHistory.aspx?pcode=I0050021
- Taiwan PDPA Enforcement Rules: https://law.moj.gov.tw/ENG/LawClass/LawAll.aspx?pcode=I0050022
- Personal Data Protection Commission Preparatory Office: https://www.pdpc.gov.tw/
- PDPC Preparatory Office — statement of 17 October 2025 on the 2025 amendments and establishment of the PDPC: https://www.pdpc.gov.tw/News_Content/82/273/
- Cloudflare Data Localization Suite: https://developers.cloudflare.com/data-localization/
