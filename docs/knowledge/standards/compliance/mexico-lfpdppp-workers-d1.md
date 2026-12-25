# Mexico LFPDPPP Privacy Compliance on Cloudflare Workers / D1
- **Date**: 2026-08-23
- **Author**: example.com
- **Status**: production

## Status correction

Corrected on 2026-12-25 against the Ley Federal de Protección de Datos Personales en Posesión de los Particulares published in the Diario Oficial de la Federación on 20 March 2025 (in force 21 March 2025; last amended DOF 14 November 2025), the 2011 Reglamento still listed by the Cámara de Diputados (issued under the abrogated 2010 law), and the Secretaría Anticorrupción y Buen Gobierno (SABG) transfer provisions in Transitorios Quinto to Décimo Tercero.

Earlier revisions said the 2010 LFPDPPP and 2011 Regulation were the operative framework enforced by INAI; said a full Aviso de Privacidad was required for websites and simplified notices were limited to SMS or physical channels; listed biometrics and genetics as sensitive data; said transfers to encargados required a Data Processing Agreement or explicit consent and that international transfers turned on an "adequate protection" test assessed by the controller; said breaches had to be reported to INAI within 3 business days; said fines ranged from 100 to 320,000 daily minimum wages; cited Art. 32 for the ARCO response period; and said the Aviso had to be published in Spanish. Corrected positions:

- **Operative law and regulator**: the 2025 LFPDPPP published DOF 20 March 2025 entered into force 21 March 2025 and abrogated the 2010 LFPDPPP (Transitorio Segundo I). It was last amended DOF 14 November 2025 (Art. 4 supplementary procedural law; application of the Código Nacional de Procedimientos Civiles y Familiares is phased in and becomes automatic on 1 April 2027 absent a declaratory order). INAI was dissolved in the December 2024 constitutional reform; the federal enforcement authority for private controllers is the Secretaría Anticorrupción y Buen Gobierno (SABG) (Art. 2 XV; powers Arts. 38–39 and 54; sanction procedure Arts. 56–59). Transitorios Quinto to Décimo Tercero transfer INAI staff, files, proceedings and resources to the Secretaría and Transparencia para el Pueblo. The 2011 Reglamento was issued under the abrogated 2010 law and has not been replaced as of 2026-12-25 (the Cámara de Diputados still lists it; Transitorio Décimo Segundo ordered adequate regulations within 90 natural days). Treat it as secondary and apply it only where consistent with the 2025 law.
- **Aviso de Privacidad (Arts. 14–17)**: Art. 15 sets six minimum contents: I identity and domicile of the responsible party; II the personal data to be processed, identifying sensitive data; III the purposes, distinguishing those that require the data subject's consent; IV options and means to limit the use or disclosure of the data; V mechanisms, means and procedures to exercise ARCO rights; and VI the procedure and means for communicating changes to the aviso. Art. 16 I requires a printed aviso to be given at the time of in-person collection. Art. 16 II requires any electronic, optical, sound, visual or other technology collection channel to provide the **simplified** aviso containing at least fractions I–IV of Art. 15 and identify the site where the full aviso can be consulted. No statutory Spanish-language requirement was found; the 2011 Reglamento Art. 24 requires simple, clear and comprehensible language.
- **Consent (Arts. 7–9)**: consent may be express or tacit; tacit consent is valid by default once the aviso has been made available unless a law requires express consent. Financial or patrimonial data require express consent, and sensitive data require **express and written** consent through an autograph signature, electronic signature or another authentication mechanism (Art. 8), unless an Art. 9 exception applies (law; public sources; prior dissociation; legal relationship; emergency; medical care where the data subject cannot consent; judicial order or reasoned resolution). Consent may be revoked at any time without retroactive effect through the mechanisms set out in the aviso (Art. 7). There is no general legitimate-interest basis.
- **Sensitive data (Art. 2 VI)**: racial or ethnic origin, present or future health status, genetic information, religious, philosophical and moral beliefs, political opinions and sexual preference. Biometrics are **not** listed. Art. 8 also bars creating sensitive-data databases without legitimate, concrete purposes.
- **ARCO rights and deadlines (Arts. 21–34)**: Art. 31 requires the controller to communicate its determination within **20 days** (días hábiles under Art. 2 VIII) from receipt of the request and, if granted, to make it effective within **15 days** from communication of the response. Both periods may be extended **once for an equal period** where the circumstances of the case justify it. Access requires prior accreditation of identity (Art. 31; delivery methods in Art. 32). ARCO is free, with charges only for reproduction, copies or sending (Art. 34). Cancellation produces a **blocking period** followed by suppression (Arts. 2 III and 24), not immediate deletion; the controller must inform the data subject when the data is cancelled and must notify recipients to whom the data was previously transmitted (Art. 24). Opposition is available for a legitimate cause and for automated processing without human intervention that produces undesired legal effects or a significant affectation of the data subject's interests, rights or freedoms (Art. 26), and does not proceed where processing is necessary to comply with a legal obligation. The earlier citation to Art. 32 and the calendar-day +20/+35 code are withdrawn.
- **Transfers and encargados (Arts. 2 XII, 2 XX, 35–36)**: a "transferencia" is any communication of personal data within or outside Mexico to a person other than the data subject, the controller or the **persona encargada** (Art. 2 XX); communications to an encargada are not transfers. For transfers to third parties, Art. 35 requires the controller to communicate the aviso de privacidad and the purposes to the recipient, include a clause in the aviso stating whether the data subject accepts the transfer, and the recipient assumes the same obligations as the transferring controller. Art. 36 lists seven exceptions where no consent is needed (law or treaty; medical care or health services; group companies under common control and the same internal policies; contract in the data subject's interest; public interest or administration of justice; recognition, exercise or defence of a right in judicial proceedings; maintenance or performance of a legal relationship). No adequacy standard, no "adequate protection" assessment and no SABG authorisation are required. Encargada relationships are governed by instructions, confidentiality (Art. 20), security (Art. 18) and related provisions; no statute requires a signed Data Processing Agreement.
- **Security breaches (Art. 19; 2011 Reglamento Arts. 63–65 where consistent)**: Art. 19 requires the controller to inform the data subject **immediately** of security breaches occurring in any phase of processing that significantly affect moral or patrimonial rights, so the data subject can take action to defend their rights. There is no statutory regulator notification and **no 3-business-day INAI deadline** in the private-party law. The 2011 Reglamento details breach categories, notice content (nature of the breach, data compromised, recommendations, corrective actions, information channels) and timing (without delay once confirmed and after starting the review), and imposes no 3-day INAI filing. The Reglamento's Art. 20 burden-of-proof rule concerns consent, not breaches.
- **Sanctions (Arts. 58–64)**: Art. 58 lists infractions; Art. 59 provides a warning (fraction I), a fine of **100 to 160,000 UMA** (fractions II–VII), a fine of **200 to 320,000 UMA** (fractions VIII–XVIII), an additional **100 to 320,000 UMA** for persistent repeat infractions, and up to **double** the amounts for infractions committed in the processing of sensitive data. Civil and criminal liability is preserved (Art. 61; Arts. 62–64 offences). The earlier "MXN 100–320,000 daily minimum wages" figure is withdrawn.
- **Standards sources**: the 2013 Lineamientos on Aviso de Privacidad were issued under the abrogated framework and no replacement has been verified; the card no longer relies on them.

---

## Symptom / Use-case
Your product collects personal data from users in Mexico. The **Ley Federal de Protección de Datos Personales en Posesión de los Particulares (LFPDPPP, 2025)** — published in the DOF on 20 March 2025, in force 21 March 2025, last amended 14 November 2025 — imposes Aviso de Privacidad obligations, ARCO rights (Acceso, Rectificación, Cancelación, Oposición), sensitive-data consent rules, transfer rules and immediate breach notification to affected data subjects. The federal enforcement authority is the **Secretaría Anticorrupción y Buen Gobierno (SABG)**. You need these controls wired into Cloudflare Workers + D1.

## Context
The SABG (Secretaría Anticorrupción y Buen Gobierno) exercises the federal enforcement powers over private controllers under the 2025 LFPDPPP (Art. 2 XV; Arts. 38–39, 54–59). INAI no longer exists; its functions, files and proceedings were transferred to the Secretaría and Transparencia para el Pueblo under the 2025 decree (Transitorios Quinto to Décimo Tercero). Key obligations:
- **Aviso de Privacidad (Arts. 14–17)**: full aviso contents in Art. 15 (six items); printed aviso at in-person collection (Art. 16 I); **simplified** aviso with at least Art. 15 fractions I–IV plus a link to the full aviso for electronic, optical, sound, visual or other technology collection (Art. 16 II).
- **ARCO rights (Arts. 21–34)**: determination within **20 business days** of receipt and execution within **15 business days** of communicating the response, extendable once for an equal period with justification (Art. 31; "Días" means business days, Art. 2 VIII). Free of charge (Art. 34).
- **Sensitive personal data (Art. 2 VI; Art. 8)**: racial or ethnic origin, present or future health status, genetic information, religious/philosophical/moral beliefs, political opinions and sexual preference — requires **express and written** consent (autograph signature, electronic signature or authentication mechanism) unless an Art. 9 exception applies. Biometrics are not listed.
- **Transfers (Arts. 2 XX, 35–36)**: third-party transfers require the aviso and purposes to be communicated to the recipient, a clause in the aviso stating whether the data subject accepts the transfer, and the recipient assumes the same obligations. Seven consent exceptions in Art. 36. Transfers to a **persona encargada** (Art. 2 XII) are not transfers under Art. 2 XX.
- **Breach notification (Art. 19)**: inform affected data subjects **immediately** of breaches that significantly affect their moral or patrimonial rights. No SABG notification deadline is set in the 2025 law.
- **Fines (Art. 59)**: warning; 100–160,000 UMA; 200–320,000 UMA; additional 100–320,000 UMA for persistent repeat; up to double for sensitive data. Civil and criminal liability is preserved (Arts. 61–64).

## Key Requirements — Aviso de Privacidad Delivery and Consent

```typescript
// worker/mexico-lfpdppp-consent.ts
interface ConsentRecord {
  subject_id: string;
  aviso_version: string;    // version hash of the published Aviso de Privacidad
  purposes: string[];
  sensitive_data: boolean;  // requires express and written consent (Art. 8)
  financial_data: boolean;  // requires express consent (Art. 7)
  consent_method: 'tacit' | 'express' | 'written';
  consented_at: string;     // ISO 8601
  ip_country: string;
}

export async function recordConsent(
  db: D1Database,
  record: ConsentRecord,
): Promise<void> {
  if (record.sensitive_data && record.consent_method !== 'written') {
    throw new Error('LFPDPPP Art. 8: sensitive personal data requires express and written consent');
  }
  if (record.financial_data && record.consent_method === 'tacit') {
    throw new Error('LFPDPPP Art. 7: financial or patrimonial data requires express consent');
  }

  // Append-only log: keep every consent event for the audit trail (Art. 29 designates a
  // data protection contact/department; the burden of proving consent falls on the controller).
  await db
    .prepare(
      `INSERT INTO mexico_consent_log
         (subject_id, aviso_version, purposes_json, sensitive_data, financial_data,
          consent_method, consented_at, ip_country)
       VALUES (?, ?, ?, ?, ?, ?, ?, ?)`,
    )
    .bind(
      record.subject_id,
      record.aviso_version,
      JSON.stringify(record.purposes),
      record.sensitive_data ? 1 : 0,
      record.financial_data ? 1 : 0,
      record.consent_method,
      record.consented_at,
      record.ip_country,
    )
    .run();
}

// Art. 7: consent may be revoked at any time without retroactive effect through the
// mechanisms set out in the aviso.
export async function revokeConsent(
  db: D1Database,
  subjectId: string,
  revokedAt: string = new Date().toISOString(),
): Promise<void> {
  await db
    .prepare(
      `UPDATE mexico_consent_log
       SET revoked_at = ?
       WHERE subject_id = ? AND revoked_at IS NULL`,
    )
    .bind(revokedAt, subjectId)
    .run();
}

// Serve the Aviso de Privacidad link on responses so electronic collection channels
// can reach the simplified notice and the full aviso required by Art. 16 II.
export function withAvisoHeader(response: Response, avisoUrl: string): Response {
  const headers = new Headers(response.headers);
  headers.set('X-Aviso-Privacidad', avisoUrl);
  return new Response(response.body, {
    status: response.status,
    statusText: response.statusText,
    headers,
  });
}
```

D1 schema:
```sql
CREATE TABLE IF NOT EXISTS mexico_consent_log (
  id             INTEGER PRIMARY KEY AUTOINCREMENT,
  subject_id     TEXT NOT NULL,
  aviso_version  TEXT NOT NULL,
  purposes_json  TEXT NOT NULL,
  sensitive_data INTEGER NOT NULL DEFAULT 0,
  financial_data INTEGER NOT NULL DEFAULT 0,
  consent_method TEXT NOT NULL CHECK (consent_method IN ('tacit','express','written')),
  consented_at   TEXT NOT NULL,
  ip_country     TEXT NOT NULL,
  revoked_at     TEXT
);
```

## ARCO Rights Handler (Arts. 21–34 LFPDPPP)

```typescript
// worker/mexico-lfpdppp-arco.ts
type ArcoType = 'acceso' | 'rectificacion' | 'cancelacion' | 'oposicion';

// Art. 2 VIII LFPDPPP: "Días" means días hábiles (business days). Pass the federal and
// state holiday calendar actually applicable to the responsible party.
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

export async function handleArcoRequest(
  db: D1Database,
  subjectId: string,
  type: ArcoType,
  holidays: ReadonlySet<string>,
  detail?: Record<string, string>,
): Promise<Response> {
  const receivedAt = new Date();
  // Art. 31: determination within 20 business days of receipt; manifest within 15
  // business days of the communication; both extendable once for an equal period.
  const responseDeadline = addBusinessDays(receivedAt, 20, holidays).toISOString();

  await db
    .prepare(
      `INSERT INTO mexico_arco_requests
         (subject_id, type, detail_json, requested_at, response_deadline,
          execution_deadline, extended_once, completed_at)
       VALUES (?, ?, ?, ?, ?, NULL, 0, NULL)`,
    )
    .bind(subjectId, type, JSON.stringify(detail ?? {}), receivedAt.toISOString(), responseDeadline)
    .run();

  if (type === 'acceso') {
    // Art. 31 requires prior accreditation of identity before delivering access.
    const rows = await db
      .prepare('SELECT * FROM personal_data WHERE subject_id = ?')
      .bind(subjectId)
      .all();
    return Response.json({ type: 'acceso', data: rows.results, response_deadline: responseDeadline });
  }

  if (type === 'cancelacion') {
    // Arts. 2 III and 24: cancellation triggers a blocking period (no processing, no
    // third-party access) followed by suppression once the limitation period ends; the
    // controller must notify the data subject and prior recipients.
    await db
      .prepare(
        `UPDATE personal_data SET blocked = 1, blocked_at = CURRENT_TIMESTAMP
         WHERE subject_id = ?`,
      )
      .bind(subjectId)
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
          `UPDATE personal_data_fields SET value = ?, updated_at = CURRENT_TIMESTAMP
           WHERE subject_id = ? AND field = ?`,
        )
        .bind(value, subjectId, field)
        .run();
    }
    return Response.json({ type: 'rectificacion', status: 'updated', fields: Object.keys(detail) });
  }

  if (type === 'oposicion') {
    // Art. 26: opposition for legitimate cause or automated processing without human
    // intervention producing undesired legal effects or a significant affectation.
    await db
      .prepare(
        `INSERT INTO mexico_opposition_log (subject_id, reason, registered_at)
         VALUES (?, ?, CURRENT_TIMESTAMP)
         ON CONFLICT(subject_id) DO UPDATE SET
           reason = excluded.reason,
           registered_at = CURRENT_TIMESTAMP`,
      )
      .bind(subjectId, detail?.reason ?? null)
      .run();
    return Response.json({ type: 'oposicion', status: 'registered' });
  }

  return Response.json({ error: 'invalid ARCO type' }, { status: 400 });
}
```

## Data Transfers and Encargados (Arts. 2 XX, 35–36 LFPDPPP)

```typescript
// worker/mexico-lfpdppp-transfers.ts
type TransferType = 'third_party' | 'encargada';
type TransferBasis = 'aviso_clause' | 'art36_exception' | 'encargada_instruction';

interface TransferRecord {
  recipient_name: string;
  recipient_country: string;
  purpose: string;
  recipient_type: TransferType;
  legal_basis: TransferBasis;
  // Art. 36 exceptions I–VII (only for third_party transfers without consent).
  exception_code?: 'I' | 'II' | 'III' | 'IV' | 'V' | 'VI' | 'VII';
  // Art. 35: the aviso must contain a clause on whether the data subject accepts the transfer.
  aviso_version?: string;
  titular_accepts_transfer?: boolean;
  // Documented instruction/confidentiality arrangement for an encargada (Art. 2 XII).
  agreement_ref?: string;
  effective_from: string;
}

export async function registerTransfer(
  db: D1Database,
  transfer: TransferRecord,
): Promise<void> {
  if (transfer.recipient_type === 'encargada' && transfer.legal_basis !== 'encargada_instruction') {
    throw new Error('LFPDPPP Art. 2 XX: an encargada is not a third-party transfer');
  }
  if (transfer.recipient_type === 'third_party' && transfer.legal_basis === 'art36_exception'
      && !transfer.exception_code) {
    throw new Error('LFPDPPP Art. 36: exception code is required');
  }
  if (transfer.recipient_type === 'third_party' && transfer.legal_basis === 'aviso_clause'
      && (!transfer.aviso_version || transfer.titular_accepts_transfer === undefined)) {
    throw new Error('LFPDPPP Art. 35: record the aviso version and the transfer clause');
  }

  await db
    .prepare(
      `INSERT INTO mexico_transfer_register
         (recipient_name, recipient_country, purpose, recipient_type,
          legal_basis, exception_code, aviso_version, titular_accepts_transfer,
          agreement_ref, effective_from, created_at)
       VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, CURRENT_TIMESTAMP)`,
    )
    .bind(
      transfer.recipient_name,
      transfer.recipient_country,
      transfer.purpose,
      transfer.recipient_type,
      transfer.legal_basis,
      transfer.exception_code ?? null,
      transfer.aviso_version ?? null,
      transfer.titular_accepts_transfer === undefined ? null : (transfer.titular_accepts_transfer ? 1 : 0),
      transfer.agreement_ref ?? null,
      transfer.effective_from,
    )
    .run();
}
```

## Breach Notification (Art. 19 LFPDPPP — Notify Data Subjects Immediately)

```typescript
// worker/mexico-lfpdppp-breach.ts
interface BreachRecord {
  id: string;
  description: string;
  data_types: string[];
  affected_count: number;
  significant_rights_impact: boolean; // moral or patrimonial rights significantly affected
}

export async function recordBreach(db: D1Database, breach: BreachRecord): Promise<void> {
  await db
    .prepare(
      `INSERT INTO mexico_breach_log
         (id, description, data_types_json, affected_count,
          significant_rights_impact, discovered_at, titular_notified_at)
       VALUES (?, ?, ?, ?, ?, CURRENT_TIMESTAMP, NULL)`,
    )
    .bind(
      breach.id,
      breach.description,
      JSON.stringify(breach.data_types),
      breach.affected_count,
      breach.significant_rights_impact ? 1 : 0,
    )
    .run();
}

// Art. 19: notify affected data subjects immediately so they can defend their rights.
// The 2011 Reglamento (Arts. 63–65) details the notice content where still consistent:
// nature of the breach, data compromised, recommendations, corrective actions, and
// information channels.
export async function markTitularesNotified(
  db: D1Database,
  id: string,
  noticeContent: Record<string, unknown>,
): Promise<void> {
  await db
    .prepare(
      `UPDATE mexico_breach_log
       SET titular_notified_at = CURRENT_TIMESTAMP, notice_content_json = ?
       WHERE id = ?`,
    )
    .bind(JSON.stringify(noticeContent), id)
    .run();
}

export async function alertUnnotifiedBreaches(db: D1Database): Promise<void> {
  const pending = await db
    .prepare(
      `SELECT id, discovered_at FROM mexico_breach_log
       WHERE significant_rights_impact = 1 AND titular_notified_at IS NULL`,
    )
    .all();

  for (const row of pending.results) {
    console.error(`[LFPDPPP Art. 19] URGENT: data subjects not yet notified for breach ${row.id}`);
  }
}
```

D1 schema additions:
```sql
CREATE TABLE IF NOT EXISTS mexico_arco_requests (
  id                INTEGER PRIMARY KEY AUTOINCREMENT,
  subject_id        TEXT NOT NULL,
  type              TEXT NOT NULL CHECK (type IN ('acceso','rectificacion','cancelacion','oposicion')),
  detail_json       TEXT NOT NULL DEFAULT '{}',
  requested_at      TEXT NOT NULL,
  response_deadline TEXT NOT NULL,   -- 20 business days from receipt (Art. 31)
  responded_at      TEXT,
  execution_deadline TEXT,           -- 15 business days from communication (Art. 31)
  extended_once     INTEGER NOT NULL DEFAULT 0, -- one equal extension permitted
  completed_at      TEXT
);
CREATE TABLE IF NOT EXISTS mexico_opposition_log (
  subject_id    TEXT PRIMARY KEY,
  reason        TEXT,
  registered_at TEXT NOT NULL
);
CREATE TABLE IF NOT EXISTS mexico_transfer_register (
  id                      INTEGER PRIMARY KEY AUTOINCREMENT,
  recipient_name          TEXT NOT NULL,
  recipient_country       TEXT NOT NULL,
  purpose                 TEXT NOT NULL,
  recipient_type          TEXT NOT NULL CHECK (recipient_type IN ('third_party','encargada')),
  legal_basis             TEXT NOT NULL CHECK (legal_basis IN ('aviso_clause','art36_exception','encargada_instruction')),
  exception_code          TEXT,
  aviso_version           TEXT,
  titular_accepts_transfer INTEGER,
  agreement_ref           TEXT,
  effective_from          TEXT NOT NULL,
  created_at              TEXT NOT NULL
);
CREATE TABLE IF NOT EXISTS mexico_breach_log (
  id                       TEXT PRIMARY KEY,
  description              TEXT NOT NULL,
  data_types_json          TEXT NOT NULL,
  affected_count           INTEGER NOT NULL DEFAULT 0,
  significant_rights_impact INTEGER NOT NULL DEFAULT 0,
  discovered_at            TEXT NOT NULL,
  titular_notified_at      TEXT,
  notice_content_json      TEXT
);
```

## Anti-patterns
- **Serving only a full aviso for electronic collection** — Art. 16 II requires the simplified notice (at least Art. 15 I–IV) plus the site where the full aviso can be consulted. Do not treat simplified notices as limited to SMS or physical channels.
- **Treating a persona encargada as a third-party transfer** — Art. 2 XX excludes the encargada from "transferencia"; Art. 35 applies to third-party transfers, and no statute requires a signed Data Processing Agreement for the encargada relationship.
- **Processing sensitive data without express and written consent** — Art. 8 requires express written consent (autograph or electronic signature or authentication mechanism) unless an Art. 9 exception applies; there is no legitimate-interest basis.
- **Counting ARCO deadlines in calendar days or starting the clock on validation** — Art. 2 VIII defines "Días" as business days, Art. 31 counts from receipt, and each period is extendable once for an equal period.
- **Reporting a private-sector breach to SABG on a 3-business-day clock instead of notifying data subjects** — the 2025 LFPDPPP Art. 19 requires immediate notice to affected data subjects who suffer a significant affectation of their moral or patrimonial rights; no regulator deadline is set in the private-party law.

## Gotchas
- **Business days** (días hábiles) exclude weekends and applicable federal and state holidays; the code requires a holiday calendar rather than a calendar-day approximation. Art. 2 VIII.
- The **Cancelación** right results in **blocking first**, not immediate deletion; suppression follows once the limitation period of the actions arising from the legal relationship ends, and the controller must notify the data subject and prior recipients (Arts. 2 III and 24).
- **No adequacy list**: third-party transfers rest on the Art. 35 aviso clause/consent route or an Art. 36 exception; no SABG authorisation or adequacy assessment applies.
- **Aviso versioning**: a material change of purpose requires a new aviso and new consent (Art. 11). Track aviso versions and consent revocations per subject.
- **Reglamento status**: the 2011 Reglamento remains listed by the Cámara de Diputados but was issued under the abrogated 2010 law; Transitorio Décimo Segundo ordered adequate regulations within 90 natural days. Confirm its supplemental application with counsel until a replacement is published.

## Verification
```bash
# ARCO requests approaching their response deadline (next 5 days)
wrangler d1 execute compliance-db \
  --command "SELECT subject_id, type, requested_at, response_deadline FROM mexico_arco_requests
             WHERE completed_at IS NULL
               AND response_deadline < datetime('now', '+5 days')
               AND response_deadline > datetime('now')
             ORDER BY response_deadline;"

# Significant-rights breaches with no data-subject notification recorded
wrangler d1 execute compliance-db \
  --command "SELECT id, discovered_at FROM mexico_breach_log
             WHERE significant_rights_impact = 1 AND titular_notified_at IS NULL;"

# Sensitive-data consents without 'written' method
wrangler d1 execute compliance-db \
  --command "SELECT subject_id, consent_method FROM mexico_consent_log
             WHERE sensitive_data = 1 AND consent_method != 'written' AND revoked_at IS NULL;"

# Third-party transfers missing an Art. 36 exception or the Art. 35 aviso clause
wrangler d1 execute compliance-db \
  --command "SELECT id, recipient_name, legal_basis FROM mexico_transfer_register
             WHERE recipient_type = 'third_party'
               AND ((legal_basis = 'art36_exception' AND exception_code IS NULL)
                 OR (legal_basis = 'aviso_clause' AND aviso_version IS NULL));"
```

## Related
- [GDPR data subject rights API](gdpr-data-subject-rights-api.md)
- [GDPR consent management on Cloudflare Workers](gdpr-consent-management-cloudflare-workers.md)
- [Cross-border data transfer on Cloudflare Workers](cross-border-data-transfer-cloudflare-workers.md)
- [Automated data retention and deletion on Workers](data-retention-automated-deletion-workers.md)
- [Argentina PDAPA data localisation on Workers](argentina-pdpa-data-localization-workers.md)
- [Peru LPDP personal data compliance on Workers / D1](peru-lpdp-workers-d1.md)

## Sources
- LFPDPPP 2025, consolidated text (last reform DOF 14-11-2025), Cámara de Diputados: https://www.diputados.gob.mx/LeyesBiblio/pdf/LFPDPPP.pdf
- DOF decree of 20 March 2025 (evening edition): https://dof.gob.mx/nota_detalle_popup.php?codigo=5752650
- DOF evening edition PDF, 20 March 2025: https://dof.gob.mx/abrirPDF.php?anio=2025&archivo=20032025-VES.pdf&repo=repositorio/
- LFPDPPP reform history, Cámara de Diputados: https://www.diputados.gob.mx/LeyesBiblio/ref/lfpdppp.htm
- Reglamento de la LFPDPPP (2011, issued under the abrogated 2010 law), Cámara de Diputados: https://www.diputados.gob.mx/LeyesBiblio/regley/Reg_LFPDPPP.pdf
- Secretaría Anticorrupción y Buen Gobierno: https://www.gob.mx/anticorrupcion
- Cloudflare D1: https://developers.cloudflare.com/d1/
