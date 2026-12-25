# Ghana Data Protection Act 2012 (Act 843) Compliance on Cloudflare Workers + D1

Date: 2026-08-23 / Author: example.com / Status: production

## Status correction

Corrected on 2026-12-25 against the Data Protection Act 2012 (Act 843), the Data Protection Commission (DPC) registration and compliance guidance, and the DPC website (dpc.gov.gh).

Earlier revisions said Act 843 s.17 sets six lawful bases, s.33 requires explicit consent for sensitive categories, ss.25–26 govern access and correction with no statutory response period, s.39 restricts cross-border transfers to adequate countries or with DPC authorisation, s.31 sets no breach deadline but 72 hours is DPC best practice, controller registrations renew annually, and the Act has a financial-data category. Corrected positions:

- **Principles and lawful bases**: s.17 lists eight principles (accountability, lawfulness, purpose specification, compatibility of further processing, quality, openness, data security safeguards, data subject participation). The lawful bases are in s.20(1): prior consent unless the purpose is (a) necessary for a contract with the data subject, (b) authorised or required by law, (c) to protect a legitimate interest of the data subject, (d) necessary for the proper performance of a statutory duty, or (e) necessary to pursue the legitimate interest of the controller or a third party. Under s.20(2)–(3), a data subject may object and the person processing must stop.
- **Special personal data (s.37)**: data relating to a child under parental control, religious or philosophical beliefs, ethnic origin, race, trade-union membership, political opinions, health, sexual life, or criminal behaviour. Under s.37(2) a controller may process special personal data where processing is necessary or the data subject consents, subject to the s.37(3)–(8) conditions; s.38 provides a religious or philosophical exemption. There is no general financial-data category in s.37.
- **Registration**: s.27(1) requires a data controller who intends to process personal data to register with the Commission; ss.46–49 govern the Data Protection Register and applications; s.47(1)(g) asks for the country to which the applicant may transfer data; s.50 renews registration every two years (not annually); s.53 prohibits processing without registration; s.55 requires notice of changes within 14 days; s.56 makes failure to register an offence with a fine up to 250 penalty units and/or imprisonment up to two years.
- **Scope (s.45)**: applies where the controller is established in Ghana and data is processed in Ghana; where the controller is not established in Ghana but uses equipment or a processor in Ghana; or where processing concerns information originating partly or wholly from Ghana. A controller not incorporated in Ghana must register as an external company (s.45(2)).
- **Breach notification (s.31)**: notify the Commission and the data subject where there are reasonable grounds to believe personal data was accessed or acquired by an unauthorised person; notice must be given as soon as reasonably practicable after discovery (no fixed 72-hour period); the controller must restore the integrity of the information system (s.31(3)); subject notice is delayed where the security agencies or the Commission say it would impede a criminal investigation (s.31(4)); s.31(5)–(8) list the methods and content.
- **Rights**: access under ss.32 and 35 with compliance promptly and in any event within 40 days (s.35(10)); correction or deletion under s.33; right to prevent processing under s.39 (response within 21 days, s.39(2)); direct marketing requires prior written consent and a written opt-out (s.40); automated decisions under s.41 (21 days to respond, s.41(3)); Commission orders on rectification, blocking, erasure and destruction under s.44. There is no general portability right.
- **Cross-border transfers**: Act 843 contains no cross-border transfer restriction, adequacy test or DPC authorisation. Section 47(1)(g) only asks the applicant to name the country to which data may be transferred; s.30(4) requires a controller to ensure that a data processor not domiciled in Ghana complies with relevant Ghanaian law; s.18(2) requires foreign data subjects' data sent to Ghana for processing to comply with the law of the subject's jurisdiction. The invented s.39 transfer restriction, `ADEQUATE_COUNTRIES`, DPC-authorisation route and "US not on the list" anti-pattern are withdrawn.
- **Data protection supervisor (s.58)**: s.58(1) says a data controller *may* appoint a certified and qualified data protection supervisor; the DPC's compliance guidelines state that its administrative arrangements exempt small data controllers while medium and large controllers are required to appoint a designated supervisor (under s.3(b) of the Act).
- **Penalties**: s.56 failure to register (up to 250 penalty units and/or two years); s.80 failure to comply with an enforcement or information notice (up to 150 penalty units); s.82 (up to 250 penalty units and/or two years); s.85 unlawful disclosure (up to 2,500 penalty units and/or five years); s.88 (up to 250 penalty units and/or two years); s.89 sale of personal data (up to 2,500 penalty units and/or five years); s.95 general penalty (up to 5,000 penalty units and/or ten years). Penalty units are set by law and not converted here.

## Symptom / Use-case

Example serves Ghanaian users (fintech, Mobile Money, healthtech, e-government or e-commerce) and processes personal data of Ghanaian residents. The Ghana Data Protection Act 2012 (Act 843) requires registration with the Data Protection Commission (DPC) before processing (s.27(1), s.53), lawful processing under s.20, security safeguards (s.28), breach notification to the Commission and data subjects (s.31), and data subject rights (ss.32–35, 39–41). You need to map these obligations to a Cloudflare Workers + D1 architecture and implement a compliant pipeline.

---

## Context

Ghana's Data Protection Act 2012 (Act 843) is enforced by the **Data Protection Commission (DPC)**, with a register maintained under ss.46–49. Key requirements:

| Obligation | Detail |
|---|---|
| Registration | s.27(1): a data controller who intends to process must register with the Commission; s.46–50 register, application and grant, renewal every two years (s.50); s.53 prohibits processing without registration; s.55 notify changes within 14 days; s.56 offence for failure to register |
| Scope | s.45: controller established in Ghana and data processed in Ghana; not established but using equipment or a processor in Ghana; data originating partly or wholly from Ghana; s.45(2) external-company registration |
| Principles | s.17 eight principles: accountability, lawfulness, purpose specification, compatibility of further processing, quality, openness, data security safeguards, data subject participation |
| Lawful basis | s.20(1): prior consent unless necessary for a contract, authorised or required by law, a legitimate interest of the data subject, a statutory duty, or the legitimate interest of the controller or a third party; objection stops processing (s.20(2)–(3)) |
| Special personal data | s.37: child under parental control, religious or philosophical beliefs, ethnic origin, race, trade-union membership, political opinions, health, sexual life, criminal behaviour; necessary or consent with conditions (s.37(2)–(8)); s.38 religious/philosophical exemption |
| Data subject rights | access within 40 days (s.35(10)); correction/deletion (s.33); prevent processing 21 days (s.39(2)); direct marketing prior written consent and opt-out (s.40); automated decisions 21 days (s.41(3)) |
| Cross-border | No general transfer restriction in Act 843; s.47(1)(g) declares destination countries at registration; s.30(4) ensures non-Ghanaian processors comply with Ghanaian law; s.18(2) foreign data subjects |
| Breach notification | s.31: notify Commission and data subject as soon as reasonably practicable after discovery; delay for criminal investigations (s.31(4)); restore integrity (s.31(3)) |
| Security | s.28: appropriate, reasonable technical and organisational measures; s.30 written contract with processors |
| Data protection supervisor | s.58(1): controller *may* appoint a certified, qualified supervisor; DPC compliance guidelines make it an administrative requirement for medium and large controllers |

---

## 1. Data Controller Registration Check

Every data controller must register before processing (s.27(1), s.53). Registration is renewed every two years (s.50). The DPC's registration page gives inconsistent wording for the renewal window, so start the renewal well before expiry and confirm the window with the DPC; the DPC requires a compliance report with the renewal.

```typescript
// src/middleware/ghana-dpc-registration-gate.ts

interface DPCRegistration {
  registrationNumber: string;
  grantedAt: string;
  expiresAt: string;          // s.50: renewed every two years
  dataController: string;
  categories: string[];
  countriesOfTransfer: string[]; // s.47(1)(g): countries named in the application
}

export async function assertDPCRegistrationValid(
  db: D1Database,
): Promise<DPCRegistration> {
  const reg = await db
    .prepare(
      `SELECT registration_number, granted_at, expires_at, data_controller,
              categories, countries_of_transfer
       FROM dpc_registration
       ORDER BY expires_at DESC
       LIMIT 1`,
    )
    .first<{
      registration_number: string;
      granted_at: string;
      expires_at: string;
      data_controller: string;
      categories: string;
      countries_of_transfer: string;
    }>();

  if (!reg) {
    throw new Error('No DPC registration on file; processing not permitted (Act 843 s.27(1), s.53)');
  }

  const now = new Date();
  const expiresAt = new Date(reg.expires_at);
  if (expiresAt < now) {
    throw new Error(
      `DPC registration ${reg.registration_number} expired at ${reg.expires_at}`,
    );
  }

  const daysToExpiry = (expiresAt.getTime() - now.getTime()) / 86_400_000;
  if (daysToExpiry < 90) {
    console.warn(
      `DPC registration ${reg.registration_number} expires in ${Math.round(daysToExpiry)} days; ` +
        'start renewal with the DPC compliance report',
    );
  }

  return {
    registrationNumber: reg.registration_number,
    grantedAt: reg.granted_at,
    expiresAt: reg.expires_at,
    dataController: reg.data_controller,
    categories: JSON.parse(reg.categories) as string[],
    countriesOfTransfer: JSON.parse(reg.countries_of_transfer) as string[],
  };
}

export async function upsertDPCRegistration(
  db: D1Database,
  reg: DPCRegistration,
): Promise<void> {
  await db
    .prepare(
      `INSERT INTO dpc_registration
        (registration_number, granted_at, expires_at, data_controller,
         categories, countries_of_transfer)
       VALUES (?, ?, ?, ?, ?, ?)
       ON CONFLICT(registration_number) DO UPDATE SET
         granted_at = excluded.granted_at,
         expires_at = excluded.expires_at,
         countries_of_transfer = excluded.countries_of_transfer`,
    )
    .bind(
      reg.registrationNumber,
      reg.grantedAt,
      reg.expiresAt,
      reg.dataController,
      JSON.stringify(reg.categories),
      JSON.stringify(reg.countriesOfTransfer),
    )
    .run();
}
```

---

## 2. Detecting Ghanaian Data Subjects

```typescript
// src/middleware/ghana-subject-detector.ts

export interface GhanaSignals {
  cfCountry: boolean;
  phonePrefix: boolean;
  ghanaCardNumber: boolean;  // GhanaCard national ID (GHA-XXXXXXXXX-X format)
}

export function detectGhanaSubject(request: Request): GhanaSignals {
  const country = request.cf?.country ?? '';
  const phone = request.headers.get('x-user-phone') ?? '';
  const ghanaCard = request.headers.get('x-user-ghana-card') ?? '';

  return {
    cfCountry: country === 'GH',
    phonePrefix: /^\+233/.test(phone),
    // GhanaCard: GHA- followed by 9 digits, dash, 1 check digit
    ghanaCardNumber: /^GHA-\d{9}-\d$/.test(ghanaCard),
  };
}

export function isGhanaSubject(signals: GhanaSignals): boolean {
  return signals.cfCountry || signals.phonePrefix || signals.ghanaCardNumber;
}
```

Act 843 s.45 also reaches controllers outside Ghana that use equipment or a processor in Ghana, and processing of information originating partly or wholly from Ghana, so `CF-IPCountry` is only one signal.

---

## 3. Lawful Basis and Consent Management

Section 20(1) requires prior consent unless the purpose falls within one of the five listed grounds. Section 20(2)–(3) lets the data subject object, after which processing must stop. Special personal data (s.37) may be processed where necessary or with consent, subject to the s.37 conditions.

```typescript
// src/services/ghana-consent.ts

type GhanaLawfulBasis =
  | 'consent'                                    // s.20(1) default
  | 'contract'                                   // s.20(1)(a)
  | 'authorised_or_required_by_law'              // s.20(1)(b)
  | 'data_subject_legitimate_interest'           // s.20(1)(c)
  | 'statutory_duty'                             // s.20(1)(d)
  | 'controller_or_third_party_legitimate_interest'; // s.20(1)(e)

type GhanaSpecialPersonalCategory =
  | 'child_under_parental_control'
  | 'religious_or_philosophical_beliefs'
  | 'ethnic_origin'
  | 'race'
  | 'trade_union_membership'
  | 'political_opinions'
  | 'health'
  | 'sexual_life'
  | 'criminal_behaviour';

interface GhanaConsentRecord {
  consentId: string;
  subjectId: string;
  legalBasis: GhanaLawfulBasis;
  purposes: string[];
  sensitiveCategories: GhanaSpecialPersonalCategory[];
  specialProcessingBasis?: 'necessary' | 'consent'; // s.37(2) where sensitiveCategories is non-empty
  grantedAt: string;
  withdrawnAt?: string;
  noticeLanguage: string;
  noticeVersion: string;
}

export async function recordGhanaConsent(
  db: D1Database,
  record: GhanaConsentRecord,
): Promise<void> {
  // Act 843 s.37(2): special personal data may be processed where necessary OR with consent.
  if (record.sensitiveCategories.length > 0 && !record.specialProcessingBasis) {
    throw new Error(
      'Act 843 s.37(2): record whether special personal data processing is necessary or consented',
    );
  }

  await db
    .prepare(
      `INSERT INTO ghana_consents
        (consent_id, subject_id, legal_basis, purposes, sensitive_categories,
         special_processing_basis, granted_at, notice_language, notice_version)
       VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)`,
    )
    .bind(
      record.consentId,
      record.subjectId,
      record.legalBasis,
      JSON.stringify(record.purposes),
      JSON.stringify(record.sensitiveCategories),
      record.specialProcessingBasis ?? null,
      record.grantedAt,
      record.noticeLanguage,
      record.noticeVersion,
    )
    .run();
}

export async function withdrawGhanaConsent(
  db: D1Database,
  consentId: string,
): Promise<void> {
  await db
    .prepare(
      `UPDATE ghana_consents
       SET withdrawn_at = datetime('now')
       WHERE consent_id = ?`,
    )
    .bind(consentId)
    .run();
}

export async function recordGhanaObjection(
  db: D1Database,
  subjectId: string,
  purpose: string,
): Promise<void> {
  // s.20(2)–(3): on objection the person processing must stop processing for that purpose
  await db
    .prepare(
      `INSERT INTO ghana_objections (subject_id, purpose, received_at)
       VALUES (?, ?, datetime('now'))`,
    )
    .bind(subjectId, purpose)
    .run();
}
```

---

## 4. Data Subject Rights Handling

Act 843 grants access under s.35 (comply within 40 days, s.35(10)), correction or deletion under s.33, the right to prevent processing under s.39 (respond within 21 days, s.39(2)), and rights on automated decisions under s.41 (21 days to respond, s.41(3)). Direct marketing needs prior written consent and a written opt-out (s.40). Sections 33 and 44 set no fixed response period for correction and deletion; use an internal SLA and record it.

```typescript
// src/handlers/ghana-dsr.ts

type GhanaDSRType = 'access' | 'correction' | 'deletion' | 'objection' | 'automated_decision';

interface GhanaDSRRequest {
  requestId: string;
  type: GhanaDSRType;
  subjectId: string;
  details?: string;
  receivedAt: string;
}

const GHANA_DEADLINE_DAYS: Record<GhanaDSRType, number | null> = {
  access: 40,             // s.35(10)
  objection: 21,          // s.39(2)
  automated_decision: 21, // s.41(3)
  correction: null,       // s.33: no fixed statutory period
  deletion: null,         // s.33: no fixed statutory period
};

export async function createGhanaDSR(
  db: D1Database,
  req: GhanaDSRRequest,
): Promise<{ deadline: string | null }> {
  const days = GHANA_DEADLINE_DAYS[req.type];
  let deadline: string | null = null;

  if (days !== null) {
    const due = new Date(req.receivedAt);
    due.setDate(due.getDate() + days);
    deadline = due.toISOString();
  }

  await db
    .prepare(
      `INSERT INTO ghana_dsr_log
        (request_id, type, subject_id, details, received_at, deadline, status)
       VALUES (?, ?, ?, ?, ?, ?, 'pending')`,
    )
    .bind(
      req.requestId,
      req.type,
      req.subjectId,
      req.details ?? null,
      req.receivedAt,
      deadline,
    )
    .run();

  return { deadline };
}

export async function fulfillAccessRequest(
  db: D1Database,
  subjectId: string,
): Promise<Record<string, unknown>> {
  const user = await db
    .prepare(
      `SELECT id, email, phone, created_at, updated_at
       FROM users WHERE id = ?`,
    )
    .bind(subjectId)
    .first<Record<string, unknown>>();

  const consents = await db
    .prepare(
      `SELECT consent_id, legal_basis, purposes, granted_at, withdrawn_at
       FROM ghana_consents WHERE subject_id = ?`,
    )
    .bind(subjectId)
    .all();

  return {
    personalData: user,
    consentHistory: consents.results,
    exportedAt: new Date().toISOString(),
  };
}
```

---

## 5. Cross-Border Transfers and Processor Compliance

Act 843 contains no cross-border transfer restriction or adequacy test. Three obligations are relevant: the registration application must name the country to which data may be transferred (s.47(1)(g)); a processor not domiciled in Ghana must be bound by written contract (s.30(2)–(3)) and the controller must ensure it complies with relevant Ghanaian law (s.30(4)); and data of foreign data subjects sent to Ghana for processing must comply with the law of that subject's jurisdiction (s.18(2)). A controller not incorporated in Ghana must register as an external company (s.45(2)).

```typescript
// src/services/ghana-cross-border.ts

interface GhanaTransferLog {
  transferId: string;
  subjectId: string;
  destinationCountry: string;
  dataCategories: string[];
  processorId?: string;
  transferredAt: string;
}

export async function validateAndLogGhanaTransfer(
  db: D1Database,
  entry: GhanaTransferLog,
): Promise<void> {
  // s.47(1)(g): the destination country must be covered by the registered particulars
  const reg = await assertDPCRegistrationValid(db);
  if (!reg.countriesOfTransfer.includes(entry.destinationCountry)) {
    throw new Error(
      `Destination ${entry.destinationCountry} is not named in DPC registration ` +
        `${reg.registrationNumber} (Act 843 s.47(1)(g)); update the registration first`,
    );
  }

  await db
    .prepare(
      `INSERT INTO ghana_transfer_log
        (transfer_id, subject_id, destination_country, data_categories,
         processor_id, transferred_at)
       VALUES (?, ?, ?, ?, ?, ?)`,
    )
    .bind(
      entry.transferId,
      entry.subjectId,
      entry.destinationCountry,
      JSON.stringify(entry.dataCategories),
      entry.processorId ?? null,
      entry.transferredAt,
    )
    .run();
}

interface GhanaProcessor {
  processorId: string;
  name: string;
  domicile: 'ghana' | 'outside_ghana';
  contractSignedAt?: string;      // s.30(2)-(3)
  ghanaLawAssuranceRef?: string;  // s.30(4) where outside Ghana
}

export async function assertProcessorCompliant(
  db: D1Database,
  processor: GhanaProcessor,
): Promise<void> {
  if (!processor.contractSignedAt) {
    throw new Error('Act 843 s.30(2): processing by a processor requires a written contract');
  }
  if (processor.domicile === 'outside_ghana' && !processor.ghanaLawAssuranceRef) {
    throw new Error(
      'Act 843 s.30(4): the controller must ensure a processor outside Ghana complies with Ghanaian law',
    );
  }
  await db
    .prepare(
      `INSERT INTO ghana_processors
        (processor_id, name, domicile, contract_signed_at, ghana_law_assurance_ref)
       VALUES (?, ?, ?, ?, ?)
       ON CONFLICT(processor_id) DO UPDATE SET
         contract_signed_at = excluded.contract_signed_at,
         ghana_law_assurance_ref = excluded.ghana_law_assurance_ref`,
    )
    .bind(
      processor.processorId,
      processor.name,
      processor.domicile,
      processor.contractSignedAt ?? null,
      processor.ghanaLawAssuranceRef ?? null,
    )
    .run();
}
```

---

## 6. Breach Notification and Security Logging

Section 31 requires notification to the Commission and the data subject as soon as reasonably practicable after discovery of unauthorised access or acquisition. There is no fixed 72-hour period. Notification to the data subject is delayed where the security agencies or the Commission say it would impede a criminal investigation (s.31(4)), and the controller must restore the integrity of the information system (s.31(3)).

```typescript
// src/services/ghana-breach.ts

interface GhanaBreach {
  breachId: string;
  discoveredAt: string;
  subjectsAffected: number;
  dataCategories: string[];
  cause: string;
  remediation: string;
  notifySubjects: boolean;
  delayRequestedByAuthority: boolean;
  delayReason?: string;
}

export async function logGhanaBreach(
  db: D1Database,
  breach: GhanaBreach,
): Promise<void> {
  await db
    .prepare(
      `INSERT INTO ghana_breach_log
        (breach_id, discovered_at, subjects_affected, data_categories, cause,
         remediation, notify_subjects, delay_requested_by_authority, delay_reason,
         dpc_notified_at, subjects_notified_at)
       VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, NULL, NULL)`,
    )
    .bind(
      breach.breachId,
      breach.discoveredAt,
      breach.subjectsAffected,
      JSON.stringify(breach.dataCategories),
      breach.cause,
      breach.remediation,
      breach.notifySubjects ? 1 : 0,
      breach.delayRequestedByAuthority ? 1 : 0,
      breach.delayReason ?? null,
    )
    .run();
}

export async function markDPCNotified(
  db: D1Database,
  breachId: string,
  notifiedAt: string,
): Promise<void> {
  await db
    .prepare(
      `UPDATE ghana_breach_log
       SET dpc_notified_at = ?
       WHERE breach_id = ?`,
    )
    .bind(notifiedAt, breachId)
    .run();
}

export async function markSubjectsNotified(
  db: D1Database,
  breachId: string,
  notifiedAt: string,
  notifiedBy: string,
): Promise<void> {
  await db
    .prepare(
      `UPDATE ghana_breach_log
       SET subjects_notified_at = ?, subjects_notified_by = ?
       WHERE breach_id = ?`,
    )
    .bind(notifiedAt, notifiedBy, breachId)
    .run();
}

export async function getUnnotifiedBreaches(
  db: D1Database,
): Promise<unknown[]> {
  const result = await db
    .prepare(
      `SELECT breach_id, discovered_at, subjects_affected,
              delay_requested_by_authority, delay_reason
       FROM ghana_breach_log
       WHERE dpc_notified_at IS NULL
       ORDER BY discovered_at`,
    )
    .all();
  return result.results;
}
```

---

## Anti-patterns

- **Processing before DPC registration** — Act 843 s.27(1) and s.53 require registration before processing; operating without registration is an offence under s.56 (fine up to 250 penalty units and/or up to two years).
- **Treating Act 843 as identical to GDPR** — Act 843 has its own structure: eight principles in s.17, six matters in s.20(1), no general DPO mandate (s.58 says a controller *may* appoint a supervisor), no general portability right, and no 72-hour breach clock.
- **No data subject access mechanism** — s.35 creates an enforceable right with a 40-day compliance period (s.35(10)).
- **Claiming a US transfer needs DPC authorisation** — that is withdrawn; the Act has no adequacy list or transfer authorisation. Confirm the destination is named in the registration (s.47(1)(g)) and that a processor outside Ghana is contractually bound to comply with Ghanaian law (s.30(4)).
- **Renewing registration annually** — registration is renewed every two years (s.50).
- **Assuming a "financial data" special category** — s.37 does not list financial data; Mobile Money and payment data still require the s.28 security safeguards and the s.17 principles.

---

## Gotchas

- **Registration renewal**: every two years (s.50). The DPC registration page contains conflicting wording on the renewal window (it mentions both three months/six weeks before expiry and seven days after); confirm the window with the DPC and submit the compliance report the DPC requires.
- **GhanaCard storage**: GhanaCard numbers are national identifiers; treat them with the same care as government-issued ID numbers.
- **SSNIT numbers**: common in employment data; protect them under the s.28 security requirement and the s.17 principles, but they are not in the s.37 special categories.
- **Objection stops processing**: on a s.20(2) objection, s.20(3) requires the processor to stop processing; build a durable stop flag rather than a soft preference.
- **External company registration**: a controller not incorporated in Ghana must register as an external company (s.45(2)).
- **Data protection supervisor**: s.58(1) says a controller may appoint a certified and qualified supervisor; the DPC compliance guidelines state that medium and large controllers are required to appoint a designated supervisor under the DPC's administrative arrangements.

---

## Verification

```bash
# Check DPC registration is valid and not expired
wrangler d1 execute example-db --command \
  "SELECT registration_number, data_controller, expires_at
   FROM dpc_registration
   WHERE expires_at > datetime('now')
   ORDER BY expires_at ASC"

# Sensitive category consent audit
wrangler d1 execute example-db --command \
  "SELECT COUNT(*) FROM ghana_consents
   WHERE json_array_length(sensitive_categories) > 0
     AND withdrawn_at IS NULL"

# Breaches awaiting Commission notification (no fixed 72-hour deadline)
wrangler d1 execute example-db --command \
  "SELECT breach_id, discovered_at, subjects_affected
   FROM ghana_breach_log
   WHERE dpc_notified_at IS NULL"

# Cross-border transfer summary
wrangler d1 execute example-db --command \
  "SELECT destination_country, COUNT(*) FROM ghana_transfer_log GROUP BY destination_country"
```

---

## Related

- [Nigeria NDPR Workers D1](nigeria-ndpr-workers-d1.md)
- [South Africa POPIA Workers D1](south-africa-popia-workers-d1.md)
- [Kenya Data Protection Act Workers D1](kenya-data-protection-act-workers-d1.md)
- [Cross-Border Data Transfer on Cloudflare Workers](cross-border-data-transfer-cloudflare-workers.md)
- [Data Retention and Automated Deletion on Workers](data-retention-automated-deletion-workers.md)

---

## Sources

- Ghana Data Protection Act 2012 (Act 843), DPC-hosted copy: https://www.dpc.gov.gh/wp-content/uploads/2025/05/data-protection-act-2012-act-843.pdf
- Data Protection Commission Ghana: https://dpc.gov.gh/
- DPC — Registration and renewal guidelines: https://dpc.gov.gh/about/registration/
- DPC — Compliance guidelines: https://dpc.gov.gh/about/compliance/
- DPC — Guidelines to Demonstrate Data Protection Compliance: https://dpc.gov.gh/documents/1/GUIDELINES-TO-DEMONSTRATE-DATA-PROTECTION-COMPLIANCE-1.pdf
- Cloudflare D1 data location: https://developers.cloudflare.com/d1/configuration/data-location/
