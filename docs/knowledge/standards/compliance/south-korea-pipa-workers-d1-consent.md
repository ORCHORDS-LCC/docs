# South Korea PIPA Compliance with Workers and D1: Consent, Purpose Limitation, and Retention

Date: 2026-08-24 / Author: example.com / Status: production

---

## Status correction

Earlier revisions of this card described a 5-year maximum retention period for consent records, treated Article 15 as consent-only, attributed withdrawal of consent to Article 36, treated analytics as necessarily opt-in consent, described cross-border transfers as PIPC adequacy or consent, and stated penalties of "KRW 3 billion or 3% of global turnover". Corrected on 2026-12-25 against the Personal Information Protection Act (PIPA) as amended by Act No. 21445 (promulgated 10 March 2026, in force 11 September 2026) and the Enforcement Decree as amended by Presidential Decree No. 36671 (10 September 2026, in force 11 September 2026). Act No. 21910 (promulgated 8 September 2026, in force 9 March 2027) is enacted but not yet in force; mandatory ISMS-P certification is deferred to 1 July 2027.

- **No statutory 5-year retention or consent-record period:** Article 21 requires personal information to be destroyed without delay when it becomes unnecessary owing to expiry of the retention period, attainment of the processing purpose, expiry of a pseudonymised processing period, or similar; Article 21(2) requires measures against recovery and revival; Article 21(3) requires separate storage where another law mandates retention. The `expires_at -- max 5 years` comment and fixed `RETENTION_YEARS = 5` are withdrawn; retention is a policy period disclosed under Article 30 and stored per record as `retention_until`.
- **Article 15 is not consent-only:** Article 15(1) lists seven bases (consent; statute or legal obligation; public institution work; contract; imminent danger to life, body or property; legitimate interests manifestly superior to the data subject's rights, substantially related and within a reasonable scope; urgent public safety, public health). Article 15(3) allows use without consent within a scope reasonably related to the initial purpose as prescribed by the Enforcement Decree.
- **Article 16 (minimisation and no conditioning):** a controller must collect only the minimum personal information necessary, and must not refuse service because the data subject declines consent to processing beyond the minimum (Article 16(3)).
- **Article 22 consent mechanics:** Article 22(1) requires each matter requiring consent to be distinctly presented and consent obtained separately for the eight categories (including Article 15(1)1 collection and use, Article 17(1)1 third-party provision, Article 18(2)1 repurposing or out-of-scope provision, Article 19(1) a recipient's use or onward provision beyond the intended purpose, Article 23(1)1 sensitive information, Article 24(1)1 personally identifiable information, and Article 22(1)7 promotion or solicitation). Article 22(3) requires non-consent processing items and their legal basis to be disclosed separately. Article 22(5) prohibits refusing goods or services because the data subject declines selective consent or items under Article 22(1)3 and 7. Article 22-2 requires legal representative consent for children under 14.
- **Withdrawal and correction:** Article 36 covers correction or erasure of personal information; Article 37 covers suspension of processing and withdrawal of consent, with destruction without delay to prevent recovery and reproduction under Article 37(3). Earlier text attributed withdrawal to Article 36; corrected.
- **Sensitive information and personally identifiable information:** Article 23 sensitive information (ideology, belief, trade union or political party membership, political opinions, health, sex life, and other information prescribed by Decree — Enforcement Decree Article 18 adds DNA information from genetic testing, criminal history records, biometric data processed for unique identification, and racial or ethnic origin) requires separate consent apart from other personal information (Article 23(1)1) or another legal ground, heightened security (Article 23(2), Article 29) and a disclosure-risk warning under Article 23(3). Article 24 personally identifiable information (Enforcement Decree Article 19: resident registration number, passport number, driver's licence number, alien registration number) requires separate consent apart from other personal information (Article 24(1)1) or another legal ground and encryption (Article 24(3)); Article 24-2 separately restricts resident registration numbers. `PURPOSE_CODES` now exposes `SENSITIVE_INFO` and `PERSONALLY_IDENTIFIABLE` (the old `SENSITIVE_BIOMETRIC` and `SENSITIVE_HEALTH` entries are folded into `SENSITIVE_INFO`).
- **Analytics is not automatically an opt-in consent item:** `ANALYTICS` may rely on Article 15(1)6 legitimate interests (manifestly superior, substantially related, reasonable scope), Article 15(3) related use, or pseudonymised information under Article 28-2 for statistical, scientific research or public-interest archiving purposes without consent, subject to Article 28-2(2) (no uniquely identifying information when providing to a third party), Article 28-4 (security, separate storage and records kept at least three years after destruction), Article 28-5 (no re-identification; immediate destruction if uniquely identifying information is generated) and Article 28-7 (disapplication of Articles 20, 20-2, 27, 34(1)–(2), 35, 35-2, 36 and 37).
- **Cross-border transfers (Article 28-8(1)):** five routes — separate consent after prior notice of the Article 28-8(2) items; statute, treaty or international convention; necessity to perform a contract with the data subject where the Article 28-8(2) matters are in the Privacy Policy or communicated; a recipient holding PIPC certification that takes the required safeguards and certified measures; or PIPC recognition that the destination provides substantially equal protection. Article 28-8(5) prohibits contracts violating the Act; Article 28-9 allows suspension orders (objection within seven days); Article 28-10 addresses reciprocity; Article 28-11 addresses onward transfers. The "PIPC adequacy recognition or consent" summary is withdrawn.
- **Breach notification (Article 34):** data subjects must be notified without delay (Enforcement Decree Article 39(1): within 72 hours, with exceptions in Article 39(1)1–2, interim notice under Article 39(2), and website posting for at least 30 days under Article 39(3)). Article 34(2) (added by Act No. 21445) requires notice of the possibility of divulgence without delay; Enforcement Decree Article 39-2 sets the triggers (unlawful access where affected data subjects are unidentified; confirmed partial divulgence or trading with possible further affected subjects) and Article 39-3 sets 72 hours and 30-day website posting. Article 34(4) requires a report to the PIPC or KISA without delay; Enforcement Decree Article 40(1) sets 72 hours where at least 1,000 data subjects are affected, sensitive information or personally identifiable information is involved, or illegal external access occurred; Article 40(2) allows an interim report and Article 40(3) names KISA as the specialised institution.
- **Penalties and damages:** there is no "KRW 3 billion or 3% of global turnover" figure. Article 64-2(1) allows a penalty surcharge up to 3/100 of total sales (up to KRW 2 billion where there are no sales or sales are impracticable to calculate); Article 64-2(2) allows up to 10/100 (up to KRW 5 billion) for a repeat of the same violation within three years with intent or gross negligence, intentional or gross negligence violations harming at least 10 million data subjects, or a breach after failure to comply with a corrective order; Article 64-2(3) calculates on gross sales net of sales unrelated to the violation. Article 75 sets administrative fines in tiers (up to KRW 50 million, 30 million, 20 million and 10 million). Article 39(3) allows punitive damages up to five times actual damage for intentional or gross negligence; Article 39-2 allows statutory compensation up to KRW 3 million per data subject for divulgence caused by intention or negligence, with no release from liability absent proof of no intention or negligence.
- **Accountability:** Article 30 requires a Privacy Policy containing the listed matters and disclosure so data subjects may easily recognise it; Article 30-3 makes the business owner or representative ultimately responsible. Article 31 requires a privacy officer (micro-enterprise exemption under Article 31(1) and Enforcement Decree Article 32(1)); if none is designated the owner or representative becomes the privacy officer (Article 31(2)). Article 31(3) requires board resolution and PIPC reporting for controllers meeting Enforcement Decree Article 32(3) thresholds (annual sales above KRW 180 billion and at least 50,000 data subjects' sensitive or personally identifiable information or at least 1 million data subjects; higher-education institutions with at least 20,000 students; high-tier general care hospitals; public system operators), with the report within six months of the ground arising, extendable by up to one year (Enforcement Decree Article 32(4)). Article 31-2 requires foreign controllers meeting Enforcement Decree Article 32-3(1) (previous-year total sales of at least KRW 1 trillion, or an average of at least 1 million domestic data subjects over the preceding three months, or a PIPC resolution) to designate a domestic agent; failure or failure to manage or supervise is an administrative fine of up to KRW 20 million (Article 75(3)2–4).

## Symptom / Use-case

Your service processes personal information (개인정보) of South Korean users. You need to comply with the Personal Information Protection Act (PIPA / 개인정보 보호법), including obtaining valid consent tied to specific purposes where consent is the basis, maintaining auditable consent records, applying the lawful basis for processing that does not rely on consent, destroying personal information when retention is no longer necessary, and providing a withdrawal-of-consent endpoint — all using Cloudflare Workers and D1.

## Context

PIPA (Act No. 21445, in force 11 September 2026, with Enforcement Decree No. 36671) is enforced by the Personal Information Protection Commission (PIPC / 개인정보보호위원회). Key obligations:

- **Article 15** — personal information may be collected and used only under one of the seven Article 15(1) bases, within the scope of the purpose; consent requires the Article 15(2) notice items (purpose, data items, retention period, right to refuse and disadvantages of refusal).
- **Article 15(3)** — use without consent is permitted within a scope reasonably related to the initial purpose as prescribed by the Enforcement Decree, considering disadvantages and safety measures such as encryption.
- **Article 16** — collection is minimised to what is necessary, and service may not be refused because the data subject declines consent to non-minimum processing.
- **Article 22** — consent requests must be clearly presented with each matter distinct, consent obtained separately for the Article 22(1) categories, non-consent items and bases disclosed separately (Article 22(3)), and no refusal of service for declining selective consent or Article 22(1)3 and 7 (Article 22(5)).
- **Article 21** — personal information must be destroyed without delay when no longer necessary (retention expiry, purpose attained, pseudonymised period expired), with anti-recovery measures (Article 21(2)) and separate storage where retention is required by law (Article 21(3)).
- **Articles 23 and 24** — separate consent for sensitive information and personally identifiable information, with heightened security; Article 24-2 restricts resident registration numbers.
- **Articles 30–31-2** — Privacy Policy, ultimate responsibility of the business owner or representative, privacy officer, and domestic agent for qualifying foreign controllers.
- **Sanctions** — Article 64-2 penalty surcharges and Article 75 administrative fines; Article 39(3) punitive damages and Article 39-2 statutory compensation.

## D1 Schema — consent_records

```sql
CREATE TABLE IF NOT EXISTS consent_records (
  id              INTEGER PRIMARY KEY AUTOINCREMENT,
  user_id         TEXT    NOT NULL,
  purpose         TEXT    NOT NULL,   -- PURPOSE_CODES enum value
  legal_basis     TEXT    NOT NULL DEFAULT 'consent', -- Art 15(1) basis or Art 28-2 pseudonymised basis
  collected_at    TEXT    NOT NULL DEFAULT (strftime('%Y-%m-%dT%H:%M:%fZ','now')),
  retention_until TEXT    NOT NULL,   -- disclosed retention period for this purpose (Art 30); not a statutory maximum
  withdrawn_at    TEXT,               -- NULL = still active
  ip_hash         TEXT,               -- SHA-256 of IP for audit, not raw IP
  agent_hash      TEXT                -- SHA-256 of User-Agent
);

CREATE INDEX IF NOT EXISTS idx_consent_user
  ON consent_records(user_id, purpose, withdrawn_at);

CREATE TABLE IF NOT EXISTS consent_audit (
  id          INTEGER PRIMARY KEY AUTOINCREMENT,
  consent_id  INTEGER NOT NULL REFERENCES consent_records(id),
  event       TEXT    NOT NULL,  -- 'granted' | 'withdrawn' | 'destroyed'
  occurred_at TEXT    NOT NULL DEFAULT (strftime('%Y-%m-%dT%H:%M:%fZ','now'))
);
```

Each purpose is a separate row. Do not merge separately consented Article 22(1) categories into a single consent action.

## PURPOSE_CODES Enum and Consent Grant Worker

```typescript
// workers/pipa-consent.ts
import { Env } from './types';

interface PipaEnv extends Env {
  CONSENT_RETENTION_DAYS?: string; // policy retention from the privacy notice (Art 30)
}

/** Processing purpose categories aligned to PIPA Articles 15, 17, 22, 23, 24 and 28-8. */
export const PURPOSE_CODES = {
  SERVICE_PROVISION:       'SERVICE_PROVISION',       // 서비스 제공 (Art 15(1)1 consent or 15(1)4 contract)
  MARKETING:               'MARKETING',               // 마케팅 및 광고 (Art 22(1)7)
  ANALYTICS:               'ANALYTICS',               // 통계·연구 (Art 15(1)6, 15(3), or Art 28-2 pseudonymised)
  THIRD_PARTY_SHARING:     'THIRD_PARTY_SHARING',     // 제3자 제공 (Art 17(1))
  SENSITIVE_INFO:          'SENSITIVE_INFO',          // 민감정보 (Art 23(1)1; Decree Art 18)
  PERSONALLY_IDENTIFIABLE: 'PERSONALLY_IDENTIFIABLE', // 고유식별정보 (Art 24(1)1; Decree Art 19)
  CROSS_BORDER_TRANSFER:   'CROSS_BORDER_TRANSFER',   // 국외 이전 (Art 28-8(1)1)
} as const;

export type PurposeCode = keyof typeof PURPOSE_CODES;

const LEGAL_BASES = new Set([
  'consent',             // Art 15(1)1
  'contract',            // Art 15(1)4
  'legitimate_interest', // Art 15(1)6
  'related_use',         // Art 15(3)
  'pseudonymised',       // Art 28-2
]);

/** Policy retention in days. There is no fixed statutory retention period. */
function retentionDays(env: PipaEnv): number {
  const raw = Number(env.CONSENT_RETENTION_DAYS ?? '365');
  if (!Number.isFinite(raw) || raw <= 0) {
    throw new Error('CONSENT_RETENTION_DAYS must be a positive number of days');
  }
  return raw;
}

export default {
  async fetch(request: Request, env: PipaEnv): Promise<Response> {
    const url = new URL(request.url);

    if (request.method === 'POST' && url.pathname === '/consent/grant') {
      return handleGrant(request, env);
    }
    if (request.method === 'POST' && url.pathname === '/consent/withdraw') {
      return handleWithdraw(request, env);
    }
    if (request.method === 'GET' && url.pathname === '/consent/status') {
      return handleStatus(request, env);
    }

    return new Response('Not Found', { status: 404 });
  },
};

async function handleGrant(request: Request, env: PipaEnv): Promise<Response> {
  const { userId, purposes, legalBasis = 'consent' } = await request.json<{
    userId: string;
    purposes: PurposeCode[];
    legalBasis?: string;
  }>();

  if (!userId || !Array.isArray(purposes) || purposes.length === 0) {
    return new Response(JSON.stringify({ error: 'userId and purposes required' }), {
      status: 400, headers: { 'Content-Type': 'application/json' },
    });
  }

  if (!LEGAL_BASES.has(legalBasis)) {
    return new Response(JSON.stringify({ error: `Unknown legalBasis: ${legalBasis}` }), {
      status: 400, headers: { 'Content-Type': 'application/json' },
    });
  }

  // Validate all purpose codes
  const invalid = purposes.filter(p => !(p in PURPOSE_CODES));
  if (invalid.length > 0) {
    return new Response(JSON.stringify({ error: `Unknown purposes: ${invalid}` }), {
      status: 400, headers: { 'Content-Type': 'application/json' },
    });
  }

  const retentionUntil = new Date();
  retentionUntil.setUTCDate(retentionUntil.getUTCDate() + retentionDays(env));
  const retentionUntilStr = retentionUntil.toISOString();

  const ipHash = await sha256(request.headers.get('CF-Connecting-IP') ?? '');
  const agentHash = await sha256(request.headers.get('User-Agent') ?? '');

  const results: { purpose: PurposeCode; consentId: number }[] = [];

  for (const purpose of purposes) {
    const ins = await env.DB.prepare(
      `INSERT INTO consent_records
         (user_id, purpose, legal_basis, retention_until, ip_hash, agent_hash)
       VALUES (?, ?, ?, ?, ?, ?)`
    ).bind(userId, purpose, legalBasis, retentionUntilStr, ipHash, agentHash).run();

    const consentId = ins.meta.last_row_id as number;

    await env.DB.prepare(
      `INSERT INTO consent_audit (consent_id, event) VALUES (?, 'granted')`
    ).bind(consentId).run();

    results.push({ purpose, consentId });
  }

  return new Response(JSON.stringify({ granted: results, retention_until: retentionUntilStr }), {
    status: 201, headers: { 'Content-Type': 'application/json' },
  });
}

async function handleWithdraw(request: Request, env: PipaEnv): Promise<Response> {
  const { userId, purpose } = await request.json<{
    userId: string;
    purpose: PurposeCode;
  }>();

  const row = await env.DB.prepare(
    `SELECT id FROM consent_records
     WHERE user_id = ? AND purpose = ? AND withdrawn_at IS NULL
     LIMIT 1`
  ).bind(userId, purpose).first<{ id: number }>();

  if (!row) {
    return new Response(JSON.stringify({ error: 'Active consent not found' }), {
      status: 404, headers: { 'Content-Type': 'application/json' },
    });
  }

  await env.DB.prepare(
    `UPDATE consent_records SET withdrawn_at = strftime('%Y-%m-%dT%H:%M:%fZ','now') WHERE id = ?`
  ).bind(row.id).run();

  await env.DB.prepare(
    `INSERT INTO consent_audit (consent_id, event) VALUES (?, 'withdrawn')`
  ).bind(row.id).run();

  // Art 37(3): after withdrawal, destroy the collected personal information without delay
  // to prevent recovery and reproduction (subject to the Art 37(2) exceptions).
  return new Response(JSON.stringify({ withdrawn: true, consentId: row.id }), {
    status: 200, headers: { 'Content-Type': 'application/json' },
  });
}

async function handleStatus(request: Request, env: PipaEnv): Promise<Response> {
  const userId = new URL(request.url).searchParams.get('userId');
  if (!userId) return new Response('userId required', { status: 400 });

  const { results } = await env.DB.prepare(
    `SELECT purpose, legal_basis, collected_at, retention_until, withdrawn_at
     FROM consent_records WHERE user_id = ?`
  ).bind(userId).all();

  return new Response(JSON.stringify({ consents: results }), {
    status: 200, headers: { 'Content-Type': 'application/json' },
  });
}

async function sha256(input: string): Promise<string> {
  const buf = await crypto.subtle.digest('SHA-256', new TextEncoder().encode(input));
  return Array.from(new Uint8Array(buf)).map(b => b.toString(16).padStart(2, '0')).join('');
}
```

Correction and erasure requests under Article 36 must be investigated and acted on without delay, with the result notified to the data subject (Article 36(2)) and anti-recovery measures applied on erasure (Article 36(3)).

## Cron Trigger — Article 21 Destruction

PIPA Article 21 requires destruction of personal information without delay when it becomes unnecessary owing to expiry of the retention period, attainment of the purpose of processing, expiry of a pseudonymised processing period, or similar. A scheduled Worker runs nightly to record the destruction event and delete expired consent records.

```typescript
// workers/pipa-purge.ts  (scheduled handler)
export default {
  async scheduled(_event: ScheduledEvent, env: Env): Promise<void> {
    // Record destruction events while the rows still exist
    await env.DB.prepare(
      `INSERT INTO consent_audit (consent_id, event)
       SELECT id, 'destroyed' FROM consent_records
       WHERE retention_until < strftime('%Y-%m-%dT%H:%M:%fZ','now')
         AND id NOT IN (SELECT consent_id FROM consent_audit WHERE event = 'destroyed')`
    ).run();

    // Art 21(1): destroy without delay; Art 21(2): prevent recovery and revival.
    // In D1 this deletes the rows; age out backups and exports on the same schedule,
    // or crypto-shred the fields if backups retain the data.
    // If another law requires retention, store it separately (Art 21(3)) and do not
    // keep it mixed with the destroyed records.
    await env.DB.prepare(
      `DELETE FROM consent_records
       WHERE retention_until < strftime('%Y-%m-%dT%H:%M:%fZ','now')`
    ).run();
  },
};
```

```toml
# wrangler.toml
[triggers]
crons = ["0 1 * * *"]   # 01:00 UTC daily
```

## Anti-patterns

- Bundling Article 22(1) categories into one consent action — PIPA Article 22(1) requires each matter to be distinctly presented and consent obtained separately for the categories, and Article 22(5) prohibits refusing service because the data subject declines selective consent or Article 22(1)3 and 7 items.
- Storing raw IP addresses in consent records — hash them; raw IPs constitute personal information under PIPA.
- Never running the destruction job — personal information kept past the disclosed retention period without a legal basis violates Article 21 and is an administrative-fine item under Article 75(2)4.
- Recording consent without the purpose, notice version and legal basis disclosed to the user at collection time.
- Treating non-consent bases as if they required consent — for example, holding service provision hostage to consent when Article 15(1)4 or 15(1)6 applies, or collecting consent for processing that is mandatory under another statute (Article 15(1)2).

## Gotchas

- PIPA distinguishes **sensitive information** (Article 23; Enforcement Decree Article 18 adds DNA/genetic test information, criminal history records, biometric data for unique identification and racial or ethnic origin) and **personally identifiable information** (Article 24; Enforcement Decree Article 19 lists resident registration numbers, passport numbers, driver's licences and alien registration numbers). Each requires separate consent apart from other personal information (Article 23(1)1, Article 24(1)1) or another legal ground, plus heightened security (Article 23(2), Article 29, Article 24(3)); Article 23(3) requires a disclosure-risk warning before providing goods or services where sensitive information may be disclosed.
- Children under 14 require legal representative consent (Article 22-2(1)), with confirmation; only prescribed minimum information may be collected directly from the child (Article 22-2(2)).
- Cross-border transfers have five routes under Article 28-8(1): separate consent after prior notice of the Article 28-8(2) items (data items; destination country, date and method; recipient name and contact; recipient's purpose and retention period; refusal method and effect), statute/treaty, contract necessity with the Article 28-8(2) matters in the Privacy Policy or communicated, PIPC-certified recipient with safeguards, or PIPC recognition of substantially equal protection. The PIPC may order suspension (Article 28-9; objection within seven days); onward transfers are covered by Article 28-11.
- `PURPOSE_CODES.ANALYTICS` is not automatically an opt-in consent item. Processing analytics under Article 15(1)6 requires that the controller's legitimate interest be manifestly superior to the data subject's rights, substantially related and within a reasonable scope; Article 15(3) related use and Article 28-2 pseudonymised processing are separate routes with their own limits.
- Penalties: Article 64-2(1) penalty surcharge up to 3/100 of total sales (up to KRW 2 billion where no sales or sales are impracticable to calculate); Article 64-2(2) up to 10/100 (up to KRW 5 billion) for aggravated cases (repeat same violation within three years with intent or gross negligence, intentional or gross negligence harming at least 10 million data subjects, or breach after failing to comply with a corrective order); Article 64-2(3) uses gross sales net of unrelated sales. Article 75 administrative fines apply in tiers (including up to KRW 30 million for refusing service contrary to Article 16(3) or 22(5) and up to KRW 20 million for domestic-agent failures under Article 31-2).
- Privacy officer and domestic agent: Article 31(1) designation (micro-enterprise exemption, Enforcement Decree Article 32(1)); Article 31(2) owner or representative becomes officer if none; Article 31(3) board resolution and PIPC report for Enforcement Decree Article 32(3) thresholds, reported within six months, extendable up to one year (Article 32(4)); Article 31-2 domestic agent for foreign controllers meeting Enforcement Decree Article 32-3(1) thresholds.
- No statutory 5-year retention or consent-record period exists in PIPA; choose retention per purpose and disclose it in the Privacy Policy (Article 30). The data subject privacy policy must also disclose non-consent processing items and their legal basis separately (Article 22(3)).

## Verification

```bash
# Check active consents for a user
wrangler d1 execute example project-db --command \
  "SELECT purpose, legal_basis, collected_at, retention_until FROM consent_records \
   WHERE user_id = 'u_001' AND withdrawn_at IS NULL;"

# Confirm destruction job ran
wrangler d1 execute example project-db --command \
  "SELECT * FROM consent_audit WHERE event = 'destroyed' ORDER BY occurred_at DESC LIMIT 5;"

# Test withdrawal endpoint
curl -X POST https://privacy.example.com/consent/withdraw \
  -H 'Content-Type: application/json' \
  -d '{"userId":"u_001","purpose":"MARKETING"}'
```

## Related

- `compliance/south-korea-pipa-workers.md`
- `compliance/australia-privacy-act-workers-d1.md`
- `compliance/indonesia-pdp-law-workers-d1.md`
- `compliance/hong-kong-pdpo-workers-d1.md`

## Sources

- https://www.law.go.kr/LSW/eng/engLsInfoR.do?lsiSeq=283839 (PIPA, Act No. 21445, in force 11 September 2026)
- https://www.law.go.kr/LSW/eng/engLsInfoR.do?lsiSeq=289537 (Enforcement Decree, Presidential Decree No. 36671)
- https://www.pipc.go.kr/eng/
- https://pipc.go.kr/eng/user/ltn/new/noticeDetail.do?bbsId=BBSMSTR_000000000001&nttId=3005
- https://developers.cloudflare.com/workers/configuration/cron-triggers/
