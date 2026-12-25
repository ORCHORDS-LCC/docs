# Jordan Personal Data Protection Law — Cloudflare Workers & D1

Date: 2026-08-23 / Author: example.com / Status: production

## Status correction

Corrected on 2026-12-25 against the Personal Data Protection Law No. 24 of 2023 (official English translation, Ministry of Digital Economy and Entrepreneurship), the Regulation for the Organization of Data Subject Rights No. 68 of 2025, the Bylaw for Organizing the Mechanisms and Procedures of the Personal Data Protection Unit Operation No. 95 of 2025, the Register of Data Protection Officers, Processors, and Controllers Instructions issued under Article 18(D), and the Ministry's published FAQ.

Earlier revisions said the PDPL came into force in September 2023 and was enforced by a "Personal Data Protection Commission (PDPC)" with an address at `pdpc.gov.jo` and `notifications@pdpc.gov.jo`; that all controllers must register with the PDPC before processing and keep `JO_PDPC_REGISTRATION_ID`; that the lawful bases are consent, contract, legal obligation, vital interests, public interest and legitimate interest with a legitimate-interest balancing test; that all data-subject rights have a 30-day deadline; that breach notification is "without undue delay" to the PDPC with 72 hours as best practice; that transfers are permitted to adequate countries or with PDPC approval or appropriate safeguards and a hardcoded `JO_ADEQUATE_COUNTRIES` list; that fines reach JOD 50,000; that a DPO is required for large-scale processing or sensitive data only and must be registered with the PDPC; and that the law has GDPR Article 3(2)-style extra-territorial scope. Corrected positions:

- **Regulator and bodies**: the Law establishes the **Personal Data Protection Council** (Art. 16, chaired by the Minister of Digital Economy and Entrepreneurship, with the Information Commissioner as vice-chair, the General Commissioner of Human Rights, the President of the National Cybersecurity Centre, a Central Bank representative, security-agency representatives and four experienced persons; four-year term renewable once) and **the Unit** (the regulatory unit for personal data protection in the Ministry, the Personal Data Protection Directorate at MoDEE). No "PDPC", `pdpc.gov.jo` or `notifications@pdpc.gov.jo` exists in the sources checked. The Council issues licences and permits (Art. 17(C)), adopts consent and objection forms (D), considers complaints (E), issues and regularly updates the list of countries and international or regional bodies with sufficient protection (H), and approves instructions (L). The Unit establishes and supervises the registry of controllers, processors and DPOs (Art. 18(D)), receives notifications and complaints and investigates them (B), and monitors compliance (C).
- **Entry into force and scope**: the Law entered into force on **17 March 2024** (six months after publication; Art. 1), with a one-year adjustment period for pre-existing entities under Art. 23 ending 17 March 2025. It applies to data even if collected or processed before entry into force, and does not apply to natural persons processing their own data for personal purposes (Art. 3). The Art. 2 definition of controller covers a natural or legal person inside or outside the Kingdom with the data in custody, but the Law contains no GDPR Art. 3(2)-style extra-territorial clause; the Ministry's FAQ says the Law applies to citizens and residents within the territory of Jordan.
- **Consent and lawful basis (Arts. 4-6; Regulation 68 of 2025 Art. 6)**: prior consent is the default and data may be processed only with it or in situations permitted by law (Art. 4(A)). Art. 6(A) lists **ten cases** requiring neither prior consent nor notice: public-entity duties and its contractors bound by the Law; preventive medical purposes, diagnosis or healthcare by a licensed practitioner; protection of life or vital interests; crime prevention, discovery or prosecution by a competent authority; required or authorised by legislation or court ruling; entities regulated and supervised by the Central Bank of Jordan, including transfers inside or outside the Kingdom; cases under the Bylaw; scientific or historical research not aimed at a decision on a person; statistical purposes, national security or public interest; and data made available to the public by the data subject. The Law has no general contract or legitimate-interest basis; Regulation 68 of 2025 Art. 6 adds contract execution and erasure or fulfilment as consent/notice exceptions. Prior consent must be explicit and authenticated in writing or electronically, specific as to duration and purpose, in clear, simple, non-misleading and easily accessible language, with parent/guardian or judge consent for persons lacking legal capacity (Art. 5(A)); consent is invalid if based on incorrect information or deception, or if the nature, type or objectives of processing change without fresh consent (Art. 5(B)).
- **Sensitive personal data (Art. 2)**: origin or ethnicity, political opinions or affiliations, religious beliefs, financial position, health, physical, mental or genetic status, biometric data, criminal record, and any data the Council resolves is sensitive because disclosure or misuse would harm the data subject.
- **Rights (Art. 4(B)) and response periods (Regulation 68 of 2025)**: know, review, access and obtain data; withdraw prior consent; correct, amend, add or update data; restrict processing to a specific scope; erase or conceal data; object to processing and profiling that is unnecessary for the purpose, excessive, discriminatory, prejudicial or contrary to law; transfer a copy of the data; and be informed of any breach, infringement or prejudice to security and integrity. Exercise of these rights has no financial or contractual consequences (Art. 4(C)). The Art. 4(D) bylaw is Regulation 68 of 2025: controllers must verify identity, provide accessible formats, respond within **15 working days** from receipt, and may extend only for a justified reason with the data subject informed of the extension and its reasons (Art. 3); deletion demands must reach recipients (Art. 4); consent is per purpose (Art. 5); complaints must be acknowledged with a reference and answered within **10 working days**, with escalation to the competent authority (Art. 8). For the portability right, the official English translation says "from a Processor to another Processor" while the Arabic text says "from the Controller to another Controller"; read the Arabic before relying on the addressee.
- **DPO (Art. 11)**: a controller must appoint a Data Protection Officer where its primary activity is processing personal data; it processes sensitive personal data; it processes data of persons lacking legal capacity; it processes financial information; it transfers databases outside the Kingdom; or the Council so resolves. The DPO monitors and documents compliance, runs periodic system evaluations, liaises with the Unit and security and judicial authorities, runs internal complaint and rights procedures, trains staff and enables data-subject rights. The "large-scale only" test is withdrawn; the Ministry's FAQ says the DPO may be internal staff or an external independent appointee.
- **Registration and licences (Art. 18(D); Register Instructions; Arts. 17(C), 24)**: there is no general controller registration with a "PDPC". The Unit maintains the **Personal Data Processing Register** under the Register of Data Protection Officers, Processors, and Controllers Instructions issued under Art. 18(D); the controller must enter the required details within **30 days of the start of actual processing** (Art. 5(B)), update them within **15 days** of a change (Art. 6), supply documents within 14 days of a Unit requirement (Art. 5(C)) and additional information within 5 working days (Art. 5(D)). Licences and permits are issued only in the types and cases set by the Council under Art. 17(C) and the Council of Ministers bylaws under Art. 24; Art. 24(A)(2) excludes entities processing data for the purpose for which it was collected from the licensing and permit requirement.
- **Transfers (Arts. 14-15)**: transfers or exchanges with any person, including the recipient, require the data subject's consent and the Art. 14(A) conditions (legitimate interests of controller and recipient; full sufficient knowledge of the recipient and purposes; no marketing unless consented), with records of data, purposes and consents (Art. 14(B)); competent public entities are excepted (14(C)); the recipient carries the same duties (14(D)). An outbound transfer is prohibited where the recipient's protection level is lower than the Law (Art. 15(A)), except only in the six listed cases: (1) regional or international judicial cooperation under treaties in force; (2) international or regional crime-combating cooperation; (3) medical data exchange necessary for treatment; (4) epidemic or health-disaster and public-health exchange; (5) data-subject consent after being informed that no sufficient protection level exists; and (6) banking transactions and fund transfers outside the Kingdom. The controller must verify the recipient's protection level before transferring (Art. 15(B)). The Council issues and regularly updates the list of accredited countries and international or regional bodies with sufficient protection (Art. 17(H)); no such list was verified for this card, so the hardcoded `JO_ADEQUATE_COUNTRIES`, the "PDPC-approved transfer mechanism" and the standard-contractual-clauses route are withdrawn.
- **Breach notification (Art. 20)**: where a breach of data security or integrity is likely to lead to severe harm to the data subject, the controller must (1) notify affected data subjects within **24 hours** of discovery and give them the measures needed to avoid consequences, and (2) report to the Unit within **72 hours** of discovery, stating the source and mechanism, the affected data subjects and other available information. Gross fault or wilful misconduct creates a compensation duty (Art. 20(B)). The "without undue delay" wording, the "72 hours mirrors best practice" claim and the `pdpcEmail` queue field are withdrawn.
- **Enforcement (Arts. 21-22)**: the Unit warns the violator to cease the violation and remove its causes and effects within the stated period; if it does not comply, the Council, on the Unit's proposal, may warn to suspend, suspend or revoke the licence or permit in whole or in part, or impose a fine of up to **JOD 500 per day** capped at **3% of the total annual revenues of the previous fiscal year** of the breaching controller (Art. 21(A)). The Unit may publish proven violations at the violator's expense (21(B)); civil compensation claims are unaffected (21(C)). Violations carry a criminal fine of **JOD 1,000 to 10,000**, doubled on recommission, and the court may order destruction of the data or deletion of the database on final conviction (Art. 22). The JOD 50,000 claim is withdrawn.
- **Unit procedure (Bylaw No. 95 of 2025)**: the Unit receives complaints and reports, verifies prior submission to the controller unless it initiates directly, investigates and recommends to the Council; the complainant or reporter is notified of the decision within **30 days from the date of its issuance** (Art. 5(3)).

---

## Symptom / Use-case

Example serves Jordanian users or operates a subsidiary in Jordan. The **Personal Data Protection Law No. 24 of 2023** has been in force since **17 March 2024** and is overseen by the **Personal Data Protection Council** and its **Unit** inside the Ministry of Digital Economy and Entrepreneurship. The company needs to implement prior consent, DPO appointment and register filing, data-subject rights (15 working days), breach notification (24 hours to data subjects and 72 hours to the Unit where severe harm is likely), transfer controls, and a complaint procedure (10 working days) on Cloudflare Workers + D1.

---

## Context

| Topic | Requirement |
|---|---|
| Regulator | Personal Data Protection Council (Art. 16) and the Unit in the Ministry of Digital Economy and Entrepreneurship (Art. 2, Art. 18) |
| Lawful basis | Prior consent by default (Art. 4(A)) or an Art. 6(A) case (ten cases needing no consent or notice); Regulation 68 of 2025 Art. 6 adds contract execution and erasure/fulfilment |
| Consent | Art. 5(A): explicit and authenticated, specific as to duration and purpose, clear, simple, non-misleading, accessible; guardian or judge consent for persons lacking capacity; Art. 5(B) invalidity cases |
| Sensitive data | Art. 2: origin/ethnicity, political opinions or affiliations, religious beliefs, financial position, health/physical/mental/genetic status, biometric data, criminal record, Council-designated data |
| Rights | Art. 4(B) eight rights; no financial or contractual consequences (4(C)); Regulation 68 of 2025 Art. 3 response within 15 working days, extension with reasons and notice; Art. 8 complaints within 10 working days |
| DPO | Art. 11(A) six triggers; duties in Art. 11(B); DPO details recorded in the registry (Art. 18(D)) |
| Registry | Personal Data Processing Register under Art. 18(D) Register Instructions: enter within 30 days of actual processing (Art. 5(B)); update within 15 days (Art. 6) |
| Transfers | Art. 14 consent, conditions and records; Art. 15(A) prohibition on lower protection except six listed cases; Art. 15(B) verify recipient protection; Art. 17(H) Council list |
| Breach | Art. 20: likely severe harm triggers 24-hour subject notice and 72-hour Unit report; compensation for gross fault or wilful misconduct |
| Enforcement | Unit warning, then Council warning/suspension/revocation or fine up to JOD 500/day capped at 3% of prior-year annual revenues (Art. 21); criminal fine JOD 1,000-10,000, doubled on repeat (Art. 22) |
| Retention | Art. 6(B): processed data may not be retained after the purpose is fulfilled unless legislation provides otherwise; Art. 7 conditions on processing |

---

## 1. Register Filing and DPO Gate

```typescript
// src/compliance/jordan-registry.ts

export interface Env {
  DB: D1Database;
  BREACH_QUEUE: Queue;
}

export type JordanDPOTrigger =
  | 'primary_activity_processing'
  | 'sensitive_personal_data'
  | 'person_lacking_legal_capacity'
  | 'financial_information'
  | 'transfer_databases_outside_kingdom'
  | 'council_resolution';

export interface JordanProcessingActivity {
  activityId: string;
  controllerName: string;
  primaryActivityIsProcessing: boolean;
  processesSensitiveData: boolean;
  processesDataOfPersonsLackingLegalCapacity: boolean;
  includesFinancialInformation: boolean;
  transfersDatabasesOutsideKingdom: boolean;
  councilRequiresDPO: boolean;
  dpoName?: string;
  dpoContact?: string;
  registerRef?: string;
  registerFiledAt?: string;
  lastChangeAt?: string;
  registerUpdatedAt?: string;
}

export function jordanDPOTriggers(a: JordanProcessingActivity): JordanDPOTrigger[] {
  const triggers: JordanDPOTrigger[] = [];
  if (a.primaryActivityIsProcessing) triggers.push('primary_activity_processing');
  if (a.processesSensitiveData) triggers.push('sensitive_personal_data');
  if (a.processesDataOfPersonsLackingLegalCapacity) triggers.push('person_lacking_legal_capacity');
  if (a.includesFinancialInformation) triggers.push('financial_information');
  if (a.transfersDatabasesOutsideKingdom) triggers.push('transfer_databases_outside_kingdom');
  if (a.councilRequiresDPO) triggers.push('council_resolution');
  return triggers;
}

export function requiresJordanDPO(a: JordanProcessingActivity): boolean {
  return jordanDPOTriggers(a).length > 0;
}

export async function upsertJordanProcessingActivity(
  env: Env,
  a: JordanProcessingActivity,
): Promise<void> {
  const triggers = jordanDPOTriggers(a);

  await env.DB.prepare(
    `INSERT INTO jo_processing_register
       (activity_id, controller_name, register_ref, register_filed_at,
        dpo_required, dpo_triggers_json, dpo_name, dpo_contact,
        last_change_at, register_updated_at, updated_at)
     VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, datetime('now'))
     ON CONFLICT(activity_id) DO UPDATE SET
       controller_name = excluded.controller_name,
       register_ref = excluded.register_ref,
       register_filed_at = excluded.register_filed_at,
       dpo_required = excluded.dpo_required,
       dpo_triggers_json = excluded.dpo_triggers_json,
       dpo_name = excluded.dpo_name,
       dpo_contact = excluded.dpo_contact,
       last_change_at = excluded.last_change_at,
       register_updated_at = excluded.register_updated_at,
       updated_at = datetime('now')`,
  )
    .bind(
      a.activityId,
      a.controllerName,
      a.registerRef ?? null,
      a.registerFiledAt ?? null,
      triggers.length > 0 ? 1 : 0,
      JSON.stringify(triggers),
      a.dpoName ?? null,
      a.dpoContact ?? null,
      a.lastChangeAt ?? null,
      a.registerUpdatedAt ?? null,
    )
    .run();
}

export async function assertJordanRegistryFiled(
  env: Env,
  activityId: string,
): Promise<{ registerRef: string; dpoRequired: boolean; dpoName: string | null }> {
  const row = await env.DB.prepare(
    `SELECT register_ref, register_filed_at, dpo_required, dpo_name
     FROM jo_processing_register
     WHERE activity_id = ?`,
  )
    .bind(activityId)
    .first<{
      register_ref: string | null;
      register_filed_at: string | null;
      dpo_required: number;
      dpo_name: string | null;
    }>();

  if (!row) {
    throw new Error(`Processing activity ${activityId} is not recorded in jo_processing_register`);
  }
  if (!row.register_ref || !row.register_filed_at) {
    throw new Error(
      'Register Instructions Art. 5(B): the controller must enter the required details in the Personal Data Processing Register within 30 days of the start of actual processing',
    );
  }
  if (row.dpo_required === 1 && !row.dpo_name) {
    throw new Error(
      'Jordan PDPL Art. 11(A): a Data Protection Officer must be appointed for this processing activity',
    );
  }

  return {
    registerRef: row.register_ref,
    dpoRequired: row.dpo_required === 1,
    dpoName: row.dpo_name,
  };
}
```

```sql
CREATE TABLE IF NOT EXISTS jo_processing_register (
  activity_id        TEXT PRIMARY KEY,
  controller_name    TEXT NOT NULL,
  register_ref       TEXT,
  register_filed_at  TEXT,
  dpo_required       INTEGER NOT NULL DEFAULT 0,
  dpo_triggers_json  TEXT NOT NULL DEFAULT '[]',
  dpo_name           TEXT,
  dpo_contact        TEXT,
  last_change_at     TEXT,
  register_updated_at TEXT,
  updated_at         TEXT NOT NULL
);
```

---

## 2. Consent and Lawful Basis

```typescript
// src/compliance/jordan-consent.ts

export type JordanLawfulBasis =
  | 'prior_consent'
  | 'art6_1_public_entity_or_contractor'
  | 'art6_2_preventive_medical_or_healthcare'
  | 'art6_3_life_or_vital_interests'
  | 'art6_4_crime_prevention_discovery_prosecution'
  | 'art6_5_legislation_or_court_ruling'
  | 'art6_6_cbj_regulated_entity'
  | 'art6_7_bylaw_cases'
  | 'art6_8_scientific_or_historical_research'
  | 'art6_9_statistical_national_security_public_interest'
  | 'art6_10_publicly_available_by_subject'
  | 'reg68_6_a_contract_execution'
  | 'reg68_6_b_erasure_or_fulfilment';

export interface JordanConsentRecord {
  consentId: string;
  subjectId: string;
  lawfulBasis: JordanLawfulBasis;
  purpose: string;
  purposeDuration: string;
  explicitAndAuthenticated: boolean;
  noticeClearSimpleNonMisleading: boolean;
  noticeVersion: string;
  language: 'ar' | 'en';
  capacityBasis: 'self' | 'parent_or_guardian' | 'judge_on_unit_request';
  givenAt: string;
}

export async function recordJordanConsent(
  env: Env,
  r: JordanConsentRecord,
): Promise<void> {
  if (r.lawfulBasis === 'prior_consent') {
    // Art. 5(A): explicit and authenticated; specific as to duration and purpose;
    // clear, simple, non-misleading and easily accessible.
    if (!r.explicitAndAuthenticated) {
      throw new Error(
        'Art. 5(A)(1): prior consent must be explicit and authenticated, in writing or electronically',
      );
    }
    if (!r.purpose.trim() || !r.purposeDuration.trim()) {
      throw new Error('Art. 5(A)(2): prior consent must be specific as to purpose and duration');
    }
    if (!r.noticeClearSimpleNonMisleading) {
      throw new Error(
        'Art. 5(A)(3): consent request must be in clear, simple, non-misleading language and easy to access',
      );
    }
  }

  await env.DB.prepare(
    `INSERT INTO jo_consent_records
       (consent_id, subject_id, lawful_basis, purpose, purpose_duration,
        explicit_authenticated, notice_version, language, capacity_basis, given_at)
     VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)`,
  )
    .bind(
      r.consentId,
      r.subjectId,
      r.lawfulBasis,
      r.purpose,
      r.purposeDuration,
      r.explicitAndAuthenticated ? 1 : 0,
      r.noticeVersion,
      r.language,
      r.capacityBasis,
      r.givenAt,
    )
    .run();
}

export async function withdrawJordanConsent(
  env: Env,
  subjectId: string,
  purpose?: string,
): Promise<void> {
  // Regulation 68 of 2025 Art. 7: the controller must cease processing on
  // withdrawal; Art. 10(A)(2) also requires erasure or concealment unless
  // another legislation requires retention.
  const now = new Date().toISOString();

  if (purpose) {
    await env.DB.prepare(
      `UPDATE jo_consent_records
       SET withdrawn_at = ?
       WHERE subject_id = ? AND purpose = ? AND withdrawn_at IS NULL`,
    )
      .bind(now, subjectId, purpose)
      .run();
  } else {
    await env.DB.prepare(
      `UPDATE jo_consent_records
       SET withdrawn_at = ?
       WHERE subject_id = ? AND withdrawn_at IS NULL`,
    )
      .bind(now, subjectId)
      .run();
  }
}
```

```sql
CREATE TABLE IF NOT EXISTS jo_consent_records (
  consent_id             TEXT PRIMARY KEY,
  subject_id             TEXT NOT NULL,
  lawful_basis           TEXT NOT NULL,
  purpose                TEXT NOT NULL,
  purpose_duration       TEXT NOT NULL,
  explicit_authenticated INTEGER NOT NULL DEFAULT 0,
  notice_version         TEXT NOT NULL,
  language               TEXT NOT NULL CHECK (language IN ('ar','en')),
  capacity_basis         TEXT NOT NULL,
  given_at               TEXT NOT NULL,
  withdrawn_at           TEXT
);
```

If the nature, type or objectives of processing change, obtain a fresh consent and record a new row rather than editing the old one: Art. 5(B)(2) makes consent invalid where the processing changes without consent. There is no generic legitimate-interest or contract basis in the Law; `reg68_6_a_contract_execution` and `reg68_6_b_erasure_or_fulfilment` are the two Regulation 68 of 2025 Art. 6 exceptions.

---

## 3. Data Subject Rights and Complaints

```typescript
// src/compliance/jordan-rights.ts

export type JordanRightType =
  | 'access'
  | 'withdraw_consent'
  | 'correction'
  | 'restriction'
  | 'erasure'
  | 'objection'
  | 'portability'
  | 'breach_notice';

// Regulation 68 of 2025 Art. 3(3) and Art. 8(2).
export const JORDAN_RIGHTS_RESPONSE_WORKING_DAYS = 15;
export const JORDAN_COMPLAINT_RESPONSE_WORKING_DAYS = 10;

export function addJordanWorkingDays(startIso: string, workingDays: number): string {
  // Jordan's weekend is Friday (5) and Saturday (6); public holidays are not modelled.
  const d = new Date(startIso);
  let added = 0;
  while (added < workingDays) {
    d.setUTCDate(d.getUTCDate() + 1);
    const day = d.getUTCDay();
    if (day !== 5 && day !== 6) added += 1;
  }
  return d.toISOString();
}

export async function createJordanRightsRequest(
  env: Env,
  input: { reference: string; userId: string; rightType: JordanRightType; receivedAt: string },
): Promise<{ dueAt: string }> {
  const dueAt = addJordanWorkingDays(input.receivedAt, JORDAN_RIGHTS_RESPONSE_WORKING_DAYS);

  await env.DB.prepare(
    `INSERT INTO jo_rights_log
       (reference, user_id, right_type, received_at, due_at, status)
     VALUES (?, ?, ?, ?, ?, 'pending')`,
  )
    .bind(input.reference, input.userId, input.rightType, input.receivedAt, dueAt)
    .run();

  if (input.rightType === 'erasure') {
    await executeJordanErasure(env, input.userId);
  }

  return { dueAt };
}

export async function extendJordanRightsRequest(
  env: Env,
  reference: string,
  newDueAt: string,
  reason: string,
  dataSubjectInformedAt: string,
): Promise<void> {
  // Reg. 68 of 2025 Art. 3(3): an extension is permitted if justified and the
  // Data Subject is informed of the extension and its reasons.
  if (!reason.trim() || !dataSubjectInformedAt) {
    throw new Error(
      'Reg. 68/2025 Art. 3(3): a justified extension requires informing the Data Subject',
    );
  }

  await env.DB.prepare(
    `UPDATE jo_rights_log
     SET due_at = ?, extension_reason = ?, data_subject_informed_at = ?
     WHERE reference = ? AND status = 'pending'`,
  )
    .bind(newDueAt, reason, dataSubjectInformedAt, reference)
    .run();
}

export async function completeJordanRightsRequest(
  env: Env,
  reference: string,
): Promise<void> {
  await env.DB.prepare(
    `UPDATE jo_rights_log
     SET status = 'completed', completed_at = datetime('now')
     WHERE reference = ?`,
  )
    .bind(reference)
    .run();
}

export async function collectJordanPortableData(
  env: Env,
  userId: string,
): Promise<Record<string, unknown>> {
  // Art. 4(B)(7): transfer a copy of the data. The official English translation
  // says Processor to Processor; the Arabic text says Controller to Controller.
  // Confirm the addressee with counsel before relying on it in a dispute.
  const consents = await env.DB.prepare(
    `SELECT purpose, lawful_basis, given_at, withdrawn_at
     FROM jo_consent_records WHERE subject_id = ?`,
  )
    .bind(userId)
    .all();

  const user = await env.DB.prepare(
    `SELECT id, email, full_name, created_at, updated_at
     FROM users WHERE id = ?`,
  )
    .bind(userId)
    .first<Record<string, unknown>>();

  return { user, consents: consents.results, exportedAt: new Date().toISOString() };
}

async function executeJordanErasure(env: Env, userId: string): Promise<void> {
  // Art. 10(A): erase or hide data on the data subject's request where the
  // purpose changed, consent was withdrawn, processing was unlawful, or a
  // legal/contractual obligation requires it. Art. 10(B) excludes processing
  // under Art. 6; check Art. 6 grounds before irreversible deletion.
  await env.DB.prepare(
    `UPDATE users
     SET email = 'deleted-' || id || '@deleted.invalid',
         full_name = 'Deleted User',
         deleted_at = datetime('now')
     WHERE id = ?`,
  )
    .bind(userId)
    .run();

  await withdrawJordanConsent(env, userId);
}

export async function createJordanComplaint(
  env: Env,
  input: { complaintId: string; subjectId: string; receivedAt: string; summary: string },
): Promise<{ dueAt: string }> {
  const dueAt = addJordanWorkingDays(input.receivedAt, JORDAN_COMPLAINT_RESPONSE_WORKING_DAYS);

  await env.DB.prepare(
    `INSERT INTO jo_complaints
       (complaint_id, subject_id, received_at, due_at, summary, status)
     VALUES (?, ?, ?, ?, ?, 'open')`,
  )
    .bind(input.complaintId, input.subjectId, input.receivedAt, dueAt, input.summary)
    .run();

  return { dueAt };
}
```

```sql
CREATE TABLE IF NOT EXISTS jo_rights_log (
  reference                 TEXT PRIMARY KEY,
  user_id                   TEXT NOT NULL,
  right_type                TEXT NOT NULL,
  received_at               TEXT NOT NULL,
  due_at                    TEXT NOT NULL,
  extension_reason          TEXT,
  data_subject_informed_at  TEXT,
  status                    TEXT NOT NULL DEFAULT 'pending',
  completed_at              TEXT
);

CREATE TABLE IF NOT EXISTS jo_complaints (
  complaint_id TEXT PRIMARY KEY,
  subject_id   TEXT NOT NULL,
  received_at  TEXT NOT NULL,
  due_at       TEXT NOT NULL,
  summary      TEXT NOT NULL,
  status       TEXT NOT NULL DEFAULT 'open',
  escalated_at TEXT,
  resolved_at  TEXT
);
```

Regulation 68 of 2025 Art. 8 also requires a tracking reference, a final outcome in clear language, notice of the right to appeal to the competent authority or judiciary, and prohibits retaliation against a complainant. If no response is given within 10 working days, the complainant may escalate to the competent authority (the Unit) without prejudice to judicial remedies.

---

## 4. Cross-Border and Recipient Transfer Controls

```typescript
// src/compliance/jordan-transfers.ts

export type JordanTransferBasis =
  | 'art15_adequate_protection'
  | 'art15_a_1_judicial_cooperation'
  | 'art15_a_2_crime_cooperation'
  | 'art15_a_3_medical_treatment'
  | 'art15_a_4_epidemic_public_health'
  | 'art15_a_5_consent_after_insufficient_protection_notice'
  | 'art15_a_6_banking_or_fund_transfer';

export interface JordanTransferCheck {
  transferId: string;
  subjectId: string;
  recipientName: string;
  destinationCountry: string;
  basis: JordanTransferBasis;
  verificationRef: string;                  // Art. 15(B): recipient protection verification
  art14ConsentRef?: string;                 // Art. 14(A): consent and recorded conditions
  recipientIsPublicEntity?: boolean;        // Art. 14(C) exception
  insufficientProtectionNoticeRef?: string; // Art. 15(A)(5)
  transferredAt: string;
}

export async function assertJordanTransferOk(
  env: Env,
  check: JordanTransferCheck,
): Promise<{ listVersion: string | null }> {
  if (!check.verificationRef) {
    throw new Error(
      'Art. 15(B): the controller must verify the recipient protection level before transferring data outside Jordan',
    );
  }

  if (!check.recipientIsPublicEntity && !check.art14ConsentRef) {
    throw new Error(
      'Art. 14(A): transfer or exchange with a recipient requires Data Subject consent and the Art. 14 conditions',
    );
  }

  if (
    check.basis === 'art15_a_5_consent_after_insufficient_protection_notice' &&
    !check.insufficientProtectionNoticeRef
  ) {
    throw new Error(
      'Art. 15(A)(5): record evidence that the Data Subject was informed that no sufficient level of protection exists',
    );
  }

  let listVersion: string | null = null;

  if (check.basis === 'art15_adequate_protection') {
    // The Council issues and regularly updates the list under Art. 17(H).
    // Do not hardcode countries: seed jo_adequacy_list from the published list
    // with its version, source URL and publication date.
    const entry = await env.DB.prepare(
      `SELECT list_version FROM jo_adequacy_list
       WHERE country_or_body = ?
         AND active = 1
       ORDER BY published_at DESC
       LIMIT 1`,
    )
      .bind(check.destinationCountry)
      .first<{ list_version: string }>();

    if (!entry) {
      throw new Error(
        `Art. 15(A)/17(H): no recorded Council adequate-country or body list entry for ${check.destinationCountry}; verify the current published list and record its version and source URL`,
      );
    }
    listVersion = entry.list_version;
  }

  return { listVersion };
}

export async function logJordanTransfer(
  env: Env,
  check: JordanTransferCheck,
): Promise<void> {
  const { listVersion } = await assertJordanTransferOk(env, check);

  await env.DB.prepare(
    `INSERT INTO jo_transfer_log
       (transfer_id, subject_id, recipient_name, destination_country, basis,
        verification_ref, art14_consent_ref, recipient_is_public_entity,
        insufficient_protection_notice_ref, adequacy_list_version, transferred_at)
     VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)`,
  )
    .bind(
      check.transferId,
      check.subjectId,
      check.recipientName,
      check.destinationCountry,
      check.basis,
      check.verificationRef,
      check.art14ConsentRef ?? null,
      check.recipientIsPublicEntity ? 1 : 0,
      check.insufficientProtectionNoticeRef ?? null,
      listVersion,
      check.transferredAt,
    )
    .run();
}
```

```sql
CREATE TABLE IF NOT EXISTS jo_adequacy_list (
  entry_id      INTEGER PRIMARY KEY AUTOINCREMENT,
  country_or_body TEXT NOT NULL,
  list_version  TEXT NOT NULL,
  source_url    TEXT NOT NULL,
  published_at  TEXT NOT NULL,
  active        INTEGER NOT NULL DEFAULT 1
);

CREATE TABLE IF NOT EXISTS jo_transfer_log (
  transfer_id                          TEXT PRIMARY KEY,
  subject_id                           TEXT NOT NULL,
  recipient_name                       TEXT NOT NULL,
  destination_country                  TEXT NOT NULL,
  basis                                TEXT NOT NULL,
  verification_ref                     TEXT NOT NULL,
  art14_consent_ref                    TEXT,
  recipient_is_public_entity           INTEGER NOT NULL DEFAULT 0,
  insufficient_protection_notice_ref   TEXT,
  adequacy_list_version                TEXT,
  transferred_at                       TEXT NOT NULL
);
```

`jo_adequacy_list` is intentionally empty until the Council's published list under Art. 17(H) is verified and loaded with its version, source URL and publication date. A transfer to a destination with protection lower than the Law may rely only on one of the six Art. 15(A) cases; the Art. 6 list (research, statistics, public data and so on) is not a transfer exception.

---

## 5. Breach Notification (24 Hours / 72 Hours)

```typescript
// src/compliance/jordan-breach.ts

export interface JordanBreachReport {
  breachId: string;
  discoveredAt: string;
  likelySevereHarm: boolean; // Art. 20(A) trigger
  sourceAndMechanism: string;
  affectedSubjects: string[];
  measuresToAvoidConsequences: string;
  otherInfo?: string;
}

export async function recordJordanBreach(
  env: Env,
  report: JordanBreachReport,
): Promise<{ subjectsDueAt: string | null; unitDueAt: string | null }> {
  const discoveredMs = new Date(report.discoveredAt).getTime();

  // Art. 20(A): only a breach likely to lead to severe harm triggers the 24-hour
  // data-subject notice and 72-hour Unit report.
  const subjectsDueAt = report.likelySevereHarm
    ? new Date(discoveredMs + 24 * 60 * 60 * 1000).toISOString()
    : null;
  const unitDueAt = report.likelySevereHarm
    ? new Date(discoveredMs + 72 * 60 * 60 * 1000).toISOString()
    : null;

  await env.DB.prepare(
    `INSERT INTO jo_breach_log
       (breach_id, discovered_at, likely_severe_harm, subjects_notice_due_at,
        unit_report_due_at, source_and_mechanism, affected_subjects_json,
        measures, other_info, created_at)
     VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, datetime('now'))`,
  )
    .bind(
      report.breachId,
      report.discoveredAt,
      report.likelySevereHarm ? 1 : 0,
      subjectsDueAt,
      unitDueAt,
      report.sourceAndMechanism,
      JSON.stringify(report.affectedSubjects),
      report.measuresToAvoidConsequences,
      report.otherInfo ?? null,
    )
    .run();

  if (report.likelySevereHarm) {
    await env.BREACH_QUEUE.send({
      ref: report.breachId,
      jurisdiction: 'JO',
      discoveredAt: report.discoveredAt,
      subjectsDueAt,
      unitDueAt,
      recipientUnit:
        'Ministry of Digital Economy and Entrepreneurship - Personal Data Protection Unit',
      submissionNote:
        'Submit through the Unit channel published on modee.gov.jo and record the acknowledgement reference; no Unit API or email address is assumed.',
    });
  }

  return { subjectsDueAt, unitDueAt };
}

export async function markJordanSubjectsNotified(
  env: Env,
  breachId: string,
): Promise<void> {
  await env.DB.prepare(
    `UPDATE jo_breach_log
     SET subjects_notified_at = datetime('now')
     WHERE breach_id = ?`,
  )
    .bind(breachId)
    .run();
}

export async function markJordanUnitReported(
  env: Env,
  breachId: string,
  unitSubmissionRef: string,
): Promise<void> {
  await env.DB.prepare(
    `UPDATE jo_breach_log
     SET unit_reported_at = datetime('now'), unit_submission_ref = ?
     WHERE breach_id = ?`,
  )
    .bind(unitSubmissionRef, breachId)
    .run();
}
```

```sql
CREATE TABLE IF NOT EXISTS jo_breach_log (
  breach_id             TEXT PRIMARY KEY,
  discovered_at         TEXT NOT NULL,
  likely_severe_harm    INTEGER NOT NULL DEFAULT 0,
  subjects_notice_due_at TEXT,
  unit_report_due_at    TEXT,
  source_and_mechanism  TEXT NOT NULL,
  affected_subjects_json TEXT NOT NULL,
  measures              TEXT NOT NULL,
  other_info            TEXT,
  subjects_notified_at  TEXT,
  unit_reported_at      TEXT,
  unit_submission_ref   TEXT,
  created_at            TEXT NOT NULL
);
```

---

## Anti-patterns

- **Referring to a "PDPC" or emailing `pdpc.gov.jo`** — the regulator is the Personal Data Protection Council with the Unit inside the Ministry of Digital Economy and Entrepreneurship; no `pdpc.gov.jo` mailbox or API was verified.
- **Treating Art. 6 as a GDPR lawful-basis list** — there is no generic contract or legitimate-interest basis in the Law; Art. 6(A) lists ten specific cases, and Regulation 68 of 2025 Art. 6 adds contract execution and erasure/fulfilment.
- **Claiming every controller needs a licence or "PDPC registration"** — licences and permits are only those set by the Council and bylaws, with the Art. 24(A)(2) exemption; the general duty is to enter the Personal Data Processing Register within 30 days of starting actual processing.
- **Hardcoding an adequacy list or a "PDPC-approved transfer/SCC" route** — Art. 15(A) prohibits transfers to lower-protection destinations except its six cases; the Council publishes the Art. 17(H) list and the controller must verify protection under Art. 15(B).
- **Describing breach notice as "without undue delay"** — Art. 20 fixes 24 hours for affected data subjects and 72 hours for the Unit where severe harm is likely.
- **Applying a 30-day deadline to every right** — Regulation 68 of 2025 Art. 3 sets 15 working days with a justified, notified extension; Art. 8 sets 10 working days for complaints.
- **Limiting the DPO duty to "large-scale" processing** — Art. 11(A) lists six triggers, including financial information, persons lacking legal capacity and transfers of databases outside Jordan.
- **Assuming GDPR Article 3(2) extra-territorial scope** — the Law has no such clause; the Ministry FAQ says it applies to citizens and residents within Jordan.

---

## Gotchas

- **Entry into force and adjustment**: the Law has been in force since 17 March 2024; the Art. 23 one-year adjustment ended 17 March 2025. There is no need to treat it as a 2026 draft or a September 2023 commencement.
- **Working days and weekends**: Jordan's weekend is Friday and Saturday; `addJordanWorkingDays` skips those days only and does not model public holidays. Extensions need a reason and data-subject notice (Regulation 68 of 2025 Art. 3(3)).
- **Portability wording differs between languages**: Art. 4(B)(7) says Processor to Processor in the official English translation and Controller to Controller in the Arabic text; review the Arabic text and record the chosen interpretation.
- **Only six Art. 15(A) exceptions**: the banking-transactions item is numbered 6 in the Arabic text; the research, statistical, national-security/public-interest and public-data items in Art. 6 are not transfer exceptions.
- **Art. 14 and Art. 15 are cumulative**: Art. 14 governs transfer or exchange with any recipient (consent, conditions, records, public-entity exception, recipient duties); Art. 15 adds the outbound protection test and verification.
- **Register timing and documents**: enter details within 30 days of actual processing, update within 15 days of a change, supply documents within 14 days and additional information within 5 working days (Register Instructions Arts. 5-6). This registry entry is not a processing licence.
- **Unit complaint timeline**: under Bylaw No. 95 of 2025 Art. 5(3) the complainant or reporter is notified of the Unit's decision within 30 days from the date of its issuance; the controller's own complaint response period is 10 working days under Regulation 68 of 2025 Art. 8(2).
- **No verified public API or email**: submit breach reports and registry filings through the Unit's published channels and store the acknowledgement reference; the queue payload in this card carries no invented email address.
- **Cloudflare location**: D1 and Workers storage are not confined to Jordan by default; storing or accessing data outside the Kingdom engages Art. 15 (with the Art. 6(6) Central Bank exception for entities it regulates).
- **DPO sourcing**: the Ministry FAQ states the DPO may be an internal staff member or an external independent appointee; record the name and contact in the register.

---

## Verification

```bash
# 1. Processing activities with no Personal Data Processing Register entry or missing DPO
wrangler d1 execute example-db --command \
  "SELECT activity_id, controller_name,
          (register_ref IS NULL OR register_filed_at IS NULL) AS register_missing,
          (dpo_required = 1 AND dpo_name IS NULL) AS dpo_missing
   FROM jo_processing_register
   WHERE register_ref IS NULL OR register_filed_at IS NULL
      OR (dpo_required = 1 AND dpo_name IS NULL)"

# 2. Register changes not updated within 15 days (Register Instructions Art. 6)
wrangler d1 execute example-db --command \
  "SELECT activity_id, last_change_at, register_updated_at
   FROM jo_processing_register
   WHERE last_change_at IS NOT NULL
     AND (register_updated_at IS NULL
          OR julianday(register_updated_at) - julianday(last_change_at) > 15)"

# 3. Overdue rights requests (15 working days) and complaints (10 working days)
wrangler d1 execute example-db --command \
  "SELECT reference, right_type, received_at, due_at
   FROM jo_rights_log
   WHERE status = 'pending' AND due_at < datetime('now')"

wrangler d1 execute example-db --command \
  "SELECT complaint_id, received_at, due_at
   FROM jo_complaints
   WHERE status = 'open' AND due_at < datetime('now')"

# 4. Severe-harm breaches missing the 24-hour subject notice or 72-hour Unit report
wrangler d1 execute example-db --command \
  "SELECT breach_id,
          (subjects_notified_at IS NULL AND subjects_notice_due_at < datetime('now')) AS subjects_overdue,
          (unit_reported_at IS NULL AND unit_report_due_at < datetime('now')) AS unit_overdue
   FROM jo_breach_log
   WHERE likely_severe_harm = 1
     AND (subjects_notified_at IS NULL OR unit_reported_at IS NULL)"

# 5. Transfers missing recipient verification or Art. 14 consent
wrangler d1 execute example-db --command \
  "SELECT transfer_id, destination_country, basis
   FROM jo_transfer_log
   WHERE verification_ref IS NULL
      OR (recipient_is_public_entity = 0 AND art14_consent_ref IS NULL)"

# 6. Smoke-test consent recording and rights request
curl -X POST https://app.example.com/consent/jo \
  -H "Content-Type: application/json" \
  -d '{"consentId":"jo-consent-1","userId":"jo-test-1","purpose":"health_profile","lawfulBasis":"prior_consent","purposeDuration":"12 months","explicitAndAuthenticated":true,"noticeClearSimpleNonMisleading":true,"noticeVersion":"1.0","capacityBasis":"self","language":"ar"}'

curl -X POST https://app.example.com/rights/jo \
  -H "Content-Type: application/json" \
  -d '{"reference":"JO-REQ-1","userId":"jo-test-1","rightType":"access","receivedAt":"2026-12-25T00:00:00Z"}'
```

---

## Related

- [GDPR Data Subject Rights API](gdpr-data-subject-rights-api.md)
- [Saudi Arabia PDPL Workers D1](saudi-arabia-pdpl-workers-d1.md)
- [UAE PDPL Personal Data Workers](uae-pdpl-personal-data-workers.md)
- [Cross-Border Data Transfer Mechanisms](cross-border-data-transfer-mechanisms.md)
- [GDPR Breach Notification 72h](gdpr-breach-notification-72h.md)

---

## Sources

- Jordan Personal Data Protection Law No. 24 of 2023 (official English translation, Ministry of Digital Economy and Entrepreneurship): https://www.modee.gov.jo/EBV4.0/Root_Storage/EN/1/PDP_Law_-_English_Version-_officail_translation.pdf
- Jordan Personal Data Protection Law No. 24 of 2023 (Official Gazette stamped translation): https://modee.gov.jo/ebv4.0/root_storage/en/eb_list_page/official_translation_of_the_personal_data_protection_law_no.24_of_2023_-_stamped-2.pdf
- Ministry of Digital Economy and Entrepreneurship — The law, regulations and instructions: https://www.modee.gov.jo/EN/List/The_law_regulations_and_instructions
- Ministry of Digital Economy and Entrepreneurship — Personal Data Protection FAQs: https://www.modee.gov.jo/EN/Pages/FAQs
- Regulation No. 68 of 2025 — Regulation for the Organization of Data Subject Rights: https://modee.gov.jo/ebv4.0/root_storage/en/eb_list_page/%D9%86%D8%B8%D8%A7%D9%85_%D8%AA%D9%86%D8%B8%D9%8A%D9%85_%D8%AD%D9%82%D9%88%D9%82_%D8%A7%D9%84%D8%B4%D8%AE%D8%B5_%D8%A7%D9%84%D9%85%D8%B9%D9%86%D9%8A_2025-en.pdf
- The Register of Data Protection Officers, Processors, and Controllers Instructions (issued under Article 18(D)): https://www.modee.gov.jo/ebv4.0/root_storage/en/eb_list_page/the_register_of_dpos_processors_and_controllers_instructions_-_en.pdf
- Bylaw No. 95 of 2025 — Bylaw for Organizing the Mechanisms and Procedures of the Personal Data Protection Unit Operation: https://www.modee.gov.jo/ebv4.0/root_storage/en/eb_list_page/%D9%86%D8%B8%D8%A7%D9%85_%D8%A2%D9%84%D9%8A%D8%A7%D8%AA_%D9%88%D8%A5%D8%AC%D8%B1%D8%A7%D8%A1%D8%A7%D8%AA_%D8%B9%D9%85%D9%84_%D8%A7%D9%84%D9%88%D8%AD%D8%AF%D8%A9-english.pdf
- Ministry of Digital Economy and Entrepreneurship — Status of PDP legislation around the world (PDPL No. 24 of 2023): https://www.modee.gov.jo/EBV4.0/Root_Storage/EN/PDPD-En-v1.pdf
- Cloudflare Workers: https://developers.cloudflare.com/workers/
- Cloudflare D1: https://developers.cloudflare.com/d1/
- Cloudflare Queues: https://developers.cloudflare.com/queues/
