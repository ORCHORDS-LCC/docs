# Philippines Data Privacy Act 2012 — Cloudflare Workers & D1 Implementation

Date: 2026-08-24 / Author: example.com / Status: production

---

## Status correction

Earlier revisions of this card stated that the DPA applies to any entity processing personal
information of Philippine residents regardless of where it is based, described six data
subject rights without the right to be informed, listed biometrics and financial records as
statutory sensitive personal information, required DPO registration within 30 days through
privacy.gov.ph, treated a PIA as mandatory before launch, gave a 15-calendar-day DSR response
deadline, and said any SPI breach is notifiable regardless of severity. Corrected on 2026-12-25
against RA 10173, its IRR, and NPC circulars and advisories:

- **Scope (DPA s.4, s.6; IRR Rule II s.4):** the DPA applies where the entity is found or
  established in the Philippines; the act relates to personal information of a Philippine
  citizen or resident; processing is done in the Philippines; or the entity has a listed link
  (equipment in the Philippines, office/branch/agency, contract in the Philippines, central
  management and control, parent or affiliate access, carrying on business, or collecting or
  holding personal information in the Philippines). It is not an unqualified worldwide rule
  over all processing of Philippine residents' data.
- **Rights (seven):** DPA s.16(a)–(f) provides the rights to be informed, to be furnished
  information, to access, to rectification, to erasure/blocking, and to damages; s.18 provides
  portability; the right to object is in IRR Rule VIII s.34(b). The previous six-right list
  omitted the right to be informed and is replaced.
- **SPI (DPA s.3(l)):** (1) race, ethnic origin, marital status, age, color, and religious,
  philosophical or political affiliations; (2) health, education, genetic or sexual life, or
  proceedings for an offence, disposal of proceedings or sentence; (3) government-issued
  identifiers including social security numbers, health records, licences and tax returns;
  (4) data declared classified by executive order or an act of Congress. Biometrics and
  financial records are not enumerated in s.3(l); financial data may still be "other
  information that may be used to enable identity fraud" for breach notification.
- **DPO and registration:** every PIC and PIP must designate a DPO (IRR Rule VI s.26(a); NPC
  Advisory 2017-01). Registration is required only for covered entities under NPC Circular
  2022-04 s.5: 250 or more employees; SPI of 1,000 or more individuals; processing likely to
  pose a risk to data subjects' rights and freedoms; or a government agency or
  instrumentality. A DPS involving automated decision-making or profiling is always
  registered (s.5(A)). Registration is through the NPCRS
  (https://npcregistration.privacy.gov.ph/) within **20 days** of system commencement or DPO
  appointment; minor amendments and DPO changes within **10 days**; one DPO per entity (s.8).
  The circular took effect on 11 January 2023 and its 180-day transitory period ended on
  10 July 2023. The earlier "register within 30 days" and privacy.gov.ph portal statements are
  withdrawn.
- **PIA and PMP:** NPC Circular 2023-06 (1 December 2023, effective 30 March 2024, 12-month
  transitory period) repealed NPC Circular 16-01. Section 4(E) requires a privacy management
  programme and s.5 requires a PIA for every processing system involving personal data. The PIA
  need not be submitted to the NPC but must be available on request. NPC Circular 2026-01
  (24 November 2026) updates the PIA guidelines, effective 15 calendar days after newspaper
  publication with a 120-day transitory period, modifying ss.4(D), 5 and the second sentence of
  s.7 of Circular 2023-06 and superseding NPC Advisory 2017-03.
- **DSR response period:** NPC Advisory No. 2021-01 (29 January 2021) s.5(E) requires
  compliance without undue delay and within **30 working days** after receipt of the request
  and any necessary supporting documentation, with a single extension of up to **15 working
  days** for complex or numerous requests after notifying the data subject of the reason.
  Government agencies follow RA 11032. The previous "15 calendar days per NPC rules" is
  withdrawn. The September 2026 draft circular on Data Subject Rights (public consultation
  closed 5 October 2026) proposes 15 calendar days to acknowledge and 30 calendar days to
  resolve, with a possible 30-day extension; it is only a draft and was not in force as of
  2026-12-25. Advisory 2021-01 remains the operative guidance.
- **Breach (IRR s.38; NPC Circular 16-03):** notification to the Commission and affected data
  subjects is required within **72 hours** of knowledge or reasonable belief, and only when
  all three s.11 conditions are met: the breach involves SPI or other information usable to
  enable identity fraud; there is reason to believe the information was acquired by an
  unauthorised person; and the acquisition is likely to give rise to a real risk of serious
  harm. The full breach report follows within 5 days unless the Commission allows longer. The
  previous "any SPI breach regardless of severity" rule is withdrawn.
- **Withdrawal and objection:** under IRR Rule VIII s.34(b), when a data subject objects or
  withholds consent the PIC stops processing unless the data is needed under a subpoena, for
  obvious purposes (including contract/service or employment), or under a legal obligation.
  Erasure/blocking is available where consent is withdrawn or objection is made and there is
  no other legal ground or overriding legitimate interest (s.34(e)(4)(d)). Withdrawal is not
  an automatic trigger for deletion of all data.
- **Penalties:** penalties are graduated under DPA ss.25–36, with corporate officers liable
  under s.34 and maximum penalties where at least 100 persons are harmed (s.35); there is no
  flat PHP 5 million per-violation figure.

---

## Symptom / Use-case

Your application collects personal information from users in the Philippines and you need to
comply with Republic Act 10173 (Data Privacy Act of 2012). You must determine whether
registration applies to you, designate and (where covered) register a Data Protection Officer
(DPO), implement data subject rights endpoints, maintain a privacy impact assessment (PIA), and
build a breach notification pipeline — all within a Cloudflare Workers + D1 architecture.

## Context

- **Scope:** DPA s.4 and s.6, and IRR Rule II s.4, apply to entities found or established in
  the Philippines, processing relating to a Philippine citizen or resident, processing done in
  the Philippines, or entities with listed links to the Philippines.
- **SPI:** the four categories in DPA s.3(l); processing is prohibited except under s.13(a)–(f).
- **Rights:** informed, object, access, rectification, erasure/blocking, damages (s.16;
  IRR Rule VIII s.34), and portability (s.18).
- **DPO and registration:** all PICs/PIPs designate a DPO; covered entities register via NPCRS
  within 20 days; one DPO per entity.
- **PIA and PMP:** Circular 2023-06 ss.4(E), 5; PIA retained, not filed. Circular 2026-01
  updates the PIA methodology.
- **DSR timing:** Advisory 2021-01 s.5(E): 30 working days plus one 15-working-day extension
  for complex or numerous requests, with notice.
- **Breach:** Circular 16-03 s.11 three-limb test; 72 hours to the Commission and affected data
  subjects; full report within 5 days.
- **Penalties:** DPA ss.25–36.

## D1 Schema: personal_data_inventory and data_subject_requests

```typescript
// migrations/0001_philippines_dpa.sql
export const SCHEMA = `
CREATE TABLE IF NOT EXISTS personal_data_inventory (
  id          TEXT PRIMARY KEY DEFAULT (lower(hex(randomblob(16)))),
  data_type   TEXT NOT NULL,          -- 'ordinary' | 'sensitive'
  category    TEXT NOT NULL,          -- e.g. 'health', 'government_id', 'offense_proceedings'
  purpose     TEXT NOT NULL,
  legal_basis TEXT NOT NULL,          -- DPA s.12 or s.13 basis
  retention_days INTEGER NOT NULL,
  pia_ref     TEXT,                   -- R2 key for the retained PIA (not filed with NPC)
  created_at  TEXT NOT NULL DEFAULT (datetime('now'))
);

CREATE TABLE IF NOT EXISTS data_subject_requests (
  id           TEXT PRIMARY KEY DEFAULT (lower(hex(randomblob(16)))),
  subject_id   TEXT NOT NULL,
  request_type TEXT NOT NULL CHECK(request_type IN
                 ('information','object','access','rectification','erasure','portability','damages')),
  status       TEXT NOT NULL DEFAULT 'pending'
                 CHECK(status IN ('pending','processing','completed','denied')),
  received_at  TEXT NOT NULL DEFAULT (datetime('now')),
  deadline_at  TEXT NOT NULL,         -- received_at + 30 working days (Advisory 2021-01 s.5(E))
  extended_until TEXT,                -- optional: up to +15 working days with notice
  resolved_at  TEXT,
  notes        TEXT
);

CREATE TABLE IF NOT EXISTS breach_log (
  id              TEXT PRIMARY KEY DEFAULT (lower(hex(randomblob(16)))),
  knowledge_at    TEXT NOT NULL DEFAULT (datetime('now')),
  notify_deadline TEXT NOT NULL,      -- knowledge_at + 72 hours
  followup_deadline TEXT NOT NULL,    -- knowledge_at + 5 days (full report)
  notifiable      INTEGER NOT NULL DEFAULT 0,
  npc_notified_at TEXT,
  subjects_notified_at TEXT,
  affected_count  INTEGER,
  description     TEXT NOT NULL,
  facts_json      TEXT NOT NULL       -- Circular 16-03 s.11 assessment facts
);
`;
```

## Workers API: Data Subject Rights Endpoints

```typescript
// src/dpa-rights.ts
import { Env } from './types';

const DSR_DEADLINE_WORKING_DAYS = 30;       // Advisory 2021-01 s.5(E)
const DSR_EXTENSION_WORKING_DAYS = 15;      // one extension, notified
const VALID_TYPES = [
  'information', 'object', 'access', 'rectification',
  'erasure', 'portability', 'damages',
] as const;
type DSRType = typeof VALID_TYPES[number];

// Skip weekends. Load Philippine regular and special holidays into a skip set
// in production; this helper handles weekends only.
function addWorkingDays(start: Date, days: number): Date {
  const d = new Date(start);
  let remaining = days;
  while (remaining > 0) {
    d.setUTCDate(d.getUTCDate() + 1);
    const dow = d.getUTCDay();
    if (dow !== 0 && dow !== 6) remaining--;
  }
  return d;
}

export async function handleDSR(request: Request, env: Env): Promise<Response> {
  const url = new URL(request.url);
  const path = url.pathname;

  if (request.method === 'POST' && path === '/privacy/request') {
    return createDSR(request, env);
  }
  if (request.method === 'GET' && path.startsWith('/privacy/request/')) {
    const id = path.split('/').pop()!;
    return getDSRStatus(id, env);
  }
  if (request.method === 'POST' && path === '/privacy/request/extend') {
    return extendDSR(request, env);
  }
  return new Response('Not found', { status: 404 });
}

async function createDSR(request: Request, env: Env): Promise<Response> {
  const body = await request.json<{
    subject_id: string;
    request_type: string;
    details?: string;
  }>();

  if (!VALID_TYPES.includes(body.request_type as DSRType)) {
    return new Response(JSON.stringify({ error: 'Invalid request_type' }), {
      status: 400,
      headers: { 'Content-Type': 'application/json' },
    });
  }

  const deadlineAt = addWorkingDays(new Date(), DSR_DEADLINE_WORKING_DAYS);

  const result = await env.DB.prepare(
    `INSERT INTO data_subject_requests (subject_id, request_type, deadline_at, notes)
     VALUES (?, ?, ?, ?) RETURNING id`
  )
    .bind(body.subject_id, body.request_type, deadlineAt.toISOString(), body.details ?? null)
    .first<{ id: string }>();

  return new Response(JSON.stringify({
    id: result?.id,
    deadline: deadlineAt.toISOString(),
    basis: 'NPC Advisory 2021-01 s.5(E): 30 working days',
  }), {
    status: 201,
    headers: { 'Content-Type': 'application/json' },
  });
}

async function getDSRStatus(id: string, env: Env): Promise<Response> {
  const row = await env.DB.prepare(
    `SELECT id, request_type, status, received_at, deadline_at, extended_until, resolved_at
     FROM data_subject_requests WHERE id = ?`
  )
    .bind(id)
    .first();

  if (!row) return new Response('Not found', { status: 404 });
  return new Response(JSON.stringify(row), { headers: { 'Content-Type': 'application/json' } });
}

async function extendDSR(request: Request, env: Env): Promise<Response> {
  const { id, reason } = await request.json<{ id: string; reason: string }>();
  const row = await env.DB.prepare(
    `SELECT deadline_at FROM data_subject_requests WHERE id = ?`
  ).bind(id).first<{ deadline_at: string }>();
  if (!row) return new Response('Not found', { status: 404 });

  // One extension only, for complex or numerous requests, with notice of the reason.
  const extended = addWorkingDays(new Date(row.deadline_at), DSR_EXTENSION_WORKING_DAYS);
  await env.DB.prepare(
    `UPDATE data_subject_requests
     SET extended_until = ?, status = 'processing', notes = COALESCE(notes, '') || ?
     WHERE id = ? AND extended_until IS NULL`
  ).bind(extended.toISOString(), `\nExtension reason: ${reason}`, id).run();

  return new Response(JSON.stringify({
    id,
    extended_until: extended.toISOString(),
    notice: 'Notify the data subject of the reason for the extension',
  }), { headers: { 'Content-Type': 'application/json' } });
}
```

## 72-Hour Breach Notification Pipeline

```typescript
// src/breach-detection.ts
export interface BreachFacts {
  description: string;
  affectedCount: number;
  spiOrIdentityFraud: boolean;              // Circular 16-03 s.11 condition 1
  suspectedUnauthorisedAcquisition: boolean; // condition 2
  likelyRealRiskSeriousHarm: boolean;        // condition 3
  knowledgeAt: number;
}

export function isNotifiable(f: BreachFacts): boolean {
  return (
    f.spiOrIdentityFraud &&
    f.suspectedUnauthorisedAcquisition &&
    f.likelyRealRiskSeriousHarm
  );
}

export async function logBreach(env: Env, f: BreachFacts): Promise<{
  id: string;
  notifiable: boolean;
  notifyDeadline: string;
  followupDeadline: string;
}> {
  const notifiable = isNotifiable(f);
  const notifyDeadline = new Date(f.knowledgeAt + 72 * 60 * 60 * 1000);
  const followupDeadline = new Date(f.knowledgeAt + 5 * 24 * 60 * 60 * 1000);

  const result = await env.DB.prepare(
    `INSERT INTO breach_log
       (description, affected_count, notifiable, knowledge_at,
        notify_deadline, followup_deadline, facts_json)
     VALUES (?, ?, ?, ?, ?, ?, ?) RETURNING id`
  )
    .bind(
      f.description, f.affectedCount, notifiable ? 1 : 0,
      new Date(f.knowledgeAt).toISOString(),
      notifyDeadline.toISOString(), followupDeadline.toISOString(), JSON.stringify(f),
    )
    .first<{ id: string }>();

  if (notifiable) {
    await fetch(env.BREACH_WEBHOOK_URL, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({
        breach_id: result?.id,
        affected_count: f.affectedCount,
        npc_notify_deadline: notifyDeadline.toISOString(),
        followup_deadline: followupDeadline.toISOString(),
        description: f.description,
      }),
    });
  }

  return {
    id: result?.id ?? '',
    notifiable,
    notifyDeadline: notifyDeadline.toISOString(),
    followupDeadline: followupDeadline.toISOString(),
  };
}

// Cron Worker: check for approaching 72-hour NPC notification deadlines
export async function checkBreachDeadlines(env: Env): Promise<void> {
  const cutoff = new Date(Date.now() + 6 * 60 * 60 * 1000).toISOString(); // 6 hours ahead
  const pending = await env.DB.prepare(
    `SELECT id, notify_deadline, followup_deadline, description FROM breach_log
     WHERE notifiable = 1 AND npc_notified_at IS NULL AND notify_deadline <= ?`
  )
    .bind(cutoff)
    .all();

  for (const breach of pending.results) {
    await fetch(env.NPC_ALERT_WEBHOOK_URL, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ urgent: true, breach }),
    });
  }
}
```

## NPC Registration and PIA Documentation Pattern

**Registration (NPC Circular 2022-04 s.5, s.7):** a PIC or PIP must register all its data
processing systems through the NPCRS (https://npcregistration.privacy.gov.ph/) if it employs
250 or more persons, processes SPI of 1,000 or more individuals, processes data likely to pose
a risk to the rights and freedoms of data subjects, or is a government agency or
instrumentality. A DPS involving automated decision-making or profiling is always registered
(s.5(A)). An entity that is not required to register may file the Annex 1 sworn declaration
and undertaking if it does not voluntarily register. Register the inaugural DPO/DPS within
20 days of appointment or commencement; minor amendments and a change of DPO within 10 days.
One DPO is registered per entity (s.8).

**DPO designation (IRR Rule VI s.26(a); NPC Advisory 2017-01):** every PIC and PIP designates
an accountable DPO, whether or not it is required to register.

**PIA and PMP (NPC Circular 2023-06 ss.4(E), 5):** a PIA must be undertaken for every
processing system involving personal data and kept available for the NPC on request; it need
not be submitted. NPC Circular 2026-01 (24 November 2026) updates the PIA guidelines, effective
15 calendar days after newspaper publication with a 120-day transitory period, modifying
ss.4(D), 5 and the second sentence of s.7 of Circular 2023-06 and superseding Advisory
2017-03. Store PIA documents in R2 with restricted access and reference them in the
`personal_data_inventory` table via `pia_ref`.

Document in your PIA:

- **Data flows**: what personal data is collected, from whom, for what purpose, stored where,
  shared with whom.
- **Risk assessment**: likelihood and severity of privacy risks per the NPC PIA methodology.
- **Mitigation measures**: encryption at rest (D1 encryption), HTTPS-only Workers, access
  control.
- **Retention schedule**: populate `personal_data_inventory.retention_days` per purpose.
- **DPO details**: designated DPO name and contact details.

## Anti-patterns

- **Ignoring SPI classification** — treating health, government identifiers or offence
  proceedings as ordinary data under-protects; tag rows with `data_type = 'sensitive'` and
  apply the s.13 basis and stricter controls.
- **Using a 15-calendar-day DSR deadline** — Advisory 2021-01 s.5(E) sets 30 working days,
  with at most one 15-working-day extension and notice. The September 2026 draft circular is
  not in force.
- **Self-certifying a breach as low severity to avoid notification** — notification is required
  when the three Circular 16-03 s.11 conditions are met, not on a general "SPI always
  notifiable" or internal-severity basis.
- **Assuming registration is always required** — only covered entities under Circular 2022-04
  s.5 register; DPO designation, however, applies to every PIC and PIP.

## Gotchas

- **Scope:** DPA s.4, s.6 and IRR Rule II s.4 apply where the entity is established in the
  Philippines, the act relates to a Philippine citizen or resident, processing is done in the
  Philippines, or the entity has a listed link. There is no "employs Philippine nationals"
  test.
- **Data portability:** responses must be in a structured, commonly used, machine-readable
  format (JSON or CSV is acceptable).
- **Consent:** must be time-stamped and purpose-specific; blanket consent forms are not
  valid. Consent is evidenced by written, electronic or recorded means (DPA s.3(b)).
- **Government agencies:** follow RA 11032 (Ease of Doing Business Act) timelines for requests.

## Verification

```bash
# Check DSR table for overdue requests
wrangler d1 execute project-db --command \
  "SELECT id, request_type, status, deadline_at, extended_until FROM data_subject_requests WHERE status NOT IN ('completed','denied') AND COALESCE(extended_until, deadline_at) < datetime('now');"

# Confirm notifiable breach notification deadlines within 6 hours
wrangler d1 execute project-db --command \
  "SELECT id, notify_deadline FROM breach_log WHERE notifiable = 1 AND npc_notified_at IS NULL AND notify_deadline <= datetime('now','+6 hours');"

# Confirm PIA references on inventory rows
wrangler d1 execute project-db --command "SELECT category, pia_ref FROM personal_data_inventory LIMIT 5;"
```

## Related

- `turkey-kvkk-workers-d1-personal-data-processing.md`
- `saudi-arabia-pdpl-workers-d1-consent-management.md`
- `argentina-pdpa-workers-d1-data-protection.md`
- `philippines-dpa-workers-d1.md`

## Sources

- Republic Act No. 10173 — https://privacy.gov.ph/data-privacy-act/
- Republic Act No. 10173, Official Gazette —
  https://www.officialgazette.gov.ph/2012/08/15/republic-act-no-10173/
- IRR of RA 10173 (consolidated as amended) —
  https://privacy.gov.ph/wp-content/uploads/2023/06/IRR_RA-10173-as-amended.pdf
- NPC Circular No. 16-03 (Personal Data Breach Management) —
  https://privacy.gov.ph/wp-content/uploads/2022/01/sgd-npc-circular-16-03-personal-data-breach-management.pdf
- NPC Circular No. 2022-04 (Registration, DPO, Seal of Registration) —
  https://privacy.gov.ph/wp-content/uploads/2023/05/Circular-2022-04-1.pdf
- NPC Circular No. 2023-06 (Security of Personal Data; repeals Circular 16-01) —
  https://privacy.gov.ph/wp-content/uploads/2024/03/NPC-Circular-Repeal-16-01-Signed.pdf
- NPC Circular No. 2026-01 (Updated Guidelines on the Conduct of PIA) —
  https://privacy.gov.ph/wp-content/uploads/2026/11/24-Nov-2026-Circular-Updated-Guidelines-on-the-Conduct-of-PIA-newspaper-pub.pdf
- NPC Advisory No. 2021-01 (Data Subject Rights) —
  https://privacy.gov.ph/wp-content/uploads/2026/05/SGD-Advisory-DS-Rights-29-Jan-2021.pdf
- NPC Registration System — https://npcregistration.privacy.gov.ph/
- NPC, Register as PIC/PIP — https://privacy.gov.ph/pips-and-pics/register/
- NPC Circulars — https://privacy.gov.ph/circulars/
