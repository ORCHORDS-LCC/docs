# Switzerland nFADP Data Protection on Cloudflare Workers / D1
- **Date**: 2026-08-23
- **Author**: example.com
- **Status**: production

## Status correction

Earlier revisions of this card said fines target natural persons and not corporations without qualification; that mandatory ROPA applies only to organisations with more than 250 employees or carrying high-risk processing; that breach notification is required for "serious harm" with a **72-hour** deadline; that automated individual decisions require proactive disclosure **before** the decision is taken; that a voluntary data protection advisor "pauses the FDPIC's supervisory powers (Art. 10)"; that charging for access is prohibited under Art. 25(5); that SCCs must be a Swiss version approved by the Federal Council and EU SCCs are acceptable only with a Swiss Addendum; that the rights heading is Arts. 25–27; that relying on legitimate interest for high-risk profiling is never permitted; and used an invented DPIA threshold (`>= 2` indicators). Corrected on 2026-12-25 against the Federal Act on Data Protection (FADP, SR 235.1), the Data Protection Ordinance (SR 235.11), and FDPIC guidance:

- Breach notification (Art. 24): the controller notifies the FDPIC **as quickly as possible** where a breach is likely to lead to a **high risk** to the personality or fundamental rights of the data subject. There is no 72-hour deadline. Minimum content is the nature of the breach, its likely consequences and the measures taken or proposed (Art. 24(2)); processors must notify the controller as quickly as possible (Art. 24(3)); the controller informs data subjects where required for their protection or where the FDPIC requests it (Art. 24(4)); Art. 24(5) allows limitation or delay; Art. 24(5bis) allows the FDPIC to forward the notification to the NCSC with consent.
- Records of processing (Art. 12): both controller and processor must maintain a record with the minimum contents in Art. 12(2)(a)–(g) (identity, purposes, categories of data subjects and data, recipients, retention period or criteria, general description of security measures). Art. 12(5) allows Federal Council exceptions; the Art. 24 exemption for enterprises with fewer than 250 employees on 1 January (and natural persons) does **not** apply where large volumes of sensitive personal data are processed or high-risk profiling is carried out.
- Automated decisions (Art. 21): the data subject must be informed about any decision based **exclusively** on automated processing that has a legal consequence for them or considerably affects them (Art. 21(1)); on request the person may state their point of view and request review by a natural person (Art. 21(2)); exceptions are in Art. 21(3) (contract conclusion or performance if the request is granted; explicit consent; federal body designation). No statutory "before the decision" requirement exists.
- Rights: access is Art. 25 (information free of charge under Art. 25(6), generally within 30 days under Art. 25(7)); portability is Art. 28 (automated processing, consent or contract, conventional electronic format, transfer to another controller if no disproportionate effort, free under Art. 28(3)); rectification is Art. 32(1); personality-law actions are Art. 32(2) through Civil Code arts. 28, 28a and 28g–28l (prohibition of specific processing or disclosure, deletion or destruction, marking disputed data under Art. 32(3)). Art. 27 is a media exemption, not a right to object.
- Data protection officer (Art. 10): appointment is voluntary; Art. 10(3)(a)–(d) sets conditions (professionally independent and not subject to instructions, no incompatible activities, requisite expertise, publication of contact details and notification to the FDPIC). Its effect is that the controller may dispense with consulting the FDPIC after a DPIA where the DPO was consulted (Art. 23(4)); it does **not** pause or limit the FDPIC's supervisory powers (Arts. 49–51).
- Cross-border transfers: Art. 16(1) adequacy (Annex 1 to the Data Protection Ordinance); otherwise Art. 16(2) guarantees — (a) treaty, (b) contractual clauses notified to the FDPIC beforehand, (c) specific guarantees notified beforehand, (d) SCCs approved, issued or recognised beforehand by the FDPIC, (e) BCR approved in advance — or an Art. 17 exception. The FDPIC recognises the EU SCCs (Commission Implementing Decision (EU) 2021/914) in all modules with a Swiss adaptations annex; the reporting obligation ceased on 1 September 2023. Own or unrecognised clauses require prior FDPIC approval.
- Penalties: Arts. 60–63 fines up to CHF 250,000 are imposed on complaint for wilful breaches against natural persons; Art. 64 provides corporate criminal liability via ACLA arts. 6–7, and where a fine does not exceed CHF 50,000 the authority may order the business to pay where identifying the responsible individuals would be disproportionate. The FDPIC also has administrative measures under Arts. 49–51. Civil liability runs through the Civil Code (Art. 32(2)).
- DPIA (Art. 22): required beforehand where processing is **likely to result in a high risk** to the personality or fundamental rights of the data subject; the criteria in Art. 22(2) include the nature, scope, circumstances and purposes of the processing, in particular large-scale sensitive data or systematic large-scale monitoring of publicly accessible areas. The Act sets no count or safe harbour.
- Profiling: explicit consent is required where consent is the basis for high-risk profiling by a private person (Art. 6(7)(b)); private processing is lawful unless it breaches personality rights (Art. 30(1)) and can be justified by consent, an overriding private or public interest, or a legal basis (Art. 31).

## Symptom / Use-case
You operate a SaaS or API that processes personal data of Swiss residents. Switzerland's revised Federal Act on Data Protection (FADP / nFADP, SR 235.1) has been in force since 1 September 2023 and provides for fines up to CHF 250,000 imposed on complaint for wilful breaches (with corporate criminal liability under Art. 64), and unlimited civil liability. You need records of processing, DPIA triage, data subject rights endpoints, breach notification "as quickly as possible" (no 72-hour deadline), and lawful cross-border transfer controls — all running on Cloudflare Workers + D1.

## Context
The FADP (Bundesgesetz über den Datenschutz, SR 235.1) replaced the 1992 FADP and aligns closely with GDPR. Notable Swiss-specific rules:
- Fines under Arts. 60–63 are up to CHF 250,000, imposed **on complaint** on natural persons for wilful breaches; Art. 64 extends criminal liability to legal entities through ACLA arts. 6–7, and where the fine does not exceed CHF 50,000 the authority may order the business to pay if identifying the responsible individuals is disproportionate. The FDPIC's supervisory measures are in Arts. 49–51.
- Records of processing (Art. 12) are required for controllers and processors with the Art. 12(2)(a)–(g) content. The Federal Council may create exceptions (Art. 12(5)); the exemption for enterprises with fewer than 250 employees on 1 January does not apply where large volumes of sensitive personal data are processed or high-risk profiling is carried out.
- Breach notification to the **FDPIC** is required "as quickly as possible" where the breach is likely to cause **high risk** to the personality or fundamental rights of data subjects (Art. 24(1)). There is no fixed hour count.
- Automated individual decisions must be notified to the data subject (Art. 21(1)); on request the person may state their point of view and request review by a natural person (Art. 21(2)).
- High-risk profiling by a private person requires **explicit consent** where consent is the basis (Art. 6(7)(b)); private processing is lawful unless it breaches personality rights (Art. 30(1)) and can be justified by consent, an overriding private or public interest, or a legal basis (Art. 31).
- Switzerland grants adequacy to EU/EEA states, the UK, and other listed states and territories (DPO Annex 1: Andorra, Argentina, Canada with PIPEDA or equivalent provincial law, Faroe Islands, Gibraltar, Guernsey, Isle of Man, Israel, Jersey, Monaco, New Zealand, Uruguay), plus the United States only for organisations certified under the Swiss-US Data Privacy Framework; other transfers require the Art. 16(2) guarantees (FDPIC-recognised EU SCCs with Swiss adaptations, or clauses approved by the FDPIC in advance, or BCR) or an Art. 17 exception.

## Key Requirements — Records of Processing and DPIA

```typescript
// worker/nfadp-ropa.ts
interface RopaEntry {
  id: string;
  controllerIdentity: string;  // controller (and processor, if any) identity — Art. 12(2)(a)
  purpose: string;             // Art. 12(2)(b)
  categories: string[];        // data categories — Art. 12(2)(d)
  subjects: string[];          // data subject groups — Art. 12(2)(c)
  recipients: string[];        // recipients, including abroad — Art. 12(2)(e)
  retention: string;           // retention period or criteria — Art. 12(2)(f)
  securityMeasures: string;    // general description of Art. 8 measures — Art. 12(2)(g)
  transfers: { country: string; safeguard: string }[];
  highRisk: boolean;           // recorded outcome of the Art. 22 assessment
  dpiaRef?: string;            // reference if a DPIA was conducted
}

export async function upsertRopa(db: D1Database, entry: RopaEntry): Promise<void> {
  await db
    .prepare(
      `INSERT INTO nfadp_ropa
         (id, controller_identity, purpose, categories_json, subjects_json, recipients_json,
          retention, security_measures, transfers_json, high_risk, dpia_ref, updated_at)
       VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, CURRENT_TIMESTAMP)
       ON CONFLICT(id) DO UPDATE SET
         controller_identity = excluded.controller_identity,
         purpose             = excluded.purpose,
         categories_json     = excluded.categories_json,
         subjects_json       = excluded.subjects_json,
         recipients_json     = excluded.recipients_json,
         retention           = excluded.retention,
         security_measures   = excluded.security_measures,
         transfers_json      = excluded.transfers_json,
         high_risk           = excluded.high_risk,
         dpia_ref            = excluded.dpia_ref,
         updated_at          = CURRENT_TIMESTAMP`,
    )
    .bind(
      entry.id,
      entry.controllerIdentity,
      entry.purpose,
      JSON.stringify(entry.categories),
      JSON.stringify(entry.subjects),
      JSON.stringify(entry.recipients),
      entry.retention,
      entry.securityMeasures,
      JSON.stringify(entry.transfers),
      entry.highRisk ? 1 : 0,
      entry.dpiaRef ?? null,
    )
    .run();
}

// Art. 22 nFADP: carry out a DPIA beforehand where processing is likely to result in a high
// risk to the personality or fundamental rights of the data subject. Art. 22(2) lists the
// assessment criteria (nature, scope, circumstances, purpose), in particular large-scale
// processing of sensitive personal data or systematic large-scale monitoring of publicly
// accessible areas. The Act sets no count, checklist threshold or safe harbour — assess
// case by case and document the result (highRisk + dpiaRef). Exemptions: Art. 22(4)
// (processing required by law) and Art. 22(5) (certified system or code of conduct).
export function dpiaTriage(entry: RopaEntry): { reviewRequired: boolean; indicators: string[] } {
  const indicators: string[] = [];
  const sensitive = ['health', 'biometric', 'genetic', 'religion', 'political', 'ethnicity'];
  if (entry.categories.some((c) => sensitive.includes(c))) {
    indicators.push('sensitive personal data (Art. 22(2)(a) factor)');
  }
  if (entry.subjects.includes('children')) indicators.push('children as data subjects');
  if (entry.highRisk) indicators.push('high-risk processing recorded in the ROPA');
  if (entry.transfers.some((t) => t.safeguard === 'none')) {
    indicators.push('transfer recorded with no safeguard');
  }
  return { reviewRequired: indicators.length > 0, indicators };
}
```

D1 schema:
```sql
CREATE TABLE IF NOT EXISTS nfadp_ropa (
  id                  TEXT PRIMARY KEY,
  controller_identity TEXT NOT NULL,
  purpose             TEXT NOT NULL,
  categories_json     TEXT NOT NULL,
  subjects_json       TEXT NOT NULL,
  recipients_json     TEXT NOT NULL,
  retention           TEXT NOT NULL,
  security_measures   TEXT NOT NULL,
  transfers_json      TEXT NOT NULL,
  high_risk           INTEGER NOT NULL DEFAULT 0,
  dpia_ref            TEXT,
  updated_at          TEXT NOT NULL
);
```

## Data Subject Rights (Arts. 25–29, 32 nFADP)

```typescript
// worker/nfadp-rights.ts
export async function handleRightsRequest(
  request: Request,
  db: D1Database,
): Promise<Response> {
  const { type, subject_id, reason } = await request.json<{
    type: 'access' | 'portability' | 'rectify' | 'prohibit' | 'delete';
    subject_id: string;
    reason?: string;
  }>();

  // Art. 25: access is free of charge (Art. 25(6)) and information is generally provided
  // within 30 days (Art. 25(7)).
  if (type === 'access') {
    const rows = await db
      .prepare('SELECT * FROM user_data WHERE subject_id = ?')
      .bind(subject_id)
      .all();
    return Response.json({
      data: rows.results,
      notice: {
        law: 'FADP Art. 25',
        freeOfCharge: true,
        responseTime: 'generally within 30 days (Art. 25(7))',
      },
    });
  }

  // Art. 28: portability applies to automated processing based on consent or a contract,
  // in a conventional electronic format, free of charge (Art. 28(3)); data may be
  // transferred to another controller where this does not involve disproportionate effort.
  if (type === 'portability') {
    const rows = await db
      .prepare('SELECT * FROM user_data WHERE subject_id = ?')
      .bind(subject_id)
      .all();
    return Response.json({ format: 'application/json', data: rows.results });
  }

  // Art. 32(2): the person may request the prohibition of specific processing or disclosure,
  // or the deletion or destruction of data (Civil Code arts. 28, 28a, 28g-28l). Apply
  // statutory retention periods before deletion; Art. 32(3) allows disputed data to be marked.
  if (type === 'delete' || type === 'prohibit') {
    if (type === 'delete') {
      await db
        .prepare('DELETE FROM user_data WHERE subject_id = ?')
        .bind(subject_id)
        .run();
    }
    await db
      .prepare(
        `INSERT INTO nfadp_rights_log (subject_id, type, processed_at)
         VALUES (?, ?, CURRENT_TIMESTAMP)`,
      )
      .bind(subject_id, type)
      .run();
    return Response.json({
      status: type === 'delete' ? 'deleted' : 'prohibition_recorded',
      reason: reason ?? null,
    });
  }

  // Art. 32(1): rectification of incorrect personal data unless a statutory provision
  // prohibits it or the data serves an overriding public interest (e.g. archiving).
  if (type === 'rectify') {
    await db
      .prepare(
        `INSERT INTO nfadp_rights_log (subject_id, type, processed_at)
         VALUES (?, 'rectify', CURRENT_TIMESTAMP)`,
      )
      .bind(subject_id)
      .run();
    return Response.json({ status: 'rectification_requested' });
  }

  return Response.json({ error: 'unsupported right type' }, { status: 400 });
}

// Automated decision — Art. 21 nFADP: inform the data subject about any decision based
// exclusively on automated processing that has a legal consequence for them or considerably
// affects them (Art. 21(1)); on request, allow the person to state their point of view and
// request review by a natural person (Art. 21(2)). There is no statutory requirement to
// notify before the decision is taken. Exceptions: Art. 21(3).
export async function recordAutomatedDecisionNotification(
  db: D1Database,
  subjectId: string,
  decisionType: string,
  logic: string,
): Promise<void> {
  await db
    .prepare(
      `INSERT INTO nfadp_auto_decision_log
         (subject_id, decision_type, logic_summary, informed_at)
       VALUES (?, ?, ?, CURRENT_TIMESTAMP)`,
    )
    .bind(subjectId, decisionType, logic)
    .run();
}

export async function requestHumanReview(
  db: D1Database,
  decisionId: number,
  subjectId: string,
): Promise<void> {
  await db
    .prepare(
      `UPDATE nfadp_auto_decision_log
       SET review_requested_at = CURRENT_TIMESTAMP
       WHERE id = ? AND subject_id = ?`,
    )
    .bind(decisionId, subjectId)
    .run();
}
```

## Breach Notification (Art. 24 nFADP)

```typescript
// worker/nfadp-breach.ts
interface BreachEvent {
  id: string;
  discovered_at: string;   // ISO 8601 — when the controller became aware
  description: string;
  nature: string;          // nature of the breach (Art. 24(2))
  consequences: string;    // likely consequences (Art. 24(2))
  measures: string;        // measures taken or proposed (Art. 24(2))
  data_types: string[];
  affected_count: number;
  likely_high_risk: boolean; // Art. 24(1): likely to lead to a high risk
}

// Art. 24(1): the controller notifies the FDPIC "as quickly as possible" of a breach likely
// to lead to a high risk to the personality or fundamental rights of the data subject.
// There is no 72-hour or other fixed deadline, so no computed deadline column is stored.
export async function recordBreach(db: D1Database, breach: BreachEvent): Promise<void> {
  await db
    .prepare(
      `INSERT INTO nfadp_breach_log
         (id, discovered_at, description, nature, consequences, measures,
          data_types_json, affected_count, likely_high_risk, notified_fdpic)
       VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, 0)`,
    )
    .bind(
      breach.id,
      breach.discovered_at,
      breach.description,
      breach.nature,
      breach.consequences,
      breach.measures,
      JSON.stringify(breach.data_types),
      breach.affected_count,
      breach.likely_high_risk ? 1 : 0,
    )
    .run();
}

// Flags every unnotified high-risk breach, oldest first. Notify via the FDPIC portal
// (https://www.edoeb.admin.ch/en/databreach-4) as quickly as possible and record the
// reference. The controller must also inform the data subject where required for their
// protection or where the FDPIC requests it (Art. 24(4)), and a processor must notify the
// controller as quickly as possible (Art. 24(3)).
export async function listPendingHighRisk(db: D1Database): Promise<BreachEvent[]> {
  const pending = await db
    .prepare(
      `SELECT * FROM nfadp_breach_log
       WHERE likely_high_risk = 1 AND notified_fdpic = 0
       ORDER BY discovered_at ASC`,
    )
    .all<BreachEvent>();
  return pending.results;
}
```

D1 schema additions:
```sql
CREATE TABLE IF NOT EXISTS nfadp_breach_log (
  id                   TEXT PRIMARY KEY,
  discovered_at        TEXT NOT NULL,
  description          TEXT NOT NULL,
  nature               TEXT,
  consequences         TEXT,
  measures             TEXT,
  data_types_json      TEXT NOT NULL,
  affected_count       INTEGER NOT NULL DEFAULT 0,
  likely_high_risk     INTEGER NOT NULL DEFAULT 0,
  notified_fdpic       INTEGER NOT NULL DEFAULT 0,
  fdpic_reference      TEXT,
  subjects_informed_at TEXT
);
CREATE TABLE IF NOT EXISTS nfadp_rights_log (
  id           INTEGER PRIMARY KEY AUTOINCREMENT,
  subject_id   TEXT NOT NULL,
  type         TEXT NOT NULL,
  processed_at TEXT NOT NULL
);
CREATE TABLE IF NOT EXISTS nfadp_auto_decision_log (
  id                  INTEGER PRIMARY KEY AUTOINCREMENT,
  subject_id          TEXT NOT NULL,
  decision_type       TEXT NOT NULL,
  logic_summary       TEXT NOT NULL,
  informed_at         TEXT NOT NULL,
  review_requested_at TEXT
);
```

## Anti-patterns
- Notifying the FDPIC for every breach without documenting the Art. 24(1) high-risk assessment — the threshold is a breach likely to lead to a high risk to the personality or fundamental rights of the data subject.
- Storing Swiss personal data in countries outside the Federal Council's adequacy list (DPO Annex 1) without Art. 16(2) guarantees or an Art. 17 exception.
- Charging for access requests — information is free of charge under Art. 25(6) (with limited Federal Council exceptions where the effort is disproportionate); Art. 25(5) bars advance waiver of the right to information.
- Running high-risk profiling by a private person without explicit consent where consent is the basis — Art. 6(7)(b) requires explicit consent; otherwise private processing must be justified under Arts. 30–31.
- Skipping automated-decision notification — Art. 21(1) requires informing the data subject about a decision based exclusively on automated processing, and Art. 21(2) requires a review mechanism by a natural person on request; there is no statutory "before the decision" requirement.

## Gotchas
- **Fines and liability**: Arts. 60–63 provide for fines up to CHF 250,000, imposed on complaint, for wilful breaches; they target natural persons. Art. 64 extends criminal liability to legal entities through ACLA arts. 6–7 and, where a fine does not exceed CHF 50,000, the authority may order the business to pay if identifying the responsible individuals would be disproportionate. The FDPIC also has administrative measures under Arts. 49–51 (order modification, suspension or termination of processing, deletion, prohibition of cross-border transfer, warning). Civil damages run through Art. 32(2) and the Civil Code; the FADP does not cap them.
- **Data protection officer (Art. 10)**: no universal mandate, but a private controller may appoint a DPO; Art. 10(3)(a)–(d) requires professional independence and no instructions, no incompatible activities, requisite expertise, and publication of contact details plus notification to the FDPIC. The benefit is that the controller may dispense with consulting the FDPIC after a DPIA where the DPO was consulted (Art. 23(4)); it does **not** pause or limit the FDPIC's supervisory powers (Arts. 49–51).
- **Breach timing**: Art. 24(1) requires notification "as quickly as possible" from the moment the organisation becomes aware; there is no 72-hour clock. The FDPIC's Guidelines on data breach notifications (version 1.2, April 2025) describe the risk assessment and the notification portal.
- **Profiling and explicit consent**: explicit consent is required for high-risk profiling by a private person where consent is the basis (Art. 6(7)(b)), and for sensitive personal data where consent is the basis (Art. 6(7)(a)). Private processing is lawful unless it breaches personality rights (Art. 30(1)); justification can be consent, an overriding private or public interest, or a legal basis (Art. 31), so legitimate interest is not categorically excluded.
- **SCCs**: the FDPIC recognises the EU Standard Contractual Clauses (Commission Implementing Decision (EU) 2021/914) in all modules with the Swiss adaptations annex (FDPIC as supervisory authority, Swiss jurisdiction and courts, governing law, FADP terminology, legal entities, parallel supervision); the reporting obligation for such clauses ceased on 1 September 2023. Own or unrecognised clauses require prior FDPIC approval under Art. 16(2)(d). The FDPIC also recognises the C108+ Model Contractual Clauses.
- **ROPA**: Art. 12 requires controller and processor each to maintain a record with the Art. 12(2)(a)–(g) contents; the Federal Council may provide exceptions (Art. 12(5)). The exemption for enterprises with fewer than 250 employees on 1 January (and natural persons) does not apply where large volumes of sensitive data are processed or high-risk profiling is carried out.

## Verification
```bash
# Confirm ROPA entries exist and high-risk ones have a DPIA reference
wrangler d1 execute example-db \
  --command "SELECT id, purpose, high_risk, dpia_ref FROM nfadp_ropa WHERE high_risk=1 AND dpia_ref IS NULL;"

# List unnotified high-risk breaches (no fixed deadline — notify as quickly as possible)
wrangler d1 execute example-db \
  --command "SELECT id, discovered_at FROM nfadp_breach_log
             WHERE likely_high_risk=1 AND notified_fdpic=0
             ORDER BY discovered_at ASC;"

# List automated decision notifications in last 30 days
wrangler d1 execute example-db \
  --command "SELECT * FROM nfadp_auto_decision_log
             WHERE informed_at > datetime('now','-30 days') LIMIT 20;"
```

## Related
- [GDPR data subject rights API](gdpr-data-subject-rights-api.md)
- [GDPR breach notification 72h](gdpr-breach-notification-72h.md)
- [Cross-border data transfer Cloudflare Workers](cross-border-data-transfer-cloudflare-workers.md)
- [ISO 27001 continuous monitoring automation Workers D1](iso-27001-continuous-monitoring-automation-workers-d1.md)
- [GDPR DPA standard contractual clauses](gdpr-dpa-standard-contractual-clauses.md)

## Sources
- FADP (SR 235.1): https://www.fedlex.admin.ch/eli/cc/2022/491/en
- Data Protection Ordinance (SR 235.11): https://www.fedlex.admin.ch/eli/cc/2022/568/en
- FDPIC — Guidelines on data breach notifications (v1.2, April 2025): https://www.edoeb.admin.ch/en/guidelines-data-breach
- FDPIC — Data breach notification portal: https://www.edoeb.admin.ch/en/databreach-4
- FDPIC — Cross-border transfer of personal data: https://www.edoeb.admin.ch/en/cross-border-transfer-of-personal-data
- FDPIC — Statement on recognised standard contractual clauses (EU SCCs): https://www.edoeb.admin.ch/en/27082021-the-transfer-of-personal-data-to-a-country-with-an-inadequate-level-of-data-protection-based-on-recognised-standard-contractual-clauses-and-model-contracts
- FDPIC — Adequacy: https://www.edoeb.admin.ch/en/adequacy
- Federal Office of Justice — States recognised as providing an adequate level of data protection: https://www.bj.admin.ch/en/recognition-by-switzerland-of-states-that-guarantee-an-adequate-level-of-data-protection
- Cloudflare D1 — Data security: https://developers.cloudflare.com/d1/reference/data-security/
