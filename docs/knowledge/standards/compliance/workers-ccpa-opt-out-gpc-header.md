# CCPA Global Privacy Control (GPC) Opt-Out in Cloudflare Workers

Date: 2026-08-24 / Author: example.com / Status: production

## Status correction

Corrected on 2026-12-25 against the California Consumer Privacy Act (Civ. Code §§ 1798.100–1798.199.100) as effective 1 January 2026, the CCPA regulations (Cal. Code Regs. tit. 11, §§ 7000–7304) as effective 29 October 2026, the W3C Global Privacy Control specification, and the CPPA's 4 December 2026 opt-out preference signal rulemaking proposal.

Earlier revisions gave GPC opt-outs a 24-month lifetime, issued an HMAC-signed confirmation token with an `expires_iso` field, derived consumer identity from IP address and User-Agent, stored raw IP addresses, exported a `/v1/privacy/opt-out` API as the confirmation mechanism, and claimed Firefox, Brave and DuckDuckGo send GPC by default. Corrected positions:

- **No opt-out expiry**: a GPC opt-out does not expire after 24 months. The preference remains effective until the consumer affirmatively consents to sale or sharing again, and the business must wait at least 12 months from the opt-out request before asking (§ 7026(k)). The 24-month period in § 7101 is the minimum record-retention period, not an opt-out lifetime.
- **No IP or User-Agent identity**: a business may not require additional information beyond what is necessary to send the signal, and information collected in connection with the signal may not be used, disclosed or retained for any other purpose (§ 7025(c)(2), (d)). Do not fingerprint, persist raw IP addresses, or derive an identifier from IP plus User-Agent. Honor the signal per request for that browser or device and any consumer profile associated with it, including pseudonymous profiles; if the consumer is known, honor it for the consumer as well (§ 7025(c)(1)). Explicit opt-out uses an authenticated account key or a random opaque first-party cookie created on that explicit request; do not create a new tracking identifier solely because a GPC header arrived.
- **Signal qualification (§ 7025(b))**: a qualifying opt-out preference signal is in a format commonly used and recognized by businesses (the regulation's example is an HTTP header field or JavaScript object), is sent by a platform, technology or mechanism that makes the opt-out purpose clear in its configuration or public disclosures, and is processed without charging a fee or changing the consumer's experience in violation of § 7025(f). The sender's disclosures need not be California-tailored. The current regulation does not expressly name GPC; CalPrivacy treats GPC as a valid opt-out preference signal, and the December 2026 proposal would name GPC expressly. It is not final on 25 December 2026. Do Not Track is not a qualifying opt-out preference signal.
- **No California-only gating**: do not filter the signal by `CF-IPCountry` or `cf.regionCode`; a valid opt-out preference signal must be processed for the browser or device and associated profiles regardless of geolocation.
- **Honor timing, third parties and confirmation (§ 7026)**: cease sale and sharing as soon as feasibly possible and no later than 15 business days from receipt. Notify third parties to whom the business sold or shared after the request and before compliance, direct them to comply and forward the request (§ 7026(f)(2)), and provide a way for the consumer to confirm processing (§ 7026(g)). Status display such as "Opt-Out Request Honored" is allowed. Do not require an account, verification, or information beyond what is necessary to direct the business to stop selling or sharing (§ 7026(c)–(d)). A denial based on a good-faith, reasonable and documented belief that the request is fraudulent requires an explanation (§ 7026(e)).
- **Frictionless processing (§ 7025(f))**: no fee or valuable consideration, no change to the product or service experience, and no notification, pop-up, text, graphic, animation, sound, video or interstitial content in response to the signal. Displaying that the opt-out was honored is permitted.
- **No expiry schedule or confirmation-token API**: removed the `expires_at` column, D1 expiry index, cleanup cron and `expires_iso` response. Confirmation under § 7026(g) is a status-display/status-check function, not a signed token API; any server-side event record is append-only and contains no IP address.
- **Browsers and extensions**: the earlier claim that specific browsers send GPC by default is withdrawn. State only that browsers and extensions configured to send GPC send `Sec-GPC: 1`.
- **Code, placeholders and links**: replaced the IP-derived consumer key and HMAC token with a D1 schema that stores an opaque subject key, source, timestamps, a 12-month re-ask date and opt-in state; replaced `origin.example.com`, `MY_DB` and example API hostnames with `ORIGIN`, `DB` and `localhost`; changed the opt-out response from "recorded for 12 months" to "Opt-Out Request Honored"; replaced broken links with existing relative compliance cards and current official sources.

## Symptom / Use-case

A visitor's browser sends `Sec-GPC: 1`. Your Cloudflare Worker must detect the signal on every request, treat it as a valid opt-out of sale and sharing for that browser or device and any associated pseudonymous profile (and the known consumer, if known), suppress sale/share tags in HTML and upstream analytics calls without blocking unrelated assets, persist an opt-out only against an existing profile or account without creating a new identifier or storing the IP address, confirm honor status without a pop-up, and keep the choice effective without a 24-month expiry. A review finds a TTL or expiry cron, an IP/User-Agent fingerprint, or a California-only filter.

## Context

Key 2026 requirements in force on 25 December 2026:

- **Trigger**: the business sells or shares personal information, even without money changing hands and even when the sharing is for cross-context behavioral advertising.
- **Qualifying signal**: § 7025(b) format and opt-out purpose clarity; sender disclosures need not be California-tailored.
- **Scope**: valid opt-out for the browser or device and any associated consumer profile, including pseudonymous profiles; if the consumer is known, also for the consumer.
- **Minimal data**: no extra information beyond what is needed to send the signal; optional information only to facilitate the request; collected information may not be used, disclosed or retained for any other purpose; the business and signal sender may not use, disclose or retain signal information for any other purpose.
- **Timing**: stop sale and sharing as soon as feasible and no later than 15 business days from receipt; notify interim third parties and support status confirmation.
- **No accounts or verification**: do not require a consumer to log in or verify identity to honor the signal; a good-faith documented fraud denial requires an explanation.
- **Frictionless UX**: no fee, experience degradation, pop-up or interstitial; status display allowed.
- **Persistence**: no expiry; wait at least 12 months before asking the consumer to opt back in; keep request records at least 24 months under § 7101.
- **2027**: AB 566 makes browser opt-out-preference-signal functionality operative on 1 January 2027; the CPPA's December 2026 OOPS proposal is not final.

---

## 1. D1 Schema

```sql
CREATE TABLE IF NOT EXISTS ccpa_opt_out_state (
  subject_key       TEXT PRIMARY KEY,          -- opaque account or pseudonymous profile key, never an IP address
  subject_kind      TEXT NOT NULL CHECK (subject_kind IN ('account', 'pseudonymous_profile')),
  status            TEXT NOT NULL CHECK (status IN ('opted_out', 'opted_in')),
  source            TEXT NOT NULL CHECK (source IN ('gpc', 'explicit_web')),
  first_opted_out_at TEXT NOT NULL,
  last_opted_out_at  TEXT NOT NULL,
  last_gpc_seen_at   TEXT,
  reask_eligible_at  TEXT NOT NULL,            -- date(opt-out request) + 12 months
  opt_in_at          TEXT,
  updated_at         TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS ccpa_opt_out_event (
  id             INTEGER PRIMARY KEY AUTOINCREMENT,
  subject_key    TEXT,                         -- nullable for an anonymous GPC sighting; no raw IP stored
  event          TEXT NOT NULL CHECK (
    event IN ('gpc_observed', 'opt_out_recorded', 'third_party_notice_queued', 'status_shown')
  ),
  source         TEXT NOT NULL CHECK (source IN ('gpc', 'explicit_web')),
  policy_version TEXT NOT NULL,
  occurred_at    TEXT NOT NULL,
  detail         TEXT,                         -- bounded, non-PII operational detail only
  FOREIGN KEY (subject_key) REFERENCES ccpa_opt_out_state(subject_key)
);

CREATE INDEX IF NOT EXISTS idx_ccpa_event_subject
  ON ccpa_opt_out_event(subject_key, occurred_at);
```

There is no `expires_at` column and no expiry job: state changes only on a later opt-out request or an affirmative opt-in. The `reask_eligible_at` value throttles when the business may ask the consumer to consent to sale or sharing again; it does not expire the opt-out.

---

## 2. Worker Implementation

```typescript
// src/ccpa-gpc-worker.ts
interface Env {
  DB: D1Database;
  ORIGIN: string;                 // upstream origin, e.g. the deployed site origin binding
  SALE_SHARE_DOMAINS: string;     // comma-separated third-party sale/share domains
}

const PROFILE_COOKIE = 'ccpa_subject';
const POLICY_VERSION = '2026-12-25';
const PROFILE_MAX_AGE_SECONDS = 34_560_000; // 400 days, the common browser cap; D1 state does not expire

interface OptOutState {
  subject_key: string;
  status: 'opted_out' | 'opted_in';
  last_gpc_seen_at: string | null;
}

function parseCookies(header: string | null): Map<string, string> {
  const cookies = new Map<string, string>();
  if (!header) return cookies;
  for (const part of header.split(';')) {
    const separator = part.indexOf('=');
    if (separator < 0) continue;
    const name = part.slice(0, separator).trim();
    const value = part.slice(separator + 1).trim();
    if (name) cookies.set(name, value);
  }
  return cookies;
}

function resolveExistingProfileKey(request: Request): string | null {
  const value = parseCookies(request.headers.get('Cookie')).get(PROFILE_COOKIE);
  if (!value) return null;
  return /^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$/i.test(value)
    ? value
    : null;
}

function hasGpcSignal(request: Request): boolean {
  return request.headers.get('Sec-GPC')?.trim() === '1';
}

function nowIso(now: Date): string {
  return now.toISOString();
}

function reaskEligibleOn(now: Date): string {
  const eligible = new Date(now);
  eligible.setUTCFullYear(eligible.getUTCFullYear() + 1);
  return eligible.toISOString();
}

async function getState(env: Env, subjectKey: string): Promise<OptOutState | null> {
  return await env.DB
    .prepare(
      `SELECT subject_key, status, last_gpc_seen_at
       FROM ccpa_opt_out_state
       WHERE subject_key = ?`,
    )
    .bind(subjectKey)
    .first<OptOutState>();
}

async function recordOptOut(
  env: Env,
  subjectKey: string,
  subjectKind: 'account' | 'pseudonymous_profile',
  source: 'gpc' | 'explicit_web',
  now: Date,
): Promise<void> {
  const timestamp = nowIso(now);
  const eligible = reaskEligibleOn(now);
  await env.DB.batch([
    env.DB.prepare(
      `INSERT INTO ccpa_opt_out_state
         (subject_key, subject_kind, status, source, first_opted_out_at,
          last_opted_out_at, last_gpc_seen_at, reask_eligible_at, opt_in_at, updated_at)
       VALUES (?, ?, 'opted_out', ?, ?, ?, ?, ?, NULL, ?)
       ON CONFLICT(subject_key) DO UPDATE SET
         status = 'opted_out',
         source = excluded.source,
         first_opted_out_at = CASE
           WHEN ccpa_opt_out_state.status = 'opted_out'
             THEN ccpa_opt_out_state.first_opted_out_at
           ELSE excluded.first_opted_out_at
         END,
         last_opted_out_at = excluded.last_opted_out_at,
         last_gpc_seen_at = COALESCE(excluded.last_gpc_seen_at, ccpa_opt_out_state.last_gpc_seen_at),
         reask_eligible_at = excluded.reask_eligible_at,
         opt_in_at = NULL,
         updated_at = excluded.updated_at`,
    ).bind(
      subjectKey,
      subjectKind,
      source,
      timestamp,
      timestamp,
      source === 'gpc' ? timestamp : null,
      eligible,
      timestamp,
    ),
    env.DB.prepare(
      `INSERT INTO ccpa_opt_out_event
         (subject_key, event, source, policy_version, occurred_at, detail)
       VALUES (?, 'opt_out_recorded', ?, ?, ?, ?)`,
    ).bind(subjectKey, source, POLICY_VERSION, timestamp, 'opt-out state recorded'),
  ]);
}

async function touchGpcSeen(env: Env, subjectKey: string, now: Date): Promise<void> {
  const timestamp = nowIso(now);
  await env.DB
    .prepare(
      `UPDATE ccpa_opt_out_state
       SET last_gpc_seen_at = ?, updated_at = ?
       WHERE subject_key = ? AND status = 'opted_out'`,
    )
    .bind(timestamp, timestamp, subjectKey)
    .run();
}

async function isOptedOut(env: Env, subjectKey: string | null, gpc: boolean): Promise<boolean> {
  if (gpc) return true;
  if (!subjectKey) return false;
  const state = await getState(env, subjectKey);
  return state?.status === 'opted_out';
}

async function handleExplicitOptOut(request: Request, env: Env): Promise<Response> {
  const now = new Date();
  const existing = resolveExistingProfileKey(request);
  const subjectKey = existing ?? crypto.randomUUID();
  await recordOptOut(env, subjectKey, 'pseudonymous_profile', 'explicit_web', now);

  const response = Response.json({ status: 'Opt-Out Request Honored' });
  response.headers.append(
    'Set-Cookie',
    `${PROFILE_COOKIE}=${subjectKey}; HttpOnly; Secure; SameSite=Lax; Path=/; Max-Age=${PROFILE_MAX_AGE_SECONDS}`,
  );
  return response;
}

async function applyGpcToExistingProfile(env: Env, subjectKey: string, now: Date): Promise<void> {
  const state = await getState(env, subjectKey);
  if (!state || state.status !== 'opted_out') {
    await recordOptOut(env, subjectKey, 'pseudonymous_profile', 'gpc', now);
    return;
  }
  await touchGpcSeen(env, subjectKey, now);
}

class SaleShareTagStripper implements HTMLRewriterElementContentHandlers {
  private readonly domains: string[];
  constructor(domains: string[]) {
    this.domains = domains;
  }
  element(element: Element): void {
    const src = element.getAttribute('src') ?? '';
    if (this.domains.some((domain) => src.includes(domain))) {
      element.remove();
    }
  }
}

function rewriteHtml(response: Response, optedOut: boolean, domains: string[]): Response {
  const rewriter = new HTMLRewriter();
  if (optedOut && domains.length > 0) {
    const stripper = new SaleShareTagStripper(domains);
    rewriter
      .on('script[src]', stripper)
      .on('img[src]', stripper)
      .on('iframe[src]', stripper);
  }
  const rewritten = rewriter.transform(response);
  rewritten.headers.set('Vary', 'Sec-GPC, Cookie');
  return rewritten;
}

export default {
  async fetch(request: Request, env: Env): Promise<Response> {
    const url = new URL(request.url);
    const gpc = hasGpcSignal(request);
    const profileKey = resolveExistingProfileKey(request);
    const now = new Date();

    // Honor signal for any existing pseudonymous profile; anonymous signals stay request-scoped.
    if (gpc && profileKey) {
      await applyGpcToExistingProfile(env, profileKey, now);
    }

    if (request.method === 'POST' && url.pathname === '/v1/privacy/opt-out') {
      return await handleExplicitOptOut(request, env);
    }

    if (request.method === 'GET' && url.pathname === '/v1/privacy/opt-out') {
      const optedOut = await isOptedOut(env, profileKey, gpc);
      return Response.json({
        status: optedOut ? 'Opt-Out Request Honored' : 'No opt-out on file',
      });
    }

    const upstreamUrl = new URL(`${url.pathname}${url.search}`, env.ORIGIN);
    const upstream = await fetch(upstreamUrl, {
      method: request.method,
      headers: request.headers,
      body: request.method === 'GET' || request.method === 'HEAD' ? null : request.body,
      redirect: 'manual',
    });

    const optedOut = await isOptedOut(env, profileKey, gpc);
    const contentType = upstream.headers.get('Content-Type') ?? '';
    const domains = env.SALE_SHARE_DOMAINS
      ? env.SALE_SHARE_DOMAINS.split(',').map((domain) => domain.trim()).filter(Boolean)
      : [];

    const response = contentType.includes('text/html')
      ? rewriteHtml(upstream, optedOut, domains)
      : upstream;
    response.headers.set('X-CCPA-Opt-Out', optedOut ? 'true' : 'false');
    response.headers.set('Vary', 'Sec-GPC, Cookie');
    return response;
  },
} satisfies ExportedHandler<Env>;
```

If an upstream authentication layer already provides a verified account key, pass that key as subject kind `'account'` to `recordOptOut` instead of relying on the pseudonymous cookie. Do not read an untrusted client header as an account key, and do not derive a key from IP address or User-Agent. A pseudonymous profile cookie lost by the browser breaks continuity of that profile key; authenticated accounts provide the durable linkage the regulation expects for a known consumer.

---

## 3. Testing / Verification

```bash
# Start the Worker locally with a local D1 database and an ORIGIN binding configured.
npx wrangler dev --local

# GPC signal is honored per request with no cookie and no pop-up
curl -s -D - -o /dev/null http://localhost:8787/ -H 'Sec-GPC: 1' \
  | grep -iE 'x-ccpa-opt-out|vary'
# Expected: x-ccpa-opt-out: true and Vary: Sec-GPC, Cookie

# Status display shows honor without requiring an account
curl -s http://localhost:8787/v1/privacy/opt-out -H 'Sec-GPC: 1'
# Expected: {"status":"Opt-Out Request Honored"}

# Explicit opt-out sets an opaque first-party cookie and does not ask for identity
curl -s -c jar.txt -X POST http://localhost:8787/v1/privacy/opt-out
# Expected: {"status":"Opt-Out Request Honored"}

# Subsequent status read with the cookie remains opted out, with no expiry field
curl -s -b jar.txt http://localhost:8787/v1/privacy/opt-out
# Expected: {"status":"Opt-Out Request Honored"}

# Verify D1 state and append-only events
npx wrangler d1 execute DB --command \
  "SELECT subject_kind, status, source, first_opted_out_at, reask_eligible_at FROM ccpa_opt_out_state"
npx wrangler d1 execute DB --command \
  "SELECT event, source, occurred_at FROM ccpa_opt_out_event ORDER BY occurred_at DESC LIMIT 10"
```

---

## Anti-patterns

- **Persisting raw IP addresses or deriving a consumer key from IP plus User-Agent**: that is fingerprinting, adds information beyond what is needed to send the signal, and violates the § 7025(c)(2)/(d) purpose limitation.
- **Giving an opt-out a 24-month expiry or TTL**: an opt-out stays effective until affirmative consent; only the `reask_eligible_at` gate (at least 12 months) is allowed.
- **Requiring a login, verifiable request, signed confirmation token or extra form fields for GPC**: GPC must be honored without an account or verification; status display satisfies confirmation.
- **Creating a fresh tracking cookie or identifier because a GPC request arrived**: honor the signal per request when no profile exists; create a cookie only for the consumer's explicit opt-out request.
- **Relying on `CF-IPCountry` or region codes to skip GPC**: do not gate a valid opt-out preference signal by geography.
- **Treating the absence of `Sec-GPC` as consent or treating the cookie as the authoritative opt-out record**: absence of a later signal is not consent; D1 state plus the per-request signal overlay are authoritative.
- **Stripping every third-party script, image and iframe**: remove only tags and calls involved in sale or sharing; unrelated CDN and security assets must remain.
- **Showing a confirm banner, interstitial, fee or degraded experience in response to GPC**: § 7025(f) requires frictionless processing; a status display is permitted.

## Gotchas

- `Sec-GPC: 1` is sent by browsers and extensions configured to send Global Privacy Control; do not assume every visitor's browser sends it by default.
- The current § 7025 text does not name GPC; it sets format-and-purpose criteria, and CalPrivacy treats GPC as valid. The 4 December 2026 rulemaking proposal would expressly recognize GPC; it is not final.
- Do Not Track is not a qualifying opt-out preference signal.
- The signal applies to the browser or device and any associated pseudonymous profile, and to the known consumer if known. It is not limited to a single cookie jar.
- A sender's public disclosures need not be California-tailored; do not reject a signal because its documentation is not state-specific.
- `HTMLRewriter` streams elements; the same stripper instance can be registered on multiple selectors, but do not carry mutable state across requests.
- Set `Vary: Sec-GPC, Cookie` on proxied responses so shared caches do not serve a script-stripped page to a non-opted-out visitor or a scripted page to an opted-out visitor.
- D1 `ON CONFLICT DO UPDATE` requires `subject_key` to be a primary key or have a unique constraint.
- Keep only bounded, non-PII event detail; avoid storing IP, User-Agent, email, account names or full URLs in the event log.
- Under § 7026(f)(1)–(2), backend sale/share pipelines must stop within 15 business days of receipt and send notices and forwarding directions to third parties sold or shared with after the request and before compliance.
- Under § 7101, keep request records for at least 24 months; do not treat that record-retention rule as an opt-out expiration.

## Verification

```sql
-- Opt-out states whose re-ask date is earlier than 12 months after the last request
SELECT subject_key, last_opted_out_at, reask_eligible_at
FROM ccpa_opt_out_state
WHERE reask_eligible_at < datetime(last_opted_out_at, '+12 months');

-- Inconsistent state: opted out but an opt-in timestamp is still present
SELECT subject_key, status, opt_in_at
FROM ccpa_opt_out_state
WHERE status = 'opted_out' AND opt_in_at IS NOT NULL;

-- State timestamps that move first opt-out after the last opt-out
SELECT subject_key, first_opted_out_at, last_opted_out_at
FROM ccpa_opt_out_state
WHERE first_opted_out_at > last_opted_out_at;

-- Opt-out state rows with no recorded opt-out event
SELECT s.subject_key
FROM ccpa_opt_out_state s
LEFT JOIN ccpa_opt_out_event e
  ON e.subject_key = s.subject_key AND e.event = 'opt_out_recorded'
WHERE e.id IS NULL;

-- Anonymous GPC sightings should not carry a subject key and must have no IP field
SELECT COUNT(*) AS anonymous_gpc_events
FROM ccpa_opt_out_event
WHERE event = 'gpc_observed' AND subject_key IS NULL;

-- Latest effective status (opted out with no later opt-in)
SELECT subject_key, subject_kind, source, last_opted_out_at, reask_eligible_at
FROM ccpa_opt_out_state
WHERE status = 'opted_out'
ORDER BY last_opted_out_at DESC;

-- Run unit tests
-- npx vitest run src/ccpa.test.ts
```

## Related

- [CCPA Opt-Out](ccpa-opt-out.md)
- [Workers CCPA Opt-Out Handler](workers-ccpa-opt-out-handler.md)
- [California Opt-Out Preference Signal Processing Evidence](california-opt-out-preference-signal-processing-evidence.md)
- [CCPA Privacy Policy Requirements](ccpa-privacy-policy-requirements.md)
- [CCPA/CPRA Consumer Rights Operations](ccpa-cpra-consumer-rights-operations.md)
- [GDPR Article 17 Erasure](gdpr-article-17-erasure.md)
- [Workers GDPR Right to Erasure D1](workers-gdpr-right-to-erasure-d1.md)
- [Workers GDPR Data Portability R2](workers-gdpr-data-portability-r2.md)

## Sources

- California Consumer Privacy Act statute effective 1 January 2026: https://cppa.ca.gov/pdf/20260101_ccpa_statute.pdf
- California Consumer Privacy Act statute effective 1 January 2027: https://cppa.ca.gov/regulations/pdf/20270101_ccpa_statute.pdf
- CCPA regulations effective 29 October 2026: https://privacy.ca.gov/wp-content/uploads/sites/357/2026/03/ccpa_regulations_eff_20260101-1.pdf
- 2025 CCPA updates, cyber, risk, ADMT and insurance regulations: https://cppa.ca.gov/regulations/pdf/ccpa_updates_cyber_risk_admt_appr_text.pdf
- W3C Global Privacy Control specification: https://www.w3.org/TR/gpc/
- Global Privacy Control project: https://globalprivacycontrol.org/
- CalPrivacy opt-out preference signals rulemaking: https://privacy.ca.gov/laws-and-regulations/oops/
- CPPA notice of proposed rulemaking for OOPS: https://cppa.ca.gov/regulations/pdf/nopa_oops.pdf
- CalPrivacy OOPS announcement, 4 December 2026: https://privacy.ca.gov/2026/12/calprivacy-releases-notice-of-proposed-regulatory-action-for-opt-out-preference-signals-oops/
- AB 566 California Opt Me Out Act, Civil Code § 1798.136: https://leginfo.legislature.ca.gov/faces/codes_displaySection.xhtml?lawCode=CIV&sectionNum=1798.136
- AB 566 bill information: https://leginfo.legislature.ca.gov/faces/billNavClient.xhtml?bill_id=202520260AB566
- Cloudflare HTMLRewriter: https://developers.cloudflare.com/workers/runtime-apis/html-rewriter/
- Cloudflare D1: https://developers.cloudflare.com/d1/
- Cloudflare Workers: https://developers.cloudflare.com/workers/
- CPPA general notices guide: https://cppa.ca.gov/pdf/general_notices.pdf
