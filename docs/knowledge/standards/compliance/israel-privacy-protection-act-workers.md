# Israel Privacy Protection Law (5741-1981) Compliance on Cloudflare Workers / D1

- **Date**: 2026-08-23
- **Author**: example.com
- **Status**: production

## Status correction

Corrected on 2026-12-25 against the Privacy Protection Law, 5741-1981 (unofficial English translation updated after Amendment 13), the Privacy Protection Regulations (Data Security) 5777-2017, the Privacy Protection (Transfer of Data to Databases Abroad) Regulations 5761-2001, and the Privacy Protection Authority (PPA) pages at gov.il.

Earlier revisions called the law the "Privacy Protection Act (PPA) 5741-1981", placed it under an "Israel Law, Information, and Technology Authority (ILITA)", and cited "Amendment 14 reforms (2024)" introducing a 72-hour breach notification to ILITA for medium/high databases and data-breach civil liability. They said databases holding more than 10,000 records, sensitive data or direct-marketing data must be registered; that security level is "high" when sensitive data appears in a large database and "medium" when sensitive or large; that access requests are answered within 30 days under Art. 13 PPA; that direct marketing requires GDPR-level affirmative consent; that outbound transfers from Israel require consent or a contractual guarantee under PPA Art. 23; and that fines reach ILS 3,200,000. Corrected positions:

- **Regulator and statute**: the supervisory authority is the **Privacy Protection Authority (PPA)** within the Ministry of Justice, headed by the Head of the Authority under s.17I1. The statute is the **Privacy Protection Law, 5741-1981**; the current unofficial English translation is marked "Updated After Amendment 13". No "ILITA", "Amendment 14" 72-hour breach rule or data-breach civil liability amendment appears in the text checked.
- **Registration and notification (s.8A)**: a database must be registered if (a)(1)(a) its main purpose is collecting personal data to provide to another as a business practice or for consideration, including direct mailing, and it contains data about more than 10,000 individuals, or (a)(1)(b) the controller is a public body (unless the database includes only the public body's employees). Processing a registrable database that is not registered is prohibited (a)(2), subject to deemed registration after the Art. 10(a)(1) 60-day period if no refusal or suspension is notified; the Head may exempt a database (a)(3); s.8A(c) excludes databases containing only public data. For a database not subject to registration that holds special-sensitivity data about more than 100,000 individuals, the controller must notify the Authority within **30 days** and notify changes or cessation within 30 days (b)(1)-(2).
- **Security levels (Data Security Regulations 5777-2017, reg. 1 and First/Second Schedules)**: databases are individual-managed, basic, medium or high. Medium means a First Schedule database: (1) main purpose collecting data to transfer to a third party as regular professional activity, including direct mailing; (2) public-body controller; or (3) data of the listed kinds (intimate life; medical or mental condition; genetic; political opinions or religious beliefs; criminal records; telecom data; biometric; assets, debts and financial situation; consumption habits), subject to the First Schedule item 2 exceptions (limited categories for employee/supplier business management, or no more than ten authorised users, fall to basic). High means a Second Schedule database: a First Schedule item 1(1) or 1(3) database (including a public-body database that fulfils those items) with 100,000 or more persons or more than 100 authorised users. The old `hasSensitive && isLarge` / `hasSensitive || isLarge` rule is withdrawn.
- **DPO and DSO (ss.17B, 17B1)**: a data protection officer is required where the controller or processor is a public body or processor of a public-body database (except a security body); the controller's main purpose is data brokering or direct mailing about more than 10,000 individuals; core activities involve regular and systematic monitoring at significant scale (including telecom providers and online search services); or the main activity involves processing special-sensitivity data at significant scale (including banks, insurers, general hospitals and HMOs). A data security officer is required for a controller or processor of five databases subject to the registration or notification obligation, a public body, or a bank, insurer or credit-rating company. The role, reporting line and conflict rules are in ss.17B2-17B3; "large-scale only" is not the statutory test.
- **Breach reporting (Data Security Regulations reg. 11)**: the controller must document every security incident (11(a)); medium-level databases hold an incident discussion at least annually and high-level databases at least quarterly (11(c)). For a **severe security incident** (reg. 1 definition: high-level database — any unauthorised use, use in excess of authority or damage to integrity; medium-level database — the same for a substantial part of the database), the controller must **immediately notify the Registrar and report the measures it took** (11(d)(1)). The Registrar may order the controller to notify data subjects who may suffer damage, after consulting the head of the National Cyber Defense Authority (11(d)(2)). Regulation 11 sets no 72-hour deadline; the old 72-hour "ILITA" rule and `ilita_deadline` column are withdrawn.
- **Rights (ss.13-15A)**: access under s.13 (the controller must enable access in Hebrew, Arabic or English; s.13(c) health-data exception; s.13(e) exclusions); s.13(d) leaves the mode, conditions and payment to regulations. Under the Privacy Protection Regulations (Conditions for Inspection and Appeal Procedures) 5741-1981 the access period is 30 days, refusal notice 21 days, and a court application under s.15 within 30 days. Rectification or deletion of data that is not correct, complete, clear or up to date is under s.14, with recipient notification and refusal notice periods set by regulations. Section 13A covers data held by a processor. Exemplary damages of up to NIS 10,000 are available under s.15A for specified violations; s.16 sets five years' imprisonment for breach of confidentiality; s.17 places security responsibility on both controller and processor. There is no general "right to be forgotten" in the Law.
- **Direct mailing (ss.17D-17F)**: a database used for direct mailing must be registered with mailing as one of its registered purposes (17D); the controller must keep a record of each collection's source, receipt date and recipients (17E); every contact must state that it is direct mailing, the database registration number, the recipient's right to be removed and the contact address, and the controller's identity and data sources (17F(a)). Written demands for deletion or to stop delivery to a person, type of persons or specific persons must be honoured and confirmed in writing (17F(b)-(d)); if no written notice is given within 30 days, the person may apply to the Magistrates' Court (17F(e)); the rights extend to named relatives of a deceased person (17F(f)). "Amendment 14 aligns direct marketing with GDPR consent" is withdrawn. The Law's s.3 definition of consent is "informed consent, explicit or implied".
- **Transfers abroad (Regulations 5761-2001, not PPA Art. 23)**: reg. 1 prohibits transferring data abroad unless the destination country's law ensures a level of protection no lower than Israeli law (applying five principles: lawful and fair collection; purpose limitation; accuracy and currency; data-subject inspection right; adequate security). Regulation 2 lists eight alternatives: data-subject consent; consent unobtainable and transfer vital to health or physical wellbeing; transfer to a controlled corporation with a privacy guarantee; recipient bound by a written agreement to Israeli database conditions; publicly available data; public safety or security; required by Israeli law; or a country that is a Convention 108 party, receives EU member-state data on the same terms, or is the subject of a Registrar announcement. Regulation 3 requires a written guarantee from the recipient of adequate measures and no onward transfer; reg. 4 excludes transfers under the Legal Assistance between Countries Law. EU adequacy for EU-to-Israel transfers does not displace the outbound Regulations.
- **Sanctions (s.23KF)**: there is no general "ILS 3,200,000" fine. Section 23KF sets specific monetary sanctions: for example NIS 150,000, doubled where the database contains data about 1,000,000 or more individuals, for processing an unregistered registrable database; NIS 15,000 for access refusal, rectification failures or non-compliance with a direct-mailing deletion or do-not-deliver demand; per-person amounts of NIS 50/100 (minimum NIS 30,000) for s.11 notice and direct-mailing contact violations; NIS 2/4 per person (minimum NIS 20,000/40,000) including failure to appoint a DSO or a DPO required under s.17B1(a)(1)-(2); NIS 4/8 per person (minimum NIS 200,000) including unlawful-purpose or unauthorised processing; and NIS 300,000 for obstructing an inspector. Continuous violations increase by 1% per day and repeated violations within two years are doubled (s.23L). Amounts are indexed annually from 2026 (s.23LB). Fifth Schedule s.7 reduces a sanction that exceeds 5% of the violator's turnover to 5% of turnover on request; it is a reduction rule, not a statutory cap.

## Symptom / Use-case

Example processes personal data of Israeli residents in D1 and R2. The Privacy Protection Law, 5741-1981 (as updated after Amendment 13), the Data Security Regulations 5777-2017 and the Transfer of Data Abroad Regulations 5761-2001 require the company to classify each database, register or notify the PPA where s.8A applies, appoint a data protection officer and data security officer where ss.17B/17B1 apply, answer access and rectification requests, honour written direct-mailing demands, report severe security incidents immediately to the Registrar, and keep transfer evidence for outbound data flows. This card maps those duties onto Workers and D1.

## Context

| Topic | Requirement |
|---|---|
| Regulator | Privacy Protection Authority (PPA), Ministry of Justice; Head of the Authority (s.17I1); database register managed under s.12 |
| Statute | Privacy Protection Law, 5741-1981 (updated after Amendment 13) |
| Planning and notice | s.8(b): processing only for the lawfully established purpose of the database; s.11 notice to accompany requests for personal data |
| Registration | s.8A(a): data-broker/direct-mailing database with data about >10,000 individuals, or public-body database (not employee-only); s.8A(a)(2) no processing unregistered; s.8A(b) notification for non-registrable database with special-sensitivity data about >100,000 individuals within 30 days |
| Security level | Data Security Regulations reg. 1 and First/Second Schedules: individual-managed, basic, medium, high; reg. 21 lists which regulations apply to each level |
| DPO / DSO | DPO under s.17B1(a)(1)-(4); DSO under s.17B(a)(1)-(3); PPA can impose monetary sanctions for failure to appoint (s.23KF(d)) |
| Rights | Access s.13 (Hebrew, Arabic or English; 30-day period under the Inspection Regulations); rectification/deletion s.14; court s.15; exemplary damages up to NIS 10,000 s.15A |
| Direct mailing | Registration with mailing purpose (17D), source record (17E), contact notices and written demands (17F) |
| Breach | Reg. 11(a) document incidents; 11(c) annual/quarterly review; 11(d)(1) immediately notify Registrar of a severe incident and report measures; 11(d)(2) Registrar may order subject notice after consulting the National Cyber Defense Authority |
| Transfers abroad | Regulations 5761-2001 reg. 1 (destination law no lower than Israeli law), reg. 2 alternatives, reg. 3 recipient written guarantee, reg. 4 legal-assistance exclusion |
| Enforcement | Monetary sanctions s.23KF, continuous/repeated increases s.23L, indexation s.23LB from 2026, Fifth Schedule reductions; criminal confidentiality offence s.16 (five years) |

## 1. Security Level and Registration or Notification Duty

The Data Security Regulations classify databases from the First and Second Schedules rather than a generic sensitivity-plus-size test.

```typescript
// src/compliance/israel-database-classification.ts

export type SecurityLevel = 'basic' | 'medium' | 'high' | 'individual_managed';

export type FirstScheduleCategory =
  | 'intimate_life'        // First Schedule item 1(3)(a)
  | 'medical_mental'       // (b)
  | 'genetic'              // (c)
  | 'political_religious'  // (d)
  | 'criminal_records'     // (e)
  | 'telecom_data'         // (f)
  | 'biometric'            // (g)
  | 'assets_financial'     // (h)
  | 'consumption_habits';  // (i)

export interface IsraelDatabaseMeta {
  databaseName: string;
  controllerName: string;
  controllerIsPublicBody: boolean;
  publicBodyDatabaseEmployeeOnly: boolean;
  isProcessorOfPublicBodyDatabase: boolean;
  isSecurityBody: boolean;
  mainPurposeIsDataBrokeringOrDirectMailing: boolean;
  recordCount: number;
  authorizedUserCount: number;
  specialSensitivityRecordCount: number;
  firstScheduleCategories: FirstScheduleCategory[];
  /**
   * First Schedule item 2(1): data limited to medical/mental, criminal-record,
   * telecom, facial-photo-only or employee/supplier financial data used solely
   * for business management, with none of the item 1(3) categories excluded
   * by item 2(1) (intimate life, genetic, political/religious, non-facial
   * biometric, consumption habits) present.
   */
  onlyReducedFirstScheduleData: boolean;
  publicDataOnly: boolean;
  managedByIndividualWithUpToTwoOtherUsers: boolean;
  professionalConfidentialityDuty: boolean;
  coreActivitiesRegularSystematicMonitoringAtSignificantScale: boolean;
  mainActivitySpecialSensitivityAtSignificantScale: boolean;
  registrableOrNotifiableDatabaseCount: number;
  isBankInsurerOrCreditRatingCompany: boolean;
}

export function isIndividualManagedDatabase(meta: IsraelDatabaseMeta): boolean {
  // Definition in reg. 1 excludes data brokering/direct mailing, 10,000+ persons
  // and databases subject to a professional duty of confidentiality.
  return (
    meta.managedByIndividualWithUpToTwoOtherUsers &&
    !meta.mainPurposeIsDataBrokeringOrDirectMailing &&
    meta.recordCount < 10_000 &&
    !meta.professionalConfidentialityDuty
  );
}

function isFirstScheduleItem1_1Or1_3(meta: IsraelDatabaseMeta): boolean {
  return meta.mainPurposeIsDataBrokeringOrDirectMailing || meta.firstScheduleCategories.length > 0;
}

function hasMediumFirstScheduleData(meta: IsraelDatabaseMeta): boolean {
  if (meta.firstScheduleCategories.length === 0) return false;
  if (meta.onlyReducedFirstScheduleData) return false; // First Schedule item 2(1)
  if (meta.authorizedUserCount <= 10) return false;    // First Schedule item 2(2)
  return true;
}

export function classifySecurityLevel(meta: IsraelDatabaseMeta): SecurityLevel {
  if (isIndividualManagedDatabase(meta)) return 'individual_managed';

  const firstScheduleItem1_1or1_3 = isFirstScheduleItem1_1Or1_3(meta);

  // Second Schedule: First Schedule item 1(1) or 1(3) database (including a
  // public-body database satisfying those items) with 100,000+ persons or
  // more than 100 authorised users.
  if (
    firstScheduleItem1_1or1_3 &&
    (meta.recordCount >= 100_000 || meta.authorizedUserCount > 100)
  ) {
    return 'high';
  }

  // First Schedule: item 1(1) data brokering/direct mailing, item 1(2)
  // public-body controller, or item 1(3) listed data (subject to item 2).
  if (
    meta.mainPurposeIsDataBrokeringOrDirectMailing ||
    meta.controllerIsPublicBody ||
    hasMediumFirstScheduleData(meta)
  ) {
    return 'medium';
  }

  return 'basic';
}

export interface RegistrationDuty {
  registrationRequired: boolean;
  notificationRequired: boolean;
  reason: string;
}

export function registrationDuty(meta: IsraelDatabaseMeta): RegistrationDuty {
  if (meta.publicDataOnly) {
    return {
      registrationRequired: false,
      notificationRequired: false,
      reason: 's.8A(c): database contains only public data',
    };
  }

  const brokerOver10k =
    meta.mainPurposeIsDataBrokeringOrDirectMailing && meta.recordCount > 10_000;
  const publicBodyRegistrable =
    meta.controllerIsPublicBody && !meta.publicBodyDatabaseEmployeeOnly;

  if (brokerOver10k || publicBodyRegistrable) {
    return {
      registrationRequired: true,
      notificationRequired: false,
      reason: brokerOver10k
        ? 's.8A(a)(1)(a): data brokering/direct mailing about more than 10,000 individuals'
        : 's.8A(a)(1)(b): public-body database (not employee-only)',
    };
  }

  if (meta.specialSensitivityRecordCount > 100_000) {
    return {
      registrationRequired: false,
      notificationRequired: true,
      reason: 's.8A(b)(1): special-sensitivity data about more than 100,000 individuals',
    };
  }

  return { registrationRequired: false, notificationRequired: false, reason: 'no s.8A duty' };
}
```

```sql
CREATE TABLE IF NOT EXISTS israel_databases (
  database_name                  TEXT PRIMARY KEY,
  controller_name                TEXT NOT NULL,
  security_level                 TEXT NOT NULL CHECK (security_level IN ('basic','medium','high','individual_managed')),
  registration_required          INTEGER NOT NULL DEFAULT 0,
  notification_required          INTEGER NOT NULL DEFAULT 0,
  registration_number            TEXT,
  application_submitted_at       TEXT,
  registration_refused           INTEGER NOT NULL DEFAULT 0,
  notification_ref               TEXT,
  definitions_document_ref       TEXT,
  dpo_required                   INTEGER NOT NULL DEFAULT 0,
  dpo_name                       TEXT,
  dso_required                   INTEGER NOT NULL DEFAULT 0,
  dso_name                       TEXT,
  record_count                   INTEGER NOT NULL DEFAULT 0,
  updated_at                     TEXT NOT NULL
);
```

```typescript
export interface IsraelDatabaseRecord extends IsraelDatabaseMeta {
  registrationNumber?: string;
  applicationSubmittedAt?: string;
  registrationRefused?: boolean;
  notificationRef?: string;
  definitionsDocumentRef?: string;
  dpoName?: string;
  dsoName?: string;
}

export async function upsertIsraelDatabase(
  db: D1Database,
  meta: IsraelDatabaseRecord,
): Promise<{ securityLevel: SecurityLevel; registrationRequired: boolean; notificationRequired: boolean }> {
  const securityLevel = classifySecurityLevel(meta);
  const duty = registrationDuty(meta);
  const dpoRequired = requiresDataProtectionOfficer(meta);
  const dsoRequired = requiresDataSecurityOfficer(meta);

  await db
    .prepare(
      `INSERT INTO israel_databases
         (database_name, controller_name, security_level,
          registration_required, notification_required,
          registration_number, application_submitted_at, registration_refused,
          notification_ref, definitions_document_ref,
          dpo_required, dpo_name, dso_required, dso_name,
          record_count, updated_at)
       VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, datetime('now'))
       ON CONFLICT(database_name) DO UPDATE SET
         controller_name = excluded.controller_name,
         security_level = excluded.security_level,
         registration_required = excluded.registration_required,
         notification_required = excluded.notification_required,
         registration_number = excluded.registration_number,
         application_submitted_at = excluded.application_submitted_at,
         registration_refused = excluded.registration_refused,
         notification_ref = excluded.notification_ref,
         definitions_document_ref = excluded.definitions_document_ref,
         dpo_required = excluded.dpo_required,
         dpo_name = excluded.dpo_name,
         dso_required = excluded.dso_required,
         dso_name = excluded.dso_name,
         record_count = excluded.record_count,
         updated_at = datetime('now')`,
    )
    .bind(
      meta.databaseName,
      meta.controllerName,
      securityLevel,
      duty.registrationRequired ? 1 : 0,
      duty.notificationRequired ? 1 : 0,
      meta.registrationNumber ?? null,
      meta.applicationSubmittedAt ?? null,
      meta.registrationRefused ? 1 : 0,
      meta.notificationRef ?? null,
      meta.definitionsDocumentRef ?? null,
      dpoRequired ? 1 : 0,
      meta.dpoName ?? null,
      dsoRequired ? 1 : 0,
      meta.dsoName ?? null,
      meta.recordCount,
    )
    .run();

  return {
    securityLevel,
    registrationRequired: duty.registrationRequired,
    notificationRequired: duty.notificationRequired,
  };
}

export async function assertDatabaseMayProcess(db: D1Database, databaseName: string): Promise<void> {
  const row = await db
    .prepare(
      `SELECT registration_required, registration_number, application_submitted_at,
              registration_refused, notification_required, notification_ref
       FROM israel_databases WHERE database_name = ?`,
    )
    .bind(databaseName)
    .first<{
      registration_required: number;
      registration_number: string | null;
      application_submitted_at: string | null;
      registration_refused: number;
      notification_required: number;
      notification_ref: string | null;
    }>();

  if (!row) throw new Error(`Database ${databaseName} is not recorded in israel_databases`);

  if (row.registration_required === 1 && !row.registration_number) {
    // s.8A(a)(2): an application is deemed registered once the Art. 10(a)(1)
    // 60-day period has passed without a refusal or suspension notice. This
    // check does not model the extension for a request for additional data.
    const submittedMs = row.application_submitted_at
      ? new Date(row.application_submitted_at).getTime()
      : NaN;
    const deemedRegistered =
      row.registration_refused === 0 &&
      Number.isFinite(submittedMs) &&
      Date.now() - submittedMs >= 60 * 86_400_000;

    if (!deemedRegistered) {
      throw new Error(
        `s.8A(a)(2): database ${databaseName} requires registration before processing`,
      );
    }
  }

  if (row.notification_required === 1 && !row.notification_ref) {
    throw new Error(
      `s.8A(b): database ${databaseName} requires an Authority notification reference`,
    );
  }
}
```

---

## 2. Data Protection Officer and Data Security Officer

Section 17B1 sets four categories for a DPO; s.17B sets the DSO trigger. The DPO reports directly to the general manager or to an employee reporting to the general manager (s.17B2(c)), may be external (s.17B3(b)), and must not hold a conflicting role (s.17B3(c)).

```typescript
// src/compliance/israel-officer-duties.ts

export function requiresDataProtectionOfficer(meta: IsraelDatabaseMeta): boolean {
  const publicBodyRole =
    (meta.controllerIsPublicBody || meta.isProcessorOfPublicBodyDatabase) && !meta.isSecurityBody;

  return (
    publicBodyRole || // s.17B1(a)(1), except a security body under s.23K
    (meta.mainPurposeIsDataBrokeringOrDirectMailing && meta.recordCount > 10_000) || // (a)(2)
    meta.coreActivitiesRegularSystematicMonitoringAtSignificantScale || // (a)(3)
    meta.mainActivitySpecialSensitivityAtSignificantScale // (a)(4)
  );
}

export function requiresDataSecurityOfficer(meta: IsraelDatabaseMeta): boolean {
  return (
    meta.registrableOrNotifiableDatabaseCount >= 5 || // s.17B(a)(1): five databases under s.8A
    meta.controllerIsPublicBody ||                    // s.17B(a)(2)
    meta.isBankInsurerOrCreditRatingCompany           // s.17B(a)(3)
  );
}
```

Section 17B1(b) defines "significant scale" by factors including the number of individuals, their proportion in a population, scope, quantity, types of data, duration and frequency of processing, retention period and geographic area; do not reduce it to a single headcount.

---

## 3. Data Subject Rights

The Law distinguishes access (s.13) from rectification or deletion of data that is not correct, complete, clear or up to date (s.14). A processor must refer an access requester to the controller and enable access (s.13A). Section 13(b) requires access in Hebrew, Arabic or English. Health data may be withheld from the data subject where disclosure could severely harm health or endanger life, in which case it is delivered to a physician or psychologist (s.13(c)); s.13(e) excludes security, prisons, tax and other listed databases.

```typescript
// src/compliance/israel-data-subject-rights.ts

export type IsraelRightType = 'access' | 'rectification' | 'deletion';

// Privacy Protection Regulations (Conditions for Inspection and Appeal Procedures)
// 5741-1981: reg. 2 access within 30 days; refusal notice 21 days; court appeal 30 days.
export const ISRAEL_ACCESS_RESPONSE_DAYS = 30;
export const ISRAEL_REFUSAL_NOTICE_DAYS = 21;
export const ISRAEL_COURT_APPEAL_DAYS = 30;

export interface IsraelRightRequest {
  requestId: string;
  subjectId: string;
  right: IsraelRightType;
  language: 'he' | 'ar' | 'en';
  receivedAt: string;
}

export async function createIsraelRightRequest(
  db: D1Database,
  req: IsraelRightRequest,
): Promise<{ dueAt: string | null; refusalNoticeDueAt: string | null }> {
  const receivedMs = new Date(req.receivedAt).getTime();

  // Access has a regulatory 30-day period. Section 14 sets no fixed period in
  // the Law itself; the regulations prescribe notice periods for amendments
  // and refusals, so rectification/deletion carry no fabricated due_at here.
  const dueAt =
    req.right === 'access'
      ? new Date(receivedMs + ISRAEL_ACCESS_RESPONSE_DAYS * 86_400_000).toISOString()
      : null;
  const refusalNoticeDueAt =
    req.right === 'access'
      ? new Date(receivedMs + ISRAEL_REFUSAL_NOTICE_DAYS * 86_400_000).toISOString()
      : null;

  await db
    .prepare(
      `INSERT INTO israel_rights_requests
         (request_id, subject_id, right_type, language, received_at,
          due_at, refusal_notice_due_at, status)
       VALUES (?, ?, ?, ?, ?, ?, ?, 'pending')`,
    )
    .bind(
      req.requestId,
      req.subjectId,
      req.right,
      req.language,
      req.receivedAt,
      dueAt,
      refusalNoticeDueAt,
    )
    .run();

  return { dueAt, refusalNoticeDueAt };
}

export async function handleIsraelAccessRequest(
  db: D1Database,
  req: IsraelRightRequest,
): Promise<Response> {
  // s.13(b): provide the response in Hebrew, Arabic or English.
  const rows = await db
    .prepare(
      `SELECT field_name, field_value, collected_at
       FROM personal_data_fields
       WHERE subject_id = ?`,
    )
    .bind(req.subjectId)
    .all();

  await db
    .prepare(
      `UPDATE israel_rights_requests
       SET status = 'completed', completed_at = datetime('now')
       WHERE request_id = ?`,
    )
    .bind(req.requestId)
    .run();

  return Response.json(
    {
      request_id: req.requestId,
      subject_id: req.subjectId,
      language: req.language,
      data: rows.results,
      caveat: 'Apply s.13(c) health-data and s.13(e) statutory exclusions before release.',
    },
    { headers: { 'Cache-Control': 'no-store' } },
  );
}

export async function recordIsraelAccessRefusal(
  db: D1Database,
  requestId: string,
  reason: string,
  notifiedAt: string,
): Promise<void> {
  const row = await db
    .prepare(`SELECT refusal_notice_due_at FROM israel_rights_requests WHERE request_id = ?`)
    .bind(requestId)
    .first<{ refusal_notice_due_at: string | null }>();

  if (!row) throw new Error(`Unknown rights request ${requestId}`);

  const late =
    row.refusal_notice_due_at !== null &&
    new Date(notifiedAt).getTime() > new Date(row.refusal_notice_due_at).getTime();

  await db
    .prepare(
      `UPDATE israel_rights_requests
       SET status = 'refused', refusal_reason = ?, refusal_notified_at = ?,
           refusal_late = ?
       WHERE request_id = ?`,
    )
    .bind(reason, notifiedAt, late ? 1 : 0, requestId)
    .run();
}

export async function handleIsraelRectificationRequest(
  db: D1Database,
  subjectId: string,
  field: string,
  newValue: string,
): Promise<Response> {
  const { meta } = await db
    .prepare(
      `UPDATE personal_data_fields
       SET field_value = ?, updated_at = datetime('now')
       WHERE subject_id = ? AND field_name = ?`,
    )
    .bind(newValue, subjectId, field)
    .run();

  if (meta.changes === 0) {
    return Response.json({ error: 'field not found' }, { status: 404 });
  }

  // s.14(b) also requires notifying everyone who received the data within the
  // period prescribed by regulations; record that step against the request.
  await db
    .prepare(
      `INSERT INTO israel_rectification_log
         (subject_id, field_name, new_value, corrected_at)
       VALUES (?, ?, ?, datetime('now'))`,
    )
    .bind(subjectId, field, newValue)
    .run();

  return Response.json({ status: 'corrected', subject_id: subjectId, field });
}
```

```sql
CREATE TABLE IF NOT EXISTS israel_rights_requests (
  request_id              TEXT PRIMARY KEY,
  subject_id              TEXT NOT NULL,
  right_type              TEXT NOT NULL CHECK (right_type IN ('access','rectification','deletion')),
  language                TEXT NOT NULL CHECK (language IN ('he','ar','en')),
  received_at             TEXT NOT NULL,
  due_at                  TEXT,
  refusal_notice_due_at   TEXT,
  status                  TEXT NOT NULL DEFAULT 'pending',
  refusal_reason          TEXT,
  refusal_notified_at     TEXT,
  refusal_late            INTEGER NOT NULL DEFAULT 0,
  completed_at            TEXT
);

CREATE TABLE IF NOT EXISTS israel_rectification_log (
  id           INTEGER PRIMARY KEY AUTOINCREMENT,
  subject_id   TEXT NOT NULL,
  field_name   TEXT NOT NULL,
  new_value    TEXT NOT NULL,
  corrected_at TEXT NOT NULL
);
```

---

## 4. Direct Mailing (ss.17D-17F)

Direct mailing uses a specific registered database and requires source records and notices on every contact; written deletion and do-not-deliver demands must be honoured and confirmed in writing within 30 days, failing which the person may apply to the Magistrates' Court (s.17F(e)).

```typescript
// src/compliance/israel-direct-mailing.ts

export interface DirectMailContactNotice {
  isDirectMailing: true;
  registrationNumber: string;
  deletionContactAddress: string;
  controllerIdentity: string;
  dataSources: string[];
}

export async function assertDirectMailingRegistered(
  db: D1Database,
  databaseName: string,
): Promise<{ registrationNumber: string; controllerIdentity: string; dataSources: string[] }> {
  const row = await db
    .prepare(
      `SELECT registration_number, controller_identity
       FROM israel_direct_mail_databases
       WHERE database_name = ? AND registered_mailing_purpose = 1`,
    )
    .bind(databaseName)
    .first<{ registration_number: string; controller_identity: string }>();

  if (!row) {
    throw new Error(
      `s.17D: database ${databaseName} is not registered with direct mailing as a registered purpose`,
    );
  }

  const sources = await db
    .prepare(
      `SELECT collection_name, received_at, provided_to
       FROM israel_direct_mail_sources
       WHERE database_name = ?
       ORDER BY received_at`,
    )
    .bind(databaseName)
    .all();

  if (sources.results.length === 0) {
    throw new Error(`s.17E: no source record for direct-mailing database ${databaseName}`);
  }

  return {
    registrationNumber: row.registration_number,
    controllerIdentity: row.controller_identity,
    dataSources: sources.results.map(
      (s) => `${String((s as Record<string, unknown>).collection_name)} (received ${String((s as Record<string, unknown>).received_at)})`,
    ),
  };
}

export async function buildDirectMailNotice(
  db: D1Database,
  databaseName: string,
  deletionContactAddress: string,
): Promise<DirectMailContactNotice> {
  const meta = await assertDirectMailingRegistered(db, databaseName);
  return {
    isDirectMailing: true,
    registrationNumber: meta.registrationNumber,
    deletionContactAddress,
    controllerIdentity: meta.controllerIdentity,
    dataSources: meta.dataSources,
  };
}

export interface DirectMailDemand {
  demandId: string;
  subjectId: string;
  databaseName: string;
  demandType: 'delete' | 'do_not_deliver';
  personOrCategory?: string;
  writtenDemandAt: string;
}

export async function recordDirectMailDemand(
  db: D1Database,
  demand: DirectMailDemand,
): Promise<void> {
  await db
    .prepare(
      `INSERT INTO israel_direct_mail_demands
         (demand_id, subject_id, database_name, demand_type,
          person_or_category, written_demand_at)
       VALUES (?, ?, ?, ?, ?, ?)`,
    )
    .bind(
      demand.demandId,
      demand.subjectId,
      demand.databaseName,
      demand.demandType,
      demand.personOrCategory ?? null,
      demand.writtenDemandAt,
    )
    .run();
}

export async function fulfilDirectMailDemand(
  db: D1Database,
  demandId: string,
  writtenNoticeAt: string,
): Promise<void> {
  // s.17F(d): act on the demand and notify the person in writing.
  const { meta } = await db
    .prepare(
      `UPDATE israel_direct_mail_demands
       SET fulfilled_at = datetime('now'), written_notice_sent_at = ?
       WHERE demand_id = ? AND written_notice_sent_at IS NULL`,
    )
    .bind(writtenNoticeAt, demandId)
    .run();

  if (meta.changes === 0) {
    throw new Error(`Demand ${demandId} not found or already confirmed`);
  }
}

export async function isDirectMailBlocked(
  db: D1Database,
  subjectId: string,
  databaseName: string,
): Promise<boolean> {
  // Conservative block while the demand is on record; apply the person/category
  // scope stored in person_or_category when checking individual contacts.
  const row = await db
    .prepare(
      `SELECT 1 AS blocked
       FROM israel_direct_mail_demands
       WHERE subject_id = ?
         AND database_name = ?
         AND demand_type IN ('delete','do_not_deliver')
       LIMIT 1`,
    )
    .bind(subjectId, databaseName)
    .first<{ blocked: number }>();

  return row !== null;
}
```

```sql
CREATE TABLE IF NOT EXISTS israel_direct_mail_databases (
  database_name             TEXT PRIMARY KEY,
  registration_number       TEXT NOT NULL,
  controller_identity       TEXT NOT NULL,
  registered_mailing_purpose INTEGER NOT NULL DEFAULT 0 CHECK (registered_mailing_purpose IN (0,1))
);

CREATE TABLE IF NOT EXISTS israel_direct_mail_sources (
  id             INTEGER PRIMARY KEY AUTOINCREMENT,
  database_name  TEXT NOT NULL,
  collection_name TEXT NOT NULL,
  received_at    TEXT NOT NULL,
  provided_to    TEXT
);

CREATE TABLE IF NOT EXISTS israel_direct_mail_demands (
  demand_id          TEXT PRIMARY KEY,
  subject_id         TEXT NOT NULL,
  database_name      TEXT NOT NULL,
  demand_type        TEXT NOT NULL CHECK (demand_type IN ('delete','do_not_deliver')),
  person_or_category TEXT,
  written_demand_at  TEXT NOT NULL,
  fulfilled_at       TEXT,
  written_notice_sent_at TEXT
);
```

---

## 5. Security Incidents (Data Security Regulations 5777-2017, reg. 11)

There is no 72-hour statutory window. A severe incident triggers immediate notification to the Registrar with the measures taken; data-subject notice is at the Registrar's order after consulting the National Cyber Defense Authority.

```typescript
// src/compliance/israel-security-incidents.ts

export interface IsraelSecurityIncident {
  incidentId: string;
  databaseName: string;
  discoveredAt: string;
  description: string;
  /** True where the reg. 1 severity definition is met for the database's level. */
  severeIncident: boolean;
  affectedSubjectCount: number;
}

export async function recordSecurityIncident(
  db: D1Database,
  incident: IsraelSecurityIncident,
): Promise<void> {
  const dbRow = await db
    .prepare(`SELECT security_level FROM israel_databases WHERE database_name = ?`)
    .bind(incident.databaseName)
    .first<{ security_level: SecurityLevel }>();

  if (!dbRow) throw new Error(`Unknown database ${incident.databaseName}`);

  // Reg. 1 defines a severe security incident only for high and medium levels.
  const severe =
    incident.severeIncident &&
    (dbRow.security_level === 'high' || dbRow.security_level === 'medium');

  await db
    .prepare(
      `INSERT INTO israel_security_incidents
         (incident_id, database_name, security_level, discovered_at, description,
          severe_incident, affected_subject_count, registrar_notification_required,
          registrar_notified_at, measures_report_ref, subject_notice_order_ref,
          subject_notified_at)
       VALUES (?, ?, ?, ?, ?, ?, ?, ?, NULL, NULL, NULL, NULL)`,
    )
    .bind(
      incident.incidentId,
      incident.databaseName,
      dbRow.security_level,
      incident.discoveredAt,
      incident.description,
      severe ? 1 : 0,
      incident.affectedSubjectCount,
      severe ? 1 : 0,
    )
    .run();
}

export async function recordRegistrarNotification(
  db: D1Database,
  incidentId: string,
  measuresReportRef: string,
): Promise<void> {
  // Reg. 11(d)(1): notify the Registrar immediately and report measures taken.
  await db
    .prepare(
      `UPDATE israel_security_incidents
       SET registrar_notified_at = datetime('now'), measures_report_ref = ?
       WHERE incident_id = ? AND registrar_notification_required = 1`,
    )
    .bind(measuresReportRef, incidentId)
    .run();
}

export async function recordSubjectNoticeOrder(
  db: D1Database,
  incidentId: string,
  orderRef: string,
): Promise<void> {
  // Reg. 11(d)(2): the Registrar may order data-subject notice after consulting
  // the head of the National Cyber Defense Authority.
  await db
    .prepare(
      `UPDATE israel_security_incidents
       SET subject_notice_order_ref = ?, subject_notice_ordered_at = datetime('now')
       WHERE incident_id = ?`,
    )
    .bind(orderRef, incidentId)
    .run();
}

export async function recordSubjectNotification(
  db: D1Database,
  incidentId: string,
): Promise<void> {
  await db
    .prepare(
      `UPDATE israel_security_incidents
       SET subject_notified_at = datetime('now')
       WHERE incident_id = ?`,
    )
    .bind(incidentId)
    .run();
}
```

```sql
CREATE TABLE IF NOT EXISTS israel_security_incidents (
  incident_id                    TEXT PRIMARY KEY,
  database_name                  TEXT NOT NULL,
  security_level                 TEXT NOT NULL,
  discovered_at                  TEXT NOT NULL,
  description                    TEXT NOT NULL,
  severe_incident                INTEGER NOT NULL DEFAULT 0,
  affected_subject_count         INTEGER NOT NULL DEFAULT 0,
  registrar_notification_required INTEGER NOT NULL DEFAULT 0,
  registrar_notified_at          TEXT,
  measures_report_ref            TEXT,
  subject_notice_order_ref       TEXT,
  subject_notice_ordered_at      TEXT,
  subject_notified_at            TEXT
);
```

Also keep the reg. 11(a)-(c) evidence: document every incident, hold the annual review for medium databases and quarterly review for high databases.

---

## 6. Cross-Border Transfers (Regulations 5761-2001)

```typescript
// src/compliance/israel-cross-border-transfers.ts

export type IsraelTransferBasis =
  | 'reg1_destination_law_no_lower'
  | 'reg2_1_data_subject_consent'
  | 'reg2_2_vital_health_no_consent'
  | 'reg2_3_intra_group_control_guarantee'
  | 'reg2_4_written_contract_israeli_terms'
  | 'reg2_5_publicly_available_data'
  | 'reg2_6_public_safety_or_security'
  | 'reg2_7_required_by_israeli_law'
  | 'reg2_8_convention_108_eu_or_registrar_announcement';

export interface IsraelTransferLog {
  transferId: string;
  subjectId: string;
  destinationCountry: string;
  recipientName: string;
  dataCategories: string[];
  basis: IsraelTransferBasis;
  evidenceRef: string;
  recipientWrittenGuaranteeRef: string;
  transferredAt: string;
}

export async function logIsraelTransfer(
  db: D1Database,
  transfer: IsraelTransferLog,
): Promise<void> {
  if (!transfer.evidenceRef) {
    throw new Error(
      `Regulations 5761-2001 reg. 1/2: record the transfer basis evidence for ${transfer.destinationCountry}`,
    );
  }
  if (!transfer.recipientWrittenGuaranteeRef) {
    throw new Error(
      `Regulations 5761-2001 reg. 3: record the recipient's written guarantee of adequate measures and no onward transfer`,
    );
  }

  await db
    .prepare(
      `INSERT INTO israel_transfer_log
         (transfer_id, subject_id, destination_country, recipient_name,
          data_categories_json, basis, evidence_ref,
          recipient_written_guarantee_ref, transferred_at)
       VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)`,
    )
    .bind(
      transfer.transferId,
      transfer.subjectId,
      transfer.destinationCountry,
      transfer.recipientName,
      JSON.stringify(transfer.dataCategories),
      transfer.basis,
      transfer.evidenceRef,
      transfer.recipientWrittenGuaranteeRef,
      transfer.transferredAt,
    )
    .run();
}
```

```sql
CREATE TABLE IF NOT EXISTS israel_transfer_log (
  transfer_id                    TEXT PRIMARY KEY,
  subject_id                     TEXT NOT NULL,
  destination_country            TEXT NOT NULL,
  recipient_name                 TEXT NOT NULL,
  data_categories_json           TEXT NOT NULL,
  basis                          TEXT NOT NULL,
  evidence_ref                   TEXT NOT NULL,
  recipient_written_guarantee_ref TEXT NOT NULL,
  transferred_at                 TEXT NOT NULL
);
```

Regulation 4 excludes transfers following a request under the Legal Assistance between Countries Law, 5758-1998. A transfer to a party covered by the Privacy Protection Regulations (Instructions for Data Transferred to Israel from the European Economic Area), 5783-2023, is governed by those separate rules as well.

---

## Anti-patterns

- **Naming "ILITA" or the "Privacy Protection Act (PPA)"** — the regulator is the Privacy Protection Authority (PPA) and the statute is the Privacy Protection Law, 5741-1981.
- **Classifying security level by "sensitive + large"** — apply the Data Security Regulations First and Second Schedules, including the individual-managed category and First Schedule item 2 exceptions.
- **Applying a 72-hour breach deadline** — reg. 11(d)(1) requires immediate notification to the Registrar of a severe incident and a report of measures taken; data-subject notice awaits the Registrar's order under reg. 11(d)(2).
- **Running direct mailing without registration for that purpose, source records and the s.17F(a) contact notices** — and treating a written deletion demand as a marketing preference rather than a statutory demand requiring written confirmation within 30 days.
- **Processing a registrable database while unregistered** — s.8A(a)(2) prohibits it unless the application is deemed registered after the 60-day period without refusal or suspension.
- **Hardcoding an adequacy list for outbound transfers** — test reg. 1, use a reg. 2 alternative, and obtain the reg. 3 written guarantee.
- **Quoting a single "ILS 3,200,000" cap** — s.23KF sets specific sanctions by violation; s.23L and Fifth Schedule s.7 adjust them.
- **Assuming a GDPR-style erasure right** — s.14 covers data that is not correct, complete, clear or up to date; direct-mailing deletion is the separate s.17F demand.

## Gotchas

- **"Database" has a statutory definition (s.3)** that excludes collections for personal use not for business and certain collections containing only a name, address and contact details about 100,000 individuals or fewer. Check the definition before classifying a dataset.
- **Registration and notification are different duties** — registration under s.8A(a) applies to data brokers over 10,000 individuals and non-employee public-body databases; notification under s.8A(b) applies to a non-registrable database with special-sensitivity data about more than 100,000 individuals.
- **Two sensitivity concepts** — the First Schedule data-type list drives security level; "data of special sensitivity" is defined separately in s.3 and drives the s.8A(b) threshold. Do not use one as the other.
- **Access deadlines come from regulations, not s.13 itself** — 30 days for access, 21 days for a refusal notice and 30 days to apply to the Magistrates' Court under the Inspection Regulations; s.13(d) leaves mode, conditions and fees to those regulations.
- **A DPO is not a DSO** — s.17B1 and s.17B impose separate triggers; the DPO may be external and reports to the general manager, while the DSO is responsible for database security and reports to the database manager or a senior official.
- **Deemed registration excludes a refused application** — s.8A(a)(2) deems registration only where the 60-day period passes without the Head notifying refusal or suspension; a request for additional information pauses the clock under Art. 10(a)(1), which the example check does not model.
- **EU adequacy is an inbound concept** — it governs EU-to-Israel transfers; transfers from Israel to third countries are governed by Regulations 5761-2001. Data received from the EEA has additional rules under the 5783-2023 Regulations.
- **D1 and R2 location** — Cloudflare D1 and R2 storage is not inherently confined to Israel; check the selected location or jurisdiction setting and complete the outbound transfer analysis before storing Israeli database data outside Israel.

## Verification

```bash
# Registrable databases without a registration number or a deemed-registered application
wrangler d1 execute example-db --command \
  "SELECT database_name, security_level, application_submitted_at
   FROM israel_databases
   WHERE registration_required = 1
     AND registration_number IS NULL
     AND (registration_refused = 1
          OR application_submitted_at IS NULL
          OR datetime(application_submitted_at, '+60 days') > datetime('now'))"

# Non-registrable databases awaiting the s.8A(b) notification
wrangler d1 execute example-db --command \
  "SELECT database_name, updated_at
   FROM israel_databases
   WHERE notification_required = 1 AND notification_ref IS NULL"

# Missing DPO or DSO
wrangler d1 execute example-db --command \
  "SELECT database_name,
          (dpo_required = 1 AND dpo_name IS NULL) AS dpo_missing,
          (dso_required = 1 AND dso_name IS NULL) AS dso_missing
   FROM israel_databases
   WHERE (dpo_required = 1 AND dpo_name IS NULL)
      OR (dso_required = 1 AND dso_name IS NULL)"

# Overdue access requests (30-day period under the Inspection Regulations)
wrangler d1 execute example-db --command \
  "SELECT request_id, subject_id, received_at, due_at
   FROM israel_rights_requests
   WHERE status = 'pending' AND due_at IS NOT NULL AND due_at < datetime('now')"

# Severe security incidents not yet reported to the Registrar
wrangler d1 execute example-db --command \
  "SELECT incident_id, database_name, security_level, discovered_at
   FROM israel_security_incidents
   WHERE registrar_notification_required = 1 AND registrar_notified_at IS NULL"

# Direct-mailing demands older than 30 days without written confirmation
wrangler d1 execute example-db --command \
  "SELECT demand_id, subject_id, database_name, demand_type, written_demand_at
   FROM israel_direct_mail_demands
   WHERE written_notice_sent_at IS NULL
     AND datetime(written_demand_at, '+30 days') < datetime('now')"

# Transfers missing the reg. 3 recipient written guarantee
wrangler d1 execute example-db --command \
  "SELECT transfer_id, destination_country, basis
   FROM israel_transfer_log
   WHERE recipient_written_guarantee_ref IS NULL"
```

---

## Related

- [GDPR Data Subject Rights API](gdpr-data-subject-rights-api.md)
- [GDPR Breach Notification 72h](gdpr-breach-notification-72h.md)
- [Cross-Border Data Transfer on Cloudflare Workers](cross-border-data-transfer-cloudflare-workers.md)
- [Data Retention and Automated Deletion on Workers](data-retention-automated-deletion-workers.md)

---

## Sources

- Privacy Protection Law, 5741-1981 (unofficial English translation updated after Amendment 13), Privacy Protection Authority: https://www.gov.il/BlobFolder/legalinfo/legislation/en/Protection-of-Privacy-Law57411981unofficialtranslatioup.pdf
- Privacy Protection Authority — legislation page (including the EEA data-transfer regulations, 5783-2023): https://www.gov.il/en/pages/legislation
- Privacy Protection Authority: https://www.gov.il/en/departments/the_privacy_protection_authority
- Privacy Protection Regulations (Data Security), 5777-2017 (unofficial English translation): https://www.gov.il/BlobFolder/legalinfo/data_security_regulation/en/5777%E2%80%932017.pdf
- Privacy Protection Authority — data security regulations page: https://www.gov.il/en/pages/data_security_regulation
- Privacy Protection (Transfer of Data to Databases Abroad) Regulations, 5761-2001 (unofficial English translation): https://www.gov.il/BlobFolder/legalinfo/legislation/en/Privacy-ProtectionTransferofDataabroadRegulationsun.pdf
- Privacy Protection Regulations (Conditions for Inspection and Appeal Procedures), 5741-1981 (30-day access period; 21-day refusal notice; 30-day court application)
- Privacy Protection Regulations (Instructions for Data Transferred to Israel from the European Economic Area), 5783-2023 (listed on the PPA legislation page)
- European Commission — Adequacy decisions: https://commission.europa.eu/law/law-topic/data-protection/international-dimension-data-protection/adequacy-decisions_en
- Cloudflare D1: https://developers.cloudflare.com/d1/
- Cloudflare Workers: https://developers.cloudflare.com/workers/
