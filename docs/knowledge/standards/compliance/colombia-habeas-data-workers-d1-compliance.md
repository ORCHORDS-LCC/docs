# Colombia Habeas Data Compliance on Cloudflare Workers and D1

Date: 2026-08-23
Author: example.com
Status: production

## Status correction

Corrected on 2026-12-25 against Ley Estatutaria 1581 de 2012, Decreto 1377 de 2013 (compiled in Decreto Único Reglamentario 1074 de 2015), SIC Circular Externa 002 de 2015 and SIC guidance.

Earlier revisions said consultas were acknowledged within 10 business days and resolved within 15, attributed a written-document-only consent rule to Law 1581 Art. 6, quoted a COP 2.3 billion (~2025) cap instead of 2,000 SMLMV, said every controller must register with the RNBD and that foreign companies must appoint a local representative, posted to an invented SIC JSON breach API with a bearer token, and said Ley 2300 de 2023 may extend habeas data rights to algorithmic profiling. Corrected positions:

- Ley 1581 Art. 14 (consultas): answered within **10 business days** from receipt; if that is not possible, the controller states the reasons and a date no later than **5 additional business days**. Art. 15 (reclamos): resolved within **15 business days** counted from the day after receipt; if that is not possible, the controller states the reasons and a date no later than **8 additional business days**.
- Ley 1581 Art. 23 sanctions: SIC fines of up to **2,000 SMLMV** at the time of imposition; suspension of processing for up to 6 months; temporary closure; immediate or definitive closure where sensitive data is involved; and referral of public entities to the Procuraduría. The claimed COP 2.3 billion conversion is removed.
- Decreto 1074 de 2015 (which compiles Decreto 1377 de 2013) defines datos sensibles (racial or ethnic origin, political orientation, religious or philosophical convictions, union membership, membership of social or human-rights organisations or political parties, health, sex life, biometrics) and the categories privado, semiprivado and público (Art. 2.2.2.25.1.1). The inline "bio = dato semiprivado" labels and the claim that classification at collection time is required are removed.
- Authorization (Ley 1581 Art. 9; Decreto 1074 Art. 2.2.2.25.2.4) must be prior, express and informed. It may be given in writing, orally or by unequivocal conduct that unambiguously shows consent; silence is not consent; the controller keeps proof. Sensitive data is prohibited unless a Ley 1581 Art. 6 exception applies, including explicit authorization, and Decreto 1074 Art. 2.2.2.25.2.3 requires informing the data subject that they are not obliged to authorize, which data are sensitive and the purpose. There is no written-only rule.
- Security incidents: SIC Circular Externa 002 de 2015 requires reporting to the SIC through the RNBD within **15 business days** of detection and knowledge by the responsible person or area. Controllers not obliged to register with the RNBD report through the SIC's incident-reporting application/microsite. The invented `https://sicele.sic.gov.co/api/breach-notice` endpoint and `SIC_NOTIFY_TOKEN` are removed.
- RNBD registration (Decreto 1074 Art. 2.2.2.26.1.2, as modified by Decreto 90 de 2018) applies to sociedades and non-profit entities whose total assets exceed **100,000 UVT**, and to public legal entities; each database is registered separately (Art. 2.2.2.26.1.3). Not every controller registers, and no local-representative rule is stated.
- Ley 2300 de 2023 is consumer-protection legislation on commercial calls and messages (it amends Ley 1480 de 2011), not a habeas data amendment on algorithmic profiling; that gotcha is withdrawn.

## Symptom / Use-case

Example operates in Colombia, where Ley Estatutaria 1581 de 2012 and its regulatory decrees grant residents the right to know, update, rectify, suppress and revoke consent over personal data held by public or private entities. The Superintendencia de Industria y Comercio (SIC) can fine up to **2,000 SMLMV** at the time of imposition for violations (Art. 23). An anonymous social platform must honour data-subject requests within statutory deadlines — consultas within 10 business days (up to 5 more), reclamos within 15 business days (up to 8 more) — without de-anonymising other users.

## Context

Colombia's habeas data framework pre-dates GDPR and uses its own taxonomy: *datos sensibles* (sensitive data), *datos semiprivados* and *datos privados*, defined in Decreto 1074 de 2015. Ley 1581 applies to personal data recorded in databases held by public or private entities (Art. 2). The SIC issues binding circulars, including Circular Externa 002 de 2015 on the RNBD and security-incident reporting. Cloudflare D1 stores Colombian user records; Workers handle rights-request routing, consent capture and audit logging through a Queues-backed pipeline.

## Colombian Data Capture — D1 Schema

Decreto 1074 de 2015 (compiling Decreto 1377 de 2013) sets the data definitions and authorization requirements. Record the data category and the authorization evidence for each purpose separately rather than inferring a category from a field name.

```typescript
// Schema: run via wrangler d1 execute example-db --file=schema/co.sql
const SCHEMA = `
CREATE TABLE IF NOT EXISTS co_user_data (
  user_id      TEXT PRIMARY KEY,
  pseudonym    TEXT NOT NULL,
  email        TEXT,
  phone        TEXT,
  bio          TEXT,
  created_at   INTEGER NOT NULL,
  country_code TEXT NOT NULL DEFAULT 'CO',
  active       INTEGER NOT NULL DEFAULT 1,
  deleted_at   INTEGER
);

CREATE TABLE IF NOT EXISTS co_consent (
  user_id    TEXT NOT NULL,
  purpose    TEXT NOT NULL,           -- 'analytics' | 'marketing' | 'otp'
  sensitive  INTEGER NOT NULL DEFAULT 0,  -- 1 for datos sensibles (Ley 1581 Art. 6)
  method     TEXT NOT NULL CHECK (method IN ('written','oral','conduct')),
  evidence   TEXT NOT NULL,           -- form hash, recording id or click-wrap trace
  granted    INTEGER NOT NULL DEFAULT 0,
  granted_at INTEGER,
  revoked_at INTEGER,
  PRIMARY KEY (user_id, purpose)
);

CREATE TABLE IF NOT EXISTS co_rights_requests (
  request_id   TEXT PRIMARY KEY,
  user_id      TEXT NOT NULL,
  kind         TEXT NOT NULL CHECK (kind IN ('consulta','reclamo')),
  right_type   TEXT NOT NULL,         -- 'conocer' | 'actualizar' | 'rectificar' | 'suprimir' | 'revocar'
  received_at  INTEGER NOT NULL,
  due_at       INTEGER NOT NULL,      -- 10 or 15 business days (approximated in calendar days)
  extended_due_at INTEGER,            -- +5 or +8 additional business days
  resolved_at  INTEGER,
  resolution   TEXT
);

CREATE TABLE IF NOT EXISTS co_breach_log (
  breach_id    TEXT PRIMARY KEY,
  detected_at  INTEGER NOT NULL,
  due_at       INTEGER NOT NULL,      -- 15 business days (Circular Externa 002/2015)
  nature       TEXT NOT NULL,
  categories   TEXT NOT NULL,
  status       TEXT NOT NULL DEFAULT 'pending_submission',
  sic_ref      TEXT,
  submitted_at INTEGER
);
`;
```

## Data Subject Rights Implementation — Consultas and Reclamos

Ley 1581 grants the rights to know, update, rectify, suppress and revoke authorization (Arts. 8–16). The Worker records the request with its statutory deadline and dispatches it to a handler queue. Consultas (access requests) run on Art. 14's 10-business-day clock; reclamos (rectification, update, suppression, revocation) run on Art. 15's 15-business-day clock counted from the day after receipt.

```typescript
// workers/co-habeas-data.ts
export interface Env {
  DB: D1Database;
  CO_RIGHTS_QUEUE: Queue;
}

type RightsKind = "consulta" | "reclamo";
type RightsType = "conocer" | "actualizar" | "rectificar" | "suprimir" | "revocar";

// Ley 1581 Arts. 14-15. Deadlines are in business days; the stored deadline uses a
// calendar-day approximation and the operator adds the extension only when the
// statutory impossibility notice is sent.
const CO_RESPONSE_DAYS: Record<RightsKind, { base: number; extension: number }> = {
  consulta: { base: 10, extension: 5 },  // Art. 14
  reclamo:  { base: 15, extension: 8 },  // Art. 15
};

export function computeDeadline(kind: RightsKind, receivedAt: number) {
  const { base, extension } = CO_RESPONSE_DAYS[kind];
  const day = 86_400_000;
  return {
    due_at: receivedAt + base * day,
    extended_due_at: receivedAt + (base + extension) * day,
  };
}

export default {
  async fetch(request: Request, env: Env): Promise<Response> {
    if (request.method !== "POST") return new Response("Method Not Allowed", { status: 405 });

    const { user_id, kind, type, payload } = await request.json<{
      user_id: string;
      kind: RightsKind;
      type: RightsType;
      payload?: Record<string, unknown>;
    }>();

    if (!["conocer", "actualizar", "rectificar", "suprimir", "revocar"].includes(type)) {
      return new Response(JSON.stringify({ error: "Invalid rights type" }), { status: 400 });
    }

    const requestId = crypto.randomUUID();
    const now = Date.now();
    const { due_at } = computeDeadline(kind, now);

    await env.DB.prepare(
      `INSERT INTO co_rights_requests (request_id, user_id, kind, right_type, received_at, due_at)
       VALUES (?, ?, ?, ?, ?, ?)`
    ).bind(requestId, user_id, kind, type, now, due_at).run();

    await env.CO_RIGHTS_QUEUE.send({ requestId, user_id, kind, type, payload, receivedAt: now });

    const days = CO_RESPONSE_DAYS[kind].base;
    return new Response(
      JSON.stringify({
        request_id: requestId,
        due_at,
        message: kind === "consulta"
          ? `Consulta received. Response within ${days} business days (Law 1581 Art. 14).`
          : `Reclamo received. Resolved within ${days} business days of the day after receipt (Law 1581 Art. 15).`,
      }),
      { status: 202, headers: { "Content-Type": "application/json" } }
    );
  },
};

// Queue consumer — resolves each rights type
export async function consumeRightsRequest(
  batch: MessageBatch<{ requestId: string; user_id: string; kind: RightsKind; type: RightsType; payload?: Record<string, unknown>; receivedAt: number }>,
  env: Env
): Promise<void> {
  for (const msg of batch.messages) {
    const { requestId, user_id, type, payload } = msg.body;
    let resolution = "";

    try {
      if (type === "suprimir") {
        await env.DB.prepare(
          `UPDATE co_user_data SET
             email = NULL, phone = NULL, bio = NULL,
             active = 0, deleted_at = ?
           WHERE user_id = ? AND country_code = 'CO'`
        ).bind(Date.now(), user_id).run();
        resolution = "suppressed";
      } else if ((type === "actualizar" || type === "rectificar") && payload) {
        const sets = Object.keys(payload)
          .filter((k) => ["email", "phone", "bio"].includes(k))
          .map((k) => `${k} = ?`).join(", ");
        const vals = Object.entries(payload)
          .filter(([k]) => ["email", "phone", "bio"].includes(k))
          .map(([, v]) => v);
        if (sets) {
          await env.DB.prepare(
            `UPDATE co_user_data SET ${sets} WHERE user_id = ? AND country_code = 'CO'`
          ).bind(...vals, user_id).run();
        }
        resolution = "updated";
      } else if (type === "revocar") {
        await env.DB.prepare(
          `UPDATE co_consent SET granted = 0, revoked_at = ?
           WHERE user_id = ?`
        ).bind(Date.now(), user_id).run();
        resolution = "consent_revoked";
      } else if (type === "conocer") {
        resolution = "data_disclosed_via_secure_channel";
      }

      await env.DB.prepare(
        `UPDATE co_rights_requests SET resolved_at = ?, resolution = ?
         WHERE request_id = ?`
      ).bind(Date.now(), resolution, requestId).run();

      msg.ack();
    } catch {
      msg.retry();
    }
  }
}
```

## Consent Management — Authorization Under Ley 1581 Art. 9

Authorization must be prior, express and informed. Decreto 1074 Art. 2.2.2.25.2.4 allows it to be written, oral or given through unequivocal conduct that unambiguously shows consent; silence is not consent, and the controller must be able to prove it. For *datos sensibles*, Ley 1581 Art. 6 prohibits processing unless an exception applies, including explicit authorization, and Decreto 1074 Art. 2.2.2.25.2.3 requires telling the data subject that they are not obliged to authorize, which data are sensitive and the purpose.

```typescript
// workers/co-consent.ts
export type ConsentMethod = "written" | "oral" | "conduct";

export async function grantCOConsent(
  userId: string,
  purpose: string,
  isSensitive: boolean,
  method: ConsentMethod,
  evidence: string,
  db: D1Database
): Promise<void> {
  if (isSensitive && !evidence.trim()) {
    // Ley 1581 Art. 6 and Decreto 1074 Art. 2.2.2.25.2.3: explicit authorization and
    // notice that authorization is not obligatory must be evidenced for sensitive data.
    throw new Error(
      "Datos sensibles require explicit authorization and evidence of the notice " +
      "that authorization is not obligatory (Law 1581 Art. 6; Decreto 1074 Art. 2.2.2.25.2.3)."
    );
  }

  await db.prepare(
    `INSERT INTO co_consent (user_id, purpose, sensitive, method, evidence, granted, granted_at)
     VALUES (?, ?, ?, ?, ?, 1, ?)
     ON CONFLICT(user_id, purpose) DO UPDATE SET
       sensitive = excluded.sensitive, method = excluded.method,
       evidence = excluded.evidence, granted = 1,
       granted_at = excluded.granted_at, revoked_at = NULL`
  ).bind(userId, purpose, isSensitive ? 1 : 0, method, evidence, Date.now()).run();
}

export async function hasCOConsent(
  userId: string,
  purpose: string,
  db: D1Database
): Promise<boolean> {
  const row = await db.prepare(
    `SELECT granted FROM co_consent
     WHERE user_id = ? AND purpose = ? AND granted = 1 AND revoked_at IS NULL`
  ).bind(userId, purpose).first<{ granted: number }>();
  return row !== null;
}
```

## RNBD Registration (Only When Art. 2.2.2.26.1.2 Applies)

RNBD registration is not universal. Decreto 1074 Art. 2.2.2.26.1.2 (as modified by Decreto 90 de 2018) requires it for sociedades and non-profit entities with total assets above **100,000 UVT** and for public legal entities; Art. 2.2.2.26.1.3 requires registering each database separately. Circular Externa 002 de 2015 requires updates for substantial changes within the first 10 business days of the following month and annual updates between 2 January and 31 March.

```sql
-- Record each database only where the Art. 2.2.2.26.1.2 threshold is met
CREATE TABLE IF NOT EXISTS co_rnbd_databases (
  database_name     TEXT PRIMARY KEY,
  controller_name   TEXT NOT NULL,
  controller_nit    TEXT,               -- Colombian tax ID
  purpose           TEXT NOT NULL,
  categories_json   TEXT NOT NULL,
  rnbd_registration TEXT,
  registered_at     TEXT,
  last_updated_at   TEXT
);
```

## Security Incident Reporting — SIC Circular Externa 002 de 2015

Circular Externa 002 de 2015 requires controllers to report security incidents to the SIC through the RNBD within **15 business days** of detection and knowledge by the responsible person or area. Parties not obliged to register with the RNBD report through the SIC's incident-reporting application/microsite. The SIC does not publish a JSON API for this; record the incident, submit manually through the SIC channel, and store the submission reference.

```typescript
// workers/co-breach-notify.ts
export interface Env {
  DB: D1Database;
  BREACH_KV: KVNamespace;
}

const FIFTEEN_BDAYS_MS = 15 * 86_400_000; // calendar-day approximation of 15 business days

export async function recordIncident(
  breachId: string,
  summary: { nature: string; categories: string[] },
  env: Env
): Promise<void> {
  const key = `co_breach:${breachId}`;
  if (await env.BREACH_KV.get(key)) return;

  const now = Date.now();
  await env.DB.prepare(
    `INSERT OR IGNORE INTO co_breach_log
       (breach_id, detected_at, due_at, nature, categories, status)
     VALUES (?, ?, ?, ?, ?, 'pending_submission')`
  ).bind(breachId, now, now + FIFTEEN_BDAYS_MS, summary.nature, JSON.stringify(summary.categories)).run();

  await env.BREACH_KV.put(key, "pending_submission", { expirationTtl: 30 * 86_400 });
}

export async function recordSICSubmission(
  breachId: string,
  reference: string,
  env: Env
): Promise<void> {
  await env.DB.prepare(
    `UPDATE co_breach_log
        SET sic_ref = ?, submitted_at = ?, status = 'submitted'
      WHERE breach_id = ?`
  ).bind(reference, Date.now(), breachId).run();

  await env.BREACH_KV.put(`co_breach:${breachId}`, reference, { expirationTtl: 30 * 86_400 });
}
```

## Sanctions — Ley 1581 Art. 23

The SIC may impose fines of up to **2,000 SMLMV** at the time of imposition; order suspension of processing for up to 6 months; order temporary closure; order immediate or definitive closure where processing involves sensitive data; and refer public entities to the Procuraduría. Penalties are graduated by the SIC under Art. 23 and the procedure in Art. 22.

## Anti-patterns

- Treating Colombian *supresión* as a generic GDPR erasure — Law 1581 Art. 8 and Art. 16 exceptions (legal obligations, contractual or public-interest retention) must be evaluated separately.
- Failing to record the *consulta* and *reclamo* clocks separately — Art. 14 sets 10 business days (up to 5 more) for consultas and Art. 15 sets 15 business days (up to 8 more) for reclamos; there is no single "10-day receipt confirmation" rule.
- Using opt-out consent for any processing of *datos sensibles* — Ley 1581 Art. 6 requires explicit authorization and Decreto 1074 Art. 2.2.2.25.2.3 requires the non-obligation notice.
- Posting breach notices to an invented SIC JSON endpoint — the SIC channel is the RNBD or the SIC incident-reporting microsite; store the submission reference in `co_breach_log`.
- Combining `revocar` (consent revocation) with `suprimir` (erasure) in one handler without checking whether continued processing is required by law (for example, tax records).

## Gotchas

- Business days in Colombia exclude Sundays and official public holidays; the code stores a calendar-day approximation, so production scheduling should use a Colombian business-day calendar (Ley 51 de 1983 and the labour calendar) or add a margin.
- The SIC's RNBD and incident channels change over time; record the submission reference and date rather than hard-coding a portal URL.
- Law 1581 applies to personal data in databases of public or private entities (Art. 2); RNBD registration is required only where Decreto 1074 Art. 2.2.2.26.1.2 applies (assets above 100,000 UVT or public entity). No local-representative requirement is stated in the law.
- Ley 2300 de 2023 is consumer-protection law about unsolicited commercial calls and messages (it amends Ley 1480 de 2011). It is not a habeas data amendment on algorithmic profiling.

## Verification

1. POST a `consulta` and a `reclamo`; confirm `co_rights_requests.due_at` reflects 10 and 15 days respectively and `extended_due_at` reflects a further 5 and 8 days.
2. POST with `type: "suprimir"` and confirm `co_user_data.active = 0` and `deleted_at` set.
3. POST with `type: "actualizar"` and `payload: { bio: "updated" }` and verify the D1 row reflects the change.
4. Call `grantCOConsent` with `isSensitive: true` and an empty `evidence` string; confirm it throws. Call it with evidence and method `written`, `oral` or `conduct`; confirm the row stores `method` and `evidence`.
5. Call `recordIncident` twice with the same `breachId`; confirm a single `co_breach_log` row exists with `status = 'pending_submission'`. Submit through the SIC channel, call `recordSICSubmission`, and verify `sic_ref` and `submitted_at` are populated.

## Related

- [LGPD Brazil Compliance](lgpd-brazil-compliance.md)
- [Argentina PDPA Data Localization Workers](argentina-pdpa-data-localization-workers.md)
- [Peru LPDP Workers D1](peru-lpdp-workers-d1.md)
- [GDPR Data Subject Rights API](gdpr-data-subject-rights-api.md)

## Sources

- Ley Estatutaria 1581 de 2012: https://www.funcionpublica.gov.co/eva/gestornormativo/norma.php?i=49981
- Decreto 1377 de 2013: https://sedeelectronica.sic.gov.co/transparencia/normativa/decreto-1377
- SIC Circular Externa 002 de 2015 (RNBD and security-incident reporting): https://compilacionjuridica.shd.gov.co/compilacion/docs/circular_superindustria_0002_2015.htm
- SIC concept on reporting security incidents: https://sedeelectronica.sic.gov.co/publicaciones/boletin-juridico/concepto/cumplimiento-de-la-obligacion-del-reporte-de-incidentes-de-seguridad
- SIC Registro Nacional de Bases de Datos: https://rnbd.sic.gov.co/
- Superintendencia de Industria y Comercio: https://www.sic.gov.co/
- Cloudflare D1 documentation: https://developers.cloudflare.com/d1/
- Cloudflare Queues documentation: https://developers.cloudflare.com/queues/
