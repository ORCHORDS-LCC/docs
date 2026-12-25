# Australia Privacy Act 1988 (2024 Amendments) Compliance with Workers and D1

Date: 2026-08-24 / Author: example.com / Status: production

---

## Status correction

Earlier revisions of this card described the Act as covering all Australian-facing applications without the small-business test; presented APP 12 and APP 13 as fixed 30-day deadlines for every entity; said an NDB statement must include "steps taken" and implied a 30-day notification deadline; called a non-existent OAIC API at `https://www.oaic.gov.au/api/ndb-notify`; claimed the 2024 amendments created a direct right of action for APP breaches; said APP 8 could rely on adequacy; said the OAIC can issue civil penalty orders itself at up to AUD 50 million; and said `--location` could pin D1 replicas to Australian regions. Corrected on 2026-12-25 against the Privacy Act 1988 (Cth) compilation No. 105 (compilation date 10 December 2026, C2026C00555), the Privacy and Other Legislation Amendment Act 2024 (Act No. 128 of 2024), the Privacy Legislation Amendment (Enforcement and Other Measures) Act 2022 (Act No. 83 of 2022), the Crimes (Amount of a Penalty Unit) Instrument 2026 (F2026N00424), OAIC APP guidelines and regulatory guides, and Cloudflare D1 data-location documentation:

- **Scope and small-business test (s.6D):** the Act applies to APP entities with an Australian link (s.5B). An organisation is not a small business operator if its annual turnover for the previous financial year is more than A$3,000,000 (s.6D(1)); a new business uses the current-year test (s.6D(2)). The exemption is lost if the business has had annual turnover of more than A$3,000,000 for a financial year that ended after it started and after the section commenced (s.6D(4)(a)); if the entity provides a health service to another individual and holds any health information except in an employee record (s.6D(4)(b)); if it discloses personal information about another individual to anyone else for a benefit, service or advantage (s.6D(4)(c)); if it provides a benefit, service or advantage to collect personal information about another individual from anyone else (s.6D(4)(d)); if it is a contracted service provider for a Commonwealth contract (s.6D(4)(e)); or if it is a credit reporting body (s.6D(4)(f)). s.6D(7) preserves the exemption for a disclosure under s.6D(4)(c) made with consent or as required or authorised by legislation; s.6D(8) preserves it for a collection under s.6D(4)(d) made with consent or as required or authorised by legislation where a benefit, service or advantage is provided to be allowed to collect the information; s.6D(9) treats a body corporate related to a body corporate that carries on a non-small business as not being a small business operator.
- **APP 12 and APP 13 timing:** APP 12.4(a)(i) requires an agency to respond within 30 calendar days; for an organisation APP 12.4(a)(ii) requires a response "within a reasonable period after the request is made", and the OAIC's Chapter 12 guidance says a reasonable period should generally not exceed 30 calendar days. APP 13.5 applies the same distinction to correction requests and prohibits charging. A refusal must be accompanied by a written notice under APP 12.9 or APP 13.3, and APP 13.4 gives the individual a right to request an associated statement. The universal "30 days" statement is withdrawn.
- **Notifiable Data Breaches (Part IIIC):** an eligible data breach is defined in s.26WE (with the remedial-action exception in s.26WF). A suspected breach must be assessed reasonably and expeditiously, with all reasonable steps taken to complete the assessment within 30 days after becoming aware (s.26WH(2)). The entity must prepare a statement and give a copy to the Commissioner as soon as practicable after reasonable grounds to believe there has been an eligible data breach (s.26WK(2)). The s.26WK(3) statement must set out (a) the identity and contact details of the entity, (b) a description of the breach, (c) the kinds of information concerned, and (d) recommendations about the steps individuals should take — not "steps taken". Notification to individuals is as soon as practicable under s.26WL(3) (all affected individuals, at-risk individuals, or website publication plus publicity); the Commissioner may direct notification under s.26WR. There is no 72-hour or 30-day notification deadline; the 30-day period is the assessment window. Contravening s.26WH(2), s.26WK(2), s.26WL(3) or s.26WR(10) is an interference with privacy (s.13(4A)).
- **OAIC lodging channel:** there is no OAIC API at `https://www.oaic.gov.au/api/ndb-notify`, and the automated POST to that address is withdrawn. Eligible data breach statements are lodged through the OAIC online Notifiable Data Breach form linked from the OAIC "Report a data breach" page (https://www.oaic.gov.au/privacy/notifiable-data-breaches/report-a-data-breach; form at https://forms.business.gov.au/smartforms/landing.htm?formCode=OAIC-NDB). Record the OAIC reference, lodgement time and individual-notice time in `breach_log`.
- **Cross-border disclosure (APP 8 and s.16C):** APP 8.1 requires reasonable steps to ensure the overseas recipient does not breach the APPs (other than APP 1); s.16C makes the discloser accountable for the recipient's acts. APP 8.2 sets out exceptions, including a substantially similar law or binding scheme or a prescribed country or scheme (s.6A(4) covers foreign-law-required acts), consent after express information, law or court-required disclosure, permitted general situations, international agreements and enforcement-related activity. There is no general adequacy whitelist; contractual safeguards such as the s.95B standard may support reasonable steps but are not a statutory exception. The "rely on adequacy" statement is withdrawn.
- **Penalties and enforcement:** the OAIC does not impose civil penalty orders itself; it applies to the Federal Court or the Federal Circuit and Family Court (s.80U). s.13G (serious interference): for a body corporate, the greatest of A$50 million, three times the benefit obtained and 30% of adjusted turnover; for others, A$2.5 million. s.13H (other interference): 2,000 penalty units. s.13K(1) (specified APP breaches) and s.13K(2) (non-compliant s.26WK statement): 200 penalty units. The OAIC may issue infringement notices (s.80UB) and compliance notices (s.80UC); non-compliance with a compliance notice is a civil penalty provision (s.80UC(4), 200 penalty units). The penalty unit is A$330 for 7 November 2024 to 30 June 2026 and A$364 from 1 July 2026 (Crimes (Amount of a Penalty Unit) Instrument 2026, F2026N00424): 2,000 units is A$728,000 (was A$660,000) and 200 units is A$72,800 (was A$66,000).
- **No general direct right of action for APP breaches:** the 2024 Act did not create a direct right of action for APP contraventions. The individual cause of action it created is the Schedule 2 statutory tort for serious invasions of privacy, in force since 10 June 2025. The second-tranche exposure draft Privacy Amendment (Personal Data Protection) Bill 2026, released on 31 August 2026 with consultation closed on 18 September 2026, is not law. The earlier "direct right of action" statement is withdrawn.
- **D1 data location:** D1 jurisdictions are `eu`, `fedramp` and `us`, set only at database creation and not changeable afterwards; a jurisdiction takes precedence over a location hint. Location hints (`wnam`, `enam`, `weur`, `eeur`, `apac`, `oc`) are hints only, and there is no Australia jurisdiction. Read replication creates a replica in every available region, including the primary's region, unless a jurisdiction restricts it to that jurisdiction. Jurisdiction controls where the database instance runs and persists, not where Workers execute. The "`--location` pins replicas to Australian regions" claim is withdrawn.

## Symptom / Use-case

Your application collects personal information from Australian residents. You need to comply with the Privacy Act 1988 (Cth), including the 13 Australian Privacy Principles (APPs), the Notifiable Data Breaches scheme in Part IIIC, and the 2024 amendments to the Act. Workers + D1 can host access and breach-workflow endpoints, but the legal duties are those of the APP entity, not of the runtime.

## Context

As at 25 December 2026, the current compilation is the Privacy Act 1988 compilation No. 105 (compilation date 10 December 2026, C2026C00555). The Privacy and Other Legislation Amendment Act 2024 (Act No. 128 of 2024) commenced in stages: most of Schedule 1, including the criminal doxxing offences in Schedule 3, on 11 December 2024; the statutory tort in Schedule 2 on 10 June 2025; and the automated decision-making (ADM) transparency amendments (APP 1.7–1.9) on 10 December 2026. The Privacy (Children's Online Privacy) Code 2026 (F2026L01709) was registered on 10 December 2026 and commences on 10 December 2027. The 2026 tranche-2 exposure draft is not law.

The Act covers APP entities with an Australian link (s.5B). The s.6D small-business exemption means an organisation with annual turnover of A$3,000,000 or less is generally not covered, unless one of the s.6D(4) exceptions applies (including health service providers, disclosure of personal information for a benefit, collection for a benefit, Commonwealth contract service providers and credit reporting bodies; see the Status correction for s.6D(7)–(9)).

Key APPs relevant to engineering:
- **APP 1** — open and transparent management; privacy policy; ADM transparency in APP 1.7–1.9 from 10 December 2026
- **APP 3** — collection of solicited personal information (minimisation; consent for sensitive information)
- **APP 4** — dealing with unsolicited personal information
- **APP 5** — notification of collection
- **APP 6** — use or disclosure of personal information (purpose limitation)
- **APP 8** — cross-border disclosure of personal information
- **APP 11** — security of personal information
- **APP 12** — access to personal information
- **APP 13** — correction of personal information

## APP 12 — Access Endpoint (Worker querying D1)

```typescript
// workers/privacy-access.ts
import { Env } from './types';

interface AccessRequest {
  userId: string;
}

export default {
  async fetch(request: Request, env: Env): Promise<Response> {
    if (request.method !== 'POST') {
      return new Response('Method Not Allowed', { status: 405 });
    }

    const { userId } = await request.json<AccessRequest>();
    if (!userId) {
      return new Response(JSON.stringify({ error: 'userId required' }), {
        status: 400,
        headers: { 'Content-Type': 'application/json' },
      });
    }

    // APP 12.4(a): an agency must respond within 30 calendar days; an
    // organisation must respond within a reasonable period after the request
    // is made (OAIC Chapter 12 guidance: generally no more than 30 calendar
    // days). Log every request for the period.
    await env.DB.prepare(
      `INSERT INTO access_requests (user_id, requested_at, status)
       VALUES (?, datetime('now'), 'pending')`
    ).bind(userId).run();

    // Gather all personal information held about the individual.
    const [profile, consents, activityLogs] = await Promise.all([
      env.DB.prepare('SELECT * FROM users WHERE id = ?').bind(userId).first(),
      env.DB.prepare(
        'SELECT purpose, collected_at FROM consent_records WHERE user_id = ?'
      ).bind(userId).all(),
      env.DB.prepare(
        `SELECT action, occurred_at FROM audit_log
         WHERE user_id = ? ORDER BY occurred_at DESC LIMIT 200`
      ).bind(userId).all(),
    ]);

    if (!profile) {
      return new Response(JSON.stringify({ error: 'Individual not found' }), {
        status: 404,
        headers: { 'Content-Type': 'application/json' },
      });
    }

    const payload = {
      personal_information: profile,
      consent_records: consents.results,
      activity: activityLogs.results,
      held_by: 'Example Pty Ltd',
      response_basis:
        'Privacy Act 1988 (Cth) APP 12.4(a)(ii) — reasonable period after the request',
      act_reference: 'Privacy Act 1988 (Cth) APP 12',
    };

    await env.DB.prepare(
      `UPDATE access_requests SET status = 'fulfilled', fulfilled_at = datetime('now')
       WHERE user_id = ? AND status = 'pending'`
    ).bind(userId).run();

    return new Response(JSON.stringify(payload), {
      status: 200,
      headers: { 'Content-Type': 'application/json' },
    });
  },
};
```

This is a starter sketch: it does not implement identity verification, the APP 12.2–12.3 refusal grounds, the APP 12.9 written refusal notice, or the APP 12 access-charge rules.

## APP 11 — Security: D1 Field-Level Encryption

APP 11.1 requires reasonable steps to protect personal information from misuse, interference, loss, unauthorised access, modification or disclosure. APP 11.2 requires destruction or de-identification when the information is no longer needed, unless it is part of a Commonwealth record or the entity is required by Australian law or a court order to retain it. APP 11.3, added by the 2024 Act, confirms that reasonable steps include technical and organisational measures (and applies to personal information held from 11 December 2024). Field-level encryption with the Web Crypto API is one technical measure; key management, access control, logging and retention are equally part of the APP 11.1/11.3 assessment.

```typescript
// lib/fieldEncrypt.ts
const ALGO = { name: 'AES-GCM', length: 256 } as const;

export async function encryptField(
  plaintext: string,
  keyHex: string
): Promise<string> {
  const raw = hexToBytes(keyHex);
  const key = await crypto.subtle.importKey('raw', raw, ALGO, false, ['encrypt']);
  const iv = crypto.getRandomValues(new Uint8Array(12));
  const enc = await crypto.subtle.encrypt(
    { name: 'AES-GCM', iv },
    key,
    new TextEncoder().encode(plaintext)
  );
  // store iv + ciphertext as base64
  const combined = new Uint8Array(iv.byteLength + enc.byteLength);
  combined.set(iv, 0);
  combined.set(new Uint8Array(enc), iv.byteLength);
  return btoa(String.fromCharCode(...combined));
}

function hexToBytes(hex: string): Uint8Array {
  const bytes = new Uint8Array(hex.length / 2);
  for (let i = 0; i < hex.length; i += 2)
    bytes[i / 2] = parseInt(hex.slice(i, i + 2), 16);
  return bytes;
}
```

D1 schema:

```sql
CREATE TABLE IF NOT EXISTS users (
  id          TEXT PRIMARY KEY,
  email_enc   TEXT NOT NULL,   -- AES-GCM encrypted
  name_enc    TEXT NOT NULL,   -- AES-GCM encrypted
  created_at  TEXT NOT NULL DEFAULT (datetime('now')),
  deleted_at  TEXT
);

CREATE TABLE IF NOT EXISTS access_requests (
  id           INTEGER PRIMARY KEY AUTOINCREMENT,
  user_id      TEXT NOT NULL,
  requested_at TEXT NOT NULL,
  fulfilled_at TEXT,
  status       TEXT NOT NULL DEFAULT 'pending'
);
```

## Notifiable Data Breaches (NDB) Scheme — Assessment and OAIC Statement

Under Part IIIC, an eligible data breach (s.26WE) exists where there is unauthorised access to or disclosure of personal information, or loss in circumstances where access or disclosure is likely, and a reasonable person would conclude that there are likely to be serious harms to individuals. The remedial-action exception is in s.26WF. If there are reasonable grounds to suspect an eligible data breach, assess reasonably and expeditiously and take all reasonable steps to complete the assessment within 30 days after becoming aware (s.26WH(2)). After reasonable grounds to believe there has been an eligible data breach, prepare a statement and give a copy to the Commissioner as soon as practicable (s.26WK(2)); the statement must contain the four matters in s.26WK(3): entity identity and contact details, a description of the breach, the kinds of information concerned, and recommendations about the steps individuals should take. Notify individuals as soon as practicable under s.26WL(3). There is no 72-hour or 30-day notification deadline.

```typescript
// workers/breach-notify.ts
interface Env {
  DB: D1Database;
  NDB_QUEUE: Queue<BreachAssessment>;
}

export interface BreachAssessment {
  breachId: string;
  discoveredAt: string;
  description: string;
  affectedCount: number;
  dataCategories: string[];
}

// s.26WH(2): complete the assessment within 30 days after becoming aware.
export function assessmentDueAt(discoveredAt: string): string {
  const due = new Date(discoveredAt);
  due.setUTCDate(due.getUTCDate() + 30);
  return due.toISOString();
}

export default {
  async fetch(request: Request, env: Env): Promise<Response> {
    if (request.method !== 'POST') {
      return new Response('Method Not Allowed', { status: 405 });
    }

    const body = await request.json<Omit<BreachAssessment, 'breachId'>>();
    const breachId = crypto.randomUUID();

    // Record the suspected breach and its s.26WH(2) assessment deadline.
    // The assessment itself must decide whether there are reasonable grounds
    // to believe an eligible data breach occurred (s.26WE).
    await env.DB.prepare(
      `INSERT INTO breach_log
         (breach_id, description, affected_count, data_categories,
          discovered_at, assessment_due_at)
       VALUES (?, ?, ?, ?, ?, ?)`
    ).bind(
      breachId,
      body.description,
      body.affectedCount,
      JSON.stringify(body.dataCategories),
      body.discoveredAt,
      assessmentDueAt(body.discoveredAt)
    ).run();

    await env.NDB_QUEUE.send({
      breachId,
      discoveredAt: body.discoveredAt,
      description: body.description,
      affectedCount: body.affectedCount,
      dataCategories: body.dataCategories,
    });

    return Response.json(
      { breachId, assessmentDueAt: assessmentDueAt(body.discoveredAt) },
      { status: 202 }
    );
  },
};

// s.26WK(3): the statement must set out the matters below. Lodge it through
// the OAIC online Notifiable Data Breach form and record the receipt details.
export function buildOaicStatement(
  breach: { description: string; dataCategories: string[] },
  entity: { name: string; contact: string }
): Record<string, unknown> {
  return {
    entity_name: entity.name,
    entity_contact: entity.contact,
    breach_description: breach.description,
    kinds_of_information: breach.dataCategories,
    recommendations_for_individuals:
      'Monitor accounts for unusual activity and contact privacy@example.com.',
  };
}

export async function recordLodgement(
  env: Env,
  breachId: string,
  oaicReference: string,
  lodgedAt: string,
  individualNoticeAt: string | null
): Promise<void> {
  await env.DB.prepare(
    `UPDATE breach_log
     SET oaic_reference = ?, oaic_lodged_at = ?, individual_notice_at = ?
     WHERE breach_id = ?`
  ).bind(oaicReference, lodgedAt, individualNoticeAt, breachId).run();
}
```

## Anti-patterns

- Storing unencrypted sensitive fields (health, financial) directly in D1 text columns without technical and organisational measures — APP 11.1/11.3.
- Assuming every Australian-facing product is covered without checking the s.6D small-business exemption and the s.5B Australian link.
- Treating 30 calendar days as a universal APP 12/13 deadline: it is the agency deadline; organisations must respond within a reasonable period, and OAIC guidance says that generally should not exceed 30 calendar days.
- Building an automated POST to a non-existent OAIC API instead of lodging through the OAIC online form and recording the reference.
- Treating the 30-day period in s.26WH(2) as a notification deadline; notification is as soon as practicable under s.26WK(2) and s.26WL(3).
- Failing to handle unsolicited personal information: APP 4 requires a decision within a reasonable period whether it could have been collected under APP 3, and destruction or de-identification if it could not.
- Collecting more personal information than is reasonably necessary (APP 3 minimisation).

## Gotchas

- **No general direct right of action for APP breaches.** The individual cause of action is the Schedule 2 statutory tort for serious invasions of privacy (from 10 June 2025); the Schedule 2 tort has its own defences, exemptions and limitation periods. The 2026 tranche-2 exposure draft is not law.
- **APP 8 has no general adequacy whitelist.** APP 8.1 requires reasonable steps; s.16C makes the discloser accountable for the recipient's acts; the APP 8.2 exceptions include a substantially similar law, binding scheme or prescribed country or scheme, consent after express information, law-required disclosure, permitted general situations, international agreements and enforcement-related activity. Contractual safeguards can support reasonable steps but are not an exception in themselves.
- **D1 location:** jurisdiction options are `eu`, `fedramp` and `us`, set only at database creation and not changeable afterwards; there is no Australia jurisdiction. Location hints are requests only, not guarantees. Without a jurisdiction, read replication places a replica in every available region, including the primary's region; a jurisdiction keeps the database and its replicas in that jurisdiction. A jurisdiction controls where D1 runs and persists, not where Workers execute; use Regional Services to control request regions, and remember that an overseas recipient with an Australian link may itself be bound by the Act.
- **Penalties:** the OAIC applies to the Federal Court or the Federal Circuit and Family Court (s.80U); it also has infringement-notice (s.80UB) and compliance-notice (s.80UC) powers. s.13G (serious interference) for a body corporate is the greatest of A$50 million, three times the benefit obtained and 30% of adjusted turnover (A$2.5 million for others). s.13H is 2,000 penalty units. s.13K(1)/(2) and s.80UC(4) are 200 penalty units. The penalty unit is A$364 from 1 July 2026 (A$330 for 7 November 2024 to 30 June 2026), so the unit-based maximums are A$728,000 and A$72,800 (previously A$660,000 and A$66,000).
- **Sensitive information** (s.6(1): racial or ethnic origin, political opinions, membership of a political association, religious beliefs or affiliations, philosophical beliefs, membership of a professional or trade association, membership of a trade union, sexual orientation or practices, criminal record, health information, genetic information not otherwise health information, biometric information used for automated verification or identification, and biometric templates) requires consent under APP 3.3. "Consent" in s.6(1) means express or implied, but OAIC guidance says entities should generally seek express consent.
- **Employee records exemption (s.7B(3))** is narrow: it applies only to an act or practice directly related to both a current or former employment relationship and an employee record, for the purposes of s.7(1)(ee). It does not cover prospective employees, volunteers or contractors, or non-employment uses, and it does not apply to the Schedule 2 statutory tort.
- **Children's Online Privacy Code:** registered 10 December 2026 (F2026L01709); commences 10 December 2027 and is not enforceable in December 2026.
- **Keep request and assessment evidence:** s.26WH(2) assessment records and APP 12/APP 13 request logs are the evidence an OAIC assessment or court proceeding will examine.

## Verification

```bash
# Confirm access request is logged
wrangler d1 execute example-db --command \
  "SELECT * FROM access_requests ORDER BY requested_at DESC LIMIT 5;"

# Confirm breach log and assessment deadline
wrangler d1 execute example-db --command \
  "SELECT breach_id, discovered_at, assessment_due_at, oaic_reference
   FROM breach_log ORDER BY discovered_at DESC LIMIT 5;"

# Smoke-test access endpoint
curl -X POST https://privacy.example.com/access \
  -H 'Content-Type: application/json' \
  -d '{"userId":"u_001"}'
```

## Related

- [south-korea-pipa-workers-d1-consent.md](south-korea-pipa-workers-d1-consent.md)
- [canada-pipeda-workers-d1-breach.md](canada-pipeda-workers-d1-breach.md)
- [indonesia-pdp-law-workers-d1.md](indonesia-pdp-law-workers-d1.md)
- [hong-kong-pdpo-workers-d1.md](hong-kong-pdpo-workers-d1.md)
- [australia-privacy-act-1988-workers-d1-compliance.md](australia-privacy-act-1988-workers-d1-compliance.md)
- [australia-privacy-act-reform-2026.md](australia-privacy-act-reform-2026.md)

## Sources

- Privacy Act 1988 (Cth), compilation No. 105 (compilation date 10 December 2026, C2026C00555): https://www.legislation.gov.au/C2004A03712/latest
- Privacy and Other Legislation Amendment Act 2024 (Act No. 128 of 2024): https://www.legislation.gov.au/C2024A00128/asmade
- Privacy Legislation Amendment (Enforcement and Other Measures) Act 2022 (Act No. 83 of 2022): https://www.legislation.gov.au/C2022A00083/asmade
- Crimes (Amount of a Penalty Unit) Instrument 2026 (F2026N00424): https://www.legislation.gov.au/F2026N00424
- OAIC — Read the Australian Privacy Principles: https://www.oaic.gov.au/privacy/australian-privacy-principles/read-the-australian-privacy-principles
- OAIC — Australian Privacy Principles guidelines: https://www.oaic.gov.au/privacy/australian-privacy-principles/australian-privacy-principles-guidelines
- OAIC — Chapter 1: APP 1 Open and transparent management of personal information: https://www.oaic.gov.au/privacy/australian-privacy-principles/australian-privacy-principles-guidelines/chapter-1-app-1-open-and-transparent-management-of-personal-information
- OAIC — Chapter 8: APP 8 Cross-border disclosure of personal information: https://www.oaic.gov.au/privacy/australian-privacy-principles/australian-privacy-principles-guidelines/chapter-8-app-8-cross-border-disclosure-of-personal-information
- OAIC — Chapter 11: APP 11 Security of personal information: https://www.oaic.gov.au/privacy/australian-privacy-principles/australian-privacy-principles-guidelines/chapter-11-app-11-security-of-personal-information
- OAIC — Chapter 12: APP 12 Access to personal information: https://www.oaic.gov.au/privacy/australian-privacy-principles/australian-privacy-principles-guidelines/chapter-12-app-12-access-to-personal-information
- OAIC — Chapter 13: APP 13 Correction of personal information: https://www.oaic.gov.au/privacy/australian-privacy-principles/australian-privacy-principles-guidelines/chapter-13-app-13-correction-of-personal-information
- OAIC — Notifiable data breaches: https://www.oaic.gov.au/privacy/notifiable-data-breaches
- OAIC — Report a data breach: https://www.oaic.gov.au/privacy/notifiable-data-breaches/report-a-data-breach
- OAIC — Notifiable Data Breach online form: https://forms.business.gov.au/smartforms/landing.htm?formCode=OAIC-NDB
- OAIC — Guide to privacy regulatory action, Chapter 8A: Compliance notices (updated 2 December 2026): https://www.oaic.gov.au/about-the-OAIC/our-regulatory-approach/guide-to-privacy-regulatory-action/chapter-8a-compliance-notices
- OAIC — Children's Online Privacy Code: https://www.oaic.gov.au/privacy/privacy-registers/privacy-codes/childrens-online-privacy-code
- Attorney-General's Department — Privacy Reform exposure draft consultation (31 August 2026): https://consultations.ag.gov.au/rights-and-protections/privacy-reform/
- Cloudflare D1 — Data location: https://developers.cloudflare.com/d1/configuration/data-location/
- Cloudflare D1 — Read replication: https://developers.cloudflare.com/d1/best-practices/read-replication/
- Cloudflare D1 docs: https://developers.cloudflare.com/d1/
