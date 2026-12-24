# Saudi Arabia PDPL Data Protection on Cloudflare Workers / D1
- **Date**: 2026-08-23
- **Author**: example.com
- **Status**: production

## Status correction

Earlier revisions of this card described the PDPL as requiring **data localisation** for certain
categories of personal data, named the regulator as "SDAIA/NDMO" issuing "NDMO Regulation 1445-A",
and listed credit and location data as sensitive categories. None of those statements is supported
by the primary texts. The Personal Data Protection Law (Royal Decree M/19 dated 9/2/1443H, 16
September 2021, as amended by Royal Decree M/148 dated 5/9/1444H, 27 March 2023) regulates
**transfers and disclosures outside the Kingdom** (Article 29) but imposes no general in-Kingdom
storage requirement. The Implementing Regulation was issued by SDAIA (Administrative Decision No.
1516 dated 19/2/1445H), not by NDMO; SDAIA is the Competent Authority designated by Council of
Ministers Decision No. 98 dated 7/2/1443H, and NDMO is the data-management office within SDAIA.
Sensitive data is defined in PDPL Article 1(11) and does not include credit or location data;
credit data is a separate category (Article 1(15)). The edition statements, the data model, the
cross-border section and the enforcement figures were corrected on 2026-12-24 against the SDAIA
knowledge-centre texts of the PDPL, the Implementing Regulation and the Regulation on Personal Data
Transfer outside the Kingdom. SDAIA published draft amendments on 6 October 2026 that would add an
in-Kingdom storage rule (draft Article 23(2)), but the consultation closed on 5 November 2026 and
no final text had been published as of 2026-12-24.

## Symptom / Use-case
Your product handles personal data of individuals in the Kingdom of Saudi Arabia. The **Personal
Data Protection Law (PDPL)**, issued by Royal Decree M/19 dated 9/2/1443H (16 September 2021) and
amended by Royal Decree M/148 dated 5/9/1444H (27 March 2023), entered into force on 14 September
2023, with a one-year corrective period that ended on 14 September 2024. Its Implementing
Regulation was issued by SDAIA (Administrative Decision No. 1516 dated 19/2/1445H), and the
Regulation on Personal Data Transfer outside the Kingdom (version 2.0, SDAIA President's Decision
No. 1840) has been in force since 1 September 2024. The law requires lawful processing, data
subject rights answered within 30 days (extendable by up to 30 more), notification of certain
breaches to the **Competent Authority (SDAIA)** within **72 hours**, and compliance with detailed
rules for **transfers and disclosures outside the Kingdom**. You need these controls running on
Cloudflare Workers + D1.

## Context
SDAIA (Saudi Data & AI Authority) is the **Competent Authority** for the PDPL (Council of Ministers
Decision No. 98 dated 7/2/1443H designated SDAIA, initially for two years, after which transfer of
supervision to the National Data Management Office (NDMO) would be considered; no transfer had been
announced as of 2026-12-24). NDMO is the data-management office within SDAIA, not a separate
regulator that issues the PDPL implementing rules. Key requirements:

- **Lawful processing**: consent is the default (PDPL Art. 5); Article 6 lists the cases where
  consent is not required (actual interest of the data subject where communication is impossible or
  difficult; processing under another law or a prior agreement; public-entity security or judicial
  requirements; legitimate interest). Legitimate interest is narrower than under the GDPR: public
  entities cannot rely on it, it may not cover sensitive data, and it requires a documented
  balancing assessment (PDPL Art. 6(4); Implementing Regulation Art. 16).
- **Sensitive data** (PDPL Art. 1(11)): data revealing racial or ethnic origin, or religious,
  intellectual or political belief; data relating to security criminal convictions and offences;
  biometric or genetic data for the purpose of identifying the person; health data; and data
  indicating that one or both parents are unknown. When consent is the basis, consent must be
  **explicit** for sensitive data, for **credit data**, and for decisions based solely on automated
  processing (IR Art. 11(2)). Credit data (Art. 1(15)) is a separate category with its own controls
  (Art. 24; IR Art. 27), not a subset of sensitive data.
- **Cross-border transfers and disclosures**: permitted under PDPL Art. 29 and the 2024 Transfer
  Regulation where they do not prejudice national security or the Kingdom's vital interests, are
  limited to the minimum necessary, and rest on an adequacy decision, one of four safeguards
  (Binding Common Rules, SDAIA-issued Standard Contractual Clauses, an accreditation certificate or
  a binding code of conduct) or one of the limited exemptions in Transfer Regulation Art. 6. There
  is **no general prior authorisation requirement** (Binding Common Rules and binding codes of
  conduct are themselves approved by SDAIA, Art. 5(1)(a), (d)) and **no general in-Kingdom storage
  requirement** in the current framework.
- **Data subject rights**: informed, access, copy in a readable format, correction/completion/
  updating, and destruction (PDPL Art. 4; IR Arts. 5–8). The controller must act within **30 days**,
  extendable by up to **30 additional days** with advance notice and reasons (IR Art. 3(1)(a)).
  Restriction of processing is available only while the accuracy of the data is contested (IR
  Art. 7(1)).
- **Breach notification**: to the Competent Authority within **72 hours** of becoming aware of an
  incident that could potentially cause harm to the personal data or conflict with the data
  subject's rights or interests (IR Art. 24(1)); to affected individuals without undue delay where
  the breach may cause damage or prejudice (PDPL Art. 20(2); IR Art. 24(5)).
- **DPO**: mandatory in the three cases set out in IR Art. 32(1) — a public entity processing at
  large scale; primary activities relying on regular and systematic monitoring; or core activities
  based on processing sensitive data. The DPO may be an executive, an employee or an external
  contractor (IR Art. 32(2)).
- **Impact assessment**: required for sensitive data; combining or linking two or more datasets
  from different sources; large-scale or repetitive processing of persons lacking legal capacity,
  constant monitoring, new technology or automated decisions; and products or services likely to
  cause serious harm (PDPL Art. 22; IR Art. 25(1)(a)–(d)).
- **Records of processing**: kept while the processing runs and for up to five years after it ends,
  including whether data is transferred or disclosed outside the Kingdom (PDPL Art. 31; IR Art. 33).
- **Penalties**: a warning or a fine of up to **SAR 5 000 000** for violations not covered by
  Art. 35, doubled on repeat (PDPL Art. 36(1)); up to **two years' imprisonment and/or a fine of up
  to SAR 3 000 000** for knowingly disclosing or publishing sensitive data in violation of the law,
  doubled on recidivism (Art. 35); confiscation and publication of the judgment are also available
  (Art. 38).

## Key Requirements — Lawful Basis and DPIA Register

```typescript
// worker/ksa-pdpl-processing.ts
export type KsaLawfulBasis =
  | 'consent'
  | 'actual_interest'                    // PDPL Art. 6(1)
  | 'law_or_agreement'                   // PDPL Art. 6(2)
  | 'public_entity_security_or_judicial' // PDPL Art. 6(3)
  | 'legitimate_interest';               // PDPL Art. 6(4); IR Art. 16

interface ProcessingActivity {
  id: string;
  purpose: string;
  lawful_basis: KsaLawfulBasis;
  data_categories: string[];
  is_sensitive: boolean;       // PDPL Art. 1(11): ethnic/racial origin, religious/intellectual/political belief,
                               // security convictions, biometric/genetic (identifying), health, unknown parentage
  is_credit_data: boolean;     // PDPL Art. 1(15): separate category with its own controls (Art. 24; IR Art. 27)
  explicit_consent: boolean;   // required when consent is the basis for sensitive/credit data (IR Art. 11(2))
  requires_dpia: boolean;      // PDPL Art. 22; IR Art. 25(1)(a)-(d)
  dpia_ref?: string;
  transfer_outside_kingdom: boolean; // recorded per PDPL Art. 31(5); IR Art. 33(5)(g)
  storage_region: string;      // engineering choice: the current PDPL framework sets no in-Kingdom storage rule
  updated_at?: string;
}

export async function upsertActivity(
  db: D1Database,
  act: ProcessingActivity,
): Promise<void> {
  // PDPL Art. 6(4): legitimate interest may not cover sensitive data.
  if (act.is_sensitive && act.lawful_basis === 'legitimate_interest') {
    throw new Error(
      'KSA PDPL Art. 6(4): legitimate interest cannot cover sensitive personal data',
    );
  }

  // IR Art. 11(2): consent must be explicit for sensitive data, credit data and
  // decisions based solely on automated processing.
  if (
    act.lawful_basis === 'consent' &&
    (act.is_sensitive || act.is_credit_data) &&
    !act.explicit_consent
  ) {
    throw new Error(
      'KSA PDPL IR Art. 11(2): explicit consent required for sensitive or credit data',
    );
  }

  await db
    .prepare(
      `INSERT INTO ksa_processing_activities
         (id, purpose, lawful_basis, data_categories_json, is_sensitive, is_credit_data,
          explicit_consent, requires_dpia, dpia_ref, transfer_outside_kingdom, storage_region, updated_at)
       VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, CURRENT_TIMESTAMP)
       ON CONFLICT(id) DO UPDATE SET
         purpose                  = excluded.purpose,
         lawful_basis             = excluded.lawful_basis,
         data_categories_json     = excluded.data_categories_json,
         is_sensitive             = excluded.is_sensitive,
         is_credit_data           = excluded.is_credit_data,
         explicit_consent         = excluded.explicit_consent,
         requires_dpia            = excluded.requires_dpia,
         dpia_ref                 = excluded.dpia_ref,
         transfer_outside_kingdom = excluded.transfer_outside_kingdom,
         storage_region           = excluded.storage_region,
         updated_at               = CURRENT_TIMESTAMP`,
    )
    .bind(
      act.id, act.purpose, act.lawful_basis,
      JSON.stringify(act.data_categories),
      act.is_sensitive ? 1 : 0,
      act.is_credit_data ? 1 : 0,
      act.explicit_consent ? 1 : 0,
      act.requires_dpia ? 1 : 0,
      act.dpia_ref ?? null,
      act.transfer_outside_kingdom ? 1 : 0,
      act.storage_region,
    )
    .run();
}
```

D1 schema:
```sql
CREATE TABLE IF NOT EXISTS ksa_processing_activities (
  id                       TEXT PRIMARY KEY,
  purpose                  TEXT NOT NULL,
  lawful_basis             TEXT NOT NULL,
  data_categories_json     TEXT NOT NULL,
  is_sensitive             INTEGER NOT NULL DEFAULT 0,
  is_credit_data           INTEGER NOT NULL DEFAULT 0,
  explicit_consent         INTEGER NOT NULL DEFAULT 0,
  requires_dpia            INTEGER NOT NULL DEFAULT 0,
  dpia_ref                 TEXT,
  transfer_outside_kingdom INTEGER NOT NULL DEFAULT 0,
  storage_region           TEXT NOT NULL,
  updated_at               TEXT NOT NULL
);
```

## Data Subject Rights (PDPL Art. 4; IR Arts. 3, 5–8 — 30-day response window)

```typescript
// worker/ksa-pdpl-rights.ts
type KsaRightType = 'access' | 'copy' | 'correct' | 'destroy' | 'restrict_accuracy';

export async function handleRight(
  db: D1Database,
  subjectId: string,
  rightType: KsaRightType,
  detail?: Record<string, string>,
): Promise<Response> {
  // IR Art. 3(1)(a): act within 30 days, extendable by up to another 30 days
  // where the request requires disproportionate effort or is repetitive, with
  // advance notice to the data subject stating the reasons.
  const deadline = new Date(Date.now() + 30 * 24 * 60 * 60 * 1000).toISOString();

  await db
    .prepare(
      `INSERT INTO ksa_rights_log
         (subject_id, right_type, detail_json, requested_at, response_deadline, completed_at)
       VALUES (?, ?, ?, CURRENT_TIMESTAMP, ?, NULL)`,
    )
    .bind(subjectId, rightType, JSON.stringify(detail ?? {}), deadline)
    .run();

  if (rightType === 'access' || rightType === 'copy') {
    const rows = await db
      .prepare('SELECT * FROM personal_data WHERE subject_id = ?')
      .bind(subjectId)
      .all();
    return Response.json({ right: rightType, data: rows.results, deadline });
  }

  if (rightType === 'destroy') {
    // PDPL Art. 18(2): retention is mandatory where a legal basis requires a
    // specific retention period or where the data relates to a judicial case.
    // Check the hold for this subject, not a global flag.
    const hold = await db
      .prepare(
        `SELECT 1 FROM ksa_processing_holds
         WHERE subject_id = ? AND (retention_until IS NULL OR retention_until > CURRENT_TIMESTAMP)
         LIMIT 1`,
      )
      .bind(subjectId)
      .first();

    if (hold) {
      return Response.json(
        { right: 'destroy', status: 'denied', reason: 'legal_retention_or_judicial_hold' },
        { status: 200 },
      );
    }

    await db
      .prepare('DELETE FROM personal_data WHERE subject_id = ?')
      .bind(subjectId)
      .run();
    return Response.json({ right: 'destroy', status: 'deleted' });
  }

  if (rightType === 'correct' && detail) {
    for (const [field, value] of Object.entries(detail)) {
      await db
        .prepare(
          `UPDATE personal_data_fields SET value = ?, updated_at = CURRENT_TIMESTAMP
           WHERE subject_id = ? AND field = ?`,
        )
        .bind(value, subjectId, field)
        .run();
    }
    return Response.json({ right: 'correct', updated: Object.keys(detail) });
  }

  // IR Art. 7(1): restriction is limited to the period needed to verify the
  // accuracy of data whose accuracy the data subject contests.
  return Response.json({ right: rightType, status: 'queued', deadline });
}
```

## Cross-Border Transfer Safeguards

```typescript
// worker/ksa-pdpl-transfers.ts
// PDPL Art. 29 + Regulation on Personal Data Transfer outside the Kingdom (v2.0, 2024)
export type TransferMechanism =
  | 'adequacy'          // Transfer Reg. Arts. 3-4: assessment by the Competent Authority
  | 'safeguards_bcr'    // Art. 5(1)(a): Binding Common Rules approved by the Competent Authority
  | 'safeguards_scc'    // Art. 5(1)(b): Standard Contractual Clauses (SDAIA model, 2024)
  | 'safeguards_cert'   // Art. 5(1)(c): certification from an authorised body
  | 'safeguards_code'   // Art. 5(1)(d): binding code of conduct
  | 'exemption';        // Art. 6: agreement, public-entity security/public interest, crime, vital interests

export async function registerTransfer(
  db: D1Database,
  recipientCountry: string,
  purpose: string,
  mechanism: TransferMechanism,
  safeguardRef?: string,
): Promise<void> {
  // Transfer Reg. Art. 8: a documented risk assessment is required for
  // Art. 5 and Art. 6 transfers and for continuous or large-scale transfers
  // of sensitive data outside the Kingdom.
  await db
    .prepare(
      `INSERT INTO ksa_transfer_log
         (recipient_country, purpose, mechanism, safeguard_ref, registered_at)
       VALUES (?, ?, ?, ?, CURRENT_TIMESTAMP)`,
    )
    .bind(recipientCountry, purpose, mechanism, safeguardRef ?? null)
    .run();
}
```

The current framework regulates **transfers and disclosures outside the Kingdom**, not where data
is stored. Prefer a Cloudflare region that keeps the primary copy and backups where your transfer
register says they are; if Workers or D1 read or replicate data from outside the Kingdom, record
the legal basis and mechanism in the transfer log rather than assuming a country check is enough.

## Breach Notification (PDPL Art. 20; IR Art. 24 — 72 h to the Competent Authority)

```typescript
// worker/ksa-pdpl-breach.ts
export async function recordBreach(
  db: D1Database,
  id: string,
  description: string,
  dataCategories: string[],
  affectedCount: number,
  isSensitive: boolean,
  likelyHarm: boolean,
): Promise<void> {
  // IR Art. 24(1): 72 hours from becoming aware, where the incident could
  // potentially cause harm to the data or conflict with the subject's rights.
  const deadline = likelyHarm
    ? new Date(Date.now() + 72 * 60 * 60 * 1000).toISOString()
    : '';

  await db
    .prepare(
      `INSERT INTO ksa_breach_log
         (id, description, data_categories_json, affected_count, is_sensitive, likely_harm,
          sdaia_deadline, discovered_at, notified_sdaia_at, notified_subjects_at)
       VALUES (?, ?, ?, ?, ?, ?, ?, CURRENT_TIMESTAMP, NULL, NULL)`,
    )
    .bind(
      id, description, JSON.stringify(dataCategories),
      affectedCount, isSensitive ? 1 : 0, likelyHarm ? 1 : 0, deadline,
    )
    .run();
}

export async function checkOverdueNotifications(db: D1Database): Promise<void> {
  const overdue = await db
    .prepare(
      `SELECT id, sdaia_deadline FROM ksa_breach_log
       WHERE likely_harm = 1 AND notified_sdaia_at IS NULL AND sdaia_deadline < CURRENT_TIMESTAMP`,
    )
    .all();

  for (const breach of overdue.results) {
    console.error(`[PDPL] OVERDUE SDAIA notification — breach ${breach.id}`);
  }
}
```

D1 schema additions:
```sql
CREATE TABLE IF NOT EXISTS ksa_rights_log (
  id                INTEGER PRIMARY KEY AUTOINCREMENT,
  subject_id        TEXT NOT NULL,
  right_type        TEXT NOT NULL,
  detail_json       TEXT NOT NULL DEFAULT '{}',
  requested_at      TEXT NOT NULL,
  response_deadline TEXT NOT NULL,
  completed_at      TEXT
);
CREATE TABLE IF NOT EXISTS ksa_processing_holds (
  id              INTEGER PRIMARY KEY AUTOINCREMENT,
  subject_id      TEXT NOT NULL,
  reason          TEXT NOT NULL CHECK (reason IN ('legal_retention','judicial_proceeding')),
  retention_until TEXT,
  created_at      TEXT NOT NULL DEFAULT (datetime('now'))
);
CREATE TABLE IF NOT EXISTS ksa_transfer_log (
  id                INTEGER PRIMARY KEY AUTOINCREMENT,
  recipient_country TEXT NOT NULL,
  purpose           TEXT NOT NULL,
  mechanism         TEXT NOT NULL,
  safeguard_ref     TEXT,
  registered_at     TEXT NOT NULL
);
CREATE TABLE IF NOT EXISTS ksa_breach_log (
  id                    TEXT PRIMARY KEY,
  description           TEXT NOT NULL,
  data_categories_json  TEXT NOT NULL,
  affected_count        INTEGER NOT NULL DEFAULT 0,
  is_sensitive          INTEGER NOT NULL DEFAULT 0,
  likely_harm           INTEGER NOT NULL DEFAULT 0,
  sdaia_deadline        TEXT NOT NULL,
  discovered_at         TEXT NOT NULL,
  notified_sdaia_at     TEXT,
  notified_subjects_at  TEXT
);
```

## Anti-patterns
- Assuming the PDPL requires KSA-resident sensitive data to be stored in the Kingdom — the current
  framework has no general in-Kingdom storage rule; cross-border transfers and disclosures are
  governed by Art. 29 and the 2024 Transfer Regulation. (A draft Art. 23(2) in-Kingdom storage rule
  was out for consultation in October–November 2026 but is not in force.)
- Using legitimate interest as the lawful basis for sensitive data (PDPL Art. 6(4); IR Art. 16(1)(c)).
- Relying on EU SCCs for KSA transfers — the Transfer Regulation requires SDAIA-issued Standard
  Contractual Clauses, Binding Common Rules approved by SDAIA, a certification, a binding code of
  conduct or an adequacy decision (or one of the Art. 6 exemptions), plus a documented risk
  assessment where Art. 5 or Art. 6 applies (Art. 8).
- Responding to deletion requests without checking retention obligations first — PDPL Art. 18(2)
  requires retention where a specific legal retention period applies or a judicial case is pending.
- Treating credit or location data as PDPL sensitive data categories — credit data is a separate
  category (Art. 1(15)) with explicit-consent and SAMA-related controls, and location is not listed
  in Art. 1(11).

## Gotchas
- There is no in-Kingdom storage mandate today. SDAIA's draft amendments (consultation 6 October –
  5 November 2026) would add one at draft Art. 23(2), for adoption 60 days after publication if
  approved; check for the final text before designing for it.
- The 72-hour clock runs from **becoming aware** of the incident, and under the current IR Art. 24(1)
  the notification duty is triggered only where the incident could potentially cause harm. The draft
  amendment would remove the harm threshold; keep the harm assessment recorded either way.
- The DPO is mandatory in the cases listed in IR Art. 32(1) (large-scale public-entity processing,
  regular and systematic monitoring, sensitive-data core activities); SDAIA's Rules for Appointing a
  Personal Data Protection Officer (2024) set out the appointment process.
- Records of processing must note whether personal data is transferred or disclosed outside the
  Kingdom (PDPL Art. 31(5); IR Art. 33(5)(g)) and be kept for up to five years after processing ends.
- The PDPL applies to processing of personal data of individuals residing in the Kingdom by any
  party, including parties outside the Kingdom (PDPL Art. 2(1)), and the Competent Authority may
  monitor and enforce against controllers outside the Kingdom (Art. 33(4)).

## Verification
```bash
# Consent-based activities involving sensitive or credit data without explicit consent
wrangler d1 execute <DB_NAME> \
  --command "SELECT id, purpose FROM ksa_processing_activities
             WHERE lawful_basis = 'consent' AND (is_sensitive = 1 OR is_credit_data = 1)
               AND explicit_consent = 0;"

# Sensitive activities recorded under legitimate interest
wrangler d1 execute <DB_NAME> \
  --command "SELECT id, purpose FROM ksa_processing_activities
             WHERE is_sensitive = 1 AND lawful_basis = 'legitimate_interest';"

# Transfers outside the Kingdom with no recorded mechanism
wrangler d1 execute <DB_NAME> \
  --command "SELECT id, recipient_country, mechanism FROM ksa_transfer_log
             WHERE mechanism IS NULL OR mechanism = '';"

# Overdue SDAIA breach notifications
wrangler d1 execute <DB_NAME> \
  --command "SELECT id, sdaia_deadline FROM ksa_breach_log
             WHERE likely_harm = 1 AND notified_sdaia_at IS NULL
               AND sdaia_deadline < datetime('now');"

# Rights requests near or past deadline
wrangler d1 execute <DB_NAME> \
  --command "SELECT subject_id, right_type, response_deadline FROM ksa_rights_log
             WHERE completed_at IS NULL AND response_deadline < datetime('now', '+3 days');"
```

## Related
- `saudi-arabia-pdpl-workers-d1-consent-management.md`
- `cross-border-data-transfer-cloudflare-workers.md`
- `data-localization-requirements.md`
- `gdpr-data-subject-rights-api.md`
- `gdpr-breach-notification-72h.md`
- `uae-pdpl-personal-data-workers.md`

## Sources
- Personal Data Protection Law (Royal Decree M/19, 1443H; amended by M/148, 1444H), SDAIA knowledge
  centre: https://dgp.sdaia.gov.sa/wps/portal/pdp/knowledgecenter/details/PDPL
- Implementing Regulation of the Personal Data Protection Law (Administrative Decision No. 1516,
  1445H), SDAIA knowledge centre: https://dgp.sdaia.gov.sa/wps/portal/pdp/knowledgecenter/details/PDPL2
- Regulation on Personal Data Transfer outside the Kingdom (version 2.0, 2024), SDAIA knowledge
  centre: https://dgp.sdaia.gov.sa/wps/portal/pdp/knowledgecenter/details/RegulationonPersonalDataTransferOutsidetheKingdom
- SDAIA: https://sdaia.gov.sa/en/
- SDAIA draft amendments to the Implementing Regulation (consultation 6 October – 5 November 2026,
  not final as of 2026-12-24): https://www.clydeco.com/en/insights/2026/10/sdaia-publishes-draft-amendments-to-the-pdpl
- Cloudflare D1: https://developers.cloudflare.com/d1/
