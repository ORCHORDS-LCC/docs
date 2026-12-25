# Qatar Personal Data Privacy Protection Law Compliance on Cloudflare Workers + D1

Date: 2026-08-23 / Author: example.com / Status: production

## Status correction

Corrected on 2026-12-25 against Law No. 13 of 2016 on Protecting Personal Data Privacy (Official Gazette issue 15 of 2016; NCSA/NCGAA English translation), the QFC Data Protection Regulations 2021 (Version 2, August 2021, made under Article 9 of Law No. 7 of 2005), the NCSA controller/processor guideline, and the QFC Regulations text published by the QFC Regulatory Authority.

Earlier revisions said Law No. 13 of 2016 provides six GDPR lawful bases; that sensitive data means health, genetics, religion, political views, sexual orientation, criminal record and biometrics requiring explicit consent; that cross-border transfers require an adequate country or MOTC approval and a hardcoded `MOTC_ADEQUATE_COUNTRIES` list; that breach notification goes to MOTC "promptly (target 72 hours)" and to subjects if high risk; that data-subject rights include access, correction, deletion, restriction, objection and portability with a 30-day deadline extendable by 30 days; that controllers must register with MOTC and appoint a DPO for high-risk processing; that Qatar National IDs are sensitive; that notices must be in Arabic; that the QFC regime is supervised by QFCRA with QFCRA adequacy decisions; that QFC entities must satisfy both regimes; that dual notification goes to MOTC and QFCRA; and that penalties are enforced by MOTC/QFCRA. Corrected positions:

- **Regulator**: the Law names the Ministry of Transport and Communications (MOTC) and its "Competent Department" (Art. 1). The National Cyber Security Agency (NCSA), through National Cyber Governance and Assurance Affairs (NCGAA), publishes the law's English translation and data protection guidance and hosts the notification material; confirm the operative filing channel with NCSA/NCGAA before submitting. The QFC regime is separate: the QFC Data Protection Office is established by the QFC Authority and managed by the Data Protection Commissioner (QFC Regulations Art. 32(1), (3)); it is **not QFCRA**.
- **Scope (Art. 2)**: the Law applies to personal data that is electronically processed, obtained, gathered or extracted in preparation for electronic processing, or processed by a combination of electronic and traditional processing. It excludes personal data processed by individuals within a private or family scope and personal data processed for official statistics under Law No. 2 of 2011.
- **Lawful basis (Art. 4; exemptions Art. 19)**: the Controller may process personal data only after obtaining the Individual's consent unless the processing is necessary to achieve a **Lawful Purpose** for the Controller or another recipient. Lawful Purpose is defined in Art. 1 as a purpose in accordance with law, and Acceptable Practices are determined or approved by the Competent Department. There is no six-basis GDPR list. Article 19 exempts controllers from Arts. 4, 5(1)-(3) and 6 for public-interest tasks under law, legal obligations or court orders, vital interests, scientific research in the public interest, and criminal-investigation information requested officially by investigative bodies. The `QatarLegalBasis` union is withdrawn.
- **Rights (Arts. 5-7)**: the Individual may withdraw consent, object to processing, request omission or erasure when the purpose or justifications cease, and request correction with proof (Art. 5); the Individual may access data and be notified of processing and its purposes, notified of disclosure of inaccurate data, and obtain a copy on payment not exceeding the service charge (Art. 6). Article 7 leaves the controls and procedures for exercising these rights to a decision of the Minister. The Law contains **no 30-day deadline extendable by another 30 days**, no statutory portability right and no general restriction right; the old deadline claim is withdrawn.
- **Special-nature data (Art. 16)**: data relating to ethnic origin, children, health, physical or psychological condition, religious creeds, marital relations, and criminal offences. The Minister may add types and impose additional precautions. Processing requires **prior permission from the Competent Department** under the measures and controls set by Minister decision (Art. 16(3)), not merely explicit consent. Genetics, political views, sexual orientation, biometrics and Qatar National IDs are not in the Art. 16 list unless added by the Minister; the old sensitive list and the QID claim are withdrawn.
- **Breach notification (Art. 14)**: the Controller must inform the Individual **and** the Competent Department of any breach of the Art. 13 security precautions if the breach may cause serious damage to personal data or individual privacy. The Law sets **no 72-hour deadline**; do not present a 72-hour filing as a statutory requirement. A processor must notify the controller forthwith of any breach or risk (Art. 13). The old "notify MOTC promptly, target 72 hours; notify subjects if high risk" wording is replaced by the Art. 14 test and recipients.
- **Cross-border transfers (Art. 15)**: the Controller is forbidden from taking any decision or measure that may limit Cross-Border Data Flow unless the processing breaches the Law or may cause serious damage to personal data or the Individual's privacy. The Law provides **no adequacy list, no MOTC approval mechanism and no standard transfer gate**; the `MOTC_ADEQUATE_COUNTRIES` set and `motc_approval` mechanism are withdrawn. Article 15 is a free-flow default with a narrow exception.
- **Penalties (Arts. 23-25)**: up to **QAR 1,000,000** for violations of Arts. 4, 8, 9, 10, 11, 12, 14, 15 and 22 (Art. 23); up to **QAR 5,000,000** for violations of Arts. 13, 16(3) and 17 (Art. 24); a legal person committing an offence in its name or interest faces up to QAR 1,000,000 without prejudice to the natural person's liability (Art. 25). Complaints go to the Competent Department under Art. 26. The old penalty framing tied to MOTC/QFCRA is withdrawn.
- **No registration, DPO mandate, Arabic notice rule or national-ID sensitivity**: the Law contains no controller registration requirement, no data protection officer mandate, and no express Arabic-language notice requirement in the articles checked; notices under Art. 9 must contain the controller's details, the Lawful Purposes, a comprehensive and accurate description of processing activities and disclosure levels (or the required general description), and other necessary information. The old claims are withdrawn.
- **QFC regime (QFC Data Protection Regulations 2021)**: applies to QFC Institutions and data protection within the QFC. Article 23 permits transfers outside the QFC where the **Data Protection Office** has decided that the destination has adequate protection; the Office publishes its decisions and may base them on adequacy decisions of other authorities, with no authorisation or notification needed for adequacy transfers. Absent adequacy, Art. 24 allows transfers with appropriate safeguards (including enforceable rights and effective remedies, or a legally binding agreement/standard clauses adopted by the Office), specified derogations (explicit informed consent, legal obligation, vital interests, public-interest or QFC-body tasks, legal claim), or limited circumstances (Office permit with safeguards, a documented non-repetitive/limited-subjects/no-sensitive-data assessment, or legitimate interests with a documented assessment and safeguards). Article 27 requires a DPIA for high-risk processing, including automated profiling decisions, large-scale sensitive data, and systematic monitoring of a publicly accessible area on a large scale. Article 31 requires breach notification to the Data Protection Office without undue delay and where feasible within 72 hours (unless unlikely risk), may be phased, must be documented, and requires the controller to consider notifying affected data subjects. Article 37(3) sets a maximum penalty of **USD 1,500,000** for infringements or non-compliance with an Office order, appealable to the Regulatory Tribunal (Art. 37(4)). The card's "QFCRA", "QFCRA adequacy decisions", "QFC entities must satisfy both", "dual notification to MOTC/QFCRA" and "QFCRA penalty" statements are withdrawn: QFC Institutions follow the QFC Regulations and should separately assess whether the mainland Law also applies to their activity; the authority is the QFC Data Protection Office/Commissioner.

---

## Symptom / Use-case

Your platform operates in Qatar — fintech, healthcare, e-commerce, or government services — and processes personal data of individuals in Qatar. Qatar Law No. 13 of 2016 (Personal Data Privacy Protection Law, PDPPL) sets consent-or-Lawful-Purpose processing, special-nature permission, breach notice, cross-border free-flow protection and individual rights. You need to implement compliance in a Cloudflare Workers + D1 stack while navigating the National Cyber Security Agency (NCSA) guidance and the separate Qatar Financial Centre (QFC) Data Protection Regulations 2021 for QFC Institutions.

---

## Context

Qatar has two separate data protection frameworks; assess both against the entity and activity rather than assuming automatic dual application:

| Framework | Scope | Authority |
|---|---|---|
| Law No. 13 of 2016 (PDPPL) | Personal data electronically processed or originating from electronic processing, plus mixed electronic/traditional processing; excludes private/family and official statistics (Art. 2) | MOTC Competent Department is named in the Law; NCSA/NCGAA publishes the law and guidance |
| QFC Data Protection Regulations 2021 (Version 2, August 2021) | QFC Institutions and data protection within the QFC | QFC Data Protection Office, managed by the Data Protection Commissioner (Art. 32) |

Key PDPPL requirements:

| Obligation | Detail |
|---|---|
| Lawful basis | Consent, unless processing is necessary to achieve a Lawful Purpose for the controller or other recipient (Art. 4); Art. 19 exemptions |
| Special-nature data | Ethnic origin, children, health, physical/psychological condition, religious creeds, marital relations, criminal offences; prior permission from the Competent Department (Art. 16) |
| Cross-border transfers | Controller may not restrict cross-border data flow unless processing breaches the Law or may cause serious damage (Art. 15) |
| Breach notification | Inform the Individual and Competent Department of a breach of Art. 13 precautions that may cause serious damage (Art. 14); no statutory 72-hour deadline |
| Data subject rights | Withdraw consent, object, erasure/omission, correction with proof (Art. 5); access, notification, copy for a fee not exceeding service charge (Art. 6); procedure by Minister decision (Art. 7) |
| Controller obligations | Honest and legitimate processing; controls for product/system design; administrative, technical and financial precautions per Competent Department; privacy policies (Art. 8); pre-processing notice (Art. 9); relevance, adequacy, accuracy, completeness, retention (Art. 10); internal complaint/access/correction and breach-reporting systems (Art. 11); direct-marketing consent (Art. 22) |
| Penalties | Up to QAR 1,000,000 (Art. 23); up to QAR 5,000,000 (Art. 24); legal person up to QAR 1,000,000 (Art. 25) |
| Registration / DPO | No controller registration requirement and no DPO mandate in the Law |

The QFC regime is GDPR-inspired and applies to QFC Institutions: DPIA under Art. 27, records under Art. 30, breach notice to the Data Protection Office under Art. 31 (72 hours where feasible), transfers under Arts. 23-24, and penalties up to USD 1,500,000 under Art. 37(3).

---

## D1 Schema

```sql
CREATE TABLE IF NOT EXISTS qatar_consents (
  consent_id          TEXT PRIMARY KEY,
  subject_id          TEXT NOT NULL,
  lawful_purpose      TEXT NOT NULL,
  purposes            TEXT NOT NULL,   -- JSON array
  special_nature      TEXT NOT NULL,   -- JSON array; Art. 16 categories
  permission_ref      TEXT,            -- Competent Department permission (Art. 16(3))
  granted_at          TEXT NOT NULL,
  withdrawn_at        TEXT,
  notice_version      TEXT NOT NULL,
  language            TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS qatar_transfer_log (
  entry_id            TEXT PRIMARY KEY,
  subject_id          TEXT NOT NULL,
  destination_country TEXT NOT NULL,
  mechanism           TEXT NOT NULL,
  evidence_reference  TEXT,
  consent_id          TEXT,
  data_categories     TEXT NOT NULL,   -- JSON
  transferred_at      TEXT NOT NULL,
  regime              TEXT NOT NULL    -- 'pdppl' | 'qfc'
);

CREATE TABLE IF NOT EXISTS qatar_breach_log (
  breach_id               TEXT PRIMARY KEY,
  discovered_at           TEXT NOT NULL,
  notification_deadline   TEXT,        -- QFC 72 hours where feasible; NULL for PDPPL Art. 14
  affected_subjects_count INTEGER,
  data_categories         TEXT NOT NULL,
  risk_level              TEXT NOT NULL,
  serious_damage          INTEGER NOT NULL DEFAULT 0, -- Art. 14 trigger
  cause                   TEXT NOT NULL,
  containment_measures    TEXT NOT NULL,
  regime                  TEXT NOT NULL,
  authority_notified_at   TEXT,        -- NCSA/NCGAA for PDPPL; QFC Data Protection Office for QFC
  subjects_notified_at    TEXT,
  status                  TEXT NOT NULL DEFAULT 'open'
);

CREATE TABLE IF NOT EXISTS qatar_dsr_log (
  request_id   TEXT PRIMARY KEY,
  type         TEXT NOT NULL,
  subject_id   TEXT NOT NULL,
  received_at  TEXT NOT NULL,
  sla_due_at   TEXT NOT NULL,          -- internal SLA; not a statutory PDPPL deadline
  completed_at TEXT,
  regime       TEXT NOT NULL,
  status       TEXT NOT NULL DEFAULT 'pending',
  notes        TEXT
);

CREATE TABLE IF NOT EXISTS qfc_dpias (
  dpia_id             TEXT PRIMARY KEY,
  processing_activity TEXT NOT NULL,
  risk_assessment     TEXT NOT NULL,
  mitigation_measures TEXT NOT NULL,
  dpo_reviewed_at     TEXT,
  approved_at         TEXT,
  next_review_date    TEXT NOT NULL
);
```

---

## 1. Dual-Regime Detection

```typescript
// src/middleware/qatar-regime-detector.ts

export interface QatarContext {
  isQatarResident: boolean;
  isQFCEntity: boolean;  // set by your business logic (entity type)
  signals: {
    cfCountry: boolean;
    phonePrefix: boolean;
    qatarNationalId: boolean;
  };
}

export function detectQatarContext(
  request: Request,
  entityType: 'qfc' | 'general',
): QatarContext {
  const country = request.cf?.country ?? '';
  const phone = request.headers.get('x-user-phone') ?? '';
  const nationalId = request.headers.get('x-user-national-id') ?? '';

  const signals = {
    cfCountry: country === 'QA',
    phonePrefix: /^\+974/.test(phone),
    // Qatar national ID: 11 digits (not a special-nature category in Art. 16 by itself)
    qatarNationalId: /^\d{11}$/.test(nationalId),
  };

  return {
    isQatarResident: signals.cfCountry || signals.phonePrefix || signals.qatarNationalId,
    isQFCEntity: entityType === 'qfc',
    signals,
  };
}
```

---

## 2. Consent Recording for PDPPL

PDPPL Art. 4 requires consent unless a Lawful Purpose applies. Special-nature data (Art. 16) requires prior permission from the Competent Department, recorded alongside consent.

```typescript
// src/services/qatar-consent.ts

type QatarSpecialNatureCategory =
  | 'ethnic_origin'
  | 'children'
  | 'health'
  | 'physical_psychological_condition'
  | 'religious_creeds'
  | 'marital_relations'
  | 'criminal_offences'
  | 'minister_added';

interface ConsentRecord {
  consentId: string;
  subjectId: string;
  lawfulPurpose: string;
  purposes: string[];
  specialNature: QatarSpecialNatureCategory[];
  permissionReference?: string;   // Competent Department permission under Art. 16(3)
  grantedAt: string;
  withdrawnAt?: string;
  noticeVersion: string;
  language: string;
}

export async function recordQatarConsent(
  db: D1Database,
  record: ConsentRecord,
): Promise<void> {
  if (record.specialNature.length > 0 && !record.permissionReference) {
    throw new Error(
      'Special-nature data under PDPPL Art. 16 requires prior permission from the Competent Department',
    );
  }

  await db
    .prepare(
      `INSERT INTO qatar_consents
        (consent_id, subject_id, lawful_purpose, purposes, special_nature,
         permission_ref, granted_at, notice_version, language)
       VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)`,
    )
    .bind(
      record.consentId,
      record.subjectId,
      record.lawfulPurpose,
      JSON.stringify(record.purposes),
      JSON.stringify(record.specialNature),
      record.permissionReference ?? null,
      record.grantedAt,
      record.noticeVersion,
      record.language,
    )
    .run();
}

export async function withdrawQatarConsent(
  db: D1Database,
  consentId: string,
): Promise<void> {
  const withdrawnAt = new Date().toISOString();
  await db
    .prepare(
      `UPDATE qatar_consents SET withdrawn_at = ? WHERE consent_id = ?`,
    )
    .bind(withdrawnAt, consentId)
    .run();
}
```

---

## 3. Cross-Border Transfer Controls

The mainland PDPPL treats cross-border data flow as the default: Art. 15 forbids the Controller from deciding or acting to limit it unless the processing breaches the Law or may cause serious damage to personal data or privacy. There is no adequacy list or prior approval regime in the Law. QFC Institutions follow the separate Art. 23-24 framework: a Data Protection Office adequacy decision, or Art. 24 safeguards, derogations, permit or limited circumstances.

```typescript
// src/services/qatar-transfer-controls.ts

type TransferMechanism =
  | 'mainland_art15_assessment'
  | 'qfc_adequacy'
  | 'qfc_safeguards'
  | 'qfc_derogation'
  | 'qfc_permit'
  | 'qfc_limited_circumstances';

interface TransferEntry {
  entryId: string;
  subjectId: string;
  destinationCountry: string;
  mechanism: TransferMechanism;
  evidenceReference?: string;   // QFC DPO adequacy decision, safeguard, assessment or permit reference
  consentId?: string;
  dataCategories: string[];
  transferredAt: string;
  regime: 'pdppl' | 'qfc';
}

export async function validateAndRecordTransfer(
  db: D1Database,
  entry: TransferEntry,
): Promise<void> {
  if (entry.regime === 'pdppl') {
    if (entry.mechanism !== 'mainland_art15_assessment') {
      throw new Error('PDPPL Art. 15 has no adequacy list or approval gate; record a mainland Art. 15 assessment');
    }
    // Document why the processing is lawful and does not create serious damage risk
    // (the two Art. 15 exceptions).
    if (!entry.evidenceReference) {
      throw new Error('PDPPL Art. 15: record the assessment that the transfer is not restricted by the Art. 15 exceptions');
    }
  } else {
    if (entry.mechanism === 'mainland_art15_assessment') {
      throw new Error('QFC transfers must use Arts. 23-24 mechanisms, not the mainland Art. 15 assessment');
    }
    const needsReference =
      entry.mechanism === 'qfc_safeguards' ||
      entry.mechanism === 'qfc_permit' ||
      entry.mechanism === 'qfc_derogation' ||
      entry.mechanism === 'qfc_limited_circumstances';
    if (needsReference && !entry.evidenceReference) {
      throw new Error(`QFC Regulations Art. 24: ${entry.mechanism} requires a recorded reference`);
    }
  }

  await db
    .prepare(
      `INSERT INTO qatar_transfer_log
        (entry_id, subject_id, destination_country, mechanism,
         evidence_reference, consent_id, data_categories,
         transferred_at, regime)
       VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)`,
    )
    .bind(
      entry.entryId,
      entry.subjectId,
      entry.destinationCountry,
      entry.mechanism,
      entry.evidenceReference ?? null,
      entry.consentId ?? null,
      JSON.stringify(entry.dataCategories),
      entry.transferredAt,
      entry.regime,
    )
    .run();
}
```

---

## 4. Breach Notification

PDPPL Art. 14 requires the controller to inform the Individual **and** the Competent Department of a breach of the Art. 13 precautions if it may cause serious damage to personal data or individual privacy. The Law sets no 72-hour deadline. QFC Regulations Art. 31 requires notification to the QFC Data Protection Office without undue delay and, where feasible, not later than 72 hours after awareness (unless unlikely to result in risk), may be phased, must be documented, and requires the controller to consider notifying affected data subjects.

```typescript
// src/services/qatar-breach-handler.ts

type BreachRiskLevel = 'low' | 'medium' | 'high' | 'critical';

interface QatarBreach {
  breachId: string;
  discoveredAt: string;
  affectedSubjectsCount: number;
  dataCategories: string[];
  riskLevel: BreachRiskLevel;
  seriousDamage: boolean;   // PDPPL Art. 14 trigger
  cause: string;
  containmentMeasures: string;
  regime: 'pdppl' | 'qfc';
}

export async function logQatarBreach(
  db: D1Database,
  breach: QatarBreach,
): Promise<void> {
  // QFC Art. 31: 72 hours where feasible. PDPPL Art. 14: no fixed deadline in the Law.
  const notificationDeadline =
    breach.regime === 'qfc'
      ? new Date(new Date(breach.discoveredAt).getTime() + 72 * 60 * 60 * 1000).toISOString()
      : null;

  if (breach.regime === 'pdppl' && breach.seriousDamage) {
    console.warn('PDPPL Art. 14: notify the Individual and the Competent Department of the serious-damage breach');
  }

  await db
    .prepare(
      `INSERT INTO qatar_breach_log
        (breach_id, discovered_at, notification_deadline, affected_subjects_count,
         data_categories, risk_level, serious_damage, cause, containment_measures,
         regime, status)
       VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, 'open')`,
    )
    .bind(
      breach.breachId,
      breach.discoveredAt,
      notificationDeadline,
      breach.affectedSubjectsCount,
      JSON.stringify(breach.dataCategories),
      breach.riskLevel,
      breach.seriousDamage ? 1 : 0,
      breach.cause,
      breach.containmentMeasures,
      breach.regime,
    )
    .run();
}

export async function markBreachNotified(
  db: D1Database,
  breachId: string,
  authority: 'ncsa' | 'qfc_dp_office',
  notifiedAt: string,
): Promise<void> {
  // Both regimes record a single authority notification timestamp:
  // NCSA/NCGAA for the mainland Law; QFC Data Protection Office for QFC Institutions.
  if (authority !== 'ncsa' && authority !== 'qfc_dp_office') {
    throw new Error('Unsupported authority for Qatar breach notification');
  }
  await db
    .prepare(`UPDATE qatar_breach_log SET authority_notified_at = ? WHERE breach_id = ?`)
    .bind(notifiedAt, breachId)
    .run();
}

export async function markSubjectsNotified(
  db: D1Database,
  breachId: string,
  notifiedAt: string,
): Promise<void> {
  await db
    .prepare(`UPDATE qatar_breach_log SET subjects_notified_at = ? WHERE breach_id = ?`)
    .bind(notifiedAt, breachId)
    .run();
}
```

---

## 5. Data Subject Rights

PDPPL Arts. 5-6 grant withdrawal of consent, objection, omission or erasure when the purpose or justifications cease, correction with proof, and access (notification of processing and purposes, notification of inaccurate-data disclosure, and a copy for a fee not exceeding the service charge). Art. 7 leaves procedures to a Minister decision; the Law sets **no statutory response period**. The code records an internal SLA and completes requests without presenting it as a statutory deadline.

```typescript
// src/handlers/qatar-dsr.ts

type QatarDSRType =
  | 'access'
  | 'correction'
  | 'erasure'
  | 'objection'
  | 'withdraw_consent'
  | 'portability'   // QFC regime only
  | 'restriction';  // QFC regime only

interface DSRRequest {
  requestId: string;
  type: QatarDSRType;
  subjectId: string;
  receivedAt: string;
  regime: 'pdppl' | 'qfc';
}

export async function createDSRTicket(
  db: D1Database,
  req: DSRRequest,
): Promise<string> {
  if (req.regime === 'pdppl' && (req.type === 'portability' || req.type === 'restriction')) {
    throw new Error(`PDPPL Arts. 5-6 do not provide a ${req.type} right`);
  }
  // Art. 7 leaves PDPPL procedures to a Minister decision; 30 days is an internal SLA, not a statutory limit.
  const slaDue = new Date(req.receivedAt);
  slaDue.setDate(slaDue.getDate() + 30);

  await db
    .prepare(
      `INSERT INTO qatar_dsr_log
        (request_id, type, subject_id, received_at, sla_due_at, regime, status)
       VALUES (?, ?, ?, ?, ?, ?, 'pending')`,
    )
    .bind(
      req.requestId,
      req.type,
      req.subjectId,
      req.receivedAt,
      slaDue.toISOString(),
      req.regime,
    )
    .run();

  return slaDue.toISOString();
}

export async function completeDSR(
  db: D1Database,
  requestId: string,
  notes: string,
): Promise<void> {
  const completedAt = new Date().toISOString();
  await db
    .prepare(
      `UPDATE qatar_dsr_log
       SET status = 'completed', completed_at = ?, notes = ?
       WHERE request_id = ?`,
    )
    .bind(completedAt, notes, requestId)
    .run();
}
```

---

## 6. QFC-Specific Enhanced Controls

QFC Institutions operate under the QFC Data Protection Regulations 2021, including the Art. 27 DPIA duty for high-risk processing: automated processing including profiling that leads to decisions significantly affecting the data subject, large-scale processing of sensitive personal data, or systematic monitoring of a publicly accessible area on a large scale.

```typescript
// src/services/qfc-accountability.ts

interface QFCDPIARecord {
  dpiaId: string;
  processingActivity: string;
  riskAssessment: string;
  mitigationMeasures: string;
  dpoReviewedAt?: string;
  approvedAt?: string;
  nextReviewDate: string;
}

export async function recordQFCDPIA(
  db: D1Database,
  dpia: QFCDPIARecord,
): Promise<void> {
  await db
    .prepare(
      `INSERT INTO qfc_dpias
        (dpia_id, processing_activity, risk_assessment, mitigation_measures,
         dpo_reviewed_at, approved_at, next_review_date)
       VALUES (?, ?, ?, ?, ?, ?, ?)
       ON CONFLICT(dpia_id) DO UPDATE SET
         risk_assessment = excluded.risk_assessment,
         mitigation_measures = excluded.mitigation_measures,
         next_review_date = excluded.next_review_date`,
    )
    .bind(
      dpia.dpiaId,
      dpia.processingActivity,
      dpia.riskAssessment,
      dpia.mitigationMeasures,
      dpia.dpoReviewedAt ?? null,
      dpia.approvedAt ?? null,
      dpia.nextReviewDate,
    )
    .run();
}
```

---

## Anti-patterns

- **Conflating PDPPL and QFC regimes** — QFC Institutions follow the QFC Regulations (Data Protection Office/Commissioner); assess separately whether the mainland Law also applies to their activity, and keep the `regime` column so notices, transfers and breach records are not mixed.
- **Importing GDPR lawful bases into the PDPPL** — Art. 4 is consent unless processing is necessary for a Lawful Purpose; Art. 19 lists the exemptions.
- **Relying on explicit consent for special-nature data** — Art. 16(3) requires prior permission from the Competent Department, plus any Minister-imposed precautions.
- **Assuming an MOTC adequacy list or transfer approval** — the mainland Law has no adequacy list or approval gate; Art. 15 forbids restricting cross-border flow unless the statutory exceptions apply. QFC Institutions use Art. 23 adequacy decisions or Art. 24 mechanisms.
- **Storing without MOTC registration or appointing a DPO on the strength of the Law** — the Law contains no controller registration requirement and no DPO mandate.
- **Asserting an Arabic-language notice rule or national-ID sensitivity** — Art. 9 sets notice contents without an express Arabic requirement, and Qatar National IDs are not in the Art. 16 special-nature list unless the Minister adds them.
- **Treating GDPR SCCs as automatically satisfying the QFC regime** — QFC Art. 24 requires enforceable rights and effective remedies through a legally binding agreement, derogation, permit or documented limited-circumstance assessment.

---

## Gotchas

- **Regulator naming**: the Law text names the MOTC Competent Department; NCSA/NCGAA publishes the law's English translation and guidance and hosts notification material. Confirm the filing channel before relying on an address or portal.
- **Dual regimes are not automatic**: QFC Regulations apply to QFC Institutions; mainland Law scope is electronic or mixed processing of personal data (Art. 2) and can reach a QFC Institution's non-QFC activity. Document the scope assessment.
- **National ID sensitivity**: Qatar National IDs are not listed in Art. 16; treat them under general Art. 4/8/13 duties unless the Minister adds a category.
- **NCSA Cyber Framework**: NCSA cybersecurity requirements for critical sectors (finance, health, energy) overlap with PDPPL Art. 8/13 precautions; they are separate requirements.
- **Retention**: Art. 10 requires personal data to be relevant, adequate, accurate, complete and up to date, and not kept longer than necessary for the Lawful Purposes; document retention in the register.
- **QFC penalties**: infringements or non-compliance with a Data Protection Office order carry a maximum penalty of USD 1,500,000 (Art. 37(3)), appealable to the Regulatory Tribunal (Art. 37(4)).

---

## Verification

```bash
# Breach notification queue check
wrangler d1 execute example-db --command \
  "SELECT breach_id, regime, notification_deadline
   FROM qatar_breach_log
   WHERE authority_notified_at IS NULL
     AND notification_deadline IS NOT NULL
     AND notification_deadline < datetime('now')"

# Special-nature permission audit
wrangler d1 execute example-db --command \
  "SELECT COUNT(*) FROM qatar_consents
   WHERE json_array_length(special_nature) > 0
     AND permission_ref IS NULL
     AND withdrawn_at IS NULL"

# Transfer mechanism breakdown
wrangler d1 execute example-db --command \
  "SELECT mechanism, regime, COUNT(*) FROM qatar_transfer_log GROUP BY mechanism, regime"

# DSR SLA compliance (internal target, not a statutory PDPPL deadline)
wrangler d1 execute example-db --command \
  "SELECT type, status,
     AVG(julianday(completed_at) - julianday(received_at)) AS avg_days
   FROM qatar_dsr_log GROUP BY type, status"
```

---

## Related

- [Bahrain PDPL Workers D1 Compliance](bahrain-pdp-law-workers-d1-compliance.md)
- [UAE PDPL Personal Data Workers](uae-pdpl-personal-data-workers.md)
- [Saudi Arabia PDPL Workers D1](saudi-arabia-pdpl-workers-d1.md)
- [Cross-Border Data Transfer on Cloudflare Workers](cross-border-data-transfer-cloudflare-workers.md)
- [GDPR Data Subject Rights API](gdpr-data-subject-rights-api.md)

---

## Sources

- Law No. 13 of 2016 on Protecting Personal Data Privacy (NCSA/NCGAA English translation; official version in Official Gazette issue 15 of 2016 at almeezan.qa): https://ncsa.gov.qa/shared/document_library/94787172324409/33000/2895/1.0~9c456709-128e-4095-9fc4-d0829aad9fc4?mimetype=application/pdf&filename=Law.pdf
- Official Gazette (almeezan.qa): https://www.almeezan.qa
- QFC Data Protection Regulations 2021 (Version 2, August 2021): https://qfcra-en.thomsonreuters.com/sites/default/files/net_file_store/QFCA_CP2021-01_appendix_2_DATA_PROTECTION_REGULATIONS.pdf
- NCSA — Controller and Processor Guideline for Regulated Entities: https://assurance.ncsa.gov.qa/sites/default/files/library/2020-11/Controller%20and%20Processor%20-%20Guideline%20for%20Regulated%20Entities%20(English).pdf
- National Cyber Security Agency: https://www.ncsa.gov.qa
- Qatar Financial Centre Regulatory Authority: https://www.qfcra.com
- Cloudflare D1 data location: https://developers.cloudflare.com/d1/configuration/data-location/
