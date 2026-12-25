# Canada PIPEDA Compliance with Workers and D1: Breach of Security Safeguards

Date: 2026-08-24 / Author: example.com / Status: production

---

## Status correction

Earlier revisions of this card said OPC notification is due within 72 hours per "industry guidance", attributed RROSH factors to "Regulations s. 7" and 24-month retention to "Regulations s. 10", auto-classified breaches with invented numeric thresholds (`>=100` individuals or sensitive categories), said Quebec's Law 25 imposes a 72-hour mandatory notification to the CAI, and said PIPEDA penalties include "public naming in OPC reports and court orders". Corrected on 2026-12-25 against PIPEDA (S.C. 2000, c. 5, ss.10.1–10.3, s.14, s.16, s.28), the Breach of Security Safeguards Regulations (SOR/2018-64, ss.2–7), and the Quebec private-sector Act (CQLR c. P-39.1, s.3.5):

- PIPEDA sets no 72-hour deadline. An organisation must report a breach to the Commissioner "as soon as feasible after the organization determines that the breach has occurred" where it is reasonable in the circumstances to believe the breach creates a real risk of significant harm (s.10.1(1)–(2)); the same trigger and "as soon as feasible" timing apply to individual notice after determination (s.10.1(3), (6)).
- RROSH factors are statutory: s.10.1(8) lists sensitivity of the personal information and the probability that it has been, is being or will be misused; "significant harm" examples are in s.10.1(7). There is no numeric threshold and no automatic determination.
- The 24-month record-keeping period is SOR/2018-64 s.6(1), running 24 months after the day the organisation determines the breach occurred — not from `created_at` — and is a minimum, with the record containing the information needed for the Commissioner to verify compliance with s.10.1(1) and (3) (s.6(2)). Individual notice content is SOR/2018-64 s.3(a)–(f); s.7 is the coming-into-force provision, not RROSH factors.
- PIPEDA has no administrative monetary penalties. Enforcement includes OPC investigation, Federal Court hearings under s.14 and remedies under s.16 (corrective orders, publication of notice, damages including humiliation), and the s.28 offence for knowingly contravening s.8(8), s.10.1 or s.10.3(1) (summary conviction fine up to CAD 10,000; indictable up to CAD 100,000).
- Quebec's Law 25 requires notification to the Commission d'accès à l'information (CAI) "promptly" where the incident presents a risk of serious injury (s.3.5), not within 72 hours.

The code below now records `determined_at`, treats RROSH as an explicit human assessment, removes the invented numeric thresholds and 72-hour notification stub, and builds an OPC report draft with the prescribed content.

## Symptom / Use-case

Your service collects personal information from Canadian users in the course of commercial activity. You need to comply with the Personal Information Protection and Electronic Documents Act (PIPEDA, S.C. 2000, c. 5) including the Breach of Security Safeguards Regulations (SOR/2018-64): logging breaches in D1, determining whether a breach is reasonable in the circumstances to believe creates a "real risk of significant harm" (RROSH), reporting to the Office of the Privacy Commissioner of Canada (OPC) as soon as feasible after the organisation determines the breach occurred, and notifying affected individuals as soon as feasible.

## Context

PIPEDA governs federally regulated private sector organisations and interprovincial/international commerce. Quebec, Alberta, and British Columbia have substantially similar provincial laws (Law 25 / PIPA AB / PIPA BC). PIPEDA's 10 Fair Information Principles (Schedule 1) drive the architectural obligations:

1. Accountability
2. Identifying purposes
3. Consent
4. Limiting collection
5. Limiting use, disclosure, and retention
6. Accuracy
7. Safeguards
8. Openness
9. Individual access
10. Challenging compliance

The Breach of Security Safeguards Regulations and PIPEDA Division 1.1 require:
- A **breach record** for every breach, maintained for 24 months after the day the organisation determines the breach occurred (SOR/2018-64 s.6(1)), with information enabling the Commissioner to verify compliance with s.10.1(1) and (3) (s.6(2)).
- A report to the OPC when it is reasonable to believe the breach creates RROSH (s.10.1(1)), made as soon as feasible after determination (s.10.1(2)), with the prescribed content in SOR/2018-64 s.2(1)(a)–(g).
- Individual notification as soon as feasible after determination when RROSH exists (s.10.1(3), (6)), with the content in SOR/2018-64 s.3(a)–(f); direct notice under s.4 unless the indirect-notice conditions in s.5(1) apply.
- Notice to other organisations that may be affected where the organisation believes they could reduce the risk (s.10.2).

RROSH is not a number. Section 10.1(8) requires consideration of (a) the sensitivity of the personal information and (b) the probability that the information has been, is being or will be misused. Section 10.1(7) gives examples of significant harm: bodily harm, humiliation, damage to reputation or relationships, loss of employment/business/professional opportunities, financial loss, identity theft, negative effects on a credit record, and damage to or loss of property.

## D1 Schema — security_breaches

```sql
CREATE TABLE IF NOT EXISTS security_breaches (
  id              INTEGER PRIMARY KEY AUTOINCREMENT,
  description     TEXT    NOT NULL,
  cause           TEXT,
  affected_count  INTEGER NOT NULL DEFAULT 0,
  data_categories TEXT    NOT NULL,  -- JSON array e.g. ["name","email","SIN"]
  discovered_at   TEXT    NOT NULL,
  determined_at   TEXT    NOT NULL,  -- day the organization determined the breach occurred
  rrosh           INTEGER NOT NULL DEFAULT 0,  -- 1 only after human assessment under s.10.1(8)
  assessment_notes TEXT,
  assessed_by     TEXT,
  reported_at     TEXT,              -- timestamp of OPC report submission
  individuals_notified_at TEXT,      -- timestamp of individual notification
  remediation     TEXT,
  created_at      TEXT    NOT NULL DEFAULT (datetime('now'))
);

-- The 24-month retention clock runs from determined_at (SOR/2018-64 s.6(1))
CREATE INDEX IF NOT EXISTS idx_breach_determined
  ON security_breaches(determined_at);

CREATE TABLE IF NOT EXISTS breach_notifications (
  id         INTEGER PRIMARY KEY AUTOINCREMENT,
  breach_id  INTEGER NOT NULL REFERENCES security_breaches(id),
  channel    TEXT    NOT NULL,  -- 'opc' | 'individual' | 'other_organisation'
  sent_at    TEXT    NOT NULL DEFAULT (datetime('now')),
  reference  TEXT               -- OPC reference number or notification ID
);
```

## Breach Worker — RROSH Assessment and OPC Report Draft

```typescript
// workers/pipeda-breach.ts
import { Env } from './types';

interface BreachPayload {
  description: string;
  cause?: string;
  affectedCount: number;
  dataCategories: string[];
  discoveredAt: string;
  determinedAt: string;   // day the organization determined the breach occurred (s.10.1(2))
  remediation?: string;
}

interface BreachRow {
  id: number;
  description: string;
  cause: string | null;
  affected_count: number;
  data_categories_json: string;
  discovered_at: string;
  determined_at: string;
  remediation: string | null;
  individuals_notified_at: string | null;
  assessed_by: string | null;
}

// PIPEDA s.10.1(8): RROSH assessment factors. There is no numeric threshold in the Act;
// a human must document the determination.
const RROSH_FACTORS = [
  'sensitivity of the personal information (s.10.1(8)(a))',
  'probability that the information has been, is being or will be misused (s.10.1(8)(b))',
] as const;

// PIPEDA s.10.1(7): examples of "significant harm".
const SIGNIFICANT_HARM = [
  'bodily harm', 'humiliation', 'damage to reputation or relationships',
  'loss of employment, business or professional opportunities', 'financial loss',
  'identity theft', 'negative effects on a credit record', 'damage to or loss of property',
] as const;

// SOR/2018-64 s.2(1)(a)-(g): prescribed content of the report to the Commissioner.
export function buildOpcReport(row: BreachRow): Record<string, unknown> {
  return {
    circumstances_and_cause: { circumstances: row.description, cause: row.cause },
    breach_day_or_period: { discoveredAt: row.discovered_at, determinedAt: row.determined_at },
    personal_information: JSON.parse(row.data_categories_json),
    affected_individuals: { count: row.affected_count },
    steps_to_reduce_or_mitigate_risk: row.remediation,
    steps_re_individuals: row.individuals_notified_at ? 'individuals notified' : 'not yet notified',
    contact_person: { name: row.assessed_by },
  };
}

export default {
  async fetch(request: Request, env: Env): Promise<Response> {
    const url = new URL(request.url);

    if (request.method === 'POST' && url.pathname === '/breach/report') {
      return handleReport(request, env);
    }
    if (request.method === 'POST' && url.pathname === '/breach/assess') {
      return handleAssess(request, env);
    }
    if (request.method === 'POST' && url.pathname === '/breach/opc-submitted') {
      return handleOpcSubmitted(request, env);
    }
    if (request.method === 'POST' && url.pathname === '/breach/individual-notified') {
      const { breachId } = await request.json<{ breachId: number }>();
      await notifyIndividuals(env, breachId);
      return Response.json({ breachId, individualsNotified: true });
    }
    if (request.method === 'GET' && url.pathname === '/breach/list') {
      return handleList(env);
    }

    return new Response('Not Found', { status: 404 });
  },
};

async function handleReport(request: Request, env: Env): Promise<Response> {
  const payload = await request.json<BreachPayload>();
  const { description, cause, affectedCount, dataCategories, discoveredAt, determinedAt, remediation } = payload;

  if (!description || !dataCategories?.length || !discoveredAt || !determinedAt) {
    return new Response(JSON.stringify({
      error: 'Missing required fields (description, dataCategories, discoveredAt, determinedAt)',
    }), { status: 400, headers: { 'Content-Type': 'application/json' } });
  }

  // Insert the breach unassessed. RROSH is a human determination under s.10.1(8), and the
  // 24-month retention clock runs from determined_at (SOR/2018-64 s.6(1)).
  const ins = await env.DB.prepare(
    `INSERT INTO security_breaches
       (description, cause, affected_count, data_categories, discovered_at, determined_at, remediation)
     VALUES (?, ?, ?, ?, ?, ?, ?)`
  ).bind(
    description, cause ?? null, affectedCount, JSON.stringify(dataCategories),
    discoveredAt, determinedAt, remediation ?? null
  ).run();

  const breachId = ins.meta.last_row_id as number;

  return new Response(JSON.stringify({
    breachId,
    rrosh: 'unassessed',
    assessmentRequired: true,
    factors: RROSH_FACTORS,
    significantHarmExamples: SIGNIFICANT_HARM,
    nextStep: 'Record the assessment via POST /breach/assess. If RROSH, report to the OPC as soon as feasible after determining the breach occurred (s.10.1(2)) using the OPC online form, and notify affected individuals as soon as feasible (s.10.1(3), (6)).',
  }), { status: 201, headers: { 'Content-Type': 'application/json' } });
}

async function handleAssess(request: Request, env: Env): Promise<Response> {
  const { breachId, rrosh, assessmentNotes, assessedBy } = await request.json<{
    breachId: number;
    rrosh: boolean;
    assessmentNotes: string;
    assessedBy: string;
  }>();

  if (!breachId || typeof rrosh !== 'boolean' || !assessmentNotes || !assessedBy) {
    return new Response(JSON.stringify({
      error: 'breachId, rrosh (boolean), assessmentNotes and assessedBy are required',
    }), { status: 400, headers: { 'Content-Type': 'application/json' } });
  }

  await env.DB.prepare(
    `UPDATE security_breaches
     SET rrosh = ?, assessment_notes = ?, assessed_by = ?
     WHERE id = ?`
  ).bind(rrosh ? 1 : 0, assessmentNotes, assessedBy, breachId).run();

  const row = await env.DB.prepare('SELECT * FROM security_breaches WHERE id = ?')
    .bind(breachId).first<BreachRow>();
  if (!row) return new Response('Not Found', { status: 404 });

  return new Response(JSON.stringify({
    breachId,
    rrosh,
    opcReportDraft: rrosh ? buildOpcReport(row) : null,
    nextStep: rrosh
      ? 'Submit the report through the OPC online breach report form as soon as feasible, notify affected individuals as soon as feasible, then record the OPC reference via POST /breach/opc-submitted.'
      : 'No OPC report required on this assessment; retain the record for at least 24 months after determined_at.',
  }), { status: 200, headers: { 'Content-Type': 'application/json' } });
}

async function handleOpcSubmitted(request: Request, env: Env): Promise<Response> {
  const { breachId, reference } = await request.json<{ breachId: number; reference: string }>();
  if (!breachId || !reference) {
    return new Response(JSON.stringify({ error: 'breachId and reference are required' }), {
      status: 400, headers: { 'Content-Type': 'application/json' },
    });
  }

  await env.DB.prepare(
    `UPDATE security_breaches SET reported_at = datetime('now') WHERE id = ?`
  ).bind(breachId).run();
  await env.DB.prepare(
    `INSERT INTO breach_notifications (breach_id, channel, reference) VALUES (?, 'opc', ?)`
  ).bind(breachId, reference).run();

  return Response.json({ breachId, recorded: true, reference });
}

async function handleList(env: Env): Promise<Response> {
  const { results } = await env.DB.prepare(
    `SELECT id, rrosh, assessed_by, affected_count, discovered_at, determined_at, reported_at
     FROM security_breaches
     ORDER BY determined_at DESC LIMIT 50`
  ).all();

  return new Response(JSON.stringify({ breaches: results }), {
    status: 200, headers: { 'Content-Type': 'application/json' },
  });
}
```

## 24-Month Record Retention Purge

```typescript
// workers/pipeda-purge.ts (scheduled)
export default {
  async scheduled(_event: ScheduledEvent, env: Env): Promise<void> {
    // SOR/2018-64 s.6(1): maintain a record of every breach for 24 months after the day the
    // organization determines that the breach occurred. Deleting earlier violates s.6(1).
    await env.DB.prepare(
      `DELETE FROM breach_notifications
       WHERE breach_id IN (
         SELECT id FROM security_breaches
         WHERE determined_at < datetime('now', '-24 months')
       )`
    ).run();
    await env.DB.prepare(
      `DELETE FROM security_breaches
       WHERE determined_at < datetime('now', '-24 months')`
    ).run();
  },
};
```

## Individual Notification Endpoint

```typescript
// Individuals are notified "as soon as feasible" after the organization determines a breach
// creates RROSH (PIPEDA s.10.1(3), (6)). Use direct notice under SOR/2018-64 s.4 (in person,
// by telephone, by mail, by email or other reasonable means) unless the indirect-notice
// conditions in s.5(1) apply, and include the content required by s.3(a)-(f).
async function notifyIndividuals(env: Env, breachId: number): Promise<void> {
  await env.DB.prepare(
    `UPDATE security_breaches
     SET individuals_notified_at = datetime('now') WHERE id = ?`
  ).bind(breachId).run();

  await env.DB.prepare(
    `INSERT INTO breach_notifications (breach_id, channel) VALUES (?, 'individual')`
  ).bind(breachId).run();
}
```

## Anti-patterns

- Deleting breach records before 24 months after the day the organisation determined the breach occurred — contrary to SOR/2018-64 s.6(1) (and PIPEDA s.10.3(1)).
- Using a fixed 72-hour clock as a hard deadline — PIPEDA has no 72-hour period; report to the OPC and notify individuals "as soon as feasible" after determining the breach occurred (s.10.1(2), (6)), with the available information.
- Auto-classifying RROSH from a count of affected individuals or a sensitive-category list — the statutory test is the s.10.1(8) assessment of sensitivity and probability of misuse; record a documented human determination.
- Conflating RROSH assessment with severity for internal purposes — RROSH is a legal threshold, not a priority label.
- Collecting SINs (Social Insurance Numbers) without strict necessity — SINs are sensitive personal information under a s.10.1(8) assessment.

## Gotchas

- Quebec's Law 25 (Bill 64) requires notification to the Commission d'accès à l'information (CAI) "promptly" where a confidentiality incident presents a risk of serious injury (s.3.5), not within 72 hours; the affected persons must also be notified (failing which the CAI may order it), and the incident must be entered in the register (s.3.8). If serving Quebec residents, comply with Law 25.
- PIPEDA applies to **employee personal information** in the federally regulated private sector; provincially regulated employers in ON/QC/BC/AB may be exempt.
- The OPC breach report form is available at: https://www.priv.gc.ca/en/report-a-concern/report-a-privacy-breach-at-your-organization/report-a-privacy-breach-at-your-business/
- Knowingly contravening s.10.1 (reporting) or s.10.3(1) (records) is an offence under s.28 (summary conviction fine up to CAD 10,000; indictable up to CAD 100,000). Complainants or the Commissioner may apply to the Federal Court under s.14; the Court may order corrective practices, publication of notice and damages including humiliation under s.16. PIPEDA does not provide for administrative monetary penalties.
- Bill C-36 (introduced 15 June 2026) would replace Part 1 of PIPEDA if enacted; it was not law as at 25 December 2026.

## Verification

```bash
# List recent breaches
wrangler d1 execute example-db --command \
  "SELECT id, rrosh, affected_count, determined_at, reported_at FROM security_breaches \
   ORDER BY determined_at DESC LIMIT 10;"

# Test breach report endpoint (returns rrosh "unassessed" for human assessment)
curl -X POST https://privacy.example.com/breach/report \
  -H 'Content-Type: application/json' \
  -d '{"description":"DB dump exposed","affectedCount":500,\
       "dataCategories":["SIN","email"],"discoveredAt":"2026-08-24T09:00:00Z",\
       "determinedAt":"2026-08-24T12:00:00Z"}'

# Record the assessment (rrosh=true requires a documented human assessment)
curl -X POST https://privacy.example.com/breach/assess \
  -H 'Content-Type: application/json' \
  -d '{"breachId":1,"rrosh":true,\
       "assessmentNotes":"SIN exposure; probable misuse","assessedBy":"Privacy Officer"}'

# Confirm notification record
wrangler d1 execute example-db --command \
  "SELECT * FROM breach_notifications ORDER BY sent_at DESC LIMIT 5;"
```

## Related

- [Australia Privacy Act workers D1](australia-privacy-act-workers-d1.md)
- [Hong Kong PDPO workers D1](hong-kong-pdpo-workers-d1.md)
- [Indonesia PDP Law workers D1](indonesia-pdp-law-workers-d1.md)

## Sources

- PIPEDA (S.C. 2000, c. 5), s.10.1: https://laws-lois.justice.gc.ca/eng/acts/p-8.6/section-10.1.html
- PIPEDA full text: https://laws-lois.justice.gc.ca/eng/acts/P-8.6/FullText.html
- Breach of Security Safeguards Regulations (SOR/2018-64), s.6: https://laws-lois.justice.gc.ca/eng/regulations/SOR-2018-64/section-6.html
- Breach of Security Safeguards Regulations full text: https://laws.justice.gc.ca/eng/regulations/SOR-2018-64/FullText.html
- OPC — Report a privacy breach at your business: https://www.priv.gc.ca/en/report-a-concern/report-a-privacy-breach-at-your-organization/report-a-privacy-breach-at-your-business/
- Quebec private-sector Act (CQLR c. P-39.1), s.3.5: https://www.legisquebec.gouv.qc.ca/en/document/cs/P-39.1
- CAI — Incidents de confidentialité et mesures de sécurité (entreprises privées): https://www.cai.gouv.qc.ca/protection-renseignements-personnels/information-entreprises-privees/incidents-confidentialite-mesures-securite-entreprises
- Bill C-36 (45-1) LegisInfo: https://www.parl.ca/LegisInfo/en/bill/45-1/C-36
- Cloudflare D1: https://developers.cloudflare.com/d1/
