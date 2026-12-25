# Chile Law 21.719 Personal Data Protection — Cloudflare Workers + D1 Compliance

Date: 2026-08-23 / Author: example.com / Status: production

---

## Status correction

Corrected on 2026-12-25 against Ley 21.719 (published 13 December 2024), Ley 21.855 (published 23 November 2026), Ley 19.628, and the prevention-model regulation published 9 September 2026.

Earlier revisions said the transition ends in December 2026, named the CPLT as the breach-notification and sanctions authority, listed vital interests and public interest as lawful bases, described rights as including "processing restriction" and cited portability in Art. 15, said a DPO is mandatory for high-risk large-scale processing, claimed a 72-hour CPLT breach deadline with 30-day subject notification, said SCCs are approved by the CPLT, hardcoded an adequacy list, and said fines were capped at 10,000 UTM (about USD 700K). Corrected positions:

- Ley 21.855 (promulgated 19 November 2026, published 23 November 2026) moved the entry into force of Ley 21.719 to **15 October 2027** (the original 24-month rule would have been 1 December 2026). It also changes the council under Art. 30 quáter from 3 to 5 consejeros with non-renewable 6-year terms and partial renewal every 2 years. Ley 19.628 remains in force until 15 October 2027.
- The regulator is the **Agencia de Protección de Datos Personales**, an autonomous public body whose Consejo Directivo has five consejeros designated by the President with the Senate's 2/3 agreement. It is not the CPLT: the Consejo para la Transparencia is the transparency body and has only a consulted opinion role in certain Agency rulemaking.
- Lawful bases: consent (Art. 12); and without consent, Art. 13(a)–(e): data concerning economic, financial, banking or commercial obligations processed under Title III; compliance with a legal obligation or law; contract or pre-contract; legitimate interests of the controller or a third party that do not harm the data subject's rights and freedoms (the data subject may request information on the legitimate interest); and exercise or defence of a right before courts or public bodies. There is no "vital interests" or "public interest" basis. The controller must prove lawfulness.
- Rights (Art. 4): access (Art. 5), rectification (Art. 6), supresión or deletion (Art. 7), opposition (Art. 8), portability (Art. 9) and bloqueo or blocking (Art. 8 ter) — blocking, not "processing restriction". Art. 11 procedure: written request to the controller, written response within **30 consecutive days** (días corridos) of receipt, extendable once for another 30 consecutive days; a denial states the cause, facts relied on and the right to complain to the Agency within 30 business days (Art. 41); a blocking request is answered within 2 business days.
- The data protection impact assessment is Art. 15 ter, not Art. 22. It is mandatory for a systematic and exhaustive evaluation of personal aspects based on automated processing or decisions such as profiling that produces significant legal effects, and for massive or large-scale data processing, among the other Art. 15 ter cases; for other processing with probable high risk the controller assesses on a case-by-case basis, and the Agency publishes an indicative list.
- A data protection delegate (DPO) is not generally mandatory. Arts. 49–51 make a delegado a required element only of a voluntary prevention or compliance model; the delegate is appointed by the highest directive or administrative authority and must have autonomy and adequate knowledge. The prevention-model regulation was published in the Diario Oficial on 9 September 2026.
- Breach notification (Art. 14 sexies): the controller must report to the Agency by the most expeditious means possible and without undue delay ("sin dilaciones indebidas") when the breach poses a reasonable risk to the rights and freedoms of data subjects, and must keep a record (nature, effects, categories of data, approximate number of affected data subjects, measures adopted). Data subjects must also be notified in clear, simple language when the breach concerns sensitive personal data, data of children under 14, or data relating to economic, financial, banking or commercial obligations; if individual notice is not possible, a notice must be published in mass media of national scope. There are no 72-hour or 30-day statutory deadlines.
- Cross-border transfers (Arts. 27–29): Art. 27 authorises transfers where the recipient is in a country on the Agency's Art. 28 adequacy list; covered by adequate guarantees (contractual clauses, binding corporate rules or other legal instruments); subject to a compliance model or certification mechanism; or within a specific exception. The Agency — not the CPLT — determines and publishes the adequacy list and may approve model clauses. No list or approved clauses exist yet, and the hardcoded `ADEQUATE_COUNTRIES` set was invented.
- Sanctions (Arts. 35–38): leves up to 5,000 UTM, graves up to 10,000 UTM, gravísimas up to 20,000 UTM; a 50% surcharge applies where remediation measures are not adopted within 60 days; recidivism (sanctioned twice or more in 30 months) can raise the fine up to 3×; for non-small enterprises repeating grave or gravísima infringements, the higher of 3× the fine or 2% (grave) / 4% (gravísima) of annual revenue from sales, services or other business activity in the last calendar year.
- Sensitive data consent (Art. 16) must be express and may be given through a written declaration, verbally or by equivalent technological means; the written-only claim and the "Art. 16 transitorio" label were wrong.

---

## Symptom / Use-case

Example serves users in Chile. Chile's Law 21.719 (Ley de Protección de Datos Personales), published on 13 December 2024, modifies and renames Law 19.628 and becomes enforceable on **15 October 2027** under Ley 21.855 (published 23 November 2026). It introduces GDPR-style obligations: lawful bases for processing, data subject rights, breach notification to the Agencia de Protección de Datos Personales, and fines in three tiers up to 20,000 UTM with surcharges and revenue-based multipliers. This article covers the engineering work needed on Cloudflare Workers + D1 before the law becomes enforceable.

---

## Context

Law 21.719 modifies and renames the 1999 Law 19.628 (now "sobre Protección de los Datos Personales"). Key pillars relevant to an anonymous social platform:

- **Lawful bases**: consent (Art. 12); without consent, Art. 13(a)–(e) covers economic/financial/banking/commercial obligations under Title III, legal obligation or law, contract or pre-contract, legitimate interests of the controller or a third party (where rights and freedoms are not harmed; information on request), and exercise or defence of a right before courts or public bodies.
- **Sensitive data**: health, biometrics, sexual orientation, political opinions, religion, racial or ethnic origin — requires express consent (Art. 16), which may be given in writing, verbally or by equivalent technological means.
- **Data subject rights** (Art. 4): access (Art. 5), rectification (Art. 6), deletion/supresión (Art. 7), opposition (Art. 8), portability (Art. 9), and blocking (Art. 8 ter). Responses are due within 30 consecutive days under Art. 11, extendable once by 30 consecutive days.
- **DPO (delegado)**: required only when adopting a voluntary prevention model under Arts. 49–51; appointed by the highest directive or administrative authority; regulation published 9 September 2026.
- **DPIA** (Art. 15 ter): required before systematic and exhaustive automated evaluations or profiling with significant legal effects, and massive or large-scale processing, among other statutory cases.
- **Breach notification** (Art. 14 sexies): report to the Agency by the most expeditious means and without undue delay when there is a reasonable risk to rights and freedoms; record the breach; notify data subjects for sensitive data, children under 14, or financial/banking/commercial obligations.
- **Cross-border transfers** (Arts. 27–29): permitted under an Art. 28 adequacy listing, adequate guarantees (clauses, BCRs, other instruments), a compliance model or certification, or a specific exception; the Agency publishes the adequacy list and may approve model clauses.

---

## 1 — Consent Capture and Lawful Basis Ledger (D1)

```typescript
// schema/chile-lawful-basis.sql
// Run via: wrangler d1 execute example-db --file=schema/chile-lawful-basis.sql

CREATE TABLE IF NOT EXISTS chile_processing_records (
  id          TEXT PRIMARY KEY,          -- UUID
  account_id  TEXT NOT NULL,             -- pseudonymous Example handle hash
  purpose     TEXT NOT NULL,             -- e.g. "profile_display", "analytics"
  legal_basis TEXT NOT NULL CHECK (legal_basis IN (
    'consent','legal_obligation','contract','legitimate_interest',
    'legal_claim','financial_obligations'
  )),
  consent_ts  INTEGER,                   -- Unix epoch; null for non-consent bases
  consent_ip  TEXT,                      -- hashed IP at consent time
  withdrawn_ts INTEGER,
  created_at  INTEGER NOT NULL DEFAULT (unixepoch())
);

CREATE INDEX IF NOT EXISTS idx_clr_account ON chile_processing_records(account_id);
```

```typescript
// src/chile/lawful-basis.ts
import type { D1Database } from '@cloudflare/workers-types';

export interface Env { DB: D1Database }

export async function recordConsent(
  db: D1Database,
  accountId: string,
  purpose: string,
  ipHash: string,
): Promise<void> {
  const id = crypto.randomUUID();
  await db.prepare(
    `INSERT INTO chile_processing_records
     (id, account_id, purpose, legal_basis, consent_ts, consent_ip)
     VALUES (?, ?, ?, 'consent', ?, ?)`,
  ).bind(id, accountId, purpose, Math.floor(Date.now() / 1000), ipHash).run();
}

export async function withdrawConsent(
  db: D1Database,
  accountId: string,
  purpose: string,
): Promise<boolean> {
  const result = await db.prepare(
    `UPDATE chile_processing_records
     SET withdrawn_ts = ?
     WHERE account_id = ? AND purpose = ? AND withdrawn_ts IS NULL`,
  ).bind(Math.floor(Date.now() / 1000), accountId, purpose).run();
  return (result.meta.changes ?? 0) > 0;
}
```

---

## 2 — Data Subject Rights Router

Art. 11 requires a written response to a rights request within **30 consecutive days** (días corridos) of receipt, extendable once for another 30 consecutive days; a denial must state the cause and facts and inform the data subject of the right to complain to the Agency within 30 business days (Art. 41). A blocking request under Art. 8 ter is answered within 2 business days.

```typescript
// src/chile/dsr-router.ts
import { Hono } from 'hono';
import type { Env } from '../types';

const dsr = new Hono<{ Bindings: Env }>();

// Art. 5 (access) with the Art. 11 30-day response window
dsr.get('/cl/dsr/access', async (c) => {
  const accountId = c.req.header('X-Account-Id') ?? '';
  const rows = await c.env.DB.prepare(
    `SELECT purpose, legal_basis, consent_ts, withdrawn_ts
     FROM chile_processing_records WHERE account_id = ?`,
  ).bind(accountId).all();

  const posts = await c.env.DB.prepare(
    `SELECT post_id, body_hash, created_at FROM posts WHERE account_id = ?`,
  ).bind(accountId).all();

  return c.json({ processing: rows.results, content: posts.results });
});

// Art. 7 — right to deletion (supresión) with the Art. 11 30-day response window
dsr.delete('/cl/dsr/delete', async (c) => {
  const accountId = c.req.header('X-Account-Id') ?? '';

  // Deletion is blocked when data is needed for legal proceedings or contract
  const legalHold = await c.env.DB.prepare(
    `SELECT id FROM legal_holds WHERE account_id = ? LIMIT 1`,
  ).bind(accountId).first();
  if (legalHold) return c.json({ error: 'legal_hold_active' }, 409);

  await c.env.DB.batch([
    c.env.DB.prepare(
      `DELETE FROM chile_processing_records WHERE account_id = ?`,
    ).bind(accountId),
    c.env.DB.prepare(
      `DELETE FROM posts WHERE account_id = ?`,
    ).bind(accountId),
    c.env.DB.prepare(
      `INSERT INTO deletion_audit (account_id, law, ts) VALUES (?, 'CL-21719', ?)`,
    ).bind(accountId, Math.floor(Date.now() / 1000)),
  ]);
  return c.json({ deleted: true });
});

export default dsr;
```

---

## 3 — Breach Notification Pipeline (Art. 14 sexies)

Under Art. 14 sexies the controller must report a qualifying breach to the Agency by the most expeditious means possible and without undue delay when it poses a reasonable risk to the rights and freedoms of data subjects, and must record the nature, effects, categories of data, approximate number of affected data subjects and measures adopted. Data subjects must also be notified, in clear and simple language, when the breach concerns sensitive personal data, data of children under 14, or economic/financial/banking/commercial obligations; where individual notice is impossible, publish a notice in mass media of national scope. The Agency is not yet operational and has published no report endpoint, so the pipeline records the event and leaves submission to a human.

```typescript
// src/chile/breach-notify.ts
import type { Queue } from '@cloudflare/workers-types';

export interface BreachEvent {
  incident_id: string;
  detected_at: number;          // Unix epoch
  data_categories: string[];    // e.g. ['email','pseudonym']
  estimated_affected: number;
  description: string;          // nature of the breach
  effects: string;
  measures: string;
  reasonable_risk: boolean;
  sensitive: boolean;           // sensitive personal data (Art. 2)
  children_under_14: boolean;
  financial_obligations: boolean;
}

export interface Env { BREACH_QUEUE: Queue<BreachEvent>; DB: D1Database }

export async function enqueueBreachNotification(
  env: Env,
  event: BreachEvent,
): Promise<void> {
  const subjectNoticeRequired =
    event.sensitive || event.children_under_14 || event.financial_obligations;

  await env.DB.prepare(
    `INSERT INTO breach_log
       (incident_id, detected_at, recorded_at, nature, effects, categories,
        approx_affected, measures, reasonable_risk, subject_notice_required,
        agency_submitted_at, agency_ref, subject_notified_at, status)
     VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, NULL, NULL, NULL, 'recorded')`,
  ).bind(
    event.incident_id,
    event.detected_at,
    Math.floor(Date.now() / 1000),
    event.description,
    event.effects,
    JSON.stringify(event.data_categories),
    event.estimated_affected,
    event.measures,
    event.reasonable_risk ? 1 : 0,
    subjectNoticeRequired ? 1 : 0,
  ).run();

  await env.BREACH_QUEUE.send(event);
}

// Queue consumer — alerts on unsubmitted reports; no automatic fetch because the
// Agency has published no reporting endpoint.
export async function handleBreachQueue(
  batch: MessageBatch<BreachEvent>,
  env: Env,
): Promise<void> {
  for (const msg of batch.messages) {
    const ev = msg.body;
    if (ev.reasonable_risk) {
      console.warn(`BREACH REPORT PENDING: ${ev.incident_id} — submit to the Agency without undue delay`);
    }
    msg.ack();
  }
}

export async function recordAgencySubmission(
  env: Env,
  incidentId: string,
  agencyRef: string,
): Promise<void> {
  await env.DB.prepare(
    `UPDATE breach_log
        SET agency_ref = ?, agency_submitted_at = ?, status = 'submitted_to_agency'
      WHERE incident_id = ?`,
  ).bind(agencyRef, Math.floor(Date.now() / 1000), incidentId).run();
}

export async function recordSubjectNotification(
  env: Env,
  incidentId: string,
): Promise<void> {
  await env.DB.prepare(
    `UPDATE breach_log
        SET subject_notified_at = ?, status = 'subjects_notified'
      WHERE incident_id = ?`,
  ).bind(Math.floor(Date.now() / 1000), incidentId).run();
}
```

---

## 4 — Cross-Border Transfer Guard

```typescript
// src/chile/transfer-guard.ts
// Chile Law 21.719 Arts. 27-29 — transfers only under an Art. 27 authorisation.
// The Agency publishes the Art. 28 adequacy list and may approve model clauses;
// no list or approved clauses exist yet, so never hardcode a country allow-list.

export interface TransferAssessment {
  destinationCountry: string;
  // true only when the destination appears on the Agency's published Art. 28 list
  onAgencyAdequacyList: boolean;
  // contractual clauses, binding corporate rules or other legal instruments with
  // adequate guarantees under Art. 27(b)/Art. 28, or a compliance model or
  // certification mechanism under Art. 27(c)
  adequateGuarantees: boolean;
}

export function assertTransferLawful(a: TransferAssessment): void {
  if (a.onAgencyAdequacyList) return;
  if (a.adequateGuarantees) return;
  throw new Error(
    `Cross-border transfer to ${a.destinationCountry} requires an Art. 28 adequacy listing or adequate guarantees under CL Law 21.719 Art. 27`,
  );
}

export async function logTransfer(
  db: D1Database,
  accountId: string,
  destination: string,
  basis: 'adequacy' | 'adequate_guarantees' | 'compliance_model' | 'specific_exception',
): Promise<void> {
  await db.prepare(
    `INSERT INTO cross_border_transfers (account_id, destination, basis, ts)
     VALUES (?, ?, ?, ?)`,
  ).bind(accountId, destination, basis, Math.floor(Date.now() / 1000)).run();
}
```

---

## 5 — Portability Export (Art. 9)

```typescript
// src/chile/portability.ts
export async function buildPortabilityPackage(
  db: D1Database,
  accountId: string,
): Promise<Record<string, unknown>> {
  const [consent, posts, reactions] = await Promise.all([
    db.prepare(
      `SELECT purpose, legal_basis, consent_ts FROM chile_processing_records
       WHERE account_id = ? AND withdrawn_ts IS NULL`,
    ).bind(accountId).all(),
    db.prepare(
      `SELECT post_id, body_hash, created_at FROM posts WHERE account_id = ?`,
    ).bind(accountId).all(),
    db.prepare(
      `SELECT target_post_id, reaction_type, created_at FROM reactions
       WHERE account_id = ?`,
    ).bind(accountId).all(),
  ]);

  return {
    export_date: new Date().toISOString(),
    controller: 'Example Platform',
    law: 'Chile Law 21.719',
    consent_records: consent.results,
    posts: posts.results,
    reactions: reactions.results,
  };
}
```

---

## Anti-patterns

- **Assuming enforcement starts in December 2026** — Ley 21.855 moved the entry into force to 15 October 2027; Law 19.628 remains in force until then, and the new Agencia de Protección de Datos Personales (not the CPLT) takes over.
- **Conflating pseudonymous with anonymous**: The law applies to pseudonymous data if re-identification is possible. Example handle-to-email mappings must be protected as personal data.
- **Skipping DPIA for profiling**: A DPIA under Art. 15 ter is mandatory for systematic and exhaustive automated evaluations or profiling with significant legal effects and for massive or large-scale processing (among the other Art. 15 ter cases); other probable high-risk processing is assessed case by case against the Agency's indicative list.
- **Ignoring the legitimate interest condition**: Art. 13(d) allows legitimate interests only where they do not harm the data subject's rights and freedoms; the data subject may demand information about the legitimate interest, and the controller must prove lawfulness.

---

## Gotchas

- **Entry into force is 15 October 2027** (Ley 21.855) — Law 19.628 applies until then; start compliance engineering now and verify the Agency's published guidance once it opens.
- **Sensitive data consent must be express** (Art. 16) and may be given through a written declaration, verbally or by equivalent technological means; a generic "I agree" checkbox does not satisfy it, and the written-only reading of the former transitional text was wrong.
- **Agencia de Protección de Datos Personales, not the CPLT**: the new autonomous Agency is the data-protection regulator and sanctions authority. The Consejo para la Transparencia is the transparency body and is consulted in certain Agency rulemaking, but it does not receive breach notifications or data-subject complaints.
- **Fines are tiered, not a single 10,000 UTM cap**: up to 5,000 UTM (leve), 10,000 UTM (grave) and 20,000 UTM (gravísima) per infraction, plus a 50% surcharge if remediation measures are not adopted within 60 days, up to 3× for recidivism, and for non-small enterprises repeating grave or gravísima infringements the higher of 3× the fine or 2%/4% of annual business revenue.

---

## Verification

```bash
# Confirm lawful-basis table exists in D1
wrangler d1 execute example-db \
  --command "SELECT COUNT(*) FROM chile_processing_records;"

# Simulate a DSR access request
curl -X GET https://app.example.com/cl/dsr/access \
  -H "X-Account-Id: <test-account-hash>"

# Check breach log
wrangler d1 execute example-db \
  --command "SELECT incident_id, status, detected_at FROM breach_log ORDER BY detected_at DESC LIMIT 5;"
```

---

## Related

- [Argentina PDP law Workers D1 compliance](argentina-pdp-law-workers-d1-compliance.md) — Argentina Law 25.326 (similar LATAM regime)
- [Brazil LGPD data subject rights Workers D1](brazil-lgpd-data-subject-rights-workers-d1.md) — LGPD DSR implementation patterns
- [GDPR right to erasure D1 R2 pipeline](gdpr-right-to-erasure-d1-r2-pipeline.md) — erasure pipeline reusable for Art. 7 deletion
- [Cross-border data transfer mechanisms](cross-border-data-transfer-mechanisms.md) — SCC templates

---

## Sources

- Ley 21.719 — Ley de Protección de Datos Personales (published 13 December 2024): https://www.bcn.cl/leychile/navegar?idNorma=1209272
- Ley 21.855 — modifies Ley 21.719's entry into force (published 23 November 2026): https://www.bcn.cl/leychile/navegar?idNorma=1230520
- Ley 19.628 — current private-sector data protection law: https://www.bcn.cl/leychile/navegar?idNorma=141599
- Regulation on prevention models (Diario Oficial, 9 September 2026): https://www.diariooficial.interior.gob.cl/publicaciones/2026/09/09/44546/01/2865940.pdf
- Biblioteca del Congreso Nacional — Informe Ley de Datos Personales: https://obtienearchivo.bcn.cl/obtienearchivo?id=repositorio/10221/37137/1/Informe_12_25_Ley_Datos_Personales_rev.pdf
- Cloudflare — D1 data location: https://developers.cloudflare.com/d1/configuration/data-location/
- Cloudflare — D1 documentation: https://developers.cloudflare.com/d1/
