# CCPA Opt-Out (Do Not Sell/Share) Handler in Cloudflare Workers

Date: 2026-08-24 / Author: example.com / Status: production

## Status correction

Corrected on 2026-12-25 against the California Consumer Privacy Act (Civ. Code §§ 1798.100–1798.199.100) as effective 1 January 2026, the CCPA regulations (Cal. Code Regs. tit. 11, §§ 7000–7304) as effective 29 October 2026, the W3C Global Privacy Control specification, and the CPPA's 4 December 2026 opt-out preference signal rulemaking proposal.

Earlier revisions gave opt-outs a 12-month KV TTL and cleanup cron, derived user identity from IP address and User-Agent, injected the opt-out link into every HTML page's footer without `href` values, treated a cookie as authoritative opt-out state, claimed GPC need not be honored outside California and suggested filtering by `CF-IPCountry` or `cf.regionCode`, said opt-out confirmation lasts 12 months, and pointed at the rescinded Attorney General regulations (former 11 C.C.R. § 999.300) and broken `documentation/docs/...` paths. Corrected positions:

- **No opt-out expiry**: remove the 12-month TTL, `expiresAt`, cleanup cron and "recorded for 12 months" response. An opt-out remains effective until the consumer affirmatively consents again; wait at least 12 months from the opt-out request before asking the consumer to consent to sale or sharing (§ 7026(k)). The 24-month period in § 7101 is minimum record retention, not an opt-out lifetime.
- **Link placement (§ 7013)**: do not inject "Do Not Sell or Share My Personal Information" into every page footer. The link is conspicuous at the header or footer of the business's homepage(s), uses the exact link text, and leads to the Notice of Right to Opt-out or directly effectuates opt-out. The Alternative Opt-out Link is titled "Your Privacy Choices" or "Your California Privacy Choices" with the opt-out icon adjacent, at the header or footer of the homepage(s), and covers both opt-out and limit rights. A frictionless signal-processing business may omit those links only when § 7025(g) is satisfied and its privacy policy contains the required disclosures and instructions; it must still post the Notice of Right to Opt-out when it sells or shares. A business that neither sells nor shares need not post the notice or link if its privacy policy says so (§ 7013(g)).
- **GPC processing (§ 7025)**: honor a § 7025(b)-qualifying opt-out preference signal per request for the browser or device and any associated consumer profile, including pseudonymous profiles; if the consumer is known, honor it for the consumer as well. Do not require an account or verification, do not request extra information beyond what is needed to send the signal, and do not use, disclose or retain information collected with the signal for any other purpose. The current regulation does not expressly name GPC; CalPrivacy treats GPC as a valid signal and the December 2026 proposal would name it. Do Not Track is not a qualifying signal. The sender's disclosures need not be California-tailored.
- **No California-only gating**: remove the advice to check `CF-IPCountry` or `cf.regionCode`; do not gate signal processing by IP geolocation or treat GPC as optional outside California.
- **Identity**: remove `deriveUserId` based on IP plus User-Agent. Use a verified account key where an upstream authentication layer provides one, or a random opaque first-party cookie created only when the consumer submits an explicit opt-out. Do not create a new identifier solely because a GPC request arrived; an anonymous GPC request is honored per request without a stored identifier. Set-Cookie is used for explicit opt-out, not required for GPC.
- **KV TTL and authority**: remove the KV namespace, 365-day TTL and cookie-first authority. KV is eventually consistent and TTL-based, so it is a poor fit for authoritative opt-out state. D1 is authoritative; the cookie only maps a browser to an existing opaque profile key, and GPC overlay applies per request.
- **Timing, third parties and confirmation (§ 7026)**: stop sale and sharing as soon as feasible and no later than 15 business days from receipt. Record the compliance deadline from the request receipt date. Notify third parties to whom the business sold or shared after the request and before compliance, direct them to comply and forward the request (§ 7026(f)(2)), and provide a way to confirm processing (§ 7026(g)). No account or information beyond what is necessary to direct the business to stop selling or sharing may be required; a fraud denial requires a good-faith, reasonable and documented belief and an explanation (§ 7026(e)).
- **Frictionless UX (§ 7025(f))**: no fee or valuable consideration, no change to the product or service experience, and no notification, pop-up, text, graphic, animation, sound, video or interstitial content in response; displaying that the request was honored is allowed.
- **Placeholders, links and code**: replaced `<your-kv-namespace-id>`, `origin.example.com`, `example.com` test URLs and test consumer IDs with `DB`, `ORIGIN`, `localhost` tests and opaque keys; added real `href` values to injected links; replaced the broken `documentation/docs/policies/...` links with existing relative compliance cards; expanded the D1 schema to `ccpa_opt_out`, `ccpa_opt_out_event` and `ccpa_third_party_notice`; updated the regression test command and verification queries.

## Symptom / Use-case

Your site serves consumers and must comply with the CCPA/CPRA. A consumer clicks "Do Not Sell or Share My Personal Information" on the homepage, submits an opt-out form, or arrives with `Sec-GPC: 1`. You need to honor the request without a 12-month expiry or an account, suppress sale/share tags and downstream sharing, notify third parties where required, expose a status/confirmation endpoint without a pop-up, inject the required opt-out link only on homepage header/footer, and keep D1 as the authoritative record. A review finds a KV TTL, an IP/User-Agent fingerprint, links posted on every page with empty `href` attributes, or IP-country gating.

## Context

Key 2026 requirements in force on 25 December 2026:

- **Trigger**: selling or sharing personal information, including cross-context behavioral advertising without monetary consideration.
- **Opt-out clock**: cease as soon as feasible and no later than 15 business days from receipt; receipt is the date the request or signal is received, not a later batch import.
- **Signals**: process qualifying opt-out preference signals per request for the browser/device and associated pseudonymous profiles, plus the known consumer if known; minimal information only; no other use, disclosure or retention; no account or verification.
- **Links**: the standard "Do Not Sell or Share My Personal Information" link or the Alternative Opt-out Link at the homepage header/footer; frictionless omission only with the full privacy-policy disclosures. A business that neither sells nor shares may omit both if its privacy policy states that fact.
- **Third parties and confirmation**: notify third parties sold or shared with during the request-to-compliance window and direct forwarding; offer status confirmation; no pop-up or fee; status display allowed.
- **Persistence and records**: no opt-out expiry; wait at least 12 months before re-asking; keep CCPA request records at least 24 months (§ 7101).
- **2027**: AB 566 makes browser opt-out-preference-signal functionality operative on 1 January 2027; the CPPA's December 2026 OOPS proposal is not final.

---

## 1. D1 Schema

```sql
CREATE TABLE IF NOT EXISTS ccpa_opt_out (
  subject_key          TEXT PRIMARY KEY,       -- opaque profile or account key, never an IP address
  subject_kind         TEXT NOT NULL CHECK (subject_kind IN ('pseudonymous_profile', 'account')),
  status               TEXT NOT NULL CHECK (status IN ('opted_out', 'opted_in')),
  source               TEXT NOT NULL CHECK (source IN ('gpc', 'explicit_web')),
  first_opted_out_at   TEXT NOT NULL,
  last_opted_out_at    TEXT NOT NULL,
  last_gpc_seen_at     TEXT,
  compliance_due_at    TEXT NOT NULL,          -- 15 business days from receipt
  reask_eligible_at    TEXT NOT NULL,          -- date of opt-out request + 12 months
  opt_in_at            TEXT,
  updated_at           TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS ccpa_opt_out_event (
  id             INTEGER PRIMARY KEY AUTOINCREMENT,
  subject_key    TEXT,
  event          TEXT NOT NULL CHECK (
    event IN (
      'gpc_observed', 'opt_out_recorded', 'third_party_notice_queued',
      'link_injected', 'status_shown'
    )
  ),
  source         TEXT NOT NULL CHECK (source IN ('gpc', 'explicit_web')),
  policy_version TEXT NOT NULL,
  occurred_at    TEXT NOT NULL,
  detail         TEXT,                         -- bounded, non-PII detail only
  FOREIGN KEY (subject_key) REFERENCES ccpa_opt_out(subject_key)
);

CREATE TABLE IF NOT EXISTS ccpa_third_party_notice (
  id                                              INTEGER PRIMARY KEY AUTOINCREMENT,
  subject_key                                     TEXT NOT NULL,
  third_party                                     TEXT NOT NULL,
  sold_or_shared_between_request_and_compliance  INTEGER NOT NULL CHECK (
    sold_or_shared_between_request_and_compliance IN (0, 1)
  ),
  noticed_at                                      TEXT,
  forwarded_instruction                           INTEGER NOT NULL CHECK (forwarded_instruction IN (0, 1)),
  status                                          TEXT NOT NULL CHECK (status IN ('pending', 'sent', 'failed')),
  created_at                                      TEXT NOT NULL,
  FOREIGN KEY (subject_key) REFERENCES ccpa_opt_out(subject_key)
);

CREATE INDEX IF NOT EXISTS idx_ccpa_notice_subject
  ON ccpa_third_party_notice(subject_key, status);
```

There is no expiry column or deletion schedule. The compliance backend inserts `ccpa_third_party_notice` rows for third parties sold or shared with after the request and before compliance, then sends and records the forwarding direction.

---

## 2. Worker Solution

```typescript
// src/ccpa-opt-out-handler.ts
interface Env {
  DB: D1Database;
  ORIGIN: string;                 // upstream origin binding
  SALE_SHARE_DOMAINS: string;     // comma-separated sale/share tag domains
  OPT_OUT_PAGE_PATH: string;      // site-relative path to the Notice/opt-out form
  PRIVACY_POLICY_PATH: string;    // site-relative path to the privacy policy
  INJECT_LINKS: string;           // "1" only when origin does not render the homepage links
}

const PROFILE_COOKIE = 'ccpa_subject';
const POLICY_VERSION = '2026-12-25';
const PROFILE_MAX_AGE_SECONDS = 34_560_000; // common browser cookie cap; D1 state does not expire
const HOMEPAGE_PATHS = new Set(['/', '/index.html']);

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

function detectGpc(request: Request): boolean {
  return request.headers.get('Sec-GPC')?.trim() === '1';
}

function addDays(date: string, days: number): string {
  const value = new Date(`${date}T00:00:00Z`);
  value.setUTCDate(value.getUTCDate() + days);
  return value.toISOString().slice(0, 10);
}

function addBusinessDays(
  date: string,
  days: number,
  holidays: ReadonlySet<string> = new Set<string>(),
): string {
  let remaining = days;
  let current = date;
  while (remaining > 0) {
    current = addDays(current, 1);
    const weekday = new Date(`${current}T00:00:00Z`).getUTCDay();
    if (weekday !== 0 && weekday !== 6 && !holidays.has(current)) {
      remaining -= 1;
    }
  }
  return current;
}

function requestReceivedDate(now: Date): string {
  return now.toISOString().slice(0, 10);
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
       FROM ccpa_opt_out
       WHERE subject_key = ?`,
    )
    .bind(subjectKey)
    .first<OptOutState>();
}

async function recordOptOut(
  env: Env,
  subjectKey: string,
  subjectKind: 'pseudonymous_profile' | 'account',
  source: 'gpc' | 'explicit_web',
  now: Date,
): Promise<void> {
  const timestamp = now.toISOString();
  const receivedOn = requestReceivedDate(now);
  const dueOn = addBusinessDays(receivedOn, 15);
  const reaskOn = reaskEligibleOn(now);

  await env.DB.batch([
    env.DB.prepare(
      `INSERT INTO ccpa_opt_out
         (subject_key, subject_kind, status, source, first_opted_out_at,
          last_opted_out_at, last_gpc_seen_at, compliance_due_at,
          reask_eligible_at, opt_in_at, updated_at)
       VALUES (?, ?, 'opted_out', ?, ?, ?, ?, ?, ?, NULL, ?)
       ON CONFLICT(subject_key) DO UPDATE SET
         status = 'opted_out',
         source = excluded.source,
         first_opted_out_at = CASE
           WHEN ccpa_opt_out.status = 'opted_out'
             THEN ccpa_opt_out.first_opted_out_at
           ELSE excluded.first_opted_out_at
         END,
         last_opted_out_at = excluded.last_opted_out_at,
         last_gpc_seen_at = COALESCE(excluded.last_gpc_seen_at, ccpa_opt_out.last_gpc_seen_at),
         compliance_due_at = excluded.compliance_due_at,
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
      dueOn,
      reaskOn,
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
  const timestamp = now.toISOString();
  await env.DB
    .prepare(
      `UPDATE ccpa_opt_out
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

async function handleOptOutApi(
  request: Request,
  env: Env,
  profileKey: string | null,
  gpc: boolean,
  now: Date,
): Promise<Response> {
  const url = new URL(request.url);

  if (request.method === 'POST' && url.pathname === '/api/ccpa/opt-out') {
    const existing = profileKey;
    const subjectKey = existing ?? crypto.randomUUID();
    await recordOptOut(env, subjectKey, 'pseudonymous_profile', 'explicit_web', now);

    const response = Response.json({ status: 'Opt-Out Request Honored' });
    response.headers.append(
      'Set-Cookie',
      `${PROFILE_COOKIE}=${subjectKey}; HttpOnly; Secure; SameSite=Lax; Path=/; Max-Age=${PROFILE_MAX_AGE_SECONDS}`,
    );
    return response;
  }

  if (request.method === 'GET' && url.pathname === '/api/ccpa/status') {
    const optedOut = await isOptedOut(env, profileKey, gpc);
    return Response.json({
      status: optedOut ? 'Opt-Out Request Honored' : 'No opt-out on file',
    });
  }

  return new Response('Not found', { status: 404 });
}

function safeSitePath(value: string, fallback: string): string {
  if (!value.startsWith('/') || value.startsWith('//')) return fallback;
  return value.replace(/"/g, '%22').replace(/</g, '%3C').replace(/>/g, '%3E');
}

class SaleShareTagRemover implements HTMLRewriterElementContentHandlers {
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

class HomepageLinkInjector implements HTMLRewriterElementContentHandlers {
  private readonly optOutPath: string;
  private readonly policyPath: string;
  constructor(optOutPath: string, policyPath: string) {
    this.optOutPath = optOutPath;
    this.policyPath = policyPath;
  }
  element(element: Element): void {
    element.append(
      `<div class="ccpa-homepage-links">` +
        `<a href="${this.optOutPath}" rel="nofollow">Do Not Sell or Share My Personal Information</a>` +
        ` | <a href="${this.policyPath}">Privacy Policy</a>` +
        `</div>`,
      { html: true },
    );
  }
}

function rewriteForHtml(
  response: Response,
  opts: {
    optedOut: boolean;
    domains: string[];
    homepage: boolean;
    injectLinks: boolean;
    optOutPath: string;
    policyPath: string;
  },
): Response {
  const rewriter = new HTMLRewriter();

  if (opts.injectLinks && opts.homepage) {
    rewriter.on(
      'footer',
      new HomepageLinkInjector(opts.optOutPath, opts.policyPath),
    );
  }

  if (opts.optedOut && opts.domains.length > 0) {
    const remover = new SaleShareTagRemover(opts.domains);
    rewriter
      .on('script[src]', remover)
      .on('img[src]', remover)
      .on('iframe[src]', remover);
  }

  return rewriter.transform(response);
}

export default {
  async fetch(request: Request, env: Env): Promise<Response> {
    const url = new URL(request.url);
    const gpc = detectGpc(request);
    const profileKey = resolveExistingProfileKey(request);
    const now = new Date();

    // Apply an arriving GPC signal to an existing pseudonymous profile.
    if (gpc && profileKey) {
      const state = await getState(env, profileKey);
      if (!state || state.status !== 'opted_out') {
        await recordOptOut(env, profileKey, 'pseudonymous_profile', 'gpc', now);
      } else {
        await touchGpcSeen(env, profileKey, now);
      }
    }

    if (url.pathname.startsWith('/api/ccpa/')) {
      return await handleOptOutApi(request, env, profileKey, gpc, now);
    }

    const upstreamUrl = new URL(`${url.pathname}${url.search}`, env.ORIGIN);
    const originResponse = await fetch(upstreamUrl, {
      method: request.method,
      headers: request.headers,
      body: request.method === 'GET' || request.method === 'HEAD' ? null : request.body,
      redirect: 'manual',
    });

    const optedOut = await isOptedOut(env, profileKey, gpc);
    const contentType = originResponse.headers.get('Content-Type') ?? '';
    const domains = env.SALE_SHARE_DOMAINS
      ? env.SALE_SHARE_DOMAINS.split(',').map((domain) => domain.trim()).filter(Boolean)
      : [];
    const optOutPath = safeSitePath(env.OPT_OUT_PAGE_PATH, '/privacy/do-not-sell-or-share');
    const policyPath = safeSitePath(env.PRIVACY_POLICY_PATH, '/privacy');

    let response = originResponse;
    if (contentType.includes('text/html')) {
      response = rewriteForHtml(originResponse, {
        optedOut,
        domains,
        homepage: HOMEPAGE_PATHS.has(url.pathname),
        injectLinks: env.INJECT_LINKS === '1',
        optOutPath,
        policyPath,
      });
    }

    response.headers.set('X-CCPA-Opt-Out', optedOut ? 'true' : 'false');
    response.headers.set('Vary', 'Sec-GPC, Cookie');
    return response;
  },
} satisfies ExportedHandler<Env>;
```

The Worker only removes tags whose `src` matches configured sale/share domains; it does not block unrelated CDN, security or layout assets. If the origin already renders the homepage links, keep `INJECT_LINKS` unset and do not enable the injector. Where an upstream authentication layer supplies a verified account key, pass that key with subject kind `'account'` rather than relying on the pseudonymous cookie. Never trust a client-supplied identity header.

---

## 3. Implementation Notes

**D1 as authority**: D1 stores the opt-out state and event log; the browser cookie only identifies an existing opaque profile. A GPC request is honored from the request header even without a cookie or D1 row.

**No expiry**: there is no `expirationTtl`, KV namespace, cron deletion or `expires_iso` field. The response says "Opt-Out Request Honored" and remains true until an affirmative opt-in flow records consent after the 12-month gate.

**Homepage injection**: the injector runs only on `/` or `/index.html` when `INJECT_LINKS=1` and only on `<footer>`; adjust the selector if the origin uses a header or a different footer element. The anchor has a real site-relative `href`. Do not inject into every page footer.

**Third-party notices**: the compliance backend, not the edge request path, inserts `ccpa_third_party_notice` rows for each third party sold or shared with after the request and before compliance, sends the opt-out and forwarding direction, and marks status `sent`.

---

## Anti-patterns

- **Do not** rely on the client-side cookie as authoritative opt-out state. Cookies are clearable and can be replayed; D1 state plus the per-request GPC overlay are authoritative.
- **Do not** redirect `/api/ccpa/opt-out` to a third-party consent platform that itself sells or shares data.
- **Do not** derive a user ID from IP address plus User-Agent or use IP address as a profile key; that is fingerprinting and impermissible extra collection.
- **Do not** serve opt-out pages or set the profile cookie over non-TLS HTTP; the cookie uses `Secure`.
- **Do not** remove the opt-out link from pages behind a login wall; the right applies regardless of account state.
- **Do not** put the opt-out link on every page footer or ship anchors without `href`; place the required link at the header or footer of the homepage(s).
- **Do not** gate GPC processing by IP country or region; the signal's sender disclosures need not be California-tailored.
- **Do not** expire an opt-out after 12 months or use a cleanup cron; only an affirmative opt-in after at least 12 months ends it.
- **Do not** show a pop-up, interstitial, fee or degraded experience in response to an opt-out; status display is allowed.
- **Do not** require an account, email, verification, or extra fields to submit an opt-out; a documented good-faith fraud denial must explain why.

## Gotchas

- **Do not treat GPC as optional outside California**: there is no reliable state-level IP geolocation in standard Cloudflare headers, and a valid opt-out preference signal must be processed for the browser or device and associated profiles. Process `Sec-GPC: 1` on every request.
- **Current regulation does not name GPC**: § 7025(b) sets format-and-purpose criteria; CalPrivacy treats GPC as valid. The 4 December 2026 OOPS proposal would expressly name GPC and add related requirements; it is not final on 25 December 2026.
- **Do Not Track is not an opt-out preference signal**.
- **HTMLRewriter `on('footer')`** matches the HTML5 `<footer>` element; if the homepage uses `<div class="footer">`, change the selector or render the links in the origin template.
- **Homepage-only injection**: when the Worker proxies a path other than `/` or `/index.html`, no link is injected. That is intentional; the regulation requires the link at the header or footer of the homepage(s), not every page.
- **D1 and caches**: setting `Vary: Sec-GPC, Cookie` prevents shared caches from serving a stripped page to a non-opted-out visitor or an unstripped page to an opted-out visitor. Do not cache API responses.
- **Cookie lifetime vs opt-out lifetime**: common browsers cap cookie persistence at 400 days. The D1 state remains until affirmative opt-in; if the browser drops the cookie, authenticated accounts preserve the known-consumer link, while anonymous visitors are honored per request under GPC.
- **15 business days**: the clock runs from receipt of the request or signal, not from a later analytics import or batch run. Store `compliance_due_at` when the state is created.
- **Third-party forwarding**: § 7026(f)(2) covers third parties to whom the business sold or shared after the request and before compliance, including directions to forward the request.
- **Record retention**: keep request records for at least 24 months under § 7101; do not delete them when the consumer opts back in.
- **Frictionless link omission**: omitting links is permitted only under § 7025(g) with the complete privacy-policy disclosures; the Notice of Right to Opt-out is still required when the business sells or shares.

## Verification

```sql
-- Opt-out states whose compliance deadline is missing or not 15 business days out
SELECT subject_key, last_opted_out_at, compliance_due_at
FROM ccpa_opt_out
WHERE compliance_due_at <= date(last_opted_out_at);

-- Re-ask dates earlier than 12 months after the opt-out request
SELECT subject_key, last_opted_out_at, reask_eligible_at
FROM ccpa_opt_out
WHERE reask_eligible_at < datetime(last_opted_out_at, '+12 months');

-- Opted-out states with a stale opt-in timestamp
SELECT subject_key, status, opt_in_at
FROM ccpa_opt_out
WHERE status = 'opted_out' AND opt_in_at IS NOT NULL;

-- Requests missing the opt-out event record
SELECT o.subject_key
FROM ccpa_opt_out o
LEFT JOIN ccpa_opt_out_event e
  ON e.subject_key = o.subject_key AND e.event = 'opt_out_recorded'
WHERE e.id IS NULL;

-- Interim third parties not yet noticed for honored opt-outs
SELECT n.subject_key, n.third_party, n.created_at
FROM ccpa_third_party_notice n
JOIN ccpa_opt_out o ON o.subject_key = n.subject_key
WHERE n.sold_or_shared_between_request_and_compliance = 1
  AND n.noticed_at IS NULL
  AND o.status = 'opted_out';

-- Notices marked sent without a forwarding instruction
SELECT id, subject_key, third_party
FROM ccpa_third_party_notice
WHERE status = 'sent' AND forwarded_instruction = 0;
```

```bash
# Run locally with D1 and an ORIGIN binding configured
npx wrangler dev --local

# GPC is honored per request and varies caches correctly
curl -s -D - -o /dev/null http://localhost:8787/ -H 'Sec-GPC: 1' \
  | grep -iE 'x-ccpa-opt-out|vary'
# Expected: x-ccpa-opt-out: true and Vary: Sec-GPC, Cookie

# Explicit opt-out API sets an opaque cookie and reports honor status
curl -s -c jar.txt -X POST http://localhost:8787/api/ccpa/opt-out
# Expected: {"status":"Opt-Out Request Honored"}

# Status check with the cookie
curl -s -b jar.txt http://localhost:8787/api/ccpa/status
# Expected: {"status":"Opt-Out Request Honored"}

# Confirm the homepage link has a real href (only when INJECT_LINKS=1)
curl -s http://localhost:8787/ | grep -o 'href="[^"]*">Do Not Sell or Share My Personal Information'

# Verify D1 state and events
npx wrangler d1 execute DB --command \
  "SELECT subject_kind, status, source, compliance_due_at, reask_eligible_at FROM ccpa_opt_out"
npx wrangler d1 execute DB --command \
  "SELECT event, source, occurred_at FROM ccpa_opt_out_event ORDER BY occurred_at DESC LIMIT 10"
```

## Related

- [CCPA Opt-Out](ccpa-opt-out.md)
- [Workers CCPA GPC Header Opt-Out](workers-ccpa-opt-out-gpc-header.md)
- [California Opt-Out Preference Signal Processing Evidence](california-opt-out-preference-signal-processing-evidence.md)
- [CCPA Privacy Policy Requirements](ccpa-privacy-policy-requirements.md)
- [CCPA/CPRA Consumer Rights Operations](ccpa-cpra-consumer-rights-operations.md)
- [Cookie Consent Management Platform](cookie-consent-management-platform.md)
- [Workers GDPR Data Subject Rights API](workers-gdpr-data-subject-rights-api.md)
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
- CPPA general notices guide: https://cppa.ca.gov/pdf/general_notices.pdf
- California Legislative Information, Civil Code Title 1.81.5: https://leginfo.legislature.ca.gov/faces/codes_displayText.xhtml?article=&chapter=&division=3.&lawCode=CIV&part=4.&title=1.81.5
- Cloudflare HTMLRewriter: https://developers.cloudflare.com/workers/runtime-apis/html-rewriter/
- Cloudflare D1: https://developers.cloudflare.com/d1/
- Cloudflare Workers: https://developers.cloudflare.com/workers/
- Cloudflare KV: https://developers.cloudflare.com/kv/
