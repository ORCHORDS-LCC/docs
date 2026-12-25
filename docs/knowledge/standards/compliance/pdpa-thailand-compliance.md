# pdpa-thailand-compliance

**Issue:** Thailand Personal Data Protection Act B.E. 2562 (2019) full enforcement compliance
**Date:** 2026-08-11
**Status:** documented

## Status correction

Earlier revisions of this card stated that there is no mandatory DPO under the PDPA, that all
rights requests must be answered within 30 days, that PDPC guidance can override general PDPA
requirements, and that GDPR SCCs cannot be relied on directly. Corrected on 2026-12-25 against
the Personal Data Protection Act B.E. 2562 and PDPC notifications:

- **DPO (s.41):** a data protection officer is mandatory for a public authority; a controller
  or processor whose core activity involves regular large-scale monitoring of personal data or
  a large amount of personal data under Committee rules (Notification B.E. 2566, effective
  13 December 2023, including 100,000+ data subjects), and a controller or processor whose
  core activity is processing sensitive data under s.26.
- **Lawful bases (s.24):** include historical archives, public-interest research or statistics
  with appropriate safeguards (s.24(1)), vital interests, contract, public interest or official
  authority, legitimate interests, and legal obligation; consent under s.19 is the default
  where no other basis applies. Sensitive data (s.26) includes racial or ethnic origin,
  political opinions, cult/religious/philosophical beliefs, sexual behavior, criminal records,
  health, disability, trade union information, genetic data, biometric data and the
  Committee's catch-all; it requires explicit consent unless a s.26 exception applies.
- **Cross-border transfers (ss.28–29):** permitted where the destination ensures adequate
  protection under Committee rules, or under a s.28 exception (legal compliance; consent after
  notice of inadequate standards; contract; contract for subject benefit; vital interests;
  substantial public interest). No adequacy whitelist had been published as of 2026. s.29
  provides BCRs reviewed and certified by the Office (regulation published 17 February 2026)
  or appropriate safeguards under Committee rules enabling enforceable rights and effective
  remedies — SCCs may follow the ASEAN Model Contractual Clauses or EU GDPR SCCs with the
  required clauses, along with certification and binding governmental instruments. The 2023
  cross-border Notifications took effect on 24 March 2024.
- **Breach notification (s.37(4)):** notify the PDPC Office without delay and, where feasible,
  within 72 hours unless the breach is unlikely to risk data subjects' rights and freedoms;
  notify data subjects without delay where the breach is likely to result in a high risk. The
  2022 PDPC Notification (effective 15 December 2022) sets a risk-based test, no mandated
  form, and a 15-day delayed-notification rule with reasons; since 16 January 2025 the Office
  accepts notification by email to `saraban@pdpc.or.th` with the subject
  `[Personal Data Breach Notification] ...`.
- **Data subject rights:** access has a 30-day response period (s.30 ¶4), extendable by the
  Committee; other rights follow the PDPA and Committee rules, not a blanket 30-day period.
- **Penalties:** administrative fines up to THB 1M (ss.82, 85, 88), THB 3M (ss.83, 86) and
  THB 5M (ss.84, 87); criminal penalties under s.79 up to 6 months and/or THB 500k, or up to
  1 year and/or THB 1M for aggravated offences (s.80 up to 6 months/THB 500k); civil liability
  for actual damages (s.77) plus punitive damages up to twice the actual damages (s.78).
- **Sectoral law (s.3):** a sectoral law governs its own subject matter and the PDPA applies
  additionally in specified matters; PDPC guidance does not override the Act.

## Symptom / Context
Thailand PDPA (fully effective June 2022) applies to any entity processing personal data of individuals in Thailand, regardless of entity location, and extraterritorially where goods or services are offered to, or behaviour is monitored in, Thailand (s.5). Regulator: PDPC (Personal Data Protection Committee).

## Pattern / Solution
Lawful bases (s.24): Consent (s.19 default), Contract or pre-contract, Vital interests, Legal obligation, Public interest or official authority, Legitimate interest, Historical archives / public-interest research / statistics with safeguards.
Sensitive data (s.26, explicit consent unless a s.26 exception applies): racial or ethnic origin, political opinions, cult/religious/philosophical beliefs, sexual behavior, criminal records, health, disability, trade union information, genetic data, biometric data, and the Committee's catch-all.

Implementation checklist:
- Privacy notice in Thai (or English with Thai summary for local users)
- Consent: freely given, specific, informed, unambiguous — pre-ticked boxes invalid; consent may be withdrawn at any time and as easily as given (s.19 ¶5), effective immediately
- Separate consent for each purpose where consent is the basis; a lawful basis under s.24 removes the need for consent
- Written Data Processing Agreement with every processor
- DPO required under s.41 cases (public authority; large-scale monitoring or large amount per Notification B.E. 2566; core activity s.26 sensitive data); otherwise recommended for large-scale processing
- Cross-border transfers: adequate protection under Committee rules, s.28 exception, or s.29 certified BCRs / appropriate safeguards (SCCs incl. ASEAN MCC or EU GDPR SCCs with required clauses, certification, binding governmental instruments); no adequacy whitelist as of 2026
- Breach notification: notify PDPC Office without delay and where feasible within 72 hours where the breach risks data subjects' rights and freedoms; notify data subjects without delay when high risk; email `saraban@pdpc.or.th` since 16 January 2025
- Data subject rights: access, rectification, deletion/destruction/anonymisation, restriction of use, portability, objection — access response within 30 days (s.30 ¶4, extendable); other rights per the Act and Committee rules

Penalties: Administrative up to 5M THB (tiers of 1M, 3M and 5M under ss.82–88). Criminal: up to 6 months and/or THB 500k under s.79, or up to 1 year and/or 1M THB for aggravated offences. Civil: actual damages (s.77) plus punitive up to 2x (s.78).

## Gotchas
- Non-essential analytics and marketing cookies need a lawful basis under s.24; where consent is the basis, opt-in is required
- Under s.3 a sectoral law governs its own subject matter and the PDPA applies additionally in specified matters; PDPC guidance does not override the Act
- No adequacy whitelist had been published as of 2026; s.29 appropriate safeguards include SCCs modelled on the ASEAN MCC or EU GDPR SCCs with the required clauses — do not assume either is self-executing without the Committee rules' conditions
- Thai companies outsourcing overseas processing must still take responsibility as data controller
- PDPA exemptions (s.4) cover household/personal matters, state security/public safety, mass media/arts/literature, Parliament, courts and credit bureaus; check whether the processing falls within an exemption

## Sources
- Personal Data Protection Act B.E. 2562 (2019), English text (MDES): https://www.mdes.go.th/uploads/tinymce/source/%E0%B8%AA%E0%B8%84%E0%B8%AA/Personal%20Data%20Protection%20Act%202019.pdf
- MDES law page: https://www.mdes.go.th/law/detail/3577-Personal-Data-Protection-Act-B-E--2562--2019-
- Royal Gazette (Thai): https://www.ratchakitcha.soc.go.th/DATA/PDF/2562/A/069/T_0052.PDF
- PDPC — laws and regulations: https://www.pdpc.or.th/en/laws-regulations/
- PDPC — notifications: https://www.pdpc.or.th/en/category/notifications-of-the-pdpc/
- Tilleke & Gibbins — PDPC notification on data breaches: https://www.tilleke.com/insights/thailand-pdpc-notification-on-data-breaches/
- Rajah & Tann — BCR certification rules under Thailand's PDPA: https://www.rajahtannasia.com/viewpoints/regulatory-alert-new-rules-on-the-examination-and-certification-of-binding-corporate-rules-for-multinational-corporate-groups-under-thailands-personal-data-protection-act/

## Related
- `gdpr-consent-management.md`
- `cross-border-data-transfer-mechanisms.md`
