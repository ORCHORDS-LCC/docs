# Saudi Arabia PDPL — Cloudflare Workers & D1 Consent Management

Date: 2026-08-24 / Author: example.com / Status: production

## Status correction

Earlier revisions of this card stated that sensitive personal data of Saudi residents "must be
stored within the Kingdom of Saudi Arabia (KSA)" and "cannot be transferred abroad without SDAIA
authorisation", that controllers must appoint a Privacy Officer and publish a privacy notice in
Arabic, that legitimate interest requires advance regulatory approval, and that transfers were
submitted for SDAIA authorisation via ndmo.gov.sa. None of those claims is supported by the
primary texts. The current PDPL framework (PDPL Royal Decree M/19, 1443H, as amended by M/148,
1444H; Implementing Regulation, SDAIA Administrative Decision No. 1516, 1445H; Regulation on
Personal Data Transfer outside the Kingdom, version 2.0, in force 1 September 2024) has **no general
in-Kingdom storage requirement and no general prior authorisation regime for transfers**; transfers outside the Kingdom
rest on Art. 29 purposes plus an adequacy decision, one of four safeguards or one of the Art. 6
exemptions, with a documented risk assessment where Art. 5 or Art. 6 applies. SDAIA, not NDMO, is
the Competent Authority and the issuer of the implementing instruments; the ndmo.gov.sa links used
earlier in this card do not resolve. The data-protection-officer duty applies in the cases listed
in IR Art. 32(1), and neither the PDPL nor the IR prescribes Arabic for the privacy notice. SDAIA
published draft amendments on 6 October 2026 that would add an in-Kingdom storage rule (draft
Art. 23(2)); the consultation closed on 5 November 2026 and no final text had been published as of
2026-12-24. The claims, tables and sources were corrected on 2026-12-24.

---

## Symptom / Use-case

Your Workers application processes personal data of Saudi Arabian residents and must comply with
the Personal Data Protection Law (PDPL, Royal Decree M/19 of 1443H / 2021, as amended by Royal
Decree M/148 of 1444H / 2023). You need to geo-detect Saudi users, implement explicit opt-in
consent with D1 storage, and keep a register of any transfers or disclosures of personal data
outside the Kingdom.

## Context

The PDPL entered into force on 14 September 2023, with a one-year corrective period that ended on
14 September 2024. **SDAIA** is the Competent Authority designated by Council of Ministers Decision
No. 98 dated 7/2/1443H, initially for two years with a view to considering a transfer of supervision
to the National Data Management Office (NDMO), which is the data-management office within SDAIA; no
transfer had been announced as of 2026-12-24. SDAIA issued the Implementing Regulation
(Administrative Decision No. 1516 dated 19/2/1445H) and the Regulation on Personal Data Transfer
outside the Kingdom (version 2.0, SDAIA President's Decision No. 1840, in force 1 September 2024).

- **Consent** is the default basis (PDPL Art. 5), but Art. 6 lists processing that does not require
  consent: actual interest of the data subject where communication is impossible or difficult;
  processing under another law or a prior agreement; public-entity security or judicial
  requirements; and legitimate interest. Legitimate interest **does not require advance regulatory
  approval**, but public entities cannot rely on it, it may not cover sensitive data, and the
  controller must document a balancing assessment before processing (Art. 6(4); IR Art. 16).
- **Sensitive data** (Art. 1(11)) means data revealing racial or ethnic origin, or religious,
  intellectual or political belief; data relating to security criminal convictions and offences;
  biometric or genetic data for identifying the person; health data; and data indicating that one
  or both parents are unknown. Consent must be **explicit** for sensitive data, for credit data,
  and for decisions based solely on automated processing (IR Art. 11(2)).
- **No in-Kingdom storage mandate.** The PDPL regulates transfers and disclosures outside the
  Kingdom (Art. 29; Transfer Regulation Arts. 2–8), not the place of storage. SDAIA's draft
  amendments (consultation 6 October – 5 November 2026) would add a storage rule at draft
  Art. 23(2); it is not in force as of 2026-12-24.
- **Data protection officer** is mandatory where the controller is a public entity processing at
  large scale, its primary activities require regular and systematic monitoring, or its core
  activities are based on processing sensitive data (IR Art. 32(1)). The DPO may be an employee or
  an external contractor (IR Art. 32(2)); when appointed, their contact details must be included in
  the information given to data subjects (IR Art. 4(1)(b)).
- **Privacy notice**: the controller must adopt a privacy policy and make it available before
  collecting personal data (PDPL Art. 12); the IR specifies the content (Art. 4). Neither instrument
  prescribes Arabic specifically; IR Art. 4(7) requires an appropriate language for data subjects
  who lack legal capacity.

## Geo-Detection and Consent Routing for Saudi Users

```typescript
// src/pdpl-router.ts
import { Env } from './types';

// The PDPL has no general in-Kingdom storage rule: routing by country is an
// operational choice, not a compliance control. Use cf.country to choose the
// notice/consent context and to record the processing context.
export async function handleRequest(request: Request, env: Env): Promise<Response> {
  const cf = (request as any).cf as { country?: string } | undefined;
  const isSaudiUser = cf?.country === 'SA';
  const url = new URL(request.url);

  if (isSaudiUser && url.pathname.startsWith('/privacy/')) {
    return handleSaudiUser(request, env);
  }

  return handleGlobalUser(request, env);
}

async function handleSaudiUser(request: Request, env: Env): Promise<Response> {
  const url = new URL(request.url);
  // Check consent before processing personal data where consent is the basis.
  const subjectId = request.headers.get('X-Subject-ID');
  if (subjectId) {
    const hasConsent = await verifyConsent(subjectId, url.pathname, env);
    if (!hasConsent) {
      return new Response(JSON.stringify({ error: 'PDPL consent required', redirect: '/privacy/consent' }), {
        status: 403,
        headers: { 'Content-Type': 'application/json' },
      });
    }
  }
  return handleGlobalUser(request, env);
}

async function handleGlobalUser(request: Request, env: Env): Promise<Response> {
  return new Response(JSON.stringify({ ok: true }), { headers: { 'Content-Type': 'application/json' } });
}

async function verifyConsent(subjectId: string, purpose: string, env: Env): Promise<boolean> {
  const row = await env.DB.prepare(
    `SELECT id FROM pdpl_consent WHERE subject_id = ? AND purpose_path = ? AND withdrawn_at IS NULL LIMIT 1`
  )
    .bind(subjectId, purpose)
    .first();
  return row !== null;
}
```

## D1 Schema: Explicit Opt-In Consent Storage

```typescript
// migrations/0001_pdpl.sql
export const PDPL_SCHEMA = `
CREATE TABLE IF NOT EXISTS pdpl_consent (
  id           TEXT PRIMARY KEY DEFAULT (lower(hex(randomblob(16)))),
  subject_id   TEXT NOT NULL,
  purpose_path TEXT NOT NULL,     -- endpoint or feature the consent covers (IR Art. 11(1)(e): one consent per purpose)
  purpose_desc TEXT NOT NULL,
  data_categories TEXT NOT NULL,  -- JSON array, e.g. '["name","email"]'
  is_sensitive INTEGER NOT NULL DEFAULT 0,
  explicit     INTEGER NOT NULL DEFAULT 0,  -- IR Art. 11(2): sensitive data, credit data, solely automated decisions
  granted_at   TEXT NOT NULL DEFAULT (datetime('now')),
  withdrawn_at TEXT,
  consent_version TEXT NOT NULL DEFAULT '1.0',
  ip_hash      TEXT,
  language     TEXT NOT NULL DEFAULT 'ar'  -- notice language chosen by the controller; PDPL does not prescribe one
);

CREATE INDEX IF NOT EXISTS idx_pdpl_consent_subject ON pdpl_consent(subject_id, withdrawn_at);

CREATE TABLE IF NOT EXISTS pdpl_dsr (
  id           TEXT PRIMARY KEY DEFAULT (lower(hex(randomblob(16)))),
  subject_id   TEXT NOT NULL,
  request_type TEXT NOT NULL CHECK(request_type IN ('informed','access','copy','correction','destruction','withdraw_consent','restrict_accuracy')),
  status       TEXT NOT NULL DEFAULT 'pending',
  received_at  TEXT NOT NULL DEFAULT (datetime('now')),
  deadline_at  TEXT NOT NULL,    -- IR Art. 3(1)(a): 30 days, extendable by up to 30 more with notice
  resolved_at  TEXT
);

CREATE TABLE IF NOT EXISTS pdpl_transfer_register (
  id             TEXT PRIMARY KEY DEFAULT (lower(hex(randomblob(16)))),
  destination    TEXT NOT NULL,
  data_categories TEXT NOT NULL,
  purpose        TEXT NOT NULL,  -- PDPL Art. 29(1) or Transfer Regulation Art. 2(4)
  mechanism      TEXT NOT NULL CHECK(mechanism IN
                   ('adequacy','safeguards_bcr','safeguards_scc','safeguards_cert','safeguards_code','exemption')),
  safeguard_ref  TEXT,           -- adequacy decision, SDAIA SCC model, BCR approval, certificate or code reference
  risk_assessment_ref TEXT,      -- Transfer Regulation Art. 8: required for Art. 5/6 and continuous/large-scale sensitive transfers
  registered_at  TEXT NOT NULL DEFAULT (datetime('now'))
);
`;
```

## Consent Endpoint and PDPL-Compliant Opt-In Form

```typescript
// src/pdpl-consent.ts
const PDPL_DSR_DEADLINE_DAYS = 30; // IR Art. 3(1)(a); extendable by up to 30 more days with notice

export async function handleConsentAPI(request: Request, env: Env): Promise<Response> {
  const url = new URL(request.url);

  if (request.method === 'POST' && url.pathname === '/privacy/consent') {
    const body = await request.json<{
      subject_id: string;
      purpose_path: string;
      purpose_desc: string;
      data_categories: string[];
      is_sensitive: boolean;
      explicit?: boolean;
      language?: string;
    }>();

    const ipHash = await hashIp(request.headers.get('CF-Connecting-IP') ?? '');
    await env.DB.prepare(
      `INSERT INTO pdpl_consent (subject_id, purpose_path, purpose_desc, data_categories, is_sensitive, explicit, ip_hash, language)
       VALUES (?, ?, ?, ?, ?, ?, ?, ?)`
    )
      .bind(
        body.subject_id,
        body.purpose_path,
        body.purpose_desc,
        JSON.stringify(body.data_categories),
        body.is_sensitive ? 1 : 0,
        body.explicit ? 1 : 0,
        ipHash,
        body.language ?? 'ar'
      )
      .run();

    return new Response(JSON.stringify({ status: 'consent_granted' }), {
      status: 201,
      headers: { 'Content-Type': 'application/json' },
    });
  }

  if (request.method === 'POST' && url.pathname === '/privacy/request') {
    const body = await request.json<{ subject_id: string; request_type: string }>();
    const deadline = new Date();
    deadline.setDate(deadline.getDate() + PDPL_DSR_DEADLINE_DAYS);
    const result = await env.DB.prepare(
      `INSERT INTO pdpl_dsr (subject_id, request_type, deadline_at) VALUES (?, ?, ?) RETURNING id`
    )
      .bind(body.subject_id, body.request_type, deadline.toISOString())
      .first<{ id: string }>();
    return new Response(JSON.stringify({ id: result?.id, deadline: deadline.toISOString() }), {
      status: 201,
      headers: { 'Content-Type': 'application/json' },
    });
  }

  return new Response('Not found', { status: 404 });
}

async function hashIp(ip: string): Promise<string> {
  const buf = await crypto.subtle.digest('SHA-256', new TextEncoder().encode(ip));
  return Array.from(new Uint8Array(buf)).map(b => b.toString(16).padStart(2, '0')).join('');
}
```

## Cross-Border Transfer Register (PDPL Art. 29; Transfer Regulation v2.0, 2024)

A transfer or disclosure of personal data outside the Kingdom is permitted where it pursues an
Art. 29(1) purpose (or a Transfer Regulation Art. 2(4) purpose), does not prejudice national
security or the Kingdom's vital interests, is limited to the minimum necessary, and meets one of:

1. **Adequacy** — an assessment by the Competent Authority leading to an adequacy decision
   (Transfer Regulation Arts. 3–4).
2. **Safeguards** (Art. 5) — Binding Common Rules approved by SDAIA, Standard Contractual Clauses on
   the SDAIA model, an accreditation certificate, or a binding code of conduct, together with
   enforceable commitments from the recipient.
3. **Exemptions** (Art. 6) — performance of an agreement with the data subject; public-entity
   national security or public interest; public-entity crime investigation or enforcement; or
   protection of the vital interests of an unreachable data subject.

There is **no general prior authorisation requirement** for a transfer — SDAIA evaluates adequacy and
issues the safeguard models; Binding Common Rules and binding codes of conduct require SDAIA's
approval of the rules themselves (Art. 5(1)(a) and (d)). The same rules apply whether or not the
data is sensitive.
A documented risk assessment is required for Art. 5 and Art. 6 transfers and for continuous or
large-scale transfers of sensitive data (Art. 8); transfers must stop if they affect national
security or vital interests, if the assessment shows high risk, or if safeguards cease to apply
(Art. 7).

## Anti-patterns

- **Pre-ticked consent boxes** — consent must be freely given by a person with full legal capacity,
  purpose-specific and documented (IR Art. 11(1)); pre-ticked boxes do not meet that standard.
- **Single consent for multiple purposes** — a separate consent is required for each processing
  purpose (IR Art. 11(1)(e)).
- **Treating KSA-resident data as legally required to stay in KSA** — no such rule exists in the
  current framework; what must be documented is any transfer or disclosure outside the Kingdom and
  its legal mechanism. (SDAIA's October 2026 draft would add an in-Kingdom storage rule at draft
  Art. 23(2) if adopted.)
- **Assuming legitimate interest needs SDAIA approval** — it does not, but public entities cannot
  use it, it cannot cover sensitive data, and a documented assessment is required (IR Art. 16).

## Gotchas

- The PDPL does not prescribe Arabic for the privacy notice; it requires a privacy policy available
  before collection (Art. 12) with the content listed in IR Art. 4, in an appropriate language where
  the data subject lacks legal capacity (IR Art. 4(7)). Offering Arabic is prudent for a Saudi
  audience.
- SDAIA, not NDMO, issues the implementing regulations and guidance; monitor SDAIA's knowledge
  centre for updates, including the final outcome of the October 2026 draft amendments.
- The data protection officer is mandatory only in the IR Art. 32(1) cases, and may be an employee
  or an external contractor; SDAIA's Rules for Appointing a Personal Data Protection Officer (2024)
  set out the appointment process.
- Transfers of personal data outside the Kingdom must appear in the records of processing
  (PDPL Art. 31(5); IR Art. 33(5)(g)).

## Verification

```bash
# Audit sensitive consents currently active for SA users
wrangler d1 execute example project-db --command \
  "SELECT subject_id, purpose_path, granted_at FROM pdpl_consent
   WHERE is_sensitive = 1 AND explicit = 1 AND withdrawn_at IS NULL;"

# Sensitive or credit consents recorded without explicit flag
wrangler d1 execute example project-db --command \
  "SELECT subject_id, purpose_path FROM pdpl_consent
   WHERE is_sensitive = 1 AND explicit = 0 AND withdrawn_at IS NULL;"

# Transfers outside the Kingdom missing a mechanism or risk assessment
wrangler d1 execute example project-db --command \
  "SELECT id, destination, mechanism FROM pdpl_transfer_register
   WHERE mechanism IS NULL OR mechanism = ''
      OR (mechanism NOT IN ('adequacy','safeguards_scc') AND risk_assessment_ref IS NULL);"

# Verify DSR queue is not overdue
wrangler d1 execute example project-db --command \
  "SELECT id, request_type, deadline_at FROM pdpl_dsr
   WHERE status = 'pending' AND deadline_at < datetime('now');"
```

## Related

- `saudi-arabia-pdpl-workers-d1.md`
- `china-pipl-workers-d1-cross-border-data-transfer.md`
- `turkey-kvkk-workers-d1-personal-data-processing.md`
- `argentina-pdpa-workers-d1-data-protection.md`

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
- Cloudflare Workers cf.country reference:
  https://developers.cloudflare.com/workers/runtime-apis/request/#incomingrequestcfproperties
