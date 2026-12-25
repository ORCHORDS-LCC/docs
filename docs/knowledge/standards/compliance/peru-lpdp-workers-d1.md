# Peru LPDP Personal Data Compliance on Cloudflare Workers / D1
- **Date**: 2026-08-23
- **Author**: example.com
- **Status**: production

## Status correction

Corrected on 2026-12-25 against the Ley 29733 — Ley de Protección de Datos Personales (as amended by Decreto Legislativo 1353) and the Reglamento aprobado por Decreto Supremo 016-2024-JUS (published 30 November 2024, in force 31 March 2025), together with the MINJUSDH official compendium (December 2025), the MINJUSDH implementing announcement and the 2026 UIT resolutions.

Earlier revisions said Decreto Supremo 003-2013-JUS was the operative regulation; said data banks had to be registered with ANPD before any processing began and failure was a major violation; said ARCO deadlines were 20 calendar days plus 10 calendar days for cancellation; listed genetic and criminal data as sensitive and cited Art. 13 LPDP; said international transfers required prior ANPD notification under Art. 15 and Reg. Art. 66; said security incidents were reported "promptly" with no fixed clock under Art. 39 Reg.; and said the 2026 UIT was PEN 5,150. Corrected positions:

- **Regulation and authority**: Decreto Supremo 016-2024-JUS (published 30 November 2024 in a special edition of El Peruano, in force 31 March 2025) replaced Decreto Supremo 003-2013-JUS (Primera Disposición Complementaria Final y Transitoria Primera). The ANPD is the Dirección General de Transparencia, Acceso a la Información Pública y Protección de Datos Personales (Autoridad Nacional de Protección de Datos Personales) within MINJUSDH.
- **Definitions and sensitive data (LPDP Art. 2.5 and 2.6)**: sensitive data are biometric data that by themselves can identify the titular; racial or ethnic origin; economic income; political, religious, philosophical or moral opinions or convictions; union affiliation; and health or sexual-life information. Genetic data and criminal-offence data are **not** in the LPDP Art. 2.5 list, and the definition is Art. 2.5, not Art. 13. Art. 2.6 defines "Días" as **días hábiles** (business days), so the LPDP and Reglamento rights deadlines are counted in business days.
- **Consent (LPDP Arts. 5, 13.5, 13.6 and 13.7; DS Art. 8)**: consent must be prior, informed, express and unequivocal. Sensitive-data consent must be **written** unless a law authorises processing for an important public interest, and revocation must follow the same formalities (Art. 13.6–13.7).
- **Registry (LPDP Art. 34; DS Arts. 42–45)**: the Registro Nacional de Protección de Datos Personales (RNPD) records public and private data banks, cross-border flow communications and sanctions. Controllers must file the creation, modification or cancellation of data banks (DS Art. 42); registrable acts are listed in DS Art. 43.1, registration is free (Art. 43.3), must be kept updated (Art. 44) and is approved automatically under Ley 27444 Art. 31 (DS Art. 45.2). No provision requires registration **before any processing begins**, and no fixed registration deadline was found. Failure to register or update is **leve** (DS Art. 132.4) and becomes **grave** only if persisted after an ANPD requirement (Art. 133.13). The earlier "Art. 43 prior to any processing / major violation" claim is withdrawn.
- **Rights (DS Arts. 69–71 and 76)**: information **8 business days**; access **20 business days**; rectification, cancellation and opposition **10 business days**, each counted from the day after the request (Art. 69). The controller may request additional information within 7 days and the titular has 10 days to supply it, with the clock suspended (Art. 70). Periods other than the information right may be extended **once for an equal period**, with the justification communicated within the period to be extended (Art. 71). Portability (Art. 76) is a manifestation of the right of access (structured, commonly used and machine-readable format; where processing is based on consent or a contract, or carried out by automated means; direct transmission where technically possible) and took effect six months after the Reglamento entered into force (Primera Disposición Complementaria Final). The earlier "20 calendar days plus 10 calendar days for cancellation" rule and anti-pattern are withdrawn.
- **Cross-border flows (LPDP Art. 15; DS Arts. 18–21)**: transfers are permitted only to countries with an adequate level of protection determined by ANPD resolution (Art. 19), or where the exporter provides adequate guarantees (Art. 18), such as the model contractual clauses or other legal instruments issued by the ANPD (Art. 20). An opinion from the Directorate is optional (maximum 30 days), and **in any case** the cross-border flow must be communicated to the Directorate for registration in the RNPD through the approved form (Art. 21.2; LPDP Art. 34.2). This is not a prior-authorisation regime. Failure to communicate the flow is **leve** (DS Art. 132.8). The earlier "notify ANPD prior / Reg. Art. 66" citation is withdrawn.
- **Breaches (DS Arts. 34–36)**: notification to the ANPD is required within **48 hours** of becoming aware where the incident produces exposure of large volumes of data (by quantity or type), may affect a large number of people, involves sensitive data, or causes evident harm to other rights or freedoms (Art. 34.1). A notification made after 48 hours must state the reasons and supporting evidence, and the obligation remains even if the controller considers the incident resolved internally. The notification must contain at least the nature of the incident and data/approximate number of affected titulares, DPO or contact details, possible consequences, and measures adopted or proposed (Art. 34.2). The controller must also notify affected titulares **within 48 hours**, without undue delay, in simple and clear language, including mitigation measures, with reasons for any delay (Art. 34.3); no titular notice is required where the incident did not affect the titular and was fully remedied (Art. 34.4). Digital-environment incidents must also be notified to the Centro Nacional de Seguridad Digital (Art. 34.5). All incidents must be documented (Art. 35), and the encargado must inform the controller immediately (Art. 36). Failure to notify the ANPD is **grave** (DS Art. 133.12). The old Art. 39 Reg. citation and "no fixed hour-clock" position are withdrawn.
- **DPO (DS Arts. 37–39)**: mandatory for (1) public entities under DS 029-2021-PCM Art. 68.6; (2) controllers or processors carrying out large-volume processing, processing affecting a large number of people, sensitive data, or evident harm; or (3) entities whose main activity or business line involves sensitive data (Art. 37.1). A single DPO is allowed for a business group (Art. 37.2) and for several public bodies (Art. 37.3); contact details must be published (Art. 37.4) and communicated to the ANPD within **15 days** of designation or update (Art. 37.5). The DPO may be internal (non-exclusive) or external (Art. 38). The private-sector triggers in Art. 37.1(2)–(3) are phased by annual sales (Primera Disposición Complementaria Final): over 2,300 UIT from 30 November 2025; over 1,700 up to 2,300 UIT from 30 November 2026; over 150 up to 1,700 UIT from 30 November 2027; up to 150 UIT from 30 November 2028. Public entities are not phased. Failure to designate is **leve** (DS Art. 132.9).
- **DPIA (DS Art. 40)**: the data protection impact assessment is **facultative** ("de manera facultativa"), not mandatory. It may be carried out before processing, especially for sensitive data, profiling, vulnerable groups (children and adolescents, indigenous peoples in isolation or initial contact, persons with disabilities), large volumes or other ANPD-determined cases; NTP-ISO/IEC 27005 and NTP-ISO 31000 may be used as reference.
- **Security (DS Arts. 46–47)**: security measures for digital means (including logical interaction logs retained for at least two years, Art. 46.3) and a formally approved Security Document updated as required (Art. 47). The old "Art. 39 Reg." security citation is withdrawn because Art. 39 now sets DPO functions.
- **Sanctions (LPDP Art. 39; DS Arts. 131–135)**: leve **0.5–5 UIT**; grave **more than 5 up to 50 UIT**; muy grave **more than 50 up to 100 UIT**; in no case may the fine exceed **10% of the gross annual income** received in the prior year; coercive fines are provided in LPDP Art. 40. Reoffending within one year is an aggravating factor (DS Art. 135). The **2026 UIT is S/ 5,500** (Decreto Supremo 301-2025-EF, published 17 December 2025), so 100 UIT is S/ 550,000. The old S/ 5,150 figure is withdrawn.

---

## Symptom / Use-case
Your service processes personal data of Peruvian residents. Peru's **Ley 29733 — Ley de Protección de Datos Personales (LPDP)** and its **Reglamento approved by Decreto Supremo 016-2024-JUS** (in force 31 March 2025) require data-bank registration in the **Registro Nacional de Protección de Datos Personales (RNPD)** with the **ANPD**, ARCO rights plus portability, sensitive-data restrictions, cross-border flow controls and registration, DPO designation for covered entities, a Security Document, and 48-hour breach notification. Implementing these controls on Cloudflare Workers + D1 keeps you audit-ready for ANPD inspections.

## Context
The ANPD (Autoridad Nacional de Protección de Datos Personales) is the Dirección General de Transparencia, Acceso a la Información Pública y Protección de Datos Personales within the Ministry of Justice and Human Rights (MINJUSDH). Key obligations under the LPDP (as amended by Decreto Legislativo 1353) and DS 016-2024-JUS:
- **Database registration (LPDP Art. 34; DS Arts. 42–45)**: file the creation, modification or cancellation of public and private data banks with the RNPD; keep the registration updated at all times; registration is free and automatically approved under Ley 27444 Art. 31. Failure to register or update is leve, and becomes grave only if persisted after an ANPD requirement (Arts. 132.4, 133.13).
- **Rights (DS Arts. 69–71, 76)**: information **8 business days**; access **20 business days**; rectification, cancellation and opposition **10 business days**, from the day after the request; one equal extension is allowed except for information; additional-information requests suspend the clock; portability is an access right. "Días" means business days (LPDP Art. 2.6).
- **Sensitive data (LPDP Art. 2.5; Art. 13.6)**: biometric data that by themselves identify the titular, racial/ethnic origin, economic income, political/religious/philosophical/moral opinions or convictions, union affiliation, and health or sexual-life information — requires **written consent** unless a law authorises processing for an important public interest.
- **Cross-border flows (LPDP Art. 15; DS Arts. 18–21)**: adequacy determined by ANPD resolution, or adequate guarantees (model clauses or other legal instruments); optional ANPD opinion within 30 days; **in all cases** communicate the flow to the Directorate for registration in the RNPD (Art. 21.2).
- **Breach notification (DS Arts. 34–36)**: notify the ANPD within **48 hours** of awareness for large-volume exposure, large numbers of people, sensitive data or evident harm; notify affected titulares within **48 hours**; also notify the Centro Nacional de Seguridad Digital for digital incidents; document every incident.
- **DPO (DS Arts. 37–39)**: mandatory for public entities and for covered private processing (large volume, large number of people, sensitive data, evident harm, or sensitive data as the main business), phased by company size for private entities; communicate the DPO's contact details to the ANPD within 15 days and publish them.
- **Sanctions (LPDP Art. 39)**: leve 0.5–5 UIT; grave more than 5–50 UIT; muy grave more than 50–100 UIT; capped at 10% of the prior year's gross annual income. 2026 UIT: S/ 5,500 (DS 301-2025-EF); 100 UIT = S/ 550,000.

## Key Requirements — Database Registration and Consent

```typescript
// worker/peru-lpdp-registration.ts
type BankType = 'public' | 'private';

interface DataBank {
  registration_code?: string;   // assigned by the RNPD after filing
  bank_name: string;
  bank_type: BankType;
  purpose: string;
  data_categories: string[];
  sensitive_categories: string[];
  titular_count_estimate: number;
  responsible_party: string;
  address: string;
  filed_at?: string;            // date the act was filed (DS Art. 42)
  registered_at?: string;       // registration date (DS Art. 19 of Decreto 414/009)
}

// DS Arts. 42–45: file creation/modification/cancellation, keep the record updated,
// free of charge and automatically approved under Ley 27444 Art. 31.
export async function upsertDataBank(db: D1Database, bank: DataBank): Promise<void> {
  await db
    .prepare(
      `INSERT INTO peru_data_bank_registry
         (bank_name, bank_type, purpose, data_categories_json,
          sensitive_categories_json, titular_count_estimate,
          responsible_party, address, registration_code, filed_at, registered_at, updated_at)
       VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, CURRENT_TIMESTAMP)
       ON CONFLICT(bank_name) DO UPDATE SET
         bank_type                = excluded.bank_type,
         purpose                  = excluded.purpose,
         data_categories_json     = excluded.data_categories_json,
         sensitive_categories_json= excluded.sensitive_categories_json,
         titular_count_estimate   = excluded.titular_count_estimate,
         responsible_party        = excluded.responsible_party,
         address                  = excluded.address,
         registration_code        = excluded.registration_code,
         filed_at                 = excluded.filed_at,
         registered_at            = excluded.registered_at,
         updated_at               = CURRENT_TIMESTAMP`,
    )
    .bind(
      bank.bank_name, bank.bank_type, bank.purpose,
      JSON.stringify(bank.data_categories),
      JSON.stringify(bank.sensitive_categories),
      bank.titular_count_estimate,
      bank.responsible_party, bank.address,
      bank.registration_code ?? null,
      bank.filed_at ?? null,
      bank.registered_at ?? null,
    )
    .run();
}

// Consent record — LPDP Art. 5 and 13.5; sensitive data requires written consent (Art. 13.6).
export async function recordConsent(
  db: D1Database,
  titularId: string,
  bankName: string,
  purposes: string[],
  hasSensitiveData: boolean,
  method: 'express' | 'written',
): Promise<void> {
  if (hasSensitiveData && method !== 'written') {
    throw new Error('LPDP Art. 13.6: sensitive personal data requires written consent');
  }

  await db
    .prepare(
      `INSERT INTO peru_consent_log
         (titular_id, bank_name, purposes_json, has_sensitive_data, method, consented_at)
       VALUES (?, ?, ?, ?, ?, CURRENT_TIMESTAMP)
       ON CONFLICT(titular_id, bank_name) DO UPDATE SET
         purposes_json      = excluded.purposes_json,
         has_sensitive_data = excluded.has_sensitive_data,
         method             = excluded.method,
         consented_at       = CURRENT_TIMESTAMP,
         revoked_at         = NULL`,
    )
    .bind(
      titularId, bankName,
      JSON.stringify(purposes),
      hasSensitiveData ? 1 : 0,
      method,
    )
    .run();
}

// LPDP Art. 13.7: revocation follows the same formalities as consent.
export async function revokeConsent(
  db: D1Database,
  titularId: string,
  bankName: string,
  method: 'express' | 'written',
): Promise<void> {
  await db
    .prepare(
      `UPDATE peru_consent_log
       SET revoked_at = CURRENT_TIMESTAMP
       WHERE titular_id = ? AND bank_name = ? AND method = ? AND revoked_at IS NULL`,
    )
    .bind(titularId, bankName, method)
    .run();
}
```

D1 schema:
```sql
CREATE TABLE IF NOT EXISTS peru_data_bank_registry (
  bank_name                 TEXT PRIMARY KEY,
  bank_type                 TEXT NOT NULL CHECK (bank_type IN ('public','private')),
  purpose                   TEXT NOT NULL,
  data_categories_json      TEXT NOT NULL,
  sensitive_categories_json TEXT NOT NULL DEFAULT '[]',
  titular_count_estimate    INTEGER NOT NULL DEFAULT 0,
  responsible_party         TEXT NOT NULL,
  address                   TEXT NOT NULL,
  registration_code         TEXT,
  filed_at                  TEXT,
  registered_at             TEXT,
  updated_at                TEXT NOT NULL
);
CREATE TABLE IF NOT EXISTS peru_consent_log (
  titular_id         TEXT NOT NULL,
  bank_name          TEXT NOT NULL,
  purposes_json      TEXT NOT NULL,
  has_sensitive_data INTEGER NOT NULL DEFAULT 0,
  method             TEXT NOT NULL CHECK (method IN ('express','written')),
  consented_at       TEXT NOT NULL,
  revoked_at         TEXT,
  PRIMARY KEY (titular_id, bank_name)
);
```

## ARCO Rights and Portability Handler (DS Arts. 69–71, 76)

```typescript
// worker/peru-lpdp-arco.ts
type RightType = 'informacion' | 'acceso' | 'rectificacion' | 'cancelacion' | 'oposicion' | 'portabilidad';

// LPDP Art. 2.6: "Días" means días hábiles. Supply the applicable Peruvian holiday calendar.
function addBusinessDays(start: Date, days: number, holidays: ReadonlySet<string>): Date {
  const d = new Date(start);
  let added = 0;
  while (added < days) {
    d.setUTCDate(d.getUTCDate() + 1);
    const dow = d.getUTCDay();
    const iso = d.toISOString().slice(0, 10);
    if (dow !== 0 && dow !== 6 && !holidays.has(iso)) added++;
  }
  return d;
}

function deadlineDays(type: RightType): number {
  // DS Art. 69: information 8, access 20, rectification/cancellation/opposition 10.
  // Portability is a manifestation of access (DS Art. 76.1), so it uses the access period.
  if (type === 'informacion') return 8;
  if (type === 'acceso' || type === 'portabilidad') return 20;
  return 10;
}

export async function handleRight(
  db: D1Database,
  titularId: string,
  type: RightType,
  bankName: string,
  holidays: ReadonlySet<string>,
  detail?: Record<string, string>,
): Promise<Response> {
  const receivedAt = new Date();
  const days = deadlineDays(type);
  const responseDeadline = addBusinessDays(receivedAt, days, holidays).toISOString();

  await db
    .prepare(
      `INSERT INTO peru_rights_requests
         (titular_id, bank_name, type, detail_json, requested_at,
          response_deadline, extended_deadline, completed_at)
       VALUES (?, ?, ?, ?, ?, ?, NULL, NULL)`,
    )
    .bind(
      titularId, bankName, type,
      JSON.stringify(detail ?? {}),
      receivedAt.toISOString(),
      responseDeadline,
    )
    .run();

  if (type === 'informacion' || type === 'acceso' || type === 'portabilidad') {
    const rows = await db
      .prepare('SELECT * FROM personal_data WHERE titular_id = ?')
      .bind(titularId)
      .all();
    return Response.json({
      type,
      data: rows.results,
      format: type === 'portabilidad' ? 'structured_machine_readable' : 'json',
      response_deadline: responseDeadline,
    });
  }

  if (type === 'cancelacion') {
    // LPDP Art. 20: during the suppression procedure the data is blocked so third
    // parties cannot access it; the deletion is completed within the 10-business-day
    // period.
    await db
      .prepare(
        `UPDATE personal_data
         SET blocked = 1, blocked_at = CURRENT_TIMESTAMP
         WHERE titular_id = ?`,
      )
      .bind(titularId)
      .run();
    return Response.json({
      type: 'cancelacion',
      status: 'blocked_pending_suppression',
      response_deadline: responseDeadline,
    });
  }

  if (type === 'rectificacion' && detail) {
    for (const [field, value] of Object.entries(detail)) {
      await db
        .prepare(
          `UPDATE personal_data_fields
           SET value = ?, updated_at = CURRENT_TIMESTAMP
           WHERE titular_id = ? AND field = ?`,
        )
        .bind(value, titularId, field)
        .run();
    }
    return Response.json({ type: 'rectificacion', updated: Object.keys(detail) });
  }

  if (type === 'oposicion') {
    await db
      .prepare(
        `INSERT INTO peru_opposition_log (titular_id, bank_name, reason, registered_at)
         VALUES (?, ?, ?, CURRENT_TIMESTAMP)
         ON CONFLICT(titular_id, bank_name) DO UPDATE SET
           reason = excluded.reason,
           registered_at = CURRENT_TIMESTAMP`,
      )
      .bind(titularId, bankName, detail?.reason ?? null)
      .run();
    return Response.json({ type: 'oposicion', status: 'registered' });
  }

  return Response.json({ error: 'invalid right type' }, { status: 400 });
}
```

> DS Art. 70: if the controller requests additional information within 7 days of receiving the request, the titular has 10 days to provide it and the response period is suspended. DS Art. 71: every period except information may be extended once for an equal period, with the justification communicated within the period sought to be extended.

## Cross-Border Flows (LPDP Art. 15; DS Arts. 18–21 — Register the Flow)

```typescript
// worker/peru-lpdp-transfers.ts
type TransferRoute = 'adequacy_resolution' | 'adequate_guarantees' | 'art15_exception';

interface TransferRecord {
  recipient_country: string;
  bank_name: string;
  route: TransferRoute;
  // DS Art. 19: ANPD resolution determining the recipient country's adequate level.
  adequacy_resolution_ref?: string;
  // DS Art. 20: model contractual clauses or other legal instrument.
  guarantee_instrument?: 'model_clauses' | 'other_legal_instrument';
  // LPDP Art. 15 exceptions.
  exception_code?: string;
  // DS Art. 21.2 and LPDP Art. 34.2: in all cases the cross-border flow must be
  // communicated to the Directorate for registration in the RNPD.
  anpd_registration_ref: string;
}

export async function registerInternationalTransfer(
  db: D1Database,
  transfer: TransferRecord,
): Promise<void> {
  if (transfer.route === 'adequacy_resolution' && !transfer.adequacy_resolution_ref) {
    throw new Error('DS Art. 19: record the ANPD adequacy resolution');
  }
  if (transfer.route === 'adequate_guarantees' && !transfer.guarantee_instrument) {
    throw new Error('DS Art. 20: record the guarantee instrument');
  }
  if (transfer.route === 'art15_exception' && !transfer.exception_code) {
    throw new Error('LPDP Art. 15: record the exception relied on');
  }
  if (!transfer.anpd_registration_ref) {
    throw new Error('DS Art. 21.2: communicate the cross-border flow for RNPD registration');
  }

  await db
    .prepare(
      `INSERT INTO peru_transfer_log
         (recipient_country, bank_name, route, adequacy_resolution_ref,
          guarantee_instrument, exception_code, anpd_registration_ref, registered_at)
       VALUES (?, ?, ?, ?, ?, ?, ?, CURRENT_TIMESTAMP)`,
    )
    .bind(
      transfer.recipient_country,
      transfer.bank_name,
      transfer.route,
      transfer.adequacy_resolution_ref ?? null,
      transfer.guarantee_instrument ?? null,
      transfer.exception_code ?? null,
      transfer.anpd_registration_ref,
    )
    .run();
}
```

## Security Incident Notification (DS Art. 34 — 48 Hours)

```typescript
// worker/peru-lpdp-incident.ts
interface IncidentRecord {
  id: string;
  bank_name: string;
  description: string;
  data_categories: string[];
  affected_count: number;
  is_sensitive: boolean;
  large_volume: boolean;          // large volume of data by quantity or type
  large_number_of_people: boolean;
  evident_harm: boolean;          // evident harm to other rights or freedoms
  digital_environment: boolean;   // also notify the Centro Nacional de Seguridad Digital
  discovered_at: string;
}

export async function recordIncident(db: D1Database, incident: IncidentRecord): Promise<void> {
  const notifyRequired = incident.is_sensitive || incident.large_volume
    || incident.large_number_of_people || incident.evident_harm;
  const knownAt = new Date(incident.discovered_at);
  const notifyBy = notifyRequired
    ? new Date(knownAt.getTime() + 48 * 60 * 60 * 1000).toISOString()
    : null;

  await db
    .prepare(
      `INSERT INTO peru_incident_log
         (id, bank_name, description, data_categories_json, affected_count,
          is_sensitive, digital_environment, discovered_at, anpd_notify_by,
          titular_notify_by, notified_anpd_at, notified_titulares_at, cnds_notified_at)
       VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, NULL, NULL, NULL)`,
    )
    .bind(
      incident.id,
      incident.bank_name,
      incident.description,
      JSON.stringify(incident.data_categories),
      incident.affected_count,
      incident.is_sensitive ? 1 : 0,
      incident.digital_environment ? 1 : 0,
      incident.discovered_at,
      notifyBy,
      notifyBy, // DS Art. 34.3: affected titulares within 48 hours (unless Art. 34.4 applies)
    )
    .run();

  if (notifyRequired) {
    console.warn(`[LPDP DS Art. 34] ANPD and titular notification due by ${notifyBy} for incident ${incident.id}`);
  }
}
```

## Data Protection Officer and DPIA (DS Arts. 37–40)

```typescript
// worker/peru-lpdp-dpo.ts
// DS Art. 37.1: DPO mandatory for public entities, covered large-volume/harm processing,
// and sensitive data as the main business. Private-sector triggers are phased by annual
// sales under the Primera Disposición Complementaria Final (publication 30 November 2024).
export function dpoEffectiveDate(annualSalesUit: number, isPublicEntity: boolean): Date | null {
  if (isPublicEntity) return new Date('2024-11-30T00:00:00Z'); // no phase-in
  if (annualSalesUit > 2300) return new Date('2025-11-30T00:00:00Z');
  if (annualSalesUit > 1700) return new Date('2026-11-30T00:00:00Z');
  if (annualSalesUit > 150) return new Date('2027-11-30T00:00:00Z');
  return new Date('2028-11-30T00:00:00Z');
}

interface DpoDesignation {
  entity_id: string;
  dpo_name: string;
  dpo_contact: string;
  public_contact_url: string; // DS Art. 37.4
  designated_at: string;
}

export async function recordDpoDesignation(
  db: D1Database,
  dpo: DpoDesignation,
): Promise<void> {
  // DS Art. 37.5: communicate the designation and any update to the ANPD within 15 days.
  const notifyBy = new Date(new Date(dpo.designated_at).getTime() + 15 * 24 * 60 * 60 * 1000)
    .toISOString();

  await db
    .prepare(
      `INSERT INTO peru_dpo_registry
         (entity_id, dpo_name, dpo_contact, public_contact_url, designated_at,
          anpd_notify_by, notified_anpd_at)
       VALUES (?, ?, ?, ?, ?, ?, NULL)
       ON CONFLICT(entity_id) DO UPDATE SET
         dpo_name = excluded.dpo_name,
         dpo_contact = excluded.dpo_contact,
         public_contact_url = excluded.public_contact_url,
         designated_at = excluded.designated_at,
         anpd_notify_by = excluded.anpd_notify_by,
         notified_anpd_at = NULL`,
    )
    .bind(dpo.entity_id, dpo.dpo_name, dpo.dpo_contact, dpo.public_contact_url,
          dpo.designated_at, notifyBy)
    .run();
}

// DS Art. 40: the DPIA is facultative. If one is performed, record it for governance.
export async function recordDpia(
  db: D1Database,
  dpia: { id: string; entity_id: string; processing_name: string; completed_at: string; notes: string },
): Promise<void> {
  await db
    .prepare(
      `INSERT INTO peru_dpia_register (id, entity_id, processing_name, completed_at, notes)
       VALUES (?, ?, ?, ?, ?)`,
    )
    .bind(dpia.id, dpia.entity_id, dpia.processing_name, dpia.completed_at, dpia.notes)
    .run();
}
```

D1 schema additions:
```sql
CREATE TABLE IF NOT EXISTS peru_rights_requests (
  id                 INTEGER PRIMARY KEY AUTOINCREMENT,
  titular_id         TEXT NOT NULL,
  bank_name          TEXT NOT NULL,
  type               TEXT NOT NULL CHECK (type IN ('informacion','acceso','rectificacion','cancelacion','oposicion','portabilidad')),
  detail_json        TEXT NOT NULL DEFAULT '{}',
  requested_at       TEXT NOT NULL,
  response_deadline  TEXT NOT NULL,
  extended_deadline  TEXT,
  completed_at       TEXT
);
CREATE TABLE IF NOT EXISTS peru_opposition_log (
  titular_id    TEXT NOT NULL,
  bank_name     TEXT NOT NULL,
  reason        TEXT,
  registered_at TEXT NOT NULL,
  PRIMARY KEY (titular_id, bank_name)
);
CREATE TABLE IF NOT EXISTS peru_transfer_log (
  id                      INTEGER PRIMARY KEY AUTOINCREMENT,
  recipient_country       TEXT NOT NULL,
  bank_name               TEXT NOT NULL,
  route                   TEXT NOT NULL CHECK (route IN ('adequacy_resolution','adequate_guarantees','art15_exception')),
  adequacy_resolution_ref TEXT,
  guarantee_instrument    TEXT,
  exception_code          TEXT,
  anpd_registration_ref   TEXT NOT NULL,
  registered_at           TEXT NOT NULL
);
CREATE TABLE IF NOT EXISTS peru_incident_log (
  id                   TEXT PRIMARY KEY,
  bank_name            TEXT NOT NULL,
  description          TEXT NOT NULL,
  data_categories_json TEXT NOT NULL,
  affected_count       INTEGER NOT NULL DEFAULT 0,
  is_sensitive         INTEGER NOT NULL DEFAULT 0,
  digital_environment  INTEGER NOT NULL DEFAULT 0,
  discovered_at        TEXT NOT NULL,
  anpd_notify_by       TEXT,
  titular_notify_by    TEXT,
  notified_anpd_at     TEXT,
  notified_titulares_at TEXT,
  cnds_notified_at     TEXT
);
CREATE TABLE IF NOT EXISTS peru_dpo_registry (
  entity_id          TEXT PRIMARY KEY,
  dpo_name           TEXT NOT NULL,
  dpo_contact        TEXT NOT NULL,
  public_contact_url TEXT NOT NULL,
  designated_at      TEXT NOT NULL,
  anpd_notify_by     TEXT NOT NULL,
  notified_anpd_at   TEXT
);
CREATE TABLE IF NOT EXISTS peru_dpia_register (
  id              TEXT PRIMARY KEY,
  entity_id       TEXT NOT NULL,
  processing_name TEXT NOT NULL,
  completed_at    TEXT NOT NULL,
  notes           TEXT NOT NULL
);
```

## Anti-patterns
- **Operating a private data bank without filing it with the RNPD, or never updating the filing** — DS Arts. 42 and 44 require filing creation, modification and cancellation and keeping the record current; failure is leve (Art. 132.4), and grave only if persisted after an ANPD requirement (Art. 133.13). Registration is not a precondition to begin processing.
- **Relying on implicit or clickwrap consent for sensitive data** — LPDP Art. 13.6 requires **written** consent; the sensitive-data list is in Art. 2.5 and does not include genetic or criminal data.
- **Immediate deletion on cancellation with no blocking** — LPDP Art. 20 requires the data to be blocked during the update/rectification/suppression procedure so third parties cannot access it.
- **Running international transfers on consent alone without communicating the flow for RNPD registration** — LPDP Art. 15 and DS Arts. 18–21 require adequacy or adequate guarantees (or an Art. 15 exception) and, in every case, communication to the Directorate for registration (DS Art. 21.2). It is not a prior-authorisation regime.
- **Counting rights deadlines in calendar days** — LPDP Art. 2.6 and DS Art. 69 use business days, with different periods per right: 8 (information), 20 (access/portability), 10 (rectification, cancellation, opposition).

## Gotchas
- **Cloudflare and location of processing**: the LPDP does not impose a general data-localisation mandate. Processing or storing data outside Peru through Cloudflare's global network is a cross-border flow subject to LPDP Art. 15 and DS Arts. 18–21 (adequacy, guarantees or exception, plus communication for RNPD registration). Cloudflare does not offer a Peru D1 region; if in-country storage is needed for a sector rule, use Cloudflare Regional Services or a geographically appropriate configuration.
- **Registry upkeep**: the RNPD entry must be updated whenever the bank's purpose, responsible party or data categories change materially, and modification/cancellation filings use the approved form (DS Art. 44.3). It is not a one-time filing.
- **UIT movement**: the 2026 UIT is **S/ 5,500** under DS 301-2025-EF. Track each year's Supreme Decree because the Art. 39 fine ranges are expressed in UIT.
- **Rights intake**: requests arriving by email or physical letter still start the business-day clock from the day after receipt; DS Art. 70's suspension for additional information is not automatic.
- **DPO phase-in**: covered private entities must appoint a DPO only from the size-based date in the Primera Disposición Complementaria Final; public entities are not phased. The designation/contact details must reach the ANPD within 15 days.

## Verification
```bash
# Data banks without a registration code (likely unfiled)
wrangler d1 execute compliance-db \
  --command "SELECT bank_name, bank_type, filed_at FROM peru_data_bank_registry
             WHERE registration_code IS NULL;"

# Sensitive consent records without a written method
wrangler d1 execute compliance-db \
  --command "SELECT titular_id, bank_name, method FROM peru_consent_log
             WHERE has_sensitive_data = 1 AND method != 'written' AND revoked_at IS NULL;"

# Overdue rights responses
wrangler d1 execute compliance-db \
  --command "SELECT titular_id, type, response_deadline FROM peru_rights_requests
             WHERE completed_at IS NULL
               AND response_deadline < datetime('now') ORDER BY response_deadline;"

# Cross-border flows without an RNPD registration reference
wrangler d1 execute compliance-db \
  --command "SELECT id, recipient_country, route FROM peru_transfer_log
             WHERE anpd_registration_ref IS NULL OR anpd_registration_ref = '';"

# Incidents past the ANPD/titular 48-hour deadline
wrangler d1 execute compliance-db \
  --command "SELECT id, anpd_notify_by, titular_notify_by FROM peru_incident_log
             WHERE (anpd_notify_by < datetime('now') AND notified_anpd_at IS NULL)
                OR (titular_notify_by < datetime('now') AND notified_titulares_at IS NULL);"

# DPO designations not yet communicated to ANPD
wrangler d1 execute compliance-db \
  --command "SELECT entity_id, designated_at, anpd_notify_by FROM peru_dpo_registry
             WHERE notified_anpd_at IS NULL;"
```

## Related
- [Argentina PDAPA data localisation on Workers](argentina-pdpa-data-localization-workers.md)
- [Mexico LFPDPPP privacy compliance on Workers / D1](mexico-lfpdppp-workers-d1.md)
- [GDPR data subject rights API](gdpr-data-subject-rights-api.md)
- [Cross-border data transfer on Cloudflare Workers](cross-border-data-transfer-cloudflare-workers.md)
- [Automated data retention and deletion on Workers](data-retention-automated-deletion-workers.md)

## Sources
- Ley 29733 — Ley de Protección de Datos Personales, as amended, and Decreto Supremo 016-2024-JUS — official MINJUSDH compendium (December 2025): https://cdn.www.gob.pe/uploads/document/file/9231033/7575393-compendio_proteccion_datos_personales.pdf
- Decreto Supremo 016-2024-JUS, ANPD norms page: https://www.gob.pe/institucion/anpd/normas-legales/6554453-16-2024-jus
- MINJUSDH announcement of the new Reglamento: https://www.gob.pe/institucion/minjus/noticias/1067368-ejecutivo-aprueba-nuevo-reglamento-de-la-ley-de-proteccion-de-datos-personales
- Autoridad Nacional de Protección de Datos Personales (ANPD): https://www.gob.pe/anpd
- SUNAT annual UIT table and 2026 MEF announcement: https://www.sunat.gob.pe/indicestasas/uit.html and https://www.gob.pe/institucion/mef/noticias/1314665-mef-establece-en-s-5500-el-valor-de-la-uit-para-el-ano-
- Cloudflare D1: https://developers.cloudflare.com/d1/
- Cloudflare Regional Services: https://developers.cloudflare.com/data-localization/regional-services/
