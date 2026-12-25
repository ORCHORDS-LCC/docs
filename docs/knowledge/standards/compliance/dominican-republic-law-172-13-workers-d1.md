# Dominican Republic Law 172-13: Personal Data Compliance in Workers + D1

Date: 2026-08-23 / Author: example.com / Status: production

---

## Status correction

Corrected on 2026-12-25 against Ley No. 172-13 (promulgated 13 December 2013, G.O. No. 10737 of 15 December 2013).

Earlier revisions said Law 172-13 was enacted on 13 January 2013, that it is supervised by a National Office for Data Protection ("ONAP") under the Attorney General's office, that Arts. 27–32 require registering every database with ONAP, that violations carry fines up to DOP 150,000, that Art. 9 requires written consent for sensitive data, that Arts. 15–26 give five working days to answer ARCO rights, that Art. 34 prohibits transfers to countries without adequate protection with an ONAP-approved adequacy list, and that Art. 72 criminalises aggravated violations involving sensitive data. Corrected positions:

- **No general data-protection authority exists.** Law 172-13 does not create a data-protection regulator: credit bureaus (Sociedades de Información Crediticia, SIC) are supervised by the Superintendencia de Bancos (Arts. 41–43 and 81), and consumer matters fall to Pro Consumidor under Ley 358-05. There is no "ONAP" register, adequacy list or authorisation. The `onap.gob.do` and `procuraduria.gob.do` sources are removed.
- The law was promulgated on **13 December 2013** and published in G.O. 10737 of **15 December 2013**; it applies to personal data in public or private databases throughout the national territory (Arts. 1–3).
- Consent (Art. 5(4)) is prior, free, express and conscious, in writing or another equivalent form; Art. 27 lists the exceptions (public sources; State functions or legal obligation; marketing lists limited to biographical data; contractual, employment, professional or scientific relationship; SIC operations; law; between State bodies; public-health emergencies; anonymised data). Art. 75 prohibits forcing anyone to supply sensitive data; Art. 76 requires express **written** consent for sensitive data (political opinions, religious, philosophical or moral convictions, union affiliation, health and sexual life); Art. 77 restricts criminal-offence data to files opened after the opening of trial (*apertura a juicio*).
- Rights (Arts. 7–16): access is answered within **5 business days** of a personal request or *acte d'huissier* (Art. 10); rectification, update or suppression within **10 business days** of the claim or notice of error (Arts. 8 and 14); in a transfer or assignment, the correction or suppression must be notified to the assignee within **5 business days** (Art. 8); cancellation leads to blocking of the data (Art. 15); damages are recoverable under common law (Art. 16).
- Transfers (Art. 80): international transfer of data to countries or international organisations, where the data subject's consent is required, may be made only in the nine listed cases (free and conscious authorisation or law permitted; medical exchange; banking or stock transfers; international treaties; intelligence cooperation; contract or pre-contract measures; legally required public interest or judicial proceedings; international judicial assistance; request from an international body with a legitimate interest from a public registry). There is no adequacy list or authority approval.
- Sanctions: Art. 81 administrative sanctions for SIC are imposed by the Superintendencia de Bancos (10–100 salarios mínimos); Art. 84 (10–50 salarios mínimos); Art. 85 civil; Art. 86 criminal (10–50 salarios mínimos; 6 months–2 years where a credit report is used to commit an offence; 10–100 salarios mínimos for a different use); Art. 87 (20–100 salarios mínimos and 6 months–2 years if used for an offence); Art. 88 (6 months–2 years and 100–150 salarios mínimos for violating the law or disclosing a credit report). Art. 6(22) defines *salario mínimo* as the lowest national minimum wage in the private, non-sectorised industrial, commercial and services sector. The DOP 150,000 figure is removed.
- There is no general database-registration mandate in Law 172-13; only credit bureaus are authorised and supervised by the Superintendencia de Bancos (Arts. 41–43), and no "ONAP" exists. The `logOnapRegistration` code is replaced by consent, rights and transfer records.

---

## Symptom / Use-case

Example processes personal data of Dominican Republic residents and must comply with Ley No. 172-13 on personal data protection. There is no general data-protection regulator; the Superintendencia de Bancos supervises credit bureaus, and the law combines civil, criminal and (for credit bureaus) administrative sanctions. Workers handle rights request routing; D1 stores consent records, rights requests and transfer logs.

---

## Context

Ley 172-13 (promulgated 13 December 2013, G.O. No. 10737 of 15 December 2013) applies to personal data in public and private databases and throughout the national territory (Arts. 1–3). Key pillars:

- **Consent** (Art. 5(4)): prior, free, express and conscious, in writing or equivalent form, subject to the Art. 27 exceptions.
- **Sensitive data** (Arts. 6(8), 6(31), 75–76): racial or ethnic origin, political opinions, religious, philosophical or moral convictions, union affiliation, health and sexual life. No one may be forced to supply them; processing requires express written consent or another Art. 75 exception (statistical or scientific purposes with anonymised data). Criminal-offence data is covered separately by Art. 77.
- **Rights** (Arts. 7–16): access within 5 business days (Art. 10); rectification, update or suppression within 10 business days (Arts. 8 and 14); notice to an assignee within 5 business days (Art. 8); blocking on cancellation (Art. 15); damages under common law (Art. 16).
- **Transfers** (Art. 80): only for the nine listed purposes (consent or law, medical, banking/stock, treaties, intelligence, contract, public interest/judicial, judicial assistance, international body public registry).
- **Enforcement**: Superintendencia de Bancos for credit bureaus (Art. 81); criminal and civil sanctions in Arts. 84–88.

---

## Consent Capture (Art. 5(4), Art. 27, Arts. 75–76)

Art. 5(4) makes processing or assigning personal data unlawful without prior, free, express and conscious consent in writing or another equivalent form. Sensitive data under Art. 76 requires **express written** consent. Record the consent method and evidence, and record the Art. 27 exemption when consent is not required.

```typescript
// src/dr-compliance.ts
export interface Env {
  DB: D1Database;
}

export type ConsentMethod = "written" | "equivalent";

export async function recordDrConsent(
  env: Env,
  userId: string,
  purpose: string,
  isSensitive: boolean,
  method: ConsentMethod,
  consentText: string,
  ipAddress: string
): Promise<void> {
  // Art. 5(4): free, express, conscious consent in writing or equivalent form.
  // Art. 76: sensitive data requires express WRITTEN consent.
  if (isSensitive && (method !== "written" || !consentText.trim())) {
    throw new Error(
      "Ley 172-13 Art. 76: sensitive data requires express written consent; " +
      "store the signed consent text or an equivalent written record."
    );
  }

  await env.DB.prepare(`
    INSERT INTO dr_consents
      (user_id, purpose, is_sensitive, consent_type, consent_text,
       consented_at, ip_address)
    VALUES (?, ?, ?, ?, ?, ?, ?)
  `).bind(
    userId,
    purpose,
    isSensitive ? 1 : 0,
    isSensitive ? "express_written" : "written_or_equivalent",
    consentText,
    new Date().toISOString(),
    ipAddress
  ).run();
}
```

```sql
CREATE TABLE IF NOT EXISTS dr_consents (
  id            INTEGER PRIMARY KEY AUTOINCREMENT,
  user_id       TEXT NOT NULL,
  purpose       TEXT NOT NULL,
  is_sensitive  INTEGER NOT NULL DEFAULT 0,
  consent_type  TEXT NOT NULL,   -- 'express_written' for sensitive, else 'written_or_equivalent'
  consent_text  TEXT NOT NULL,   -- exact notice or signed reference
  exemption     TEXT,            -- Art. 27 exception, when consent is not required
  consented_at  TEXT NOT NULL,
  ip_address    TEXT
);
```

---

## Rights Request Handler (Arts. 7–16)

Law 172-13 recognises access, rectification, cancellation/suppression and opposition (Art. 8 heading), with access answered within **5 business days** (Art. 10) and rectification, update or suppression within **10 business days** of the claim or notice of error (Arts. 8 and 14). On cancellation, Art. 15 requires the data to be blocked and retained only for the State during the limitation period. When a request involves data previously assigned or transferred, the controller must notify the assignee within **5 business days** (Art. 8).

```typescript
// src/dr-rights.ts
type DrRight = "access" | "rectification" | "cancellation" | "opposition";

const DR_RESPONSE_BDAYS: Record<DrRight, number> = {
  access: 5,         // Art. 10
  rectification: 10, // Arts. 8 and 14
  cancellation: 10,  // Arts. 8 and 14
  opposition: 10,    // Art. 8 heading lists opposition; no separate period, so use the Art. 8 reclamo period
};

const DR_ASSIGNEE_NOTICE_BDAYS = 5; // Art. 8

function addDays(iso: string, days: number): string {
  const d = new Date(iso);
  d.setUTCDate(d.getUTCDate() + days); // calendar proxy; use a DR business-day calendar in production (Art. 6(32))
  return d.toISOString();
}

export async function createDrRequest(
  env: Env,
  req: { type: DrRight; subject_id: string; subject_email: string; detail?: string; received_at: string }
): Promise<{ request_id: number; deadline: string; assignee_notice_deadline: string }> {
  const deadline = addDays(req.received_at, DR_RESPONSE_BDAYS[req.type]);
  const assigneeNoticeDeadline = addDays(req.received_at, DR_ASSIGNEE_NOTICE_BDAYS);

  const result = await env.DB.prepare(`
    INSERT INTO dr_rights_requests
      (type, subject_id, subject_email, detail, received_at, deadline, assignee_notice_deadline, status)
    VALUES (?, ?, ?, ?, ?, ?, ?, 'pending')
    RETURNING id
  `).bind(
    req.type,
    req.subject_id,
    req.subject_email,
    req.detail ?? null,
    req.received_at,
    deadline,
    assigneeNoticeDeadline
  ).first<{ id: number }>();

  return {
    request_id: result!.id,
    deadline,
    assignee_notice_deadline: assigneeNoticeDeadline,
  };
}

export async function handleCancellationRequest(
  env: Env,
  subjectId: string,
  requestId: number
): Promise<void> {
  // Art. 15: cancellation leads to blocking; retain only what the State may need
  // during the limitation period. Anonymise the user-facing row and keep a blocked marker.
  await env.DB.batch([
    env.DB.prepare(`
      UPDATE users
      SET email = 'deleted+' || id || '@redacted.invalid',
          name = 'REDACTED',
          phone = NULL,
          address = NULL,
          blocked = 1,
          deleted_at = ?
      WHERE id = ?
    `).bind(new Date().toISOString(), subjectId),

    env.DB.prepare(`
      UPDATE dr_rights_requests
      SET status = 'completed', completed_at = ?
      WHERE id = ?
    `).bind(new Date().toISOString(), requestId),
  ]);
}
```

---

## International Transfers (Art. 80)

Law 172-13 has no adequacy list, no authority authorisation and no BCR regime. Art. 80 permits international transfer, where the data subject's consent is required, only in the nine listed cases. Gate transfers on a documented Art. 80 basis and evidence, not on the destination country.

```typescript
// src/dr-transfer-gate.ts
export type DrTransferBasis =
  | "consent"              // Art. 80(1)
  | "medical"              // Art. 80(2)
  | "banking_stock"        // Art. 80(3)
  | "treaty"               // Art. 80(4)
  | "intelligence_coop"    // Art. 80(5)
  | "contract"             // Art. 80(6)
  | "public_interest"      // Art. 80(7)
  | "judicial_assistance"  // Art. 80(8)
  | "international_body";  // Art. 80(9)

export function assertDrTransferLawful(
  destinationIso2: string,
  basis: DrTransferBasis | null,
  evidence: string | null
): void {
  if (!basis || !evidence?.trim()) {
    throw new Error(
      `Ley 172-13 Art. 80: transfer to ${destinationIso2} requires one of the nine ` +
      `statutory bases and documented evidence (consent, contract, treaty, and so on).`
    );
  }
}

export async function logInternationalTransfer(
  env: Env,
  userId: string,
  destination: string,
  purpose: string,
  basis: DrTransferBasis,
  evidence: string
): Promise<void> {
  assertDrTransferLawful(destination, basis, evidence);
  await env.DB.prepare(`
    INSERT INTO dr_transfer_log
      (user_id, destination_country, purpose, legal_basis, evidence, transferred_at)
    VALUES (?, ?, ?, ?, ?, ?)
  `).bind(userId, destination, purpose, basis, evidence, new Date().toISOString()).run();
}
```

---

## Anti-patterns

- **Using ordinary consent for sensitive data.** Art. 76 requires express **written** consent (or an Art. 75 exception); criminal-offence data cannot be included until the opening of trial (Art. 77).
- **Assuming an ONAP registration or approval duty.** Law 172-13 creates no general data-protection authority; only credit bureaus are supervised by the Superintendencia de Bancos (Arts. 41–43 and 81).
- **Answering access in 10 days or rectification in 5.** Art. 10 gives **5 business days** for access, and Arts. 8 and 14 give **10 business days** for rectification or suppression; an assignee must be notified within **5 business days** (Art. 8).
- **Gating transfers on an adequacy list.** Art. 80 lists nine permitted bases; there is no adequacy decision or authority authorisation.
- **Ignoring the Art. 71 withdrawal/blocking right.** A data subject may request the withdrawal or blocking of their name from marketing databases at any time, and access in those cases is free of charge.

---

## Gotchas

- Law 172-13 covers automated and structured manual files (Art. 6(2)) and excludes personal/domestic files, intelligence files, deceased persons and legal-person or employee contact data (Art. 4).
- *Salario mínimo* is defined in Art. 6(22) as the lowest private-sector, non-sectorised minimum wage. Fines in Arts. 81–88 are expressed in salarios mínimos, and convictions can carry 6 months–2 years' imprisonment (Arts. 86–88).
- The law creates no general data-protection regulator. Credit bureaus are supervised by the Superintendencia de Bancos (Arts. 41–43 and 81); consumer complaints fall to Pro Consumidor under Ley 358-05.
- Consent to SIC credit-report queries must be express and written; users must keep the permission for six months (Art. 5(4)).
- Law 172-13 has no breach-notification duty. Do not invent a 72-hour or 15-day regulator notice.

---

## Verification

1. POST `type: "access"` and confirm `deadline` is 5 days after `received_at`; `rectification` and `cancellation` should be 10 days, with `assignee_notice_deadline` 5 days.
2. POST `type: "cancellation"` and confirm the user row is anonymised and `blocked = 1`, and the request is marked `completed`.
3. Call `recordDrConsent` with `isSensitive: true` and `method: "equivalent"`; confirm it throws. Call it with `method: "written"` and `consentText`; confirm `consent_type = 'express_written'`.
4. Call `assertDrTransferLawful('US', null, null)` and confirm it throws; call `logInternationalTransfer` with `basis: "contract"` and evidence, and confirm the `dr_transfer_log` row is written.

```sql
-- Rights requests approaching or past deadline
SELECT id, type, subject_email, received_at, deadline, status
FROM dr_rights_requests
WHERE status = 'pending'
  AND deadline <= DATE('now', '+2 days')
ORDER BY deadline ASC;

-- Sensitive data consents (must all be express_written)
SELECT user_id, purpose, consent_type, consented_at
FROM dr_consents
WHERE is_sensitive = 1
  AND consent_type != 'express_written';

-- International transfers lacking a legal basis or evidence
SELECT user_id, destination_country, transferred_at
FROM dr_transfer_log
WHERE legal_basis IS NULL OR legal_basis = '' OR evidence IS NULL OR evidence = '';
```

---

## Related

- [Cross-Border Data Transfer Mechanisms](cross-border-data-transfer-mechanisms.md)
- [GDPR Data Subject Rights API](gdpr-data-subject-rights-api.md)
- [Colombia Habeas Data Workers D1](colombia-habeas-data-workers-d1-compliance.md)
- [Costa Rica PRODHAB Data Protection Workers D1](costa-rica-prodhab-data-protection-workers-d1.md)
- [Uruguay Law 18331 Workers D1](uruguay-law-18331-workers-d1.md)

---

## Sources

- Ley No. 172-13 (G.O. No. 10737, 15 December 2013): https://www.presidencia.gob.do/sites/default/files/statics/transparencia/marco-legal/leyes/Ley-172-13.pdf
- Superintendencia de Bancos — Ley No. 172-13: https://sb.gob.do/regulacion/leyes/ley-no-172-13-proteccion-de-los-datos/
- Cámara de Diputados record: https://camaradediputados.gob.do/wpfd_file/no-ley-172-13-sobre-proteccion-de-datos-personales-de-fecha-13-de-diciembre-de-2013/
- Cloudflare D1 documentation: https://developers.cloudflare.com/d1/
- Cloudflare Workers documentation: https://developers.cloudflare.com/workers/
