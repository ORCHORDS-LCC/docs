# Singapore PDPA Notifiable-Breach Assessment Clock

**Issue:** A breach-response team can lose notification time while debating impact without recording when credible grounds to believe a breach occurred or when assessment began.

**Date:** 2026-08-18
**Author:** ORCHORDS
**Status:** draft

## Status correction

Earlier revisions kept the clock at the level of generic controls and said legal thresholds and required contents "must be checked against current PDPC rules". Corrected on 2026-12-25 against Part 6A of the Personal Data Protection Act 2012 (ss.26A–26E), the Personal Data Protection (Notification of Data Breaches) Regulations 2021 (S 64/2021), and the PDPC Guide on Managing and Notifying Data Breaches (revised 15 March 2021):

- **Notifiable breach (s.26B):** a breach that results in, or is likely to result in, significant harm to an affected individual, or that is, or is likely to be, of a significant scale. Significant scale means 500 or more affected individuals (DBN Regulation 4); significant harm is deemed for prescribed personal data and circumstances (DBN Regulation 3 and Schedule).
- **Assessment (s.26C(2)):** on reason to believe a breach has occurred, the organisation must assess in a reasonable and expeditious manner whether it is notifiable. The 30-calendar-day period in the PDPC Guide is guidance for completing the assessment and explaining overruns, not a statutory deadline; unreasonable delay is a breach.
- **Commission notice (s.26D(1)):** as soon as practicable and in any event within 3 calendar days after the day the assessment concludes; late notice must explain the reasons (PDPC Guide).
- **Individual notice (s.26D(2)):** on or after notifying the Commission, in a reasonable manner, but only for breaches notifiable because of significant harm (s.26B(1)(a)); subject to the exceptions in s.26D(5)–(7) (remedial action or pre-existing technological measure, law-enforcement or Commission direction, Commission waiver).
- **Data intermediaries:** a data intermediary notifies the organisation without undue delay (s.26C(3)(a)); a data intermediary of a public agency notifies the public agency without undue delay (s.26E). It does not itself assess notifiability or notify individuals (s.4(2)).

## Controls

- Confirm PDPA applicability and current PDPC guidance with Singapore counsel.
- Open a documented assessment immediately when credible grounds to believe a breach occurred arrive — that is the s.26C(2) trigger — and record the trigger time.
- Test notifiability against s.26B (significant harm, including the DBN Regulation 3 prescribed data; significant scale of 500 or more under DBN Regulation 4) and record the reasoning, not just the conclusion.
- Treat the 30-calendar-day guideline as an assessment target: if the assessment is incomplete by then, record the explanation the PDPC Guide expects and keep the assessment moving.
- From the assessment decision, run the s.26D(1) 3-calendar-day Commission clock (the day after the decision is day one) and send s.26D(2) individual notices on or after the Commission notice, unless a s.26D(5)–(7) exception applies.
- Preserve discovery, assessment start, assessment decision, containment, Commission notification, and individual-notice timestamps.

## Verification

- Tabletop ambiguous discovery, delayed vendor notice, encrypted data, and evolving affected counts.
- Recompute the notifiable-breach decision (s.26B; DBN Regulations 3–4) and the 3-calendar-day deadline from retained evidence.
- Verify processor-to-organisation escalation meets the "without undue delay" standard in s.26C(3)(a) (and s.26E for public agencies) and the contract timing.
- Confirm any individual-notice exception claimed under s.26D(5)–(7) is documented.

## Gotchas

- Containment completion does not stop the assessment or notification clock; only the s.26D(5) exception for remedial action that renders significant harm unlikely can remove the individual-notice duty, and it must be documented against the prescribed requirements.
- The 30-calendar-day assessment period is PDPC guidance, not the statutory rule; s.26C(2) requires reasonable and expeditious assessment, and the s.26D(1) 3-calendar-day deadline runs from the day of the assessment decision, not from discovery.
- s.26D(2) individual notice is required only for breaches notifiable under s.26B(1)(a) (significant harm or likely significant harm); a breach that is notifiable only because of significant scale under s.26B(1)(b) requires Commission notice alone.
- A data intermediary's duty is to notify the organisation or public agency without undue delay; it is not required to assess notifiability or notify individuals (s.4(2)).

## Official sources

- https://www.pdpc.gov.sg/help-and-resources/2021/01/guide-on-managing-and-notifying-data-breaches-under-the-pdpa
- https://sso.agc.gov.sg/Act/PDPA2012
- https://sso.agc.gov.sg/SL/PDPA2012-S64-2021
