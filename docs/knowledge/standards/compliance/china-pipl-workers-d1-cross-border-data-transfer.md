# China PIPL — Cloudflare Workers Cross-Border Data Transfer Compliance

Date: 2026-08-24 / Author: example.com / Status: production

## Status correction

Earlier revisions of this card listed a ">1 M records/year" assessment threshold and a
"100,000 individuals/year" assessment trigger, filed SCCs with the provincial CAC "within 10
days", described certification as an intra-group route, and pointed assessment filings at
`beian.cac.gov.cn`. Those statements are not supported by the CAC texts. Corrected on
2026-12-25 against the PIPL and the 2024 Provisions:

- **Security assessment** applies to critical information infrastructure operators (CIIOs)
  and to non-CIIOs that export important data, **1,000,000 or more** non-sensitive personal
  information (PI) of individuals, or **10,000 or more** sensitive PI, cumulatively from
  1 January of the current year (2024 Provisions Art. 7). The national filing portal is
  <https://sjcj.cac.gov.cn>; applications go through the provincial CAC (Assessment Measures
  Art. 3; third edition of the application guide, published 27 June 2025).
- **Standard contract or certification** applies to non-CIIOs exporting between **100,000 and
  fewer than 1,000,000** non-sensitive PI or **fewer than 10,000** sensitive PI (2024 Provisions
  Art. 8). The standard contract must be effective before transfer and is filed with the
  provincial CAC **within 10 working days** of its effective date (SCC Measures Arts. 6–7).
- **Exemptions** (2024 Provisions Art. 5) cover contract necessity (for example cross-border
  shopping, delivery, remittance, payment, account opening, flight/hotel booking, visa or exam
  services), cross-border HR management under lawfully adopted rules or a collective contract,
  emergencies, and non-CIIO transfers of **fewer than 100,000** non-sensitive PI (important
  data is never exempt). Exemption from the three mechanisms does not remove notice, separate
  consent or the PIPIA (Art. 10).
- **Assessment validity** is three years and may be extended by three years on application
  within 60 working days before expiry (2024 Provisions Art. 9); the **certification Measures**
  (CAC/SAMR Order No. 20) were issued on 14 October 2025 and took effect on **1 January 2026**,
  with three-year certificates issued by professional certification bodies. Certification is
  not limited to intra-group transfers.
- Article 29 requires **separate consent** for processing sensitive PI (written where law or
  administrative regulation requires it), not consent "for each SPI category". Sensitive PI
  includes specific identity, medical health, financial accounts, whereabouts and trajectory,
  biometrics and religious belief, plus PI of minors under 14 (Art. 28).
- The "100,000 individuals/year" figure is the **lower bound for the SCC/certification band**,
  not an assessment trigger. The CAC's Art. 42 list restricts or prohibits providing PI to
  listed overseas organisations or individuals; there is no rule that overseas entities are
  added to a "rectification list" blocking them from PRC app stores.

## Symptom / Use-case

Your Workers application serves users globally including mainland China, and you need to
comply with the Personal Information Protection Law (PIPL, effective 1 November 2021). You
must assess whether China-resident personal information triggers domestic storage (Art. 40),
implement PIPL-compliant notice and consent for sensitive personal information (SPI), and make
sure any cross-border transfer relies on a valid Art. 38 mechanism or a 2024 Provisions
exemption.

## Context

PIPL applies to processing personal information of natural persons within China and, in the
cases set out in Art. 3, to processing outside China that aims to provide goods or services
to individuals in China or analyse their behaviour. Cross-border transfers must satisfy one of
the Art. 38 gateways: a CAC security assessment (Art. 40), certification by a professional
body, a CAC standard contract, or another condition set by law or by the CAC. The thresholds
and exemptions are in the 2024 Provisions on Promoting and Regulating Cross-Border Data Flows
(published and effective 22 March 2024), which prevail over inconsistent earlier measures
(Art. 13).

PIPL does not impose general data localisation. Domestic storage is required for CIIOs and for
processors whose volume of PI reaches the CAC-prescribed threshold (Art. 40), and important
data is treated separately. Cloudflare D1 has no China jurisdiction option: jurisdiction
constraints exist only for the EU, FedRAMP and the US, are chosen at database creation, and
location hints are not guarantees (<https://developers.cloudflare.com/d1/configuration/data-location/>).
Where Art. 40 applies, or where a transfer cannot rely on an Art. 38 gateway or an Art. 5
exemption, do not place that data in D1; route it to a China-resident data store instead.
Sensitive personal information — biometrics, religious belief, specific identity, medical
health, financial accounts, whereabouts and trajectory, and PI of minors under 14 — requires
a specific purpose, strict necessity and separate consent (Arts. 28–29; parental consent for
minors under 14 under Art. 31).

## Detecting Chinese Users and Routing to China Data Path

```typescript
// src/pipl-router.ts
import { Env } from './types';

export async function handleRequest(request: Request, env: Env): Promise<Response> {
  const country = (request as any).cf?.country as string | undefined;
  const isChinaUser = country === 'CN';

  if (isChinaUser) {
    return handleChinaPath(request, env);
  }
  return handleGlobalPath(request, env);
}

async function handleChinaPath(request: Request, env: Env): Promise<Response> {
  // D1 has no China jurisdiction option (only EU, FedRAMP and US at creation).
  // Route data subject to Art. 40, or lacking a valid Art. 38 gateway, to a China-resident backend.
  const cnBackendUrl = env.CN_BACKEND_URL; // e.g. https://api.cn.example.com
  const proxied = new Request(cnBackendUrl + new URL(request.url).pathname, {
    method: request.method,
    headers: request.headers,
    body: request.body,
  });
  const response = await fetch(proxied);
  return new Response(response.body, {
    status: response.status,
    headers: {
      ...Object.fromEntries(response.headers),
      'X-Data-Region': 'CN',
    },
  });
}

async function handleGlobalPath(request: Request, env: Env): Promise<Response> {
  // Global path — D1 is acceptable only for data not subject to Art. 40 and lawfully transferable
  const result = await env.DB.prepare('SELECT 1 AS ok').first();
  return new Response(JSON.stringify({ region: 'global', db: result }), {
    headers: { 'Content-Type': 'application/json' },
  });
}
```

## Consent Management for Sensitive Personal Information

```typescript
// src/pipl-consent.ts
export interface PIPLConsent {
  subject_id: string;
  spi_categories: string[];   // e.g. ['biometric','health','financial','whereabouts']
  purpose: string;
  third_party_sharing: boolean;
  cross_border_transfer: boolean;
  granted_at: string;
  withdrawn_at: string | null;
}

export async function recordConsent(
  env: Env,
  consent: Omit<PIPLConsent, 'granted_at' | 'withdrawn_at'>
): Promise<string> {
  // Stored in China-resident backend for CN users; this function is called from cnBackend
  const payload = {
    ...consent,
    granted_at: new Date().toISOString(),
    withdrawn_at: null,
  };
  const resp = await fetch(`${env.CN_BACKEND_URL}/consent`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json', 'X-Internal-Key': env.CN_INTERNAL_KEY },
    body: JSON.stringify(payload),
  });
  if (!resp.ok) throw new Error(`Consent store error: ${resp.status}`);
  const data = await resp.json<{ id: string }>();
  return data.id;
}

export async function withdrawConsent(env: Env, subjectId: string): Promise<void> {
  await fetch(`${env.CN_BACKEND_URL}/consent/${subjectId}/withdraw`, {
    method: 'PATCH',
    headers: { 'X-Internal-Key': env.CN_INTERNAL_KEY },
  });
  // PIPL Art. 47: delete on withdrawal where no other statutory retention ground applies
  await fetch(`${env.CN_BACKEND_URL}/data/${subjectId}`, {
    method: 'DELETE',
    headers: { 'X-Internal-Key': env.CN_INTERNAL_KEY },
  });
}
```

## Cross-Border Transfer Legal Bases

For any residual cross-border flow (for example analytics or error reporting) involving
China-resident PI, check the cumulative counters since 1 January and select the route from the
2024 Provisions (non-CIIO, no important data):

| Legal Basis | When Required | Action |
|---|---|---|
| Exemption (no mechanism) | Contract necessity, HR management or emergency under Art. 5(1)–(3); or fewer than 100,000 non-sensitive PI under Art. 5(4) (important data excluded) | Record the exemption; still give Art. 17/39 notice, obtain separate consent where required, and complete the PIPIA (Art. 10) |
| CAC Security Assessment | CIIO; or important data; or ≥1,000,000 non-sensitive PI; or ≥10,000 sensitive PI (cumulative since 1 January) | Apply through the provincial CAC to the CAC; portal https://sjcj.cac.gov.cn; result valid 3 years, extendable by 3 years (apply within 60 working days before expiry) |
| Standard Contract (SCC) | 100,000 to <1,000,000 non-sensitive PI, or <10,000 sensitive PI | Execute the CAC template (effective before transfer), complete the PIPIA, file with the provincial CAC within 10 working days of the effective date |
| Certification | Same bands as the standard contract (2024 Provisions Art. 8) | Apply to a professional certification body under the 2025 Certification Measures (in force 1 January 2026); certificate valid 3 years |

Store the filed contract or assessment reference in a D1 table (non-PII metadata only):

```typescript
// migrations/0002_pipl_transfer.sql
export const TRANSFER_SCHEMA = `
CREATE TABLE IF NOT EXISTS pipl_transfer_basis (
  id            TEXT PRIMARY KEY DEFAULT (lower(hex(randomblob(16)))),
  basis_type    TEXT NOT NULL CHECK(basis_type IN ('cac_assessment','standard_contract','certification','exemption')),
  filed_at      TEXT,
  expires_at    TEXT,
  reference_num TEXT NOT NULL,
  destination_country TEXT NOT NULL,
  data_categories TEXT NOT NULL,
  created_at    TEXT NOT NULL DEFAULT (datetime('now'))
);
`;
```

## PIPL-Compliant Privacy Notice Structure

Every Workers-served application must surface a Chinese-language privacy notice before
collecting any personal information. Required elements:

- Per PIPL Art. 17: identity and contact of the personal information processor; purpose and
  method of processing; categories and retention period of personal information; methods for
  individuals to exercise their rights (access, copy, correct, delete, withdraw consent) and
  the complaint channel.
- Per PIPL Art. 39, where PI is provided overseas: the overseas recipient's name, contact
  details, processing purpose, method and PI categories, and how the individual exercises
  PIPL rights against the recipient; and separate consent.
- Per PIPL Art. 30, for sensitive PI: the necessity of processing the sensitive PI and its
  impact on the individual's rights and interests.

Serve the notice as a static asset from R2 with locale detection:

```typescript
// src/privacy-notice.ts
export async function servePrivacyNotice(request: Request, env: Env): Promise<Response> {
  const country = (request as any).cf?.country as string;
  const lang = country === 'CN' ? 'zh-CN' : 'en';
  const key = `privacy-notice/${lang}.html`;
  const obj = await env.ASSETS.get(key);
  if (!obj) return new Response('Privacy notice not found', { status: 404 });
  return new Response(obj.body, {
    headers: { 'Content-Type': 'text/html; charset=utf-8', 'Cache-Control': 'max-age=3600' },
  });
}
```

## Anti-patterns

- **Storing China-resident PI in D1 without checking Art. 40 or Art. 38** — D1 has no China
  jurisdiction option, so an export that lacks a valid Art. 38 gateway or Art. 5 exemption is
  an unlawful cross-border transfer.
- **Bundling SPI consent with general terms** — PIPL Art. 29 requires separate consent for
  processing sensitive PI (written where law or administrative regulation requires it);
  Art. 23 requires separate consent for providing PI to another processor; Art. 39 requires
  separate consent for cross-border transfers. Checkbox-in-ToS is non-compliant.
- **Assuming GDPR adequacy covers PIPL** — PIPL has distinct requirements; a GDPR-compliant
  setup does not automatically satisfy PIPL's CAC mechanism and localisation rules.

## Gotchas

- `cf.country` reflects Cloudflare's GeoIP database; users on VPNs may appear outside CN.
  Apply a conservative fallback: if SPI is involved and country is ambiguous, treat as CN for
  routing and classify the transfer carefully.
- The CAC security assessment is required at **≥1,000,000 non-sensitive PI or ≥10,000 sensitive
  PI** (or for CIIO / important data), not at 100,000. 100,000–<1,000,000 non-sensitive or
  <10,000 sensitive falls under the standard contract or certification; <100,000 non-sensitive
  is exempt only for non-CIIOs and only if no important data is involved (2024 Provisions
  Arts. 5, 7, 8). Counters are cumulative from 1 January of the current year.
- A PIPIA is mandatory before any cross-border transfer (PIPL Arts. 55(4), 56) and the report
  must be kept at least three years; it is required even when a 2024 Provisions exemption
  applies (Art. 10).
- PIPL Art. 66 permits fines up to RMB 50 million or 5% of prior-year turnover for serious
  violations, suspension or termination of business, and licence revocation; responsible
  individuals face RMB 100,000–1,000,000 fines and a period ban on directorships. Art. 42 lets
  the CAC list overseas organisations or individuals to whom providing PI is restricted or
  prohibited (no "app-store blocking" or "rectification list" rule exists).

## Verification

```bash
# Confirm no CN-country requests are hitting D1 write paths
wrangler tail --format=json | jq 'select(.cf.country == "CN") | .url'

# Verify transfer basis records are populated
wrangler d1 execute example project-db --command \
  "SELECT basis_type, filed_at, destination_country FROM pipl_transfer_basis;"

# Test CN routing locally with a simulated CF header
curl -H 'X-Simulated-CF-Country: CN' https://your-worker.workers.dev/api/test
```

## Related

- `philippines-dpa-2012-workers-d1-data-subject-rights.md`
- `turkey-kvkk-workers-d1-personal-data-processing.md`
- `saudi-arabia-pdpl-workers-d1-consent-management.md`

## Sources

- Personal Information Protection Law of the PRC (2021) — https://www.cac.gov.cn/2021-08/20/c_1631050028355286.htm
- Provisions on Promoting and Regulating Cross-Border Data Flows (22 March 2024) — https://www.cac.gov.cn/2024-03/22/c_1712776611775634.htm
- Measures for the Security Assessment of Cross-Border Data Transfers (2022) — https://www.cac.gov.cn/2022-07/07/c_1658811536396503.htm
- Measures for Standard Contracts for the Export of Personal Information (2023) — https://www.cac.gov.cn/2023-02/24/c_1678884830036813.htm
- Measures for Certification of Personal Information Export (CAC/SAMR Order No. 20, issued 14 October 2025, in force 1 January 2026) — https://www.gov.cn/zhengce/zhengceku/202510/content_7044914.htm
- CAC announcement of the Certification Measures — https://www.cac.gov.cn/2025-10/17/c_1762449728518762.htm
- Data Export Security Assessment Application Guide (3rd edition, 27 June 2025) — https://www.cac.gov.cn/2025-06/27/c_1752652339765002.htm
- Announcement changing the certification technical standards to GB/T 35273 and GB/T 46068 (25 December 2025) — https://www.cac.gov.cn/2025-12/25/c_1768389897326323.htm
- Regulations on Network Data Security Management (State Council Decree No. 790, effective 1 January 2025) — https://www.gov.cn/zhengce/content/202409/content_6977766.htm
- Cloudflare D1 data location documentation — https://developers.cloudflare.com/d1/configuration/data-location/
- Cloudflare Workers `cf.country` docs — https://developers.cloudflare.com/workers/runtime-apis/request/#incomingrequestcfproperties
