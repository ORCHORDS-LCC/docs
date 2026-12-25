# pipl-china-cross-border-transfers

**Issue:** A SaaS or marketplace that stores or processes personal information of individuals in mainland China, and then moves that data to servers, support staff, analytics, or parent-company systems outside China, is executing a cross-border transfer under PIPL Article 38 and must route it through one of three mechanisms: a CAC security assessment, a filed standard contract, or Personal Information Protection certification. The regime shifted materially in 2024-2026 — the March 2024 "Provisions on Promoting and Regulating Cross-Border Data Flows" relaxed several thresholds and created exemptions, the third edition of the security-assessment application guide was published on 27 June 2025, the validity and extension rule for assessment results is in Article 9 of the 2024 Provisions, and the certification Measures were issued on 14 October 2025 and took effect on 1 January 2026. Teams that sized their obligations under 2022-era thresholds are frequently either over-complying (unnecessary assessments) or missing mandatory PIPIA documentation.

**Date:** 2026-08-15
**Repo:** example-org/example-repo
**Author:** ORCHORDS
**Status:** published

## Status correction

Earlier revisions of this card stated a small-volume exemption for "fewer than 10,000 individuals",
allowed SCCs for "sensitive personal information of up to 10,000 individuals", said the third
edition of the assessment guide "took effect June 27, 2025" and added the extension mechanism,
and described the certification route as creating "two certification types — a domestic
certification and one specifically for cross-border transfer". Corrected on 2026-12-25 against
the CAC texts: the small-volume exemption is for fewer than **100,000** non-sensitive personal
information (PI) of individuals, cumulative from 1 January, for non-CIIOs and excluding
important data (2024 Provisions Art. 5(4)); SCCs and certification cover 100,000 to fewer than
1,000,000 non-sensitive PI or **fewer than 10,000** sensitive PI (Art. 8); the 27 June 2025
third-edition guide is an application guide, while the three-year validity and extension right
is Art. 9 of the 2024 Provisions (extension application within 60 working days before expiry,
extendable by three years); the Certification Measures (CAC/SAMR Order No. 20) were issued on
14 October 2025, took effect on 1 January 2026, and provide a single certification route
administered by professional certification bodies, with three-year certificates and the same
threshold band as the standard contract (Arts. 5-8). The contract-necessity examples were
aligned with the official list in Art. 5(1), which does not include "account recovery", and the
statement that CAC enforcement penalises undocumented exports more heavily than late filings
was withdrawn as unsupported.

## The three transfer mechanisms and when each applies

1. **CAC security assessment (the strictest route).** Mandatory where an operator is a Critical
   Information Infrastructure Operator (CIIO) exporting PI or important data, or where a
   non-CIIO exports important data, **1,000,000 or more** non-sensitive PI, or **10,000 or more**
   sensitive PI, cumulative from 1 January of the current year (2024 Provisions Art. 7). The
   application goes through the provincial CAC to the CAC; the national portal is
   <https://sjcj.cac.gov.cn>. An assessment result is valid for **three years** from issue and
   may be extended by three years on application within 60 working days before expiry (2024
   Provisions Art. 9; the third edition of the application guide, published 27 June 2025,
   details the procedure).
2. **Standard Contract (SCC) filing.** For non-CIIOs exporting **100,000 to fewer than
   1,000,000** non-sensitive PI, or **fewer than 10,000** sensitive PI (2024 Provisions Art. 8),
   the exporter signs the CAC standard contract (which must be effective before the transfer)
   and files the contract plus a PIPIA with the provincial CAC **within 10 working days** of
   the contract taking effect (SCC Measures Arts. 6-7).
3. **PIP certification.** The Certification Measures (CAC/SAMR Order No. 20, issued 14 October
   2025, in force 1 January 2026) apply to the same threshold band as the standard contract
   and are administered by professional certification bodies; certificates are valid for three
   years. In December 2025 the CAC and SAMR changed the certification technical basis to
   GB/T 35273 and GB/T 46068. Certification is not limited to intra-group transfers, though it
   suits groups with continuous multi-entity flows that do not fit one contract per recipient.

## Exemptions and thresholds introduced by the 2024 reforms

1. **Contract-necessity exemption.** Transfers genuinely necessary to perform a contract with
   the individual — the official examples are cross-border shopping, cross-border express
   delivery, cross-border remittance, cross-border payment, cross-border account opening,
   flight and hotel booking, visa processing and examination services — are exempt from all
   three mechanisms, though notice, separate consent where required and the PIPIA still apply
   (2024 Provisions Arts. 5(1), 10).
2. **Small-volume exemption.** Transfers of non-sensitive PI concerning **fewer than 100,000**
   individuals, cumulative from 1 January of the current year, by a non-CIIO, are exempt from
   the mechanisms (2024 Provisions Art. 5(4)). Important data is excluded from every exemption
   in Art. 5.
3. **HR management exemption.** Transfers of employee PI necessary for cross-border human
   resources management under lawfully adopted labour rules and a lawfully concluded
   collective contract (Art. 5(2)).
4. **Emergency exemption.** Transfers necessary under emergency circumstances to protect a
   natural person's life, health or property (Art. 5(3)).
5. **Sensitive-data note.** The small-volume exemption in Art. 5(4) covers non-sensitive PI
   only. Sensitive PI below 10,000 individuals falls under the standard contract or
   certification; 10,000 or more falls under assessment, unless one of the Art. 5(1)-(3)
   exemptions applies and the data is not important data.
6. **The Network Data Security Regulation (State Council Decree No. 790, effective 1 January
   2025)** layers additional obligations on network data handlers on top of PIPL, DSL and CSL
   and reiterates the transfer-mechanism duties — treat it as the umbrella regulation when
   inventorying China obligations.

## The PIPIA requirement and engineering workflow

1. **PIPIA is unconditional for cross-border transfers.** Regardless of which mechanism (or
   exemption) applies, a Personal Information Protection Impact Assessment must be completed
   before transferring — covering the purpose and necessity of the processing, impact on
   individual rights and security risk, and whether protective measures are lawful, effective
   and proportionate (PIPL Art. 56) — and the report and processing record must be retained
   for at least three years (PIPL Arts. 55(4), 56; 2024 Provisions Art. 10).
2. **Separate consent for sensitive PI, third-party sharing and exports.** PIPL Art. 29
   requires separate consent for processing sensitive PI (written where law or administrative
   regulation requires it); Art. 23 requires separate consent for providing PI to another
   processor; Art. 39 requires separate consent and notice of the overseas recipient's name,
   contact details, processing purpose, method and PI categories, plus the method for
   exercising rights against the recipient. None of these can be replaced by bundling.
3. **Data inventory and region routing.** Build a registry of China-resident PI (fields,
   sensitivity classification, volumes, storage region, downstream recipients); route China
   data to a China region by default where Art. 40 applies, and treat any egress (analytics
   pipelines, support tooling, CRM sync, LLM APIs) as a gated transfer requiring a mechanism
   check in code review.
4. **Egress controls as enforcement.** Enforce the registry technically: China-region buckets
   with deny-by-default cross-region replication, egress proxies for support and analytics
   access, and DLP rules on the China tenant. Undocumented exports expose the controller to
   PIPL Art. 66 penalties.
5. **Annual threshold recount.** The 10,000/100,000/1,000,000 counters accumulate from
   1 January and reset each calendar year — a transfer programme that was exempt in year one
   can cross into SCC or assessment territory in year two as user counts grow, so recount
   quarterly and calendar the mechanism upgrade before it becomes a violation.

## Gotchas

1. **Important data has no exhaustive list.** Sectoral regulators publish important-data
   catalogs; a transfer you classified as ordinary PI can be reclassified by a catalog update,
   instantly making security assessment mandatory and removing any Art. 5 exemption.
2. **Support access can be a transfer.** A support engineer outside China querying a China
   database may be treated as a cross-border provision of PI even though no data "moves"
   architecturally — include remote access in the transfer inventory.
3. **SCC filing is not approval-free forever.** Provincial CAC can question or require
   corrections post-filing; changes to the processing require a new PIPIA and a supplemental or
   new contract with re-filing (SCC Measures Art. 8).
4. **PIPL applies to offshore processors.** Analysing or profiling individuals located in
   China from abroad is within PIPL's extraterritorial reach (Art. 3), so "we store nothing in
   China" does not end the analysis.
5. **Penalties are entity-and-person.** Serious violations of PIPL carry fines up to RMB 50
   million or 5% of prior-year turnover, suspension or termination of business, and possible
   licence revocation; directly responsible individuals face RMB 100,000-1,000,000 fines and a
   period ban on serving as directors, supervisors, senior managers or DPO (Art. 66).

## Related

1. **`cross-border-data-transfer-mechanisms.md`.** Comparative view of EU SCCs, adequacy, and other regimes.
2. **`data-localization-requirements.md`.** China storage-localization duties for CIIOs and important data.
3. **`gdpr-dpa-standard-contractual-clauses.md`.** The EU analogue for contract-based transfers, useful when the same pipeline serves both regions.

## Sources

- Personal Information Protection Law of the PRC (2021) — https://www.cac.gov.cn/2021-08/20/c_1631050028355286.htm
- Provisions on Promoting and Regulating Cross-Border Data Flows (22 March 2024) — https://www.cac.gov.cn/2024-03/22/c_1712776611775634.htm
- Measures for the Security Assessment of Cross-Border Data Transfers (2022) — https://www.cac.gov.cn/2022-07/07/c_1658811536396503.htm
- Measures for Standard Contracts for the Export of Personal Information (2023) — https://www.cac.gov.cn/2023-02/24/c_1678884830036813.htm
- Measures for Certification of Personal Information Export (CAC/SAMR Order No. 20) — https://www.gov.cn/zhengce/zhengceku/202510/content_7044914.htm
- Data Export Security Assessment Application Guide (3rd edition, 27 June 2025) — https://www.cac.gov.cn/2025-06/27/c_1752652339765002.htm
- Announcement changing the certification technical standards (25 December 2025) — https://www.cac.gov.cn/2025-12/25/c_1768389897326323.htm
- Regulations on Network Data Security Management (State Council Decree No. 790) — https://www.gov.cn/zhengce/content/202409/content_6977766.htm
