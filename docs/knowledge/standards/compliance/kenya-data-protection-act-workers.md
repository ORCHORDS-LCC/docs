# Kenya Data Protection Act — Cloudflare Workers D1

Date: 2026-08-23
Author: example.com
Status: production

---

## Status correction

Corrected on 2026-12-25 against the Kenya Data Protection Act 2019 (Cap 411C), the Data Protection (General) Regulations 2021 (LN 263 of 2021), the Data Protection (Registration of Data Controllers and Data Processors) Regulations 2021 (LN 265 of 2021), ODPC guidance, and Cloudflare documentation.

Earlier revisions gave a single 30-day DSR window extendable by 30 days, cited s.30(3) as requiring explicit consent for sensitive data, said both controllers and processors must always register with annual renewal, described sanctions as KES 5 million or 1% of annual global turnover "whichever is higher" plus directors' liability, said ODPC publishes an adequacy list, placed Kenya's nearest Cloudflare PoP in Johannesburg, and attributed breach rules to "Reg. 30". Corrected positions:

- General Regulations regs 7–12 and 18 set per-right response windows: access within 7 days, free of charge (reg 9(4),(6), Form DPG-2); rectification within 14 days, free (reg 10(4); refusal notice within 7 days); erasure within 14 days, free (reg 12(3), Form DPG-5); restriction within 14 days (reg 7(3); refusal notice within 14 days); objection within 14 days, free (reg 8(3)); portability within 30 days (reg 11(3), Form DPG-4; a reasonable fee not exceeding cost), with extension only for complex or numerous requests under s.38(7) as determined in consultation with the Data Commissioner; direct-marketing restriction within 7 days (reg 18(3)). Section 30(1) lists the lawful bases and reg 5 requires a documented, demonstrable basis; s.30(3) makes contravention of s.30(1) an offence.
- Sensitive personal data is defined in s.2 (race, health status, ethnic social origin, conscience, belief, genetic data, biometric data, property details, marital status, family details including names of children, parents or spouse(s), sex or sexual orientation). Part V (ss.44–47) permits processing only where s.25 applies and a s.45, s.46 or s.47 ground is met; consent must be express, unequivocal, free, specific and informed (s.2).
- Breach notification: a controller that believes a breach poses a real risk of harm must notify the Data Commissioner without delay and within 72 hours of becoming aware (s.43(1)(a)) and communicate to affected data subjects in writing within a reasonably practical period (s.43(1)(b)); late notification must give reasons (s.43(2)); a processor must notify the controller without delay and, where reasonably practicable, within 48 hours (s.43(3)); a controller may delay or restrict subject communication to prevent, detect or investigate an offence (s.43(4)); content is set by s.43(5)(a)–(e); no subject communication is required where appropriate safeguards such as encryption are applied (s.43(6)); a breach record must be kept (s.43(8)). General Regulations Part VI regs 37–38 define notifiable breaches and notification content. The ODPC takes reports through its web form only — there is no public JSON API.
- Registration: s.18 and Registration Regulations reg 4(1) subject to the reg 13 exemption (annual turnover/revenue below KES 5,000,000 and fewer than 10 employees), which does not apply when processing for Third Schedule purposes (reg 13(4) and Third Schedule). A registration certificate is valid for 24 months (reg 9), with renewal under reg 11 (Form DPR-2).
- Sanctions: a penalty notice under s.63 is capped at KES 5,000,000 or, for an undertaking, up to 1% of the preceding financial year's annual turnover, whichever is lower; failing to comply with an enforcement notice is an offence under s.58(3) (up to KES 5,000,000 or 2 years, or both); the s.73 general penalty is up to KES 3,000,000 or 10 years, or both. The Act has no separate directors' or officers' offence clause — ss.72–73 apply to "a person".
- Cross-border transfers: s.48 requires proof to the Data Commissioner of appropriate safeguards (s.48(a)–(b)) or a necessity ground (s.48(c): contract or pre-contract, contract in the data subject's interest, public interest, legal claims, vital interests, compelling legitimate interests not overridden); s.49 requires consent and confirmation of appropriate safeguards for sensitive data. The Act establishes no adequacy-decision procedure and ODPC has published no adequacy list. General Regulations Part VII regs 39–48 govern transfers, consent, subsequent transfers and written agreements.
- Cloudflare has points of presence in Nairobi (NBO) and Mombasa (MBA), not only Johannesburg. D1 has no Africa region: location hints are not supported for `afr`, databases run in ENAM, WNAM, WEUR, EEUR, APAC or OC, and `jurisdiction` supports only `eu`, `fedramp` and `us`; hints are not guarantees.

---

## Symptom / Use-case

Your service processes personal data of Kenyan residents or operates from Kenya. The Kenya Data Protection Act 2019 (DPA 2019) and its subsidiary regulations — the Data Protection (General) Regulations 2021, the Data Protection (Complaints Handling Procedure and Enforcement) Regulations 2021, and the Data Protection (Registration of Data Controllers and Processors) Regulations 2021 — impose consent, breach-notification, data-subject-rights, and registration obligations on your Cloudflare Workers stack.

---

## Context

Kenya's Office of the Data Protection Commissioner (ODPC) was established under DPA 2019 and became fully operational in 2021. Key obligations:

- **Lawful basis** (s.30(1)): consent; or necessary for contract/pre-contract, legal obligation, vital interests, public interest or official authority, a public authority task, other public-nature functions in the public interest, legitimate interests of the controller, processor or a third party (unless overridden), or historical, statistical, journalistic, literary, artistic or scientific research. Regulation 5 requires one documented, demonstrable basis at a time.
- **Sensitive personal data** (s.2, Part V ss.44–47): race, health status, ethnic social origin, conscience, belief, genetic data, biometric data, property details, marital status, family details (including names of children, parents or spouse(s)), sex or sexual orientation. Processing requires a s.45, s.46 or s.47 ground; consent must be express.
- **Data-subject rights** (ss.26–40): informed, access, objection, correction, deletion, restriction (s.34), portability (s.38), automated individual decision-making (s.35), objection (s.36), commercial use (s.37), and rectification/erasure without undue delay (s.40). General Regulations response windows apply per right (section 2 below).
- **Breach notification** (s.43; General Regulations regs 37–38): notify the ODPC without delay and within **72 hours** of becoming aware where there is a real risk of harm; communicate to affected data subjects in writing within a reasonably practical period; a processor notifies the controller within 48 hours where reasonably practicable.
- **Cross-border transfers** (ss.48–49; General Regulations regs 39–48): no statutory adequacy list; the controller must prove appropriate safeguards to the Data Commissioner or rely on a s.48(c) necessity ground; sensitive data requires consent plus confirmed safeguards.
- **Registration** (s.18; Registration Regulations regs 4(1), 9, 11, 13): every controller and processor must register unless the reg 13 exemption applies (annual turnover below KES 5,000,000 and fewer than 10 employees, and no Third Schedule processing); the certificate is valid for **24 months** and is renewable.
- **Sanctions**: s.63 penalty notice up to KES 5,000,000 or, for an undertaking, up to 1% of the preceding financial year's annual turnover, whichever is lower; s.58(3) offence for failing to comply with an enforcement notice (up to KES 5,000,000 or 2 years); s.73 general penalty (up to KES 3,000,000 or 10 years, or both); s.65 compensation.

---

## 1. Consent Collection and Storage

```typescript
// workers/kenya-dpa-consent.ts
import { Env } from './types';

// s.30(1)
type LawfulBasis =
  | 'consent' | 'contract' | 'legal_obligation'
  | 'vital_interests' | 'public_interest' | 'public_authority'
  | 'legitimate_interests' | 'research_archival';

// s.2 (sensitive personal data)
type SensitiveCategory =
  | 'race' | 'health_status' | 'ethnic_social_origin'
  | 'conscience' | 'belief' | 'genetic' | 'biometric'
  | 'property_details' | 'marital_status' | 'family_details'
  | 'sex' | 'sexual_orientation';

interface ConsentRecord {
  id: string;
  dataSubjectId: string;
  purpose: string;
  lawfulBasis: LawfulBasis;
  sensitiveCategories: SensitiveCategory[];
  consentText: string;
  grantedAt: string;
  revokedAt: string | null;
  ipAddress: string;
}

export async function recordConsent(
  env: Env,
  dataSubjectId: string,
  purpose: string,
  sensitiveCategories: SensitiveCategory[],
  consentText: string,
  request: Request,
): Promise<string> {
  const id = crypto.randomUUID();

  await env.DB.prepare(
    `INSERT INTO kenya_consent
     (id, data_subject_id, purpose, lawful_basis, sensitive_categories,
      consent_text, granted_at, revoked_at, ip_address)
     VALUES (?, ?, ?, 'consent', ?, ?, datetime('now'), NULL, ?)`,
  ).bind(
    id, dataSubjectId, purpose,
    JSON.stringify(sensitiveCategories),
    consentText,
    request.headers.get('CF-Connecting-IP') ?? 'unknown',
  ).run();

  return id;
}

export async function revokeConsent(env: Env, consentId: string): Promise<void> {
  await env.DB.prepare(
    `UPDATE kenya_consent SET revoked_at = datetime('now') WHERE id = ? AND revoked_at IS NULL`,
  ).bind(consentId).run();
}
```

---

## 2. Data Subject Rights (ss.26–40) — Statutory Response Windows

The General Regulations set a separate response window for each right: access within **7 days** (reg 9(4),(6), free of charge, Form DPG-2); rectification within **14 days** (reg 10(4), free, refusal notice within 7 days); erasure within **14 days** (reg 12(3), free, Form DPG-5); restriction within **14 days** (reg 7(3), refusal notice within 14 days); objection within **14 days** (reg 8(3), free); portability within **30 days** (reg 11(3), Form DPG-4, a reasonable fee not exceeding cost; an extension is available only for complex or numerous requests under s.38(7) as determined in consultation with the Data Commissioner); and direct-marketing restriction within **7 days** (reg 18(3)).

```typescript
// workers/kenya-dsr.ts
type DSRType =
  | 'access' | 'rectification' | 'erasure'
  | 'restriction' | 'objection' | 'portability';

// General Regulations regs 7-12
const STATUTORY_DAYS: Record<DSRType, number> = {
  access: 7,
  rectification: 14,
  erasure: 14,
  restriction: 14,
  objection: 14,
  portability: 30,
};

interface DSRTicket {
  id: string;
  dataSubjectId: string;
  requestType: DSRType;
  receivedAt: string;
  deadlineAt: string;
  extendedDeadlineAt: string | null;
  status: 'open' | 'extended' | 'completed' | 'denied';
  denialReason: string | null;
}

export async function openDSR(
  env: Env,
  dataSubjectId: string,
  requestType: DSRType,
): Promise<DSRTicket> {
  const id = crypto.randomUUID();
  const now = new Date();
  const deadline = new Date(now);
  deadline.setDate(deadline.getDate() + STATUTORY_DAYS[requestType]);

  const ticket: DSRTicket = {
    id, dataSubjectId, requestType,
    receivedAt: now.toISOString(),
    deadlineAt: deadline.toISOString(),
    extendedDeadlineAt: null,
    status: 'open',
    denialReason: null,
  };

  await env.DB.prepare(
    `INSERT INTO kenya_dsr
     (id, data_subject_id, request_type, received_at, deadline_at,
      extended_deadline_at, status, denial_reason)
     VALUES (?, ?, ?, ?, ?, NULL, 'open', NULL)`,
  ).bind(id, dataSubjectId, requestType, ticket.receivedAt, ticket.deadlineAt).run();

  return ticket;
}

// Extension is only available for portability requests under s.38(7).
export async function extendDSR(env: Env, ticketId: string): Promise<void> {
  const row = await env.DB.prepare(
    `SELECT request_type, deadline_at FROM kenya_dsr WHERE id = ?`,
  ).bind(ticketId).first<{ request_type: DSRType; deadline_at: string }>();

  if (!row) throw new Error('DSR ticket not found');
  if (row.request_type !== 'portability') {
    throw new Error('Only portability requests may be extended under s.38(7)');
  }

  const extended = new Date(row.deadline_at);
  extended.setDate(extended.getDate() + 30);

  await env.DB.prepare(
    `UPDATE kenya_dsr
     SET status = 'extended', extended_deadline_at = ?
     WHERE id = ?`,
  ).bind(extended.toISOString(), ticketId).run();
}

// Cron trigger: check for approaching deadlines every 12 hours
export async function alertDSRDeadlines(env: Env): Promise<void> {
  const warnBefore = new Date(Date.now() + 48 * 60 * 60 * 1000).toISOString();

  const { results } = await env.DB.prepare(
    `SELECT id, data_subject_id, request_type, deadline_at, extended_deadline_at, status
     FROM kenya_dsr
     WHERE status IN ('open','extended')
       AND COALESCE(extended_deadline_at, deadline_at) <= ?`,
  ).bind(warnBefore).all<DSRTicket>();

  for (const ticket of results) {
    await env.ALERTS_QUEUE.send({ type: 'kenya_dsr_deadline_warning', ticket });
  }
}
```

---

## 3. Breach Notification — 72-Hour ODPC Clock (s.43)

A controller must notify the Data Commissioner without delay and within 72 hours of becoming aware of a breach that poses a real risk of harm (s.43(1)(a)), and communicate to affected data subjects in writing within a reasonably practical period (s.43(1)(b), s.43(5)(a)–(e)). A processor must notify the controller without delay and, where reasonably practicable, within 48 hours (s.43(3)). Late notification must state the reasons (s.43(2)). The ODPC notification is made through the web form at https://odpc.go.ke/report-a-data-breach/ — there is no public API, so record the breach in D1 and submit the form manually.

```typescript
// workers/kenya-breach-notification.ts
interface BreachRecord {
  incidentId: string;
  discoveredAt: string;
  odpcDeadlineAt: string;   // discovered + 72 h (s.43(1)(a))
  affectedCount: number;
  sensitiveDataInvolved: boolean;
  dataCategories: string[];
  riskAssessment: 'low' | 'medium' | 'high';
  odpcNotifiedAt: string | null;
  subjectsNotifiedAt: string | null;
  containmentSteps: string[];
}

export async function registerBreach(
  env: Env,
  affectedCount: number,
  dataCategories: string[],
  riskAssessment: BreachRecord['riskAssessment'],
  containmentSteps: string[],
): Promise<BreachRecord> {
  const now = new Date();
  const deadline = new Date(now.getTime() + 72 * 60 * 60 * 1000);
  const sensitiveDataInvolved = dataCategories.some(c =>
    ['health_status','race','ethnic_social_origin','genetic','biometric','sex','sexual_orientation'].includes(c),
  );

  const record: BreachRecord = {
    incidentId: crypto.randomUUID(),
    discoveredAt: now.toISOString(),
    odpcDeadlineAt: deadline.toISOString(),
    affectedCount,
    sensitiveDataInvolved,
    dataCategories,
    riskAssessment,
    odpcNotifiedAt: null,
    subjectsNotifiedAt: null,
    containmentSteps,
  };

  await env.DB.prepare(
    `INSERT INTO kenya_breach_log
     (incident_id, discovered_at, odpc_deadline_at, affected_count,
      sensitive_data_involved, data_categories, risk_assessment,
      odpc_notified_at, subjects_notified_at, containment_steps)
     VALUES (?, ?, ?, ?, ?, ?, ?, NULL, NULL, ?)`,
  ).bind(
    record.incidentId, record.discoveredAt, record.odpcDeadlineAt,
    record.affectedCount, record.sensitiveDataInvolved ? 1 : 0,
    JSON.stringify(record.dataCategories), record.riskAssessment,
    JSON.stringify(record.containmentSteps),
  ).run();

  return record;
}
```

---

## 4. Cross-Border Transfer Controls (ss.48–49)

Section 48 requires proof to the Data Commissioner of appropriate safeguards (s.48(a)–(b)) or a necessity ground (s.48(c)). The Act establishes no adequacy-decision procedure and ODPC has published no list of adequate countries — do not hardcode one. General Regulations Part VII regs 39–48 cover transfer principles (reg 40), necessity (reg 45), consent (reg 46: explicit consent after being informed of the risks), subsequent transfers (reg 47) and written agreements (reg 48). Sensitive personal data may leave Kenya only with consent and confirmation of appropriate safeguards (s.49). D1 has no Africa region (`afr` hints are unsupported), so D1-backed Kenyan data is stored outside Africa and needs a documented s.48 basis.

```typescript
// workers/kenya-transfer-guard.ts
type TransferMechanism =
  | 'appropriate_safeguards'   // s.48(a)-(b)
  | 'consent'                  // s.48(c) / reg 46; s.49 for sensitive data
  | 'contract'
  | 'public_interest'
  | 'legal_claims'
  | 'vital_interests'
  | 'compelling_legitimate_interests';

interface TransferRecord {
  id: string;
  dataSubjectId: string;
  destinationCountry: string;
  mechanism: TransferMechanism;
  dataCategories: string[];
  transferredAt: string;
  approved: boolean;
}

export async function requestTransfer(
  env: Env,
  dataSubjectId: string,
  destinationCountry: string,
  dataCategories: string[],
  opts: {
    explicitConsent: boolean;
    appropriateSafeguards: boolean;
    sensitive: boolean;
  },
): Promise<{ approved: boolean; mechanism: TransferMechanism }> {
  let approved = false;
  let mechanism: TransferMechanism = 'appropriate_safeguards';

  if (opts.sensitive) {
    // s.49: sensitive personal data requires consent plus confirmed safeguards
    if (opts.explicitConsent && opts.appropriateSafeguards) {
      approved = true;
      mechanism = 'consent';
    }
  } else if (opts.appropriateSafeguards) {
    approved = true;
    mechanism = 'appropriate_safeguards';
  } else if (opts.explicitConsent) {
    approved = true;
    mechanism = 'consent';
  }

  await env.DB.prepare(
    `INSERT INTO kenya_transfer_log
     (id, data_subject_id, destination_country, mechanism,
      data_categories, transferred_at, approved)
     VALUES (?, ?, ?, ?, ?, datetime('now'), ?)`,
  ).bind(
    crypto.randomUUID(), dataSubjectId, destinationCountry,
    mechanism, JSON.stringify(dataCategories), approved ? 1 : 0,
  ).run();

  return { approved, mechanism };
}
```

---

## 5. ODPC Registration Reminder

Registration under s.18 is required for every controller and processor unless the reg 13 exemption applies (annual turnover/revenue below KES 5,000,000 and fewer than 10 employees; the exemption does not apply to Third Schedule processing such as health, financial services, telecoms, direct marketing, gambling, education, property, transport including ride-hailing, political canvassing, crime prevention/CCTV, genetic data). The registration certificate is valid for **24 months** (reg 9) and must be renewed under reg 11 (Form DPR-2). A Cron Trigger fires 60 and 14 days before expiry.

```typescript
// workers/kenya-odpc-registration.ts
interface RegistrationRecord {
  registrationNumber: string;
  entityName: string;
  registeredAt: string;
  expiresAt: string;       // 24 months from registration (reg 9)
  reminderSent60d: boolean;
  reminderSent14d: boolean;
}

export async function checkRegistrationExpiry(env: Env): Promise<void> {
  const in60Days = new Date(Date.now() + 60 * 24 * 60 * 60 * 1000).toISOString();
  const in14Days = new Date(Date.now() + 14 * 24 * 60 * 60 * 1000).toISOString();

  const { results: soon60 } = await env.DB.prepare(
    `SELECT registration_number, entity_name, expires_at
     FROM kenya_odpc_registration
     WHERE expires_at <= ? AND reminder_sent_60d = 0`,
  ).bind(in60Days).all<{ registration_number: string; entity_name: string; expires_at: string }>();

  for (const row of soon60) {
    await env.ALERTS_QUEUE.send({ type: 'kenya_odpc_renewal_60d', ...row });
    await env.DB.prepare(
      `UPDATE kenya_odpc_registration SET reminder_sent_60d = 1 WHERE registration_number = ?`,
    ).bind(row.registration_number).run();
  }

  const { results: soon14 } = await env.DB.prepare(
    `SELECT registration_number, entity_name, expires_at
     FROM kenya_odpc_registration
     WHERE expires_at <= ? AND reminder_sent_14d = 0`,
  ).bind(in14Days).all<{ registration_number: string; entity_name: string; expires_at: string }>();

  for (const row of soon14) {
    await env.ALERTS_QUEUE.send({ type: 'kenya_odpc_renewal_14d', ...row });
    await env.DB.prepare(
      `UPDATE kenya_odpc_registration SET reminder_sent_14d = 1 WHERE registration_number = ?`,
    ).bind(row.registration_number).run();
  }
}
```

---

## Anti-patterns

- **Treating Kenya like a lesser-known jurisdiction.** ODPC has issued enforcement decisions and penalty notices; non-compliance is not "low risk".
- **Relying on legitimate interests for sensitive data.** Sensitive personal data is governed by Part V (ss.44–47), not s.30: processing requires s.25 to apply and a s.45, s.46 or s.47 ground. Section 30(3) makes contravention of the s.30(1) grounds an offence.
- **Assuming every controller and processor must register.** Registration under reg 4(1) is subject to the reg 13 exemption (turnover below KES 5,000,000 and fewer than 10 employees), which does not apply to Third Schedule processing.
- **Conflating "breach notification" with "breach to subjects only".** s.43 requires notifying the ODPC without delay and within 72 hours where there is a real risk of harm; a processor notifies the controller within 48 hours where reasonably practicable, and subjects are notified in writing within a reasonably practical period.
- **Hardcoding an "adequate country" allow-list.** The Act has no adequacy-decision procedure; use documented s.48(a)–(b) safeguards or a s.48(c) necessity ground (and s.49 for sensitive data).

---

## Gotchas

- DSR windows run from **receipt** of the request and differ by right: access 7 days, rectification/erasure/restriction/objection 14 days, portability 30 days (General Regulations regs 7–12). Only portability has the s.38(7) extension for complex or numerous requests, determined in consultation with the Data Commissioner.
- The DPA 2019 covers **processing** (including storage, retrieval, transfer), not just collection — a Worker that merely reads and transforms Kenyan personal data is a processor.
- There is no ODPC adequacy list: the controller must demonstrate appropriate safeguards to the Data Commissioner (s.48(a)–(b)) or rely on a s.48(c) necessity ground, and sensitive data additionally needs consent and confirmed safeguards (s.49).
- Cloudflare has Nairobi (NBO) and Mombasa (MBA) PoPs, but D1 has no Africa region (`afr` location hints are unsupported; supported regions are ENAM, WNAM, WEUR, EEUR, APAC and OC; `jurisdiction` supports only `eu`, `fedramp` and `us`). Any D1 storage of Kenyan data therefore crosses a border and needs a s.48 basis.
- There is no separate offence for directors or officers. The general penalty in s.73 (fine up to KES 3,000,000 and/or imprisonment up to 10 years) and the ss.72–73 offences apply to "a person"; a breach of an enforcement notice is an offence under s.58(3).
- The ODPC breach report is a web form (https://odpc.go.ke/report-a-data-breach/), not an API; keep the submission reference in the breach record.

---

## Verification

```bash
# 1. Open DSR requests past their statutory deadline
wrangler d1 execute example-db --command \
  "SELECT id, request_type, deadline_at FROM kenya_dsr
   WHERE status IN ('open') AND deadline_at < datetime('now');"

# 2. Breaches where ODPC not notified within 72 h
wrangler d1 execute example-db --command \
  "SELECT incident_id, discovered_at, odpc_deadline_at FROM kenya_breach_log
   WHERE odpc_notified_at IS NULL AND odpc_deadline_at < datetime('now');"

# 3. Transfers with no approved mechanism
wrangler d1 execute example-db --command \
  "SELECT * FROM kenya_transfer_log WHERE approved = 0;"

# 4. ODPC registration expiry check
wrangler d1 execute example-db --command \
  "SELECT registration_number, entity_name, expires_at FROM kenya_odpc_registration
   WHERE expires_at < datetime('now', '+90 days');"
```

---

## Related

- [Kenya Data Protection Act — D1 implementation](kenya-data-protection-act-workers-d1.md)
- [Cross-border data transfer mechanisms](cross-border-data-transfer-mechanisms.md)
- [GDPR breach notification 72h](gdpr-breach-notification-72h.md)
- [GDPR data subject rights API](gdpr-data-subject-rights-api.md)
- [South Africa POPIA workers D1](south-africa-popia-workers-d1.md)
- [Data retention and automated deletion workers](data-retention-automated-deletion-workers.md)

---

## Sources

- Kenya Data Protection Act 2019 (Cap 411C): https://new.kenyalaw.org/akn/ke/act/2019/24
- Kenya Data Protection Act 2019, ODPC PDF: https://www.odpc.go.ke/wp-content/uploads/2024/02/TheDataProtectionAct__No24of2019.pdf
- Data Protection (General) Regulations 2021 (LN 263 of 2021): https://new.kenyalaw.org/akn/ke/act/ln/2021/263
- Data Protection (Registration of Data Controllers and Data Processors) Regulations 2021 (LN 265 of 2021): https://new.kenyalaw.org/akn/ke/act/ln/2021/265
- ODPC — Report a data breach: https://odpc.go.ke/report-a-data-breach/
- ODPC — FAQs: https://odpc.go.ke/faqs/
- ODPC — Guidance Note on Registration of Data Controllers and Data Processors: https://www.odpc.go.ke/wp-content/uploads/2024/02/ODPC-Guidance-Note-on-Registration-of-Data-Controllers-and-Data-Processors.pdf
- Cloudflare — D1 data location: https://developers.cloudflare.com/d1/configuration/data-location/
- Cloudflare — network locations: https://www.cloudflare.com/network/
- Cloudflare — D1 documentation: https://developers.cloudflare.com/d1/
- Cloudflare — KV documentation: https://developers.cloudflare.com/kv/
- Cloudflare — Queues documentation: https://developers.cloudflare.com/queues/
