# Turkey KVKK Personal Data Protection — Cloudflare Workers D1

- **Date**: 2026-08-23
- **Author**: example.com
- **Status**: production

## Status correction

Earlier revisions of this card said that cross-border transfers were restricted to
countries on a Board "safe country list", described Art. 6 special-category data as requiring
"explicit consent or Board permission", described Art. 5 bases as including "official duty",
attributed the 72-hour breach clock directly to Art. 12, set the VERBIS threshold at TRY 25
million, claimed annual VERBIS renewal, said that health and sexual-life data required
separate Board authorisation, and stated fines of "TRY 1,000,000 per violation (adjusted
annually)". Corrected on 2026-12-25 against Law No. 6698 (as amended by Law No. 7499, 2 March
2024, effective 1 June 2024), the Cross-Border Transfer Regulation (Official Gazette 10 July
2024 No. 32598) and KVKK decisions:

- **Cross-border transfers (Art. 9):** an Art. 5/6 condition plus an adequacy decision
  published by the Board in the Official Gazette (reviewed at least every four years). No
  adequacy decision had been published as of 2026. Absent one, the controller must use an
  Art. 9(4) safeguard: a non-treaty international agreement with Board permission; Board-
  approved BCRs; the Board-published standard contract, notified to the Authority within
  **five business days** of signature (Art. 9(5)); or a written undertaking with Board
  permission. Art. 9(6) lists incidental derogations. EU SCCs are not recognised as a
  substitute for the Turkish standard contract.
- **Special categories (Art. 6(3), as amended):** processing is prohibited unless one of the
  listed grounds applies — explicit consent; expressly provided by law; vital interests where
  the subject is incapable; data made public by the subject; establishment/exercise of a
  right; health services; employment, social security and social services; or non-profit
  bodies — and the Board's Art. 6(4) measures are taken. Health and sexual-life data have no
  additional Board-authorisation requirement.
- **Lawful bases (Art. 5(2)):** no "official duty" basis. The list is: expressly provided by
  law; vital interests; contract; legal obligation; data made public by the subject;
  establishment, exercise or protection of a right; and legitimate interest.
- **Breach notification:** Art. 12(5) requires notification "in the shortest time"; the
  72-hour deadline is from KVKK Board Decision No. 2019/10 (24 January 2019), with reasons
  attached for any justified delay.
- **Data subject requests:** 30 days from receipt, free of charge (Art. 13(2)); no 30+30
  extension. A rejection can be challenged before the Board within 30 days of learning the
  response and in any event within 60 days of the application (Art. 14).
- **VERBIS:** threshold updated by Board Decision 2023/1154: annual employees fewer than 50
  **and** annual financial balance sheet below TRY 100 million, with an exception where the
  main activity is processing special-category data. Foreign controllers register through a
  Turkish representative; changes are notified within seven days; there is no annual renewal.
- **Fines (Art. 18):** statutory ranges are TRY 5,000-100,000 (a), 15,000-1,000,000 (b),
  25,000-1,000,000 (c), 20,000-1,000,000 (ç), and 50,000-1,000,000 (d, added by Law 7499 for
  failure to notify the standard contract within five business days), adjusted each year.
  2026 amounts are TRY 85,437-1,709,200 (a), 256,357-17,092,242 (b), 427,263-17,092,242 (c),
  341,809-17,092,242 (ç), and 90,308-1,806,177 (d).

---

## Symptom / Use-case

Your service processes personal data of individuals in Turkey, triggering the Law on Protection
of Personal Data (KVKK, Law No. 6698, in force since 7 April 2016), enforced by the Personal
Data Protection Authority (Kişisel Verileri Koruma Kurumu) and its Board. Controllers meeting
the thresholds must register in the Data Controllers Registry (VERBİS) before processing,
maintain a processing inventory, rely on explicit consent or another Art. 5/6 condition, notify
the Board of breaches under Art. 12(5) and Board Decision 2019/10, and use an Art. 9 basis for
any cross-border transfer. Administrative fines are set out in Art. 18 and adjusted annually
(2026 ranges reach TRY 17,092,242); the Turkish Penal Code (Arts. 135-140) provides criminal
liability for unlawful access, processing or retention.

---

## Context

KVKK Law No. 6698 shares structural DNA with the EU GDPR (it pre-dates GDPR by about a month)
but differs in key areas:

- **VERBİS registration (Art. 16):** data controllers that meet the Board's thresholds must
  register before processing begins. The threshold exemption (Board Decision 2023/1154) covers
  controllers with fewer than 50 annual employees **and** an annual financial balance sheet
  below TRY 100 million whose main activity is not processing special-category data. Foreign
  controllers register through a Turkish representative; changes are notified within seven
  days; there is no annual renewal.
- **Consent and other processing conditions (Arts. 5, 6):** explicit consent is the default
  (Art. 5(1)); Art. 5(2) lists the conditions that allow processing without consent; legitimate
  interest is one of them (f). Consent must be specific and informed and must not be bundled
  with terms of service.
- **Special categories (Art. 6):** race/ethnic origin, political opinion, philosophical
  belief, religion/sect/other beliefs, clothing/dress, membership of association/foundation/
  union, health and sexual life, criminal convictions and security measures, biometric and
  genetic data. Processing is prohibited unless an Art. 6(3) ground applies and the Board's
  Art. 6(4) measures are in place.
- **Cross-border transfers (Art. 9, as amended by Law 7499):** an Art. 5/6 condition plus an
  adequacy decision, or an Art. 9(4) safeguard (international agreement, Board-approved BCRs,
  Board-published standard contract, written undertaking with permission), or an Art. 9(6)
  derogation. No adequacy decision had been published as of 2026; the standard contract is
  notified to KVKK within five business days.
- **Breach notification (Art. 12(5); Board Decision 2019/10):** notify the Board and affected
  data subjects in the shortest time; the Board's decision sets 72 hours from awareness,
  unless a justified reason for delay is explained. Foreign controllers must notify where a
  breach affects individuals in Turkey.
- **Data subject rights (Arts. 11, 13-14):** answer within at most 30 days, free of charge; a
  rejection may be challenged before the Board within 30 days of learning the response and in
  any event within 60 days of the application.

On Cloudflare Workers, the consent lifecycle, data subject rights pipeline, and breach
notification clock all run in D1; cross-border transfer records and VERBIS inventory exports
are stored in R2.

---

## 1. Lawful Basis Gate and Explicit Consent Lifecycle

KVKK Art. 5(2) lists processing conditions for ordinary personal data: expressly provided by
law; vital interests where the data subject is incapable; contract; legal obligation; data made
public by the data subject; establishment, exercise or protection of a right; and legitimate
interest. Art. 6(3) permits special-category processing only on its listed grounds (including
explicit consent), subject to the Board's Art. 6(4) measures.

```typescript
// workers/kvkk-consent.ts
import { Env } from './types';

const KVKK_SPECIAL_CATEGORIES = [
  'race_ethnic_origin', 'political_opinion', 'philosophical_belief',
  'religion_sect_other_beliefs', 'clothing_dress',
  'association_foundation_union_membership',
  'health_data', 'sexual_life',
  'criminal_conviction',   // criminal convictions and security measures
  'biometric_data', 'genetic_data',
] as const;
type KvkkSpecialCategory = typeof KVKK_SPECIAL_CATEGORIES[number];

type KvkkLawfulBasis =
  | 'explicit_consent' | 'provided_by_law' | 'vital_interests'
  | 'contract' | 'legal_obligation' | 'made_public'
  | 'legal_right' | 'legitimate_interest';

export async function recordKvkkConsent(
  env: Env,
  dataSubjectId: string,
  purpose: string,
  categories: string[],
  consentText: string,   // Must be a distinct, specific written statement
  isSpecialCategory: boolean,
  request: Request,
): Promise<string> {
  const id = crypto.randomUUID();
  await env.DB.prepare(
    `INSERT INTO kvkk_consent
     (id, data_subject_id, purpose, categories, consent_text,
      is_special_category, granted_at, revoked_at, ip_address, user_agent)
     VALUES (?, ?, ?, ?, ?, ?, datetime('now'), NULL, ?, ?)`,
  ).bind(
    id, dataSubjectId, purpose, JSON.stringify(categories), consentText,
    isSpecialCategory ? 1 : 0,
    request.headers.get('CF-Connecting-IP') ?? 'unknown',
    request.headers.get('User-Agent') ?? 'unknown',
  ).run();
  return id;
}

export async function revokeKvkkConsent(
  env: Env,
  dataSubjectId: string,
  purpose: string,
): Promise<void> {
  await env.DB.prepare(
    `UPDATE kvkk_consent SET revoked_at = datetime('now')
     WHERE data_subject_id = ? AND purpose = ? AND revoked_at IS NULL`,
  ).bind(dataSubjectId, purpose).run();
}

export async function hasActiveKvkkConsent(
  env: Env,
  dataSubjectId: string,
  purpose: string,
): Promise<boolean> {
  const row = await env.DB.prepare(
    `SELECT 1 FROM kvkk_consent
     WHERE data_subject_id = ? AND purpose = ? AND revoked_at IS NULL
     LIMIT 1`,
  ).bind(dataSubjectId, purpose).first();
  return row !== null;
}

export async function hasKvkkSpecialCategoryConsent(
  env: Env,
  dataSubjectId: string,
  category: KvkkSpecialCategory,
): Promise<boolean> {
  const row = await env.DB.prepare(
    `SELECT 1 FROM kvkk_consent
     WHERE data_subject_id = ? AND is_special_category = 1
       AND revoked_at IS NULL
       AND categories LIKE '%' || ? || '%'
     LIMIT 1`,
  ).bind(dataSubjectId, category).first();
  return row !== null;
}
```

---

## 2. Data Subject Rights — 30-Day Response Clock

KVKK Art. 11 grants data subjects the right to: learn whether data is processed; request
information; learn the purpose and whether it is used in accordance with its purpose; know
domestic/foreign recipients; request rectification; request erasure/destruction; request
notification of rectification or erasure to third parties; object to an automated processing
result that is adverse; and request compensation for damages. The controller must respond as
soon as possible and within **30 days** from the data subject's application, free of charge
(Art. 13(2)); there is no extension period. A rejection can be challenged before the Board
within 30 days of learning the response and in any event within 60 days of the application
(Art. 14).

```typescript
// workers/kvkk-dsr.ts
type KvkkRight =
  | 'learn_processing' | 'request_information' | 'learn_purpose'
  | 'learn_recipients' | 'rectification' | 'erasure_destruction'
  | 'notification_to_third_parties' | 'object_automated_processing'
  | 'compensation_request';

interface KvkkDsrTicket {
  id: string;
  dataSubjectId: string;
  right: KvkkRight;
  receivedAt: string;
  deadlineAt: string;   // 30 days (KVKK Art. 13(2))
  status: 'open' | 'completed' | 'denied';
  denialReason: string | null;
  completedAt: string | null;
}

export async function openKvkkRequest(
  env: Env,
  dataSubjectId: string,
  right: KvkkRight,
): Promise<KvkkDsrTicket> {
  const id = crypto.randomUUID();
  const now = new Date();
  const deadline = new Date(now.getTime() + 30 * 86_400_000);

  await env.DB.prepare(
    `INSERT INTO kvkk_dsr
     (id, data_subject_id, right, received_at, deadline_at, status)
     VALUES (?, ?, ?, ?, ?, 'open')`,
  ).bind(id, dataSubjectId, right, now.toISOString(), deadline.toISOString()).run();

  return {
    id, dataSubjectId, right,
    receivedAt: now.toISOString(),
    deadlineAt: deadline.toISOString(),
    status: 'open',
    denialReason: null,
    completedAt: null,
  };
}

export async function fulfillKvkkErasure(
  env: Env,
  ticketId: string,
  dataSubjectId: string,
): Promise<void> {
  // Anonymise in place; retain audit record per KVKK Art. 7
  await env.DB.prepare(
    `UPDATE users SET email = 'ERASED-' || id, name = 'ERASED',
      phone = NULL, address = NULL, erased_at = datetime('now')
     WHERE id = ?`,
  ).bind(dataSubjectId).run();

  await env.DB.prepare(
    `UPDATE kvkk_dsr SET status = 'completed', completed_at = datetime('now')
     WHERE id = ?`,
  ).bind(ticketId).run();
}

// Cron: alert on tickets approaching deadline
export async function alertKvkkDeadlines(env: Env): Promise<void> {
  const horizon = new Date(Date.now() + 5 * 86_400_000).toISOString();
  const { results } = await env.DB.prepare(
    `SELECT id, data_subject_id, right, deadline_at
     FROM kvkk_dsr WHERE status = 'open' AND deadline_at <= ?`,
  ).bind(horizon).all<{ id: string; data_subject_id: string; right: string; deadline_at: string }>();

  for (const r of results) {
    await env.ALERTS_QUEUE.send({ type: 'kvkk_deadline_warning', ...r });
  }
}
```

---

## 3. Breach Notification — 72-Hour Board Clock

KVKK Art. 12(5) requires the data controller to notify the Board and affected data subjects
in the shortest time after learning of a personal data breach. KVKK Board Decision No. 2019/10
(24 January 2019) interprets "shortest time" as **72 hours** from awareness; where notification
is delayed for a justified reason, the reason must be attached. Foreign controllers must notify
the Board where the breach affects data subjects in Turkey using their products or services.

```typescript
// workers/kvkk-breach.ts
type KvkkBreachSeverity = 'low' | 'medium' | 'high' | 'critical';

interface KvkkBreachRecord {
  id: string;
  description: string;
  dataSubjectsAffected: number;
  dataCategories: string[];
  severity: KvkkBreachSeverity;
  discoveredAt: string;
  boardNotificationDeadline: string;  // 72 hours from awareness (Board Decision 2019/10)
  boardNotifiedAt: string | null;
  subjectsNotifiedAt: string | null;
  remediationSteps: string;
}

export async function recordKvkkBreach(
  env: Env,
  description: string,
  affectedCount: number,
  dataCategories: string[],
  severity: KvkkBreachSeverity,
  remediationSteps: string,
): Promise<KvkkBreachRecord> {
  const id = crypto.randomUUID();
  const discoveredAt = new Date().toISOString();
  const boardDeadline = new Date(Date.now() + 72 * 3_600_000).toISOString();

  await env.DB.prepare(
    `INSERT INTO kvkk_breach_log
     (id, description, data_subjects_affected, data_categories, severity,
      discovered_at, board_notification_deadline, remediation_steps)
     VALUES (?, ?, ?, ?, ?, ?, ?, ?)`,
  ).bind(
    id, description, affectedCount, JSON.stringify(dataCategories),
    severity, discoveredAt, boardDeadline, remediationSteps,
  ).run();

  await env.ALERTS_QUEUE.send({
    type: 'kvkk_breach_72h_clock_started',
    breachId: id, boardDeadline, severity,
  });

  return {
    id, description, dataSubjectsAffected: affectedCount, dataCategories,
    severity, discoveredAt, boardNotificationDeadline: boardDeadline,
    boardNotifiedAt: null, subjectsNotifiedAt: null, remediationSteps,
  };
}

export async function markKvkkBreachBoardNotified(
  env: Env,
  breachId: string,
): Promise<void> {
  await env.DB.prepare(
    `UPDATE kvkk_breach_log SET board_notified_at = datetime('now') WHERE id = ?`,
  ).bind(breachId).run();
}
```

---

## 4. Cross-Border Transfer Record

KVKK Art. 9 (as amended by Law 7499, effective 1 June 2024) allows a transfer where an Art. 5
or Art. 6 condition exists and the destination has a Board adequacy decision published in the
Official Gazette. No adequacy decision had been published as of 2026. Absent one, Art. 9(4)
requires one of: a non-treaty international agreement with Board permission; Board-approved
BCRs; the Board-published standard contract, notified to the Authority within **five business
days** of signature (Art. 9(5)); or a written undertaking with Board permission. Art. 9(6)
lists incidental derogations (including explicit consent after risk information).

```typescript
// workers/kvkk-transfer.ts
type KvkkTransferMechanism =
  | 'adequacy_decision' | 'international_agreement' | 'binding_corporate_rules'
  | 'standard_contract' | 'undertaking' | 'incidental_derogation';

interface KvkkTransferRecord {
  id: string;
  destinationCountry: string;
  recipientName: string;
  dataCategories: string[];
  purpose: string;
  mechanism: KvkkTransferMechanism;
  mechanismReference: string;   // adequacy gazette ref, agreement, BCR approval, standard-contract ref, undertaking ref, or derogation
  approvedAt: string;
  nextReviewAt: string;
  // For mechanism === 'standard_contract': notify KVKK within 5 business days of signature.
}

export async function recordKvkkTransfer(
  env: Env,
  record: Omit<KvkkTransferRecord, 'id' | 'approvedAt'>,
): Promise<string> {
  const id = crypto.randomUUID();
  await env.DB.prepare(
    `INSERT INTO kvkk_transfer_register
     (id, destination_country, recipient_name, data_categories, purpose,
      mechanism, mechanism_reference, approved_at, next_review_at)
     VALUES (?, ?, ?, ?, ?, ?, ?, datetime('now'), ?)`,
  ).bind(
    id, record.destinationCountry, record.recipientName,
    JSON.stringify(record.dataCategories), record.purpose,
    record.mechanism, record.mechanismReference, record.nextReviewAt,
  ).run();
  return id;
}

export async function exportKvkkTransferRegisterToR2(env: Env): Promise<string> {
  const { results } = await env.DB.prepare(
    `SELECT * FROM kvkk_transfer_register ORDER BY approved_at DESC`,
  ).all();
  const key = `kvkk/transfer-register-${new Date().toISOString().slice(0, 10)}.json`;
  await env.R2.put(key, JSON.stringify(results), {
    httpMetadata: { contentType: 'application/json' },
  });
  return key;
}
```

---

## Anti-patterns

- **Bundling KVKK consent with general terms of service.** The Board considers bundled consent
  invalid — the data subject must be shown a separate, specific consent for each purpose.
- **Processing special-category data under "legitimate interests".** Legitimate interest is
  not an Art. 6(3) ground; special-category processing requires one of Art. 6(3)(a)-(g) and the
  Board's Art. 6(4) measures.
- **Assuming VERBİS registration is a one-time act.** Changes to registered information must
  be notified within seven days; there is no annual renewal.
- **Sending data to a country without an adequacy decision or safeguard.** No adequacy
  decision has been published as of 2026; use the Board-published standard contract (notified
  within five business days), Board-approved BCRs or undertaking, an international agreement
  with Board permission, or an Art. 9(6) derogation. A country deemed adequate under GDPR is
  not automatically safe under KVKK.
- **Counting 72 hours from containment rather than from awareness of the breach.** The clock
  starts at awareness (Board Decision 2019/10), and any justified delay must be explained.

---

## Gotchas

- The KVKK Board has extra-territorial reach for controllers targeting individuals in Turkey
  even when not established there, and foreign controllers must notify the Board where a
  breach affects data subjects in Turkey; enforcement mechanisms against foreign controllers
  remain limited in practice.
- VERBİS registration is **mandatory before processing begins** for threshold-meeting
  controllers — unlike GDPR's ROPA, which is an internal record, VERBİS is a public government
  registry.
- Special-category health and sexual-life data may be processed for health services under
  Art. 6(3)(e) by persons bound by confidentiality or authorised institutions, without a
  separate Board authorisation, provided the Art. 6(4) measures are taken.
- D1 has no Turkey jurisdiction option (jurisdiction constraints exist only for the EU,
  FedRAMP and the US, chosen at database creation); assess the database's location and any
  access from outside Turkey as a possible cross-border transfer under Art. 9.
- Turkish law uses a 30-day DSR response period with no extension; data subjects may appeal
  denied requests to the KVKK Board — maintain a clear denial-reason audit trail.

---

## Verification

```bash
# 1. Open DSR tickets approaching 30-day deadline
wrangler d1 execute DB --command \
  "SELECT id, right, deadline_at FROM kvkk_dsr
   WHERE status = 'open' AND deadline_at <= datetime('now', '+5 days')
   ORDER BY deadline_at;"

# 2. Breach records without Board notification
wrangler d1 execute DB --command \
  "SELECT id, severity, board_notification_deadline, board_notified_at
   FROM kvkk_breach_log WHERE board_notified_at IS NULL
   ORDER BY discovered_at DESC;"

# 3. Cross-border transfer register
wrangler d1 execute DB --command \
  "SELECT destination_country, recipient_name, mechanism, next_review_at
   FROM kvkk_transfer_register ORDER BY next_review_at;"

# 4. Special category consent in force
wrangler d1 execute DB --command \
  "SELECT data_subject_id, categories, purpose, granted_at
   FROM kvkk_consent WHERE is_special_category = 1 AND revoked_at IS NULL
   ORDER BY granted_at DESC LIMIT 20;"
```

---

## Related

- `gdpr-data-subject-rights-api.md`
- `gdpr-breach-notification-72h.md`
- `cross-border-data-transfer-cloudflare-workers.md`
- `gdpr-consent-management-cloudflare-workers.md`
- `south-africa-popia-workers-d1.md`

---

## Sources

- Law No. 6698 (consolidated text, as amended by Law No. 7499) — https://www.mevzuat.gov.tr/MevzuatMetin/1.5.6698.htm
- KVKK consolidated text of Law No. 6698 — https://www.kvkk.gov.tr/Icerik/6649/6698-SAYILI-KANUN
- Regulation on the Procedures and Principles for Transferring Personal Data Abroad (10 July 2024 No. 32598) — https://www.resmigazete.gov.tr/eskiler/2024/07/20240710-2.htm
- KVKK cross-border transfer page — https://www.kvkk.gov.tr/Icerik/2053/Yurtdisina-Aktarim
- KVKK Guide on Transferring Personal Data Abroad — https://www.kvkk.gov.tr/Icerik/8143/Kisisel-Verilerin-Yurt-Disina-Aktarilmasi-Rehberi
- KVKK announcement on standard contracts and BCR documents — https://www.kvkk.gov.tr/Icerik/7938/Standart-Sozlesmeler-ve-Baglayici-Sirket-Kurallarina-Iliskin-Dokumanlar-Hakkinda-Kamuoyu-Duyurusu
- KVKK Board Decision No. 2019/10 on breach notification (English) — https://www.kvkk.gov.tr/Icerik/6647/The-Board-Decision-No-2019-10-of-24-01-2019-about-Procedures-and-Principles-of-Personal-Data-Breach-Notification-
- KVKK breach notification page — https://www.kvkk.gov.tr/Icerik/5362/Veri-Ihlali-Bildirimi
- KVKK administrative fine amounts (2016-2026 table, updated 31 December 2025) — https://www.kvkk.gov.tr/Icerik/8145/6698-sayili-kisisel-verilerin-korunmasi-kanunu-kapsaminda-idari-para-cezasi-tutarlari
- VERBIS Regulation — https://www.kvkk.gov.tr/Icerik/5442/VERI-SORUMLULARI-SICILI-HAKKINDA-YONETMELIK
- KVKK announcement on Board Decision 2023/1154 — https://www.kvkk.gov.tr/Icerik/7646/Kamuoyu-Duyurusu-Veri-Sorumlulari-Siciline-Kayit-Yukumlulugune-Iliskin-Istisna-Kriterinde-Degisiklik-Yapilmasi-Hakkinda-
- Cloudflare D1 data location documentation — https://developers.cloudflare.com/d1/configuration/data-location/
