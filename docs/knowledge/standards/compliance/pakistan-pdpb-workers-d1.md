# Pakistan Personal Data Protection Bill — Readiness on Cloudflare Workers & D1

- **Date**: 2026-08-23
- **Author**: example.com
- **Status**: production

## Status correction

Corrected on 2026-12-25 against the Personal Data Protection Bill, May 2023 draft (Ministry of Information Technology and Telecommunication, MoITT), the MoITT legislation register, the Senate of Pakistan private member bills register, the National Assembly Acts of Parliament index, the MoITT Data Governance Policy of June 2026, and the Prevention of Electronic Crimes Act 2016.

Earlier revisions said the Personal Data Protection Bill (PDPB) was "most recently passed by the National Assembly in 2023 and pending final Senate enactment and Presidential assent"; that the article "reflects the enacted text of the 2023 Bill"; that the National Commission for Personal Data Protection (NCPDP) exists and enforces fines of PKR 25 million (general) and PKR 100 million (sensitive); that the PDPB provides six GDPR bases; that sensitive data includes trade-union membership and sexual orientation and requires explicit consent as the lawful basis; that transfers require NCPDP adequacy or safeguards; that the NCPDP may issue category-specific localisation orders; that a 30-day DSR deadline is a GDPR-aligned default because the PDPB has no specific limit; that DPO appointments must be registered with the NCPDP; and that notices may need Urdu. Corrected positions:

- **No comprehensive law in force**: as of 2026-12-25 Pakistan has not enacted a comprehensive personal data protection Act. The MoITT legislation register lists the July 2018, April 2020 and May 2023 versions, each with status "Draft". The Senate private member bills register (entry 222) records the Personal Data Protection Bill, 2023 (Senator Dr. Afnan Ullah Khan; notice 3 February 2023; introduced 13 February 2023) as neither passed nor rejected by the Committee, withdrawn from the Committee and disposed of under the proviso to Standing Order No. 2.53A. The National Assembly Acts of Parliament index (through 18 November 2026) contains no Personal Data Protection Act, and the June 2026 Data Governance Policy still defines the "Personal Data Protection Law" as anticipated and says the policy will be updated when it is enacted. The "passed by the National Assembly in 2023" and "enacted text" statements are withdrawn.
- **No NCPDP and no binding PDPB obligations**: the National Commission for Personal Data Protection is only proposed in draft Art. 35. No Commission, register, adequacy list or regulator exists. Every article reference below is to the **May 2023 draft** and is a readiness baseline, not an obligation.
- **Draft scope (Art. 3)**: controllers or processors established, present or registered in Pakistan; controllers or processors operational in Pakistan but incorporated elsewhere that process personal data concerning commercial or non-commercial activity, including profiling, within Pakistan; those with no physical presence where Pakistani law applies under public or private international law; and collection of personal data of data subjects within Pakistan, including a foreign data subject physically present at collection, subject to the conflict-of-laws proviso for a foreign data subject.
- **Draft grounds and registration (Arts. 5-6)**: controllers and processors must register with the Commission in the manner specified by a registration framework (Art. 5(3)); controllers identified as "significant" by the Commission must appoint a data protection officer (Art. 5(4)). The draft contains no separate DPO registration requirement. Consent must be free, specific, informed and unambiguous, with the burden of proof on the controller and a right to withdraw (Art. 6(1)-(5)). Article 6(6) permits processing without consent where necessary for a contract, pre-contract steps, compliance with a legal obligation, treatment/public health/medical/research or medical emergency, vital interests, a court order, legitimate interests, or functions conferred by or under law. The six-basis GDPR list is withdrawn.
- **Draft sensitive data (Arts. 2(kk), 15)**: financial information excluding identification numbers and card/account/payment instrument data; health data; CNIC or passport; biometric data; genetic data; religious beliefs; criminal records; political affiliations; caste or tribe; and ethnicity. Article 15 requires explicit consent **and** one of the Art. 15(1)(a)(i)-(ix) conditions (employment rights/obligations, vital interests, medical purposes, legal proceedings, legal advice, legal rights, administration of justice, or functions under law), or data advertently made public by the data subject (Art. 15(1)(b)). Trade-union membership and sexual orientation are not in the draft list. Critical personal data (Art. 2(g)) must be processed only on servers or digital infrastructure within Pakistan (Art. 31(2)).
- **Draft rights (Arts. 16-29)**: access compliance within **30 days**, with written notice to the requestor and the Commission and full compliance within **14 days** after expiry if unable to comply in time (Art. 17); correction within **30 days** with the same 14-day extension (Art. 20); refusal notices (Arts. 18, 21-22); withdrawal of consent (Art. 23); prevention of processing likely to cause damage or distress (Art. 25); erasure (Art. 26); portability and automated decision-making (Art. 29); grievance to the Commission (Arts. 28, 51). The old "no specific day limit" claim and 30-day GDPR-default comment are withdrawn.
- **Draft breach notification (Art. 13)**: without undue delay and where reasonably possible not beyond **72 hours** of awareness, notify the **Commission and the data subject** unless the breach is unlikely to infringe rights and freedoms; reasons for delay; prescribed contents; record of breaches; a processor notifies the controller and Commission.
- **Draft transfers (Arts. 30-32)**: critical personal data may only be processed on servers or digital infrastructure within Pakistan (Art. 31(2)). Other personal data transferred outside Pakistan requires a destination legal regime at least adequate and consistent with the draft Act, with explicit consent where applicable (Art. 31(1)); absent an adequate regime, the Commission may allow transfer under a binding contract/agreement, explicit consent not conflicting with public interest or national security, international cooperation obligations, or further conditions set by the Commission (Art. 32(1)). No adequacy list has been published. The old adequacy allowlist and `pdpb_transfer_allowlist` mechanism are replaced by a draft-readiness assessment gate; no localisation order power is asserted beyond draft Art. 31(2).
- **Draft notice and language (Art. 7)**: notice at first request/collection (or before a new purpose/disclosure) must include the data description, legal basis and duration, source, cross-border transfer information, rights and contact details, third parties, choices/restriction means, whether supply is obligatory or voluntary and consequences. Article 7(3) requires the notice in English or any other language specified in Article 251 of the Constitution, with the individual given a clear and readily accessible choice of language; a standalone "Urdu required" claim is withdrawn, though Urdu plus English templates are prudent.
- **Draft penalties (Arts. 48-50)**: draft Art. 48 sets fines up to **USD 125,000** for unlawful processing (up to USD 250,000 for a subsequent offence), up to USD 500,000 for sensitive data and up to USD 1,000,000 (or as the Commission deems appropriate) for critical data; Art. 49 up to USD 50,000 for failure to adopt data security measures; Art. 50(4)(i) up to USD 2,000,000 (or suspension/termination of registration); Art. 50(5) for a legal person a fine not exceeding 1% of annual gross revenue in Pakistan or USD 200,000, whichever is higher. The PKR 25 million/PKR 100 million figures are not in the May 2023 draft and are withdrawn.
- **Existing instruments**: until enactment, the in-force regime is sectoral and general (including the Prevention of Electronic Crimes Act 2016, as amended, and the June 2026 Data Governance Policy for public-sector data), not the draft PDPB. The draft's controls below are labelled readiness items accordingly.

## Symptom / Use-case

Your service processes personal data of individuals in Pakistan and your legal team is tracking the draft Personal Data Protection Bill (PDPB). As of 2026-12-25 there is **no comprehensive data protection law in force**: the May 2023 draft is published by MoITT for readiness planning, the 2023 Senate private member's bill was disposed of without passage, and no National Commission for Personal Data Protection (NCPDP) exists. This card shows draft-aligned controls to design now, each labelled as draft, while keeping the existing sectoral/general regime (including PECA 2016) separate.

---

## Context

| Topic | In force now (2026-12-25) | May 2023 draft (not law) |
|---|---|---|
| Comprehensive law | None enacted | Draft published by MoITT, May 2023 |
| Regulator | No dedicated data protection commission | National Commission for Personal Data Protection (NCPDP), Art. 35 |
| Scope | Sectoral/general law | Art. 3 (establishment, operational activity, international law, collection in Pakistan) |
| Registration / DPO | No general register | Controller/processor registration Art. 5(3); DPO for "significant" controllers Art. 5(4); no DPO registration stated |
| Grounds | Sectoral rules only | Art. 6(6)(a)-(h): contract, pre-contract, legal obligation, medical/public health/research, vital interests, court order, legitimate interests, functions under law |
| Sensitive data | Sectoral rules only | Art. 2(kk) list; explicit consent plus Art. 15(1)(a)(i)-(ix) condition, or data made public by subject Art. 15(1)(b) |
| Localisation | No general private-sector localisation rule verified | Critical personal data only on Pakistan servers/infrastructure Art. 31(2) |
| Data subject rights | Limited sectoral/general remedies | Access and correction 30 days plus 14-day extension after notice; withdrawal Art. 23; prevention Art. 25; erasure Art. 26; portability/automated decisions Art. 29; complaint Arts. 28, 51 |
| Notice | Sectoral rules only | Art. 7: content list; English or Art. 251 language with choice |
| Breach notification | Sectoral rules only | Art. 13: 72 hours where reasonably possible to Commission and data subject |
| Cross-border transfers | Sectoral rules only | Art. 31: adequacy + explicit consent; Art. 32: contract/consent/international cooperation/Commission conditions; no published list |
| Penalties | PECA and sectoral penalties | Arts. 48-50: USD 125,000/250,000/500,000/1,000,000; security USD 50,000; enforcement up to USD 2,000,000 or 1% revenue / USD 200,000 for legal persons |

Because the draft may change before enactment and the law would take effect under its own commencement provision, treat every draft article below as a readiness baseline, not an obligation.

---

## 1. Lawful-Basis Tracking per Processing Activity

The May 2023 draft would require each processing activity to rest on a documented ground and would add controller/processor registration with the Commission (draft Arts. 5-6). The Worker keeps a readiness log in D1 alongside the processing record.

```typescript
// workers/pdpb-lawful-basis.ts
import { Env } from './types';

// Draft Art. 6(6) grounds — readiness only; not binding law.
type PdpbDraftGround =
  | 'consent'
  | 'contract'
  | 'precontract_steps'
  | 'legal_obligation'
  | 'medical_public_health_research'
  | 'vital_interests'
  | 'court_order'
  | 'legitimate_interests'
  | 'functions_under_law';

interface ProcessingRecord {
  processingId: string;
  consumerId: string;
  purpose: string;
  basis: PdpbDraftGround;
  basisDetail?: string; // e.g., court order reference or statutory function
}

export async function recordPdpbDraftProcessing(
  env: Env,
  record: ProcessingRecord,
): Promise<void> {
  await env.DB.prepare(
    `INSERT INTO pdpb_processing_records
     (id, consumer_id, purpose, basis, basis_detail, recorded_at)
     VALUES (?, ?, ?, ?, ?, datetime('now'))`,
  )
    .bind(
      record.processingId,
      record.consumerId,
      record.purpose,
      record.basis,
      record.basisDetail ?? null,
    )
    .run();
}

export async function assertPdpbDraftGround(
  env: Env,
  consumerId: string,
  purpose: string,
): Promise<void> {
  const row = await env.DB.prepare(
    `SELECT basis FROM pdpb_processing_records
     WHERE consumer_id = ? AND purpose = ?
     ORDER BY recorded_at DESC LIMIT 1`,
  )
    .bind(consumerId, purpose)
    .first<{ basis: PdpbDraftGround }>();

  if (!row) {
    throw new Error(
      `PDPB draft readiness: no Art. 6(6) ground recorded for purpose "${purpose}" of consumer ${consumerId}`,
    );
  }
}
```

---

## 2. Consent Management for General and Sensitive Data

Draft Art. 6 requires free, specific, informed and unambiguous consent with the burden of proof on the controller. Draft Art. 15 permits sensitive processing only with explicit consent **and** one of the listed Art. 15(1)(a)(i)-(ix) conditions, or where the subject advertently made the data public (Art. 15(1)(b)).

```typescript
// workers/pdpb-consent-manager.ts
import { Env } from './types';

// Draft Art. 2(kk) sensitive categories — readiness only.
type PdpbDraftSensitiveCategory =
  | 'financial_info_ex_identifiers'
  | 'health'
  | 'cnic_or_passport'
  | 'biometric'
  | 'genetic'
  | 'religious_beliefs'
  | 'criminal_records'
  | 'political_affiliations'
  | 'caste_or_tribe'
  | 'ethnicity';

type PdpbDraftArticle15Condition =
  | 'employment_rights_obligations'
  | 'vital_interests'
  | 'medical'
  | 'legal_proceedings'
  | 'legal_advice'
  | 'legal_rights'
  | 'administration_of_justice'
  | 'functions_under_law';

export async function recordPdpbConsent(
  env: Env,
  consumerId: string,
  purpose: string,
  isSensitive: false,
  consentTextHash: string,
): Promise<void>;
export async function recordPdpbConsent(
  env: Env,
  consumerId: string,
  purpose: string,
  isSensitive: true,
  consentTextHash: string,
  sensitiveCategory: PdpbDraftSensitiveCategory,
  article15Condition: PdpbDraftArticle15Condition,
): Promise<void>;
export async function recordPdpbConsent(
  env: Env,
  consumerId: string,
  purpose: string,
  isSensitive: boolean,
  consentTextHash: string,
  sensitiveCategory?: PdpbDraftSensitiveCategory,
  article15Condition?: PdpbDraftArticle15Condition,
): Promise<void> {
  if (isSensitive && (!sensitiveCategory || !article15Condition)) {
    throw new Error(
      'PDPB draft Art. 15: sensitive processing requires explicit consent and an Art. 15(1)(a) condition',
    );
  }
  // Internal 12-month review point; the draft sets no consent expiry period.
  const expiresAt = new Date(Date.now() + 365 * 24 * 60 * 60 * 1000).toISOString();
  await env.DB.prepare(
    `INSERT INTO pdpb_consents
     (id, consumer_id, purpose, is_sensitive, sensitive_category, article15_condition,
      consent_text_hash, granted_at, expires_at)
     VALUES (?, ?, ?, ?, ?, ?, ?, datetime('now'), ?)`,
  )
    .bind(
      crypto.randomUUID(),
      consumerId,
      purpose,
      isSensitive ? 1 : 0,
      sensitiveCategory ?? null,
      article15Condition ?? null,
      consentTextHash,
      expiresAt,
    )
    .run();
}

export async function hasPdpbConsent(
  env: Env,
  consumerId: string,
  purpose: string,
): Promise<boolean> {
  const row = await env.DB.prepare(
    `SELECT 1 FROM pdpb_consents
     WHERE consumer_id = ? AND purpose = ?
       AND revoked_at IS NULL AND expires_at > datetime('now')
     LIMIT 1`,
  )
    .bind(consumerId, purpose)
    .first<{ 1: number }>();
  return row !== null;
}

export async function revokePdpbConsent(
  env: Env,
  consumerId: string,
  purpose: string,
): Promise<void> {
  await env.DB.prepare(
    `UPDATE pdpb_consents
     SET revoked_at = datetime('now')
     WHERE consumer_id = ? AND purpose = ? AND revoked_at IS NULL`,
  )
    .bind(consumerId, purpose)
    .run();
}
```

```sql
CREATE TABLE IF NOT EXISTS pdpb_processing_records (
  id          TEXT PRIMARY KEY,
  consumer_id TEXT NOT NULL,
  purpose     TEXT NOT NULL,
  basis       TEXT NOT NULL,  -- draft Art. 6(6) ground
  basis_detail TEXT,
  recorded_at TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS pdpb_consents (
  id                  TEXT PRIMARY KEY,
  consumer_id         TEXT NOT NULL,
  purpose             TEXT NOT NULL,
  is_sensitive        INTEGER NOT NULL DEFAULT 0,
  sensitive_category  TEXT,
  article15_condition TEXT,
  consent_text_hash   TEXT NOT NULL,
  granted_at          TEXT NOT NULL,
  expires_at          TEXT NOT NULL,
  revoked_at          TEXT
);
```

---

## 3. Cross-Border Transfer Controls

Draft Art. 31(2) would require **critical personal data** to be processed only on servers or digital infrastructure located in Pakistan. For other data, draft Art. 31(1) requires a destination regime at least adequate and consistent with the draft Act, with explicit consent where applicable; absent adequacy, Art. 32(1) allows a binding contract, explicit consent not conflicting with public interest or national security, international cooperation obligations, or further Commission conditions. No adequacy list exists.

```typescript
// workers/pdpb-transfer-guard.ts
import { Env } from './types';

type PdpbDataClass = 'general' | 'sensitive' | 'critical';

type TransferBasis =
  | 'adequate_regime'
  | 'binding_contract'
  | 'explicit_consent'
  | 'international_cooperation'
  | 'commission_condition';

interface TransferAssessment {
  destinationCountry: string;
  dataClassification: PdpbDataClass;
  basis: TransferBasis;
  evidenceRef: string;   // documented adequacy assessment, contract, consent record, treaty or condition
}

export async function assertPdpbDraftTransfer(
  env: Env,
  consumerId: string,
  purpose: string,
  assessment: TransferAssessment,
): Promise<void> {
  if (assessment.dataClassification === 'critical') {
    throw new Error(
      'PDPB draft Art. 31(2): critical personal data may only be processed on servers or infrastructure within Pakistan',
    );
  }
  if (!assessment.evidenceRef) {
    throw new Error(
      `PDPB draft Arts. 31-32: transfer to ${assessment.destinationCountry} requires a documented ` +
      `assessment under ${assessment.basis}`,
    );
  }
  await env.DB.prepare(
    `INSERT INTO pdpb_transfer_log
     (id, consumer_id, destination_country, basis, evidence_ref, purpose, transferred_at)
     VALUES (?, ?, ?, ?, ?, ?, datetime('now'))`,
  )
    .bind(
      crypto.randomUUID(),
      consumerId,
      assessment.destinationCountry.toUpperCase(),
      assessment.basis,
      assessment.evidenceRef,
      purpose,
    )
    .run();
}
```

---

## 4. Data Subject Rights — Access, Correction, Erasure and Portability

Draft Art. 17 requires access compliance within **30 days**; if unable, the controller must notify the requestor and the Commission in writing before expiry and comply fully within **14 days** after expiry. Draft Art. 20 applies the same 30-day plus 14-day structure to correction. The draft also provides withdrawal of consent (Art. 23), prevention of processing (Art. 25), erasure (Art. 26) and portability/automated decisions (Art. 29). These are draft-readiness records, not current statutory deadlines.

```typescript
// workers/pdpb-subject-rights.ts
import { Env } from './types';

// Draft Arts. 17, 20, 23, 25, 26 and 29 rights — readiness only.
type PdpbDraftRight = 'access' | 'correct' | 'delete' | 'port' | 'object' | 'withdraw_consent';

export async function submitPdpbRightsRequest(
  env: Env,
  consumerId: string,
  right: PdpbDraftRight,
  detail?: Record<string, unknown>,
): Promise<{ requestId: string }> {
  const requestId = crypto.randomUUID();
  // Draft Arts. 17/20: 30 days; a further 14 days applies only after written
  // notice to the requestor and the Commission before the initial period expires.
  const deadline = new Date(Date.now() + 30 * 24 * 60 * 60 * 1000).toISOString();

  await env.DB.prepare(
    `INSERT INTO pdpb_rights_requests
     (id, consumer_id, right_type, detail_json, status, submitted_at, deadline_at)
     VALUES (?, ?, ?, ?, 'open', datetime('now'), ?)`,
  )
    .bind(requestId, consumerId, right, JSON.stringify(detail ?? {}), deadline)
    .run();

  await env.RIGHTS_QUEUE.send({ law: 'pdpb_draft', requestId, consumerId, right });
  return { requestId };
}

export async function exportPdpbConsumerData(
  env: Env,
  consumerId: string,
): Promise<Record<string, unknown>> {
  const [profile, consents, processing, transfers] = await Promise.all([
    env.DB.prepare(
      `SELECT * FROM consumer_profiles WHERE consumer_id = ?`,
    ).bind(consumerId).first(),
    env.DB.prepare(
      `SELECT purpose, is_sensitive, granted_at, revoked_at FROM pdpb_consents WHERE consumer_id = ?`,
    ).bind(consumerId).all(),
    env.DB.prepare(
      `SELECT purpose, basis, recorded_at FROM pdpb_processing_records WHERE consumer_id = ?`,
    ).bind(consumerId).all(),
    env.DB.prepare(
      `SELECT destination_country, basis, purpose, transferred_at FROM pdpb_transfer_log WHERE consumer_id = ?`,
    ).bind(consumerId).all(),
  ]);

  return { profile, consents: consents.results, processing: processing.results, transfers: transfers.results };
}
```

---

## 5. Privacy Notice Version Control

Draft Art. 7 would require notice at first request or collection (or before a new purpose or disclosure) containing the data description, legal basis and duration, source, cross-border transfer information, rights and contact details, third parties, choices and restriction means, and whether supply is obligatory or voluntary with consequences. Article 7(3) requires English or any Article 251 language with a clear choice of language.

```typescript
// workers/pdpb-notice-versioning.ts
import { Env } from './types';

export async function recordPdpbNoticeAck(
  env: Env,
  consumerId: string,
  noticeVersion: string,
  channel: 'web' | 'mobile' | 'api',
): Promise<void> {
  await env.DB.prepare(
    `INSERT INTO pdpb_notice_acknowledgements
     (id, consumer_id, notice_version, channel, acknowledged_at)
     VALUES (?, ?, ?, ?, datetime('now'))`,
  )
    .bind(crypto.randomUUID(), consumerId, noticeVersion, channel)
    .run();
}

export async function currentNoticeVersion(env: Env): Promise<string> {
  const row = await env.DB.prepare(
    `SELECT version FROM pdpb_notice_versions
     WHERE published_at <= datetime('now')
     ORDER BY published_at DESC LIMIT 1`,
  ).first<{ version: string }>();
  if (!row) throw new Error('PDPB draft readiness: no published privacy notice version found');
  return row.version;
}

export async function hasAcknowledgedCurrentNotice(
  env: Env,
  consumerId: string,
): Promise<boolean> {
  const current = await currentNoticeVersion(env);
  const row = await env.DB.prepare(
    `SELECT 1 FROM pdpb_notice_acknowledgements
     WHERE consumer_id = ? AND notice_version = ? LIMIT 1`,
  )
    .bind(consumerId, current)
    .first<{ 1: number }>();
  return row !== null;
}
```

---

## Anti-patterns

- **Treating the PDPB as law** — as of 2026-12-25 there is no comprehensive data protection Act, no NCPDP and no binding PDPB rights or penalties; label every draft-aligned control as readiness and keep the existing sectoral/general regime separate.
- **Treating the draft as identical to PECA 2016** — PECA governs cybercrime and content; the PDPB draft is a proposed separate personal-data regime. Conflating them leads to missing existing obligations and overstating draft ones.
- **Repeating the old PKR penalty figures** — the May 2023 draft Art. 48 uses USD-equivalent fines (125,000/250,000/500,000/1,000,000), with separate Art. 49 security and Art. 50 enforcement/legal-person penalties.
- **Assuming a published adequacy list or NCPDP order powers** — no Commission exists and no list has been published; draft Art. 31(2) itself localises critical personal data and draft Art. 32 lists the transfer routes absent adequacy.
- **Using implicit consent for sensitive data** — draft Art. 15 requires explicit consent plus one of the Art. 15(1)(a)(i)-(ix) conditions (or data made public by the subject under Art. 15(1)(b)).
- **Claiming DPO registration with the Commission** — draft Art. 5(4) requires "significant" controllers to appoint a DPO, but the draft does not state a DPO registration requirement; Art. 5(3) registration covers controllers and processors.

---

## Gotchas

- **Bill vs. enacted law**: as of 2026-12-25 the MoITT register still labels the May 2023 text "Draft", the 2023 Senate private member's bill is disposed of under Standing Order 2.53A, and the National Assembly Acts index through 18 November 2026 has no Personal Data Protection Act. Verify the Senate, National Assembly and MoITT registers before relying on any threshold, penalty or commencement date.
- **Language**: draft Art. 7(3) requires English or any Article 251 language with a clear choice of language, not strictly Urdu; design bilingual Urdu/English notices as a practical readiness step.
- **Cloudflare data centres**: Cloudflare's edge may route Pakistani user traffic through data centres outside Pakistan. If draft Art. 31(2) critical-data localisation is enacted, review Cloudflare Smart Placement and D1 data-location options for the affected data categories.
- **DPO readiness**: draft Art. 5(4) would require "significant" controllers to appoint a DPO; no registration requirement is stated, but implementing rules could add one.
- **example project in Pakistan**: anonymous social platforms attract content-moderation scrutiny under PECA alongside any future PDPB obligations. Ensure legal counsel reviews both regimes concurrently.

---

## Verification

```sql
-- Confirm a draft Art. 6(6) ground is recorded for each active processing purpose
SELECT purpose, COUNT(DISTINCT basis) AS basis_count
FROM pdpb_processing_records
GROUP BY purpose;

-- List cross-border transfers lacking a recorded draft Art. 31/32 assessment
SELECT destination_country, purpose, transferred_at
FROM pdpb_transfer_log
WHERE evidence_ref IS NULL OR evidence_ref = '';

-- Verify consumers have acknowledged the current privacy notice
SELECT COUNT(*) AS missing_ack
FROM consumer_profiles cp
WHERE NOT EXISTS (
  SELECT 1 FROM pdpb_notice_acknowledgements na
  WHERE na.consumer_id = cp.consumer_id
    AND na.notice_version = (
      SELECT version FROM pdpb_notice_versions
      ORDER BY published_at DESC LIMIT 1
    )
);
```

---

## Related

- [Pakistan PECA Content Moderation on Cloudflare Workers](pakistan-peca-content-moderation-workers.md)
- [GDPR Consent Management on Cloudflare Workers](gdpr-consent-management-cloudflare-workers.md)
- [Cross-Border Data Transfer on Cloudflare Workers](cross-border-data-transfer-cloudflare-workers.md)
- [GDPR Data Subject Rights API](gdpr-data-subject-rights-api.md)
- [Data Localization Requirements](data-localization-requirements.md)

---

## Sources

- Personal Data Protection Bill, May 2023 draft (Ministry of Information Technology and Telecommunication, MoITT), "DRAFT OF THE PERSONAL DATA PROTECTION BILL, 2023": https://moitt.gov.pk/SiteImage/Legislations/Final%20Draft%20Personal%20Data%20Protection%20Bill%20May%202023%20(1).pdf
- MoITT — Legislation register (2018, 2020 and 2023 Personal Data Protection Bills listed as Draft): https://moitt.gov.pk/Legislations
- Senate of Pakistan — Private Member Bills (entry 222, Personal Data Protection Bill, 2023, disposed of under Standing Order 2.53A): https://senate.gov.pk/en/pbs.php
- National Assembly of Pakistan — Acts of Parliament index: https://na.gov.pk/en/acts-tenure.php
- MoITT — Data Governance Policy, June 2026 (defines Personal Data Protection Law as anticipated): https://moitt.gov.pk/SiteImage/Policies/Data%20Governance%20Policy%20June%202026.pdf
- Prevention of Electronic Crimes Act, 2016 (Act No. XL of 2016), MoITT copy: https://moitt.gov.pk/SiteImage/Legislations/1472635250_246.pdf
- Cloudflare Network Map (data centre locations): https://www.cloudflare.com/network/
- Cloudflare D1 data location: https://developers.cloudflare.com/d1/configuration/data-location/
