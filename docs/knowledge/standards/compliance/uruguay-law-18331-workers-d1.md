# Uruguay Law 18.331 (Personal Data Protection) — Cloudflare Workers & D1

Date: 2026-08-23 / Author: example.com / Status: production

## Status correction

Corrected on 2026-12-25 against Ley N° 18.331 (2008) as amended (including Laws 18.719, 18.996, 19.355, 19.670, 19.924 and 20.075), Decreto 414/009, Decreto 64/020 (17 February 2020), and URCDP Resolutions 24/026 and 25/026 (signed 11 September 2026, published 18 November 2026).

Earlier revisions said consent must be "written or electronic" and could be revoked at any time; said sensitive data required only explicit consent; said all databases had to be registered with URCDP before use and renewed annually under Art. 22; said transfers could go to a hardcoded list of adequate countries or with URCDP authorisation; listed access, rectification, deletion and opposition with a 5-business-day SLA; said breach notification had no explicit statutory clock and that URCDP guidance differentiated 72 hours for significant incidents and 7 days for minor ones; and said an "oppose" right under Art. 13 covered direct marketing. Corrected positions:

- **Consent (Art. 9; Art. 17)**: processing is lawful when the titular gives consent that is free, prior, express and informed, and **must be documented** ("el que deberá documentarse"); if given with other declarations it must appear expressly and prominently after prior notice of the Art. 13 information. There is no general statutory "written or electronic" formulation in Art. 9 and no general "revocable at any time" clause in it: Art. 17 makes prior consent for **communications** revocable, Art. 15 provides suppression, and Art. 21 provides withdrawal or blocking from advertising databases. Art. 9 exceptions: A public sources; B State functions or legal obligation; C limited identity lists (name, ID, nationality, domicile, date of birth, etc.); D contractual, scientific or professional relationship necessary for its development; E purely personal, individual or domestic use by a natural person.
- **Sensitive data (Art. 4 E; Art. 18; Art. 18-BIS)**: racial or ethnic origin, political preferences, religious or moral convictions, union affiliation, health and sexual life. Art. 18 prohibits forcing anyone to provide sensitive data; processing requires **express and written consent** and is allowed only for general-interest reasons authorised by law or legal mandate, or statistical/scientific purposes if dissociated. It bars creating databases storing sensitive data except for political parties, unions, churches or religious confessions, and associations or foundations for political, religious, philosophical or union purposes for their members, with communications always requiring prior consent. Criminal, civil or administrative offence data may be processed only by competent public authorities under the law. **Art. 18-BIS** (Law 19.924) allows biometric data processing under Art. 9 conditions after a **DPIA**.
- **Database registration (Arts. 28–29; Decreto 414/009 Arts. 15–20)**: every public or private database must be registered in the URCDP Registry; private creation, modification and suppression are registered per Art. 29. Decreto 414/009 Art. 17 requires existing databases to register within 90 days from the decree's publication and new databases **within 90 days from the start of activities**; Art. 19 sets the registration date as the URCDP resolution; Art. 20 requires the registry to be kept updated, with updates communicated quarterly. There is **no annual renewal** and no "before use" precondition; the old Art. 22 citation is withdrawn (Art. 22 concerns credit-information databases).
- **Rights (Arts. 13–17 and 21)**: Art. 13 prior information (purpose and recipients; existence, identity and domicile of the database; whether answers are mandatory or optional, especially for sensitive data; consequences; rights under Arts. 14–16; international transfers; and, for automated processing under Art. 16, the evaluation criteria, processes applied and technology solution or program used, per Law 20.075); where data was not collected directly from the titular, Art. 13 requires the information within **5 business days** of request. Art. 14 access, with prior identity accreditation, free every six months unless a renewed legitimate interest is shown, provided within **5 business days**, clear, without codes, with an explanation in accessible language, the complete record, and in the medium chosen by the titular (written, electronic, telephone, image or other). Art. 15 rectification, update, inclusion or suppression within **5 business days**; if refused or not answered, habeas data; deletion cases A–C (harm to third-party legitimate rights or interests, obvious error, breach of a legal obligation); the recipient must be notified within the **fifth business day** of the rectification, inclusion or suppression; free of charge. Art. 16 right to challenge decisions with significant legal effects based on automated processing that evaluates personal aspects (work performance, credit, reliability, conduct, etc.) and to obtain information on the evaluation criteria and the program used. Art. 21 governs **advertising databases** (addresses, mailing, advertising, commercial prospecting, sale or similar activities): data may be processed where they appear in publicly accessible documents, were provided by the titular, or were obtained with consent; access is free of charge; and the titular may at any time request the **withdrawal or blocking** of their data from those databases. Art. 17 communications require prior consent (revocable) and notice of the purpose and recipient; the recipient is subject to the same obligations and the emitter is jointly liable. The earlier "opposition under Art. 13" claim is withdrawn.
- **International transfers (Art. 23)**: transfers to countries or international organisations without an adequate level of protection under international or regional standards are prohibited; exceptions 1–5 (judicial cooperation; medical or public-health exchange; banking or stock-exchange activity; international treaties; intelligence cooperation against crime, terrorism or drug trafficking) and A–F (unequivocal consent; contract or pre-contract; contract in the interest of the titular with a third party; important public interest or legal claims; vital interest; public register under law). The URCDP may authorise transfers to non-adequate countries where the controller offers sufficient guarantees, which may derive from appropriate contractual clauses. **There is no Uruguayan statutory adequate-country list**; the hardcoded set (`EU`, `GB`, `CH`, `NO`, `IS`, `LI`, `CA`, `NZ`, `AR`, `BR`) is withdrawn. The European Commission's adequacy page lists Uruguay as providing adequate protection (Decision 2012/484/EU).
- **Breach notification (Decreto 64/020 Arts. 3–4; Res. 25/026)**: controllers must adopt technical and organisational measures; on detection of an incident (disclosure, destruction, loss, accidental or illegal alteration, unauthorised communication or access) they must start procedures to minimise its impact within the **first 24 hours** (Art. 3). The controller must notify the URCDP of a security breach affecting data protection within a maximum of **72 hours** of learning of it, with relevant information such as the certain or estimated date of occurrence, its nature, the personal data affected and possible impacts; the encargado must inform the controller immediately; the controller must notify affected titulares in clear and simple language where they suffer a **significant affectation of their rights**; after resolution, a detailed final report must be sent to the URCDP (Art. 4). Res. 25/026 classifies late notification (after 72 hours) and failure to send the final report as **leve** (B.6, B.8). The earlier "no explicit statutory clock / 72h-7d split" is withdrawn.
- **DPO (Decreto 64/020 Arts. 10–15)**: mandatory for (a) public entities (state or non-state, and private entities totally or partially state-owned); (b) private entities processing sensitive data as their main business; (c) private entities processing large volumes — **more than 35,000 persons** (Art. 10). A single DPO is allowed for groups or affine entities and for several public entities in the same administrative structure (Art. 15); the DPO may be internal (non-exclusive) or external, must act with technical autonomy and receive no instructions, and must maintain confidentiality (Arts. 12–13). Designation, cessation or resignation must be communicated to the URCDP within **90 days** (Art. 14); a legal-person DPO must notify its governance composition (Art. 12). Res. 25/026 classifies failure to communicate designation or modification as **muy leve** (A.2), failure to designate when required as **grave** (C.13), and failure to designate when required by the URCDP as **muy grave** (D.11). The old card omitted the DPO regime.
- **DPIA and proactive responsibility (Law Art. 12; Decreto 64/020 Arts. 5–9)**: controllers must adopt and document proactive measures, privacy by design and by default, and conduct a **prior DPIA** where processing may (a) use sensitive data as the main business; (b) permanently or stably process specially protected data or offence data; (c) evaluate personal aspects to create or use profiles (work performance, economic situation, health, preferences or interests, reliability of behaviour, solvency, location); (d) involve groups in a special situation of vulnerability, especially minors or persons with disabilities; (e) involve large volumes; (f) transfer data to countries or international organisations without an adequate level of protection; or (g) other cases determined by the URCDP (Art. 6). Existing treatments covered by Art. 6 had **one year** from the decree's publication to complete a DPIA. Where a DPIA reveals a potential significant risk, the controller must inform the URCDP with detailed measures and timelines (Art. 6). Art. 7 sets minimum DPIA content (systematic description and purpose; compliance evaluation; risks to data subjects; security measures and proof). Res. 24/026 (published 18 November 2026) addresses transparency and proactive responsibility for automated decisions and AI under Arts. 13(G), 16 and 34(I), requiring information on criteria, processes and technology, incorporation of those disclosures and a DPIA within **six months of publication** (by 18 May 2027), and avoiding profiling of minors without justified cause.
- **Sanctions (Law Art. 35; Decreto 64/020 Art. 16; Res. 25/026)**: observation; apercibimiento; fine up to **500,000 UI**; suspension of the database for **5 days**; and closure of the database through the corresponding court proceeding (Art. 35). The Executive Council imposes sanctions for decree breaches under Art. 16. Res. 25/026 (signed 11 September 2026, published 18 November 2026) sets a non-taxative classification (muy leve, leve, grave, muy grave) and fine bands: leves with antecedents — minimum 100–3,000 UI, medium 3,001–6,000 UI, maximum 6,001–12,000 UI; graves — 12,001–30,000 / 31,001–60,000 / 60,001–90,000 UI; muy graves — 90,001–150,000 / 150,001–300,000 / 300,001–500,000 UI (numeral 4). Observation applies to muy leve; apercibimiento to leve without antecedents; a fine to leve with antecedents, grave and muy grave; suspension or closure to muy grave where a fine is insufficient. Mitigating factors include cooperation and remedial measures; aggravating factors include risk to life, large volumes, personal impact, lack of cooperation and obstruction. Late breach notice (after 72 hours) and missing final report are leve (B.6, B.8); missing DPIA is grave (C.15); collecting or processing sensitive data without express written consent or biometric data without a DPIA is muy grave (D.3, D.4); transfers to non-adequate countries outside Art. 23 are muy grave (D.7).

---

## Symptom / Use-case

Your platform serves users in Uruguay and must comply with **Ley N° 18.331 de Protección de Datos Personales y Acción de Habeas Data** (2008), its implementing Decrees 414/009 and 64/020 (17 February 2020), and URCDP Resolutions 24/026 and 25/026, under the **Unidad Reguladora y de Control de Datos Personales (URCDP)**. Uruguay holds an EU Commission adequacy decision (2012), which simplifies EU→UY transfers; it does not remove Uruguayan registration, DPO, DPIA or breach duties. This article covers database registration tracking, consent and advertising blocklists, habeas data rights, transborder transfer controls, breach reporting and DPO/DPIA records using Cloudflare Workers, D1, R2 and KV.

## Context

Uruguay Law 18.331 is one of the strongest privacy frameworks in Latin America and the first in the region to earn EU adequacy:

- **Consent (Art. 9)**: free, prior, express and informed, and **documented**; express and prominent when given with other declarations; prior Art. 13 information. Communications consent is revocable (Art. 17).
- **Sensitive data (Arts. 4 E, 18, 18-BIS)**: racial/ethnic origin, political preferences, religious or moral convictions, union affiliation, health, sexual life — requires **express and written** consent and is barred from databases except for listed organisations; biometric data require a DPIA.
- **Advertising databases (Art. 21)**: specific rules for advertising/prospecting data; the titular may request withdrawal or blocking at any time and has free access.
- **Database registration (Arts. 28–29; Decreto 414/009 Arts. 15–20)**: all public and private databases register with the URCDP; new databases within 90 days of starting activities; updates communicated quarterly; no annual renewal.
- **Transborder transfers (Art. 23)**: permitted to countries or organisations with an adequate level of protection, or with URCDP authorisation backed by sufficient guarantees, or under the listed exceptions; no statutory adequate-country list.
- **Data subject rights (Arts. 13–16)**: information, access, rectification/update/inclusion, suppression and challenge to automated decisions — 5 business days for the Art. 13–15 steps; Art. 16 challenge; habeas data if refused.
- **Breach notification (Decreto 64/020 Arts. 3–4)**: begin minimising impact within **24 hours**; notify URCDP within **72 hours**; notify affected titulares on significant affectation; send a final report.
- **DPO (Decreto 64/020 Arts. 10–15)**: public entities, sensitive-data main business, and databases over 35,000 persons; notify URCDP within 90 days; Res. 24/026 sets a six-month implementation window for automated-decision disclosures and DPIA (by 18 May 2027).
- **Sanctions (Art. 35; Res. 25/026)**: observation, apercibimiento, fines up to 500,000 UI, 5-day suspension and court-ordered closure; fine bands in UI from Res. 25/026 numeral 4.

---

## 1. Database Registration Tracking in KV

```typescript
// src/compliance/uy-db-registry.ts
import type { Env } from "../types";

interface URCDPRegistration {
  registrationNumber: string;
  databaseName: string;
  purposes: string[];
  dataCategories: string[];
  filedAt: string;               // date of filing under Decreto 414/009 Art. 17
  registeredAt?: string;         // URCDP resolution date (Art. 19)
  lastUpdateCommunicatedAt: string; // quarterly updates (Art. 20)
  status: "filed" | "registered" | "update_pending";
}

export async function recordURCDPRegistration(
  reg: URCDPRegistration,
  env: Env
): Promise<void> {
  // No annual renewal and no expiry TTL: Ley 18.331 Art. 29 and Decreto 414/009
  // Art. 20 require the registration to be kept current (updates communicated quarterly).
  await env.UY_COMPLIANCE_KV.put(
    `uy:db-reg:${reg.databaseName}`,
    JSON.stringify(reg)
  );
}

export async function assertDatabaseFiled(
  databaseName: string,
  env: Env
): Promise<void> {
  const reg = await env.UY_COMPLIANCE_KV.get(`uy:db-reg:${databaseName}`);
  if (!reg) {
    throw new Error(
      `UY_URCDP_NOT_FILED: Database "${databaseName}" has no URCDP registration record.`
    );
  }
}
```

> Decreto 414/009 Art. 17: new databases must be registered within **90 days from the start of activities**; existing databases had 90 days from the decree's publication. Art. 19: the registration date is the date of the URCDP resolution. Art. 20: keep the registry updated and communicate modifications quarterly.

---

## 2. Consent Collection and Advertising Blocklist

```typescript
// src/routes/uy-consent.ts
import type { Env } from "../types";

interface UYConsentPayload {
  userId: string;
  email: string;
  purposes: string[];
  sensitiveCategories?: string[];   // Art. 18: express and written consent
  biometricData?: boolean;          // Art. 18-BIS: DPIA required
  consentVersion: string;
  documentationRef: string;         // Art. 9: consent must be documented
  writtenSensitiveConsentRef?: string; // evidence of Art. 18 written consent
  dpiaRef?: string;                 // Art. 18-BIS DPIA for biometric data
}

export async function collectUYConsent(
  request: Request,
  env: Env
): Promise<Response> {
  const body = await request.json<UYConsentPayload>();

  if (!body.documentationRef) {
    return new Response(
      JSON.stringify({ error: "UY_ART9_CONSENT_DOCUMENTATION_REQUIRED" }),
      { status: 422 }
    );
  }
  if (body.sensitiveCategories && body.sensitiveCategories.length > 0
      && !body.writtenSensitiveConsentRef) {
    return new Response(
      JSON.stringify({ error: "UY_ART18_WRITTEN_SENSITIVE_CONSENT_REQUIRED" }),
      { status: 422 }
    );
  }
  if (body.biometricData && !body.dpiaRef) {
    return new Response(
      JSON.stringify({ error: "UY_ART18BIS_DPIA_REQUIRED" }),
      { status: 422 }
    );
  }

  const now = new Date().toISOString();
  await env.DB.prepare(
    `INSERT INTO uy_consent_log
       (user_id, email, purposes, sensitive_categories, consent_version,
        documentation_ref, written_sensitive_consent_ref, dpia_ref,
        consented_at, withdrawn_at)
     VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, NULL)
     ON CONFLICT(user_id) DO UPDATE SET
       purposes = excluded.purposes,
       sensitive_categories = excluded.sensitive_categories,
       consent_version = excluded.consent_version,
       documentation_ref = excluded.documentation_ref,
       written_sensitive_consent_ref = excluded.written_sensitive_consent_ref,
       dpia_ref = excluded.dpia_ref,
       consented_at = excluded.consented_at,
       withdrawn_at = NULL`
  )
    .bind(
      body.userId,
      body.email,
      JSON.stringify(body.purposes),
      JSON.stringify(body.sensitiveCategories ?? []),
      body.consentVersion,
      body.documentationRef,
      body.writtenSensitiveConsentRef ?? null,
      body.dpiaRef ?? null,
      now
    )
    .run();

  return new Response(JSON.stringify({ ok: true, consentedAt: now }), {
    status: 201,
  });
}

// Art. 21: the titular may at any time request the withdrawal or blocking of their
// data from advertising/prospecting databases. Check this blocklist before any
// outbound marketing communication.
export async function requestAdvertisingWithdrawal(
  userId: string,
  env: Env
): Promise<void> {
  await env.DB.prepare(
    `INSERT INTO uy_marketing_blocklist (user_id, blocked_at, source)
     VALUES (?, datetime('now'), 'art21_request')
     ON CONFLICT(user_id) DO UPDATE SET
       blocked_at = CURRENT_TIMESTAMP,
       source = 'art21_request'`
  )
    .bind(userId)
    .run();
}

export async function isMarketingBlocked(userId: string, env: Env): Promise<boolean> {
  const row = await env.DB.prepare(
    `SELECT 1 AS blocked FROM uy_marketing_blocklist WHERE user_id = ?`
  )
    .bind(userId)
    .first<{ blocked: number }>();
  return row?.blocked === 1;
}
```

---

## 3. Habeas Data Rights Handler (5-Business-Day SLA)

```typescript
// src/routes/uy-dsr.ts
import type { Env } from "../types";

type UYRightAction =
  | "information"          // Art. 13 (data not collected directly: 5 business days)
  | "access"               // Art. 14 (5 business days)
  | "rectification"        // Art. 15 (5 business days)
  | "update_inclusion"     // Art. 15 (5 business days)
  | "suppression"          // Art. 15 (5 business days)
  | "automated_evaluation"; // Art. 16 (challenge automated decisions/criteria)

// Art. 15 refers to "días hábiles"; supply the applicable Uruguayan holiday calendar.
function addBusinessDays(start: Date, days: number, holidays: ReadonlySet<string>): Date {
  const result = new Date(start);
  let added = 0;
  while (added < days) {
    result.setUTCDate(result.getUTCDate() + 1);
    const dow = result.getUTCDay();
    const iso = result.toISOString().slice(0, 10);
    if (dow !== 0 && dow !== 6 && !holidays.has(iso)) added++;
  }
  return result;
}

export async function handleUYHabeasData(
  request: Request,
  env: Env
): Promise<Response> {
  const { userId, action, holidays, detail } = await request.json<{
    userId: string;
    action: UYRightAction;
    holidays: string[];
    detail?: Record<string, unknown>;
  }>();

  const receivedAt = new Date();
  // Arts. 13–15: 5 business days. Art. 16 states no separate period; the same internal
  // 5-business-day SLA is applied to the automated-evaluation challenge.
  const respondBy = addBusinessDays(receivedAt, 5, new Set(holidays)).toISOString();

  const ticketId = crypto.randomUUID();
  await env.DB.prepare(
    `INSERT INTO uy_dsr_log (ticket_id, user_id, action, received_at, respond_by, status)
     VALUES (?, ?, ?, ?, ?, 'OPEN')`
  )
    .bind(ticketId, userId, action, receivedAt.toISOString(), respondBy)
    .run();

  if (action === "access" || action === "information") {
    const userData = await env.DB.prepare(
      `SELECT * FROM users WHERE id = ?`
    )
      .bind(userId)
      .first();
    await closeUYDSR(ticketId, env);
    // Art. 14: clear, without codes, with an explanation in accessible language, and
    // in the medium chosen by the titular.
    return new Response(JSON.stringify({ ticketId, data: userData }), {
      status: 200,
    });
  }

  if (action === "suppression") {
    await env.DB.prepare(`DELETE FROM users WHERE id = ?`).bind(userId).run();
    await env.DB.prepare(`DELETE FROM uy_consent_log WHERE user_id = ?`)
      .bind(userId)
      .run();
    // Art. 15: notify the recipient of the suppression within the fifth business day.
    await closeUYDSR(ticketId, env);
    return new Response(JSON.stringify({ ticketId, action: "suppressed" }), {
      status: 200,
    });
  }

  if (action === "automated_evaluation") {
    // Arts. 13(G) and 16: provide the evaluation criteria, processes applied and the
    // technology/program used.
    return new Response(
      JSON.stringify({ ticketId, respondBy, status: "CRITERIA_REQUESTED" }),
      { status: 202 }
    );
  }

  await env.COMPLIANCE_QUEUE.send({ type: "UY_DSR", ticketId, userId, action, detail });
  return new Response(
    JSON.stringify({ ticketId, respondBy, status: "QUEUED" }),
    { status: 202 }
  );
}

async function closeUYDSR(ticketId: string, env: Env): Promise<void> {
  await env.DB.prepare(
    `UPDATE uy_dsr_log SET status = 'FULFILLED', fulfilled_at = CURRENT_TIMESTAMP
     WHERE ticket_id = ?`
  )
    .bind(ticketId)
    .run();
}
```

---

## 4. Transborder Transfer Controls

```typescript
// src/middleware/uy-transborder.ts
import type { Env } from "../types";

type UYTransferRoute = "adequate" | "urcdp_authorization" | "art23_exception";
type UYTransferException =
  | "1_judicial_cooperation" | "2_medical_public_health" | "3_banking_stock_exchange"
  | "4_international_treaty" | "5_intelligence_crime_terrorism_drugs"
  | "A_unequivocal_consent" | "B_contract" | "C_contract_in_interest_of_titular"
  | "D_public_interest_legal_claims" | "E_vital_interest" | "F_public_register";

interface UYTransferRecord {
  userId: string;
  destinationCountry: string;
  recipient: string;
  route: UYTransferRoute;
  // Art. 23: no Uruguayan statutory adequacy list; document the assessment.
  adequacy_basis_ref?: string;
  // Art. 23: URCDP authorisation where the controller offers sufficient guarantees.
  authorization_ref?: string;
  sufficient_guarantees_ref?: string;
  exception?: UYTransferException;
}

export async function checkUYTransborder(
  transfer: UYTransferRecord,
  env: Env
): Promise<void> {
  if (transfer.route === "adequate" && !transfer.adequacy_basis_ref) {
    throw new Error("Ley 18.331 Art. 23: document the adequacy assessment");
  }
  if (transfer.route === "urcdp_authorization"
      && (!transfer.authorization_ref || !transfer.sufficient_guarantees_ref)) {
    throw new Error("Ley 18.331 Art. 23: record the URCDP authorisation and guarantees");
  }
  if (transfer.route === "art23_exception" && !transfer.exception) {
    throw new Error("Ley 18.331 Art. 23: record the exception relied on");
  }

  await env.DB.prepare(
    `INSERT INTO uy_transfer_log
       (user_id, destination_country, recipient, route, adequacy_basis_ref,
        authorization_ref, sufficient_guarantees_ref, exception_code, transferred_at)
     VALUES (?, ?, ?, ?, ?, ?, ?, ?, CURRENT_TIMESTAMP)`
  )
    .bind(
      transfer.userId,
      transfer.destinationCountry,
      transfer.recipient,
      transfer.route,
      transfer.adequacy_basis_ref ?? null,
      transfer.authorization_ref ?? null,
      transfer.sufficient_guarantees_ref ?? null,
      transfer.exception ?? null
    )
    .run();
}
```

---

## 5. Incident Reporting to URCDP

```typescript
// src/breach/uy-breach.ts
import type { Env } from "../types";

interface UYBreachRecord {
  incidentId: string;
  affectedSubjects: number;
  dataCategories: string[];
  containsSensitiveData: boolean;
  significantRightsAffectation: boolean; // Art. 4: notify titulares
  detectedAt: string;
  description: string;
  occurredAt?: string;         // certain or estimated date
  possibleImpacts: string;
}

export async function logUYBreach(
  report: UYBreachRecord,
  env: Env
): Promise<void> {
  const detectedAt = new Date(report.detectedAt).getTime();
  // Decreto 64/020 Art. 3: start procedures to minimise impact within the first 24 hours.
  const mitigationBy = new Date(detectedAt + 24 * 60 * 60 * 1000).toISOString();
  // Decreto 64/020 Art. 4: notify the URCDP within a maximum of 72 hours of knowing.
  const urcdpNotifyBy = new Date(detectedAt + 72 * 60 * 60 * 1000).toISOString();

  await env.DB.prepare(
    `INSERT INTO uy_breach_log
       (incident_id, affected_subjects, data_categories, contains_sensitive,
        significant_rights_affectation, description, occurred_at, possible_impacts,
        detected_at, mitigation_by, urcdp_notify_by, urcdp_notified_at,
        titulares_notified_at, final_report_sent_at, status)
     VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, NULL, NULL, NULL, 'OPEN')`
  )
    .bind(
      report.incidentId,
      report.affectedSubjects,
      JSON.stringify(report.dataCategories),
      report.containsSensitiveData ? 1 : 0,
      report.significantRightsAffectation ? 1 : 0,
      report.description,
      report.occurredAt ?? null,
      report.possibleImpacts,
      report.detectedAt,
      mitigationBy,
      urcdpNotifyBy
    )
    .run();

  await env.COMPLIANCE_QUEUE.send({
    regulator: "URCDP_UY",
    incidentId: report.incidentId,
    mitigationBy,
    urcdpNotifyBy,
    titularNoticeRequired: report.significantRightsAffectation,
  });
}

export async function markUYBreachNotified(
  env: Env,
  incidentId: string,
  kind: "urcdp" | "titulares" | "final_report"
): Promise<void> {
  const column = kind === "urcdp"
    ? "urcdp_notified_at"
    : kind === "titulares"
      ? "titulares_notified_at"
      : "final_report_sent_at";
  await env.DB.prepare(
    `UPDATE uy_breach_log SET ${column} = CURRENT_TIMESTAMP WHERE incident_id = ?`
  )
    .bind(incidentId)
    .run();
}
```

> Res. 25/026 B.6 and B.8 classify notification to the URCDP after 72 hours and failure to send the final report as **leve**. There is no separate 7-day tier for minor incidents.

---

## 6. DPO and DPIA Records (Decreto 64/020 Arts. 6–15)

```typescript
// src/compliance/uy-dpo-dpia.ts
import type { Env } from "../types";

interface UYEntityProfile {
  entityId: string;
  entityName: string;
  isPublicEntity: boolean;       // state or non-state, private wholly/partly state-owned
  sensitiveMainBusiness: boolean;
  largeVolumeOver35000: boolean; // Art. 10: more than 35,000 persons
}

export function dpoRequired(profile: UYEntityProfile): boolean {
  return profile.isPublicEntity || profile.sensitiveMainBusiness || profile.largeVolumeOver35000;
}

export async function recordUYDpoDesignation(
  env: Env,
  dpo: {
    entityId: string;
    dpoName: string;
    dpoContact: string;
    designatedAt: string;
  }
): Promise<void> {
  // Art. 14: communicate designation, cessation or resignation within 90 days.
  const notifyBy = new Date(new Date(dpo.designatedAt).getTime() + 90 * 24 * 60 * 60 * 1000)
    .toISOString();
  await env.DB.prepare(
    `INSERT INTO uy_dpo_registry
       (entity_id, dpo_name, dpo_contact, designated_at, urcdp_notify_by, notified_urcdp_at)
     VALUES (?, ?, ?, ?, ?, NULL)
     ON CONFLICT(entity_id) DO UPDATE SET
       dpo_name = excluded.dpo_name,
       dpo_contact = excluded.dpo_contact,
       designated_at = excluded.designated_at,
       urcdp_notify_by = excluded.urcdp_notify_by,
       notified_urcdp_at = NULL`
  )
    .bind(dpo.entityId, dpo.dpoName, dpo.dpoContact, dpo.designatedAt, notifyBy)
    .run();
}

type UYDPiaTrigger =
  | "sensitive_main_business"
  | "permanent_special_or_offence_data"
  | "profiling_personal_aspects"
  | "vulnerable_groups"
  | "large_volumes"
  | "transfer_to_non_adequate_country"
  | "urcdp_determined";

export async function recordUYDPia(
  env: Env,
  dpia: {
    dpiaId: string;
    entityId: string;
    processingName: string;
    trigger: UYDPiaTrigger;
    completedAt: string;
    significantRiskNotifiedUrcdpAt?: string | null;
  }
): Promise<void> {
  await env.DB.prepare(
    `INSERT INTO uy_dpia_register
       (dpia_id, entity_id, processing_name, trigger_code, completed_at,
        significant_risk_notified_at)
     VALUES (?, ?, ?, ?, ?, ?)`
  )
    .bind(
      dpia.dpiaId,
      dpia.entityId,
      dpia.processingName,
      dpia.trigger,
      dpia.completedAt,
      dpia.significantRiskNotifiedUrcdpAt ?? null
    )
    .run();
}
```

D1 schema additions:
```sql
CREATE TABLE IF NOT EXISTS uy_consent_log (
  user_id                       TEXT PRIMARY KEY,
  email                         TEXT NOT NULL,
  purposes                      TEXT NOT NULL,
  sensitive_categories          TEXT NOT NULL DEFAULT '[]',
  consent_version               TEXT NOT NULL,
  documentation_ref             TEXT NOT NULL,
  written_sensitive_consent_ref TEXT,
  dpia_ref                      TEXT,
  consented_at                  TEXT NOT NULL,
  withdrawn_at                  TEXT
);
CREATE TABLE IF NOT EXISTS uy_marketing_blocklist (
  user_id    TEXT PRIMARY KEY,
  blocked_at TEXT NOT NULL,
  source     TEXT NOT NULL
);
CREATE TABLE IF NOT EXISTS uy_dsr_log (
  ticket_id   TEXT PRIMARY KEY,
  user_id     TEXT NOT NULL,
  action      TEXT NOT NULL,
  received_at TEXT NOT NULL,
  respond_by  TEXT NOT NULL,
  status      TEXT NOT NULL,
  fulfilled_at TEXT
);
CREATE TABLE IF NOT EXISTS uy_transfer_log (
  id                        INTEGER PRIMARY KEY AUTOINCREMENT,
  user_id                   TEXT NOT NULL,
  destination_country       TEXT NOT NULL,
  recipient                 TEXT NOT NULL,
  route                     TEXT NOT NULL CHECK (route IN ('adequate','urcdp_authorization','art23_exception')),
  adequacy_basis_ref        TEXT,
  authorization_ref         TEXT,
  sufficient_guarantees_ref TEXT,
  exception_code            TEXT,
  transferred_at            TEXT NOT NULL
);
CREATE TABLE IF NOT EXISTS uy_breach_log (
  incident_id                   TEXT PRIMARY KEY,
  affected_subjects             INTEGER NOT NULL DEFAULT 0,
  data_categories               TEXT NOT NULL,
  contains_sensitive            INTEGER NOT NULL DEFAULT 0,
  significant_rights_affectation INTEGER NOT NULL DEFAULT 0,
  description                   TEXT NOT NULL,
  occurred_at                   TEXT,
  possible_impacts              TEXT NOT NULL,
  detected_at                   TEXT NOT NULL,
  mitigation_by                 TEXT NOT NULL,
  urcdp_notify_by               TEXT NOT NULL,
  urcdp_notified_at             TEXT,
  titulares_notified_at         TEXT,
  final_report_sent_at          TEXT,
  status                        TEXT NOT NULL
);
CREATE TABLE IF NOT EXISTS uy_dpo_registry (
  entity_id         TEXT PRIMARY KEY,
  dpo_name          TEXT NOT NULL,
  dpo_contact       TEXT NOT NULL,
  designated_at     TEXT NOT NULL,
  urcdp_notify_by   TEXT NOT NULL,
  notified_urcdp_at TEXT
);
CREATE TABLE IF NOT EXISTS uy_dpia_register (
  dpia_id                    TEXT PRIMARY KEY,
  entity_id                  TEXT NOT NULL,
  processing_name            TEXT NOT NULL,
  trigger_code               TEXT NOT NULL,
  completed_at               TEXT NOT NULL,
  significant_risk_notified_at TEXT
);
```

## Anti-patterns

- **Skipping URCDP database registration** because Uruguay has EU adequacy — adequacy covers EU→UY transfers, not registration obligations; every operational database must be filed and kept current (90 days from the start of activities for new databases; quarterly updates; no annual renewal).
- **Treating withdrawal of consent as immediate deletion** — Art. 9 requires documented consent, Art. 17 makes communications consent revocable, Art. 21 lets the titular withdraw or block advertising-database data, and suppression is an Art. 15 right with its own 5-business-day procedure and recipient notice.
- **Ignoring sensitive-category and biometric rules** — Art. 18 requires express and written consent and bars databases storing sensitive data outside the listed organisations and purposes; biometric data require a DPIA under Art. 18-BIS.
- **Using a uniform 72-hour/7-day breach clock** — Decreto 64/020 Art. 3 requires impact-minimisation procedures within the first 24 hours and Art. 4 sets a single 72-hour URCDP notification; there is no 7-day tier for minor incidents.
- **Treating Art. 13 as a direct-marketing opposition right** — Art. 21 governs advertising databases and gives the titular the right to request withdrawal or blocking at any time; maintain a blocklist checked before outbound marketing.

## Gotchas

- **EU adequacy is not a Uruguayan adequacy list**: the European Commission lists Uruguay as providing adequate protection (Decision 2012/484/EU), which governs EU exports to Uruguay. Uruguayan transfers are tested under Art. 23, which has no statutory country list; document the adequacy assessment, URCDP authorisation or exception.
- **Advertising databases (Art. 21)**: the titular may request withdrawal or blocking at any time and access is free; the blocklist must be checked synchronously before outbound marketing communications.
- **No annual registration renewal**: the old KV TTL is removed. Track the Art. 14 90-day DPO communications, quarterly registry updates, and Res. 24/026's six-month implementation window (by 18 May 2027) for automated-decision disclosures and DPIA.
- **Sanctions exposure**: URCDP can impose observation, apercibimiento, fines up to 500,000 UI, a 5-day database suspension, and court-ordered closure (Art. 35); Res. 25/026 numeral 4 sets the fine bands and identifies missing DPIA (C.15), missing DPO designation (C.13) and non-adequate transfers outside Art. 23 (D.7) among the classified breaches.

## Verification

```sql
-- Open DSR tickets past their respond_by deadline
SELECT ticket_id, user_id, action, respond_by
FROM uy_dsr_log
WHERE status = 'OPEN' AND respond_by < datetime('now');
-- Expected: 0 rows

-- Sensitive consents without written evidence, and biometric data without a DPIA
SELECT user_id, sensitive_categories, written_sensitive_consent_ref, dpia_ref
FROM uy_consent_log
WHERE (sensitive_categories != '[]' AND written_sensitive_consent_ref IS NULL)
   OR (dpia_ref IS NULL AND sensitive_categories LIKE '%biometric%');

-- Pending breach reports past the 72-hour URCDP deadline
SELECT incident_id, urcdp_notify_by
FROM uy_breach_log
WHERE urcdp_notified_at IS NULL AND urcdp_notify_by < datetime('now');
-- Expected: 0 rows

-- Significant-affectation breaches with no titular notification
SELECT incident_id, detected_at
FROM uy_breach_log
WHERE significant_rights_affectation = 1 AND titulares_notified_at IS NULL;

-- Breaches resolved without a final report
SELECT incident_id FROM uy_breach_log WHERE final_report_sent_at IS NULL AND status = 'OPEN';

-- DPO designations not yet communicated to URCDP
SELECT entity_id, designated_at, urcdp_notify_by
FROM uy_dpo_registry
WHERE notified_urcdp_at IS NULL AND urcdp_notify_by < datetime('now');
```

```bash
# Inspect registered databases in KV (no expiry keys)
wrangler kv key list --namespace-id=uy-compliance-kv --prefix="uy:db-reg:"
```

## Related

- [Brazil LGPD data subject rights on Workers / D1](brazil-lgpd-data-subject-rights-workers-d1.md)
- [Argentina PDAPA data localisation on Workers](argentina-pdpa-data-localization-workers.md)
- [Chile data protection bill on Workers / D1](chile-data-protection-bill-workers-d1.md)
- [Colombia habeas data compliance on Workers / D1](colombia-habeas-data-workers-d1-compliance.md)
- [Peru LPDP personal data compliance on Workers / D1](peru-lpdp-workers-d1.md)
- [GDPR standard contractual clauses](gdpr-dpa-standard-contractual-clauses.md)

## Sources

- Ley N° 18.331 de Protección de Datos Personales y Acción de Habeas Data (2008), updated text — https://www.impo.com.uy/bases/leyes/18331-2008
- Decreto Reglamentario 414/009 — https://www.impo.com.uy/bases/decretos/414-2009
- Decreto 64/020 (17 February 2020) — https://www.impo.com.uy/bases/decretos/64-2020
- URCDP (Unidad Reguladora y de Control de Datos Personales) — https://www.gub.uy/unidad-reguladora-control-datos-personales/
- URCDP normativa — https://www.gub.uy/unidad-reguladora-control-datos-personales/institucional/normativa
- Resolución N° 24/026 sobre transparencia y responsabilidad proactiva — https://www.gub.uy/unidad-reguladora-control-datos-personales/institucional/normativa/resolucion-n-24026-sobre-transparencia-responsabilidad-proactiva
- Resolución N° 25/026 sobre sanciones — https://www.gub.uy/unidad-reguladora-control-datos-personales/institucional/normativa/resolucion-n-25026-sobre-sanciones
- European Commission adequacy decisions (Uruguay listed) — https://commission.europa.eu/law/law-topic/data-protection/international-dimension-data-protection/adequacy-decisions_en
- Cloudflare D1 — https://developers.cloudflare.com/d1/
