# EU AI Act Risk Classification and Provider Obligations Governance

## 1. Scope

This card governs the use of Regulation (EU) 2024/1689, the Artificial Intelligence Act, for organisations that place AI systems on the Union market, put them into service, or use them. The Act lays down harmonised rules on artificial intelligence and amends Regulations (EC) No 300/2008, (EU) No 167/2013, (EU) No 168/2013, (EU) 2018/858, (EU) 2018/1139 and (EU) 2019/2144 and Directives 2014/90/EU, (EU) 2016/797 and (EU) 2020/1828. The card covers the risk-based classification of AI systems, the obligations attached to each class, and the dates that govern when each obligation applies.

## 2. Normative references

- Regulation (EU) 2024/1689 of the European Parliament and of the Council of 13 June 2024, OJ L, 2024/1689, 12.7.2024, ELI http://data.europa.eu/eli/reg/2024/1689/oj.
- Article 113 of Regulation (EU) 2024/1689, which sets the application dates.
- Chapter III, Section 4 and Chapter V, on general-purpose AI models.
- Article 50, on transparency obligations.
- Annex I, on Union harmonisation legislation, and Annex III, on high-risk use cases.
- The Commission AI Act Service Desk implementation timeline, and the amending regulation recorded as Regulation (EU) 2026/1744 in the EUR-Lex document summary.

## 3. Terms and definitions

- **Prohibited practice**: An AI practice listed in Chapter II whose placing on the market, putting into service, or use is forbidden.
- **High-risk AI system**: A system classified as high-risk under Article 6, either because it is a safety component of, or itself is, a product covered by Annex I harmonisation legislation, or because it falls within an Annex III use case.
- **General-purpose AI (GPAI) model**: A model with significant generality used in a wide range of distinct tasks, subject to Chapter V obligations.
- **Provider**: The party that develops an AI system or GPAI model and places it on the market or puts it into service under its own name or trademark.
- **Deployer**: The party that uses an AI system under its own authority, except in the personal non-professional use cases the Act exempts.
- **FRIA**: Fundamental rights impact assessment, required for certain deployers of high-risk systems.

## 4. Risk-based classification

The Act classifies AI systems by the risk they carry, not by the technology used:

- **Unacceptable risk**: practices that are prohibited outright, including certain manipulative and exploitative techniques, social scoring of natural persons, untargeted scraping of facial images to expand facial recognition databases, and emotion inference in the workplace and education settings, subject to the exceptions the Act itself states, such as medical or safety reasons.
- **High risk**: systems covered by Article 6, which carry mandatory requirements on risk management, data quality, logging, documentation, transparency to deployers, human oversight, accuracy, robustness, and cybersecurity, plus conformity assessment and registration.
- **Limited or minimal risk**: the remaining systems, which carry transparency obligations under Article 50 where a person interacts with them.

A narrow procedural task, such as converting unstructured data into structured data or detecting duplicates, may not materially influence the outcome and therefore may not be high risk even inside an Annex III area.

## 5. Provider obligations for high-risk systems

Before placing a high-risk AI system on the Union market or putting it into service, the provider shall:

1. Establish a risk management system covering the whole life cycle.
2. Apply data governance and ensure the datasets used for training, validation, and testing are sufficiently representative, free of errors, and complete to the best of the state of the art.
3. Draw up technical documentation and keep automatic logging in place.
4. Provide the information and instructions for use to deployers, including the intended purpose and the level of accuracy, robustness, and cybersecurity.
5. Design measures for human oversight that a natural person can effectively exercise.
6. Ensure an appropriate level of accuracy, robustness, and cybersecurity.
7. Run a conformity assessment, repeated whenever the system or its purpose is substantially modified.
8. Register the system in the public EU database and affix the CE marking.
9. Report serious incidents, take corrective action on identified risks, and cooperate with market surveillance authorities.

Deployers shall monitor the operation of the system, act on identified risks and serious incidents, and assign human oversight to a named person in the organisation.

## 6. Application timeline

| Date | What applies |
|---|---|
| 1 August 2024 | Entry into force |
| 2 February 2025 | Chapters I and II: definitions, AI literacy, and the prohibitions apply |
| 2 August 2025 | Chapter III Section 4, Chapters V, VII and XII, and Article 78: GPAI model obligations, governance, penalties |
| 2 August 2026 | The Regulation applies generally, including the Article 50 transparency obligations; enforcement starts |
| 2 December 2026 | Prohibitions concerning non-consensual intimate material and child sexual abuse material apply |
| 2 December 2027 | High-risk systems classified under Article 6(2) and Annex III |
| 2 August 2027 | Providers of GPAI models placed on the market before 2 August 2025, and the delegated acts supplementing Article 6(1) |
| 2 August 2028 | High-risk systems embedded in products covered by Annex I |
| 2 December 2026 | Providers of systems generating synthetic audio, image, video, or text content placed on the market before 2 August 2026, for Article 50(2) |
| 2 August 2030 | Providers and deployers of high-risk AI systems intended for use by public authorities |

Systems placed on the market before 2 August 2026 are brought into scope only if their design changes significantly. Providers and deployers of high-risk systems are encouraged to comply voluntarily during the transitional period.

## 7. Governance workflow and controls

1. Inventory every AI system in use and in development, with its intended purpose and its provider or deployer role.
2. Classify each system against Chapter II, Article 6, and Annex III, and record the classification with its rationale.
3. For GPAI models, determine whether the model is placed on the market after 2 August 2025 and whether it exceeds the capability threshold that triggers the additional risk management and cybersecurity obligations.
4. Where the system is high risk, run the conformity assessment and register it in the EU database before placing it on the market.
5. Track the AI literacy obligation, which applied from 2 February 2025, and keep the training records.
6. Maintain the incident reporting and corrective action process, with the reporting path agreed with the market surveillance authority.
7. Record the transitional dates that apply to the specific system, so the work is sequenced against 2 December 2027 and 2 August 2028 rather than a single date.

## 8. Validation and evidence

- The AI system inventory with the classification and rationale per system.
- The risk management system documentation and the data governance record.
- The technical documentation, the logging configuration, and the instructions for use.
- The conformity assessment record and the EU database registration identifier.
- The human oversight design, and the named responsible person for each deployer.
- The incident reporting records and the corrective action log.
- The AI literacy training records for the staff in scope.

## 9. Failure correction

Common defects are a classification never recorded, an Annex III use case treated as minimal risk because the technology is generic, a conformity assessment performed once and never repeated after a purpose change, and a transitional date applied from memory rather than from the article that governs it. Corrective actions are to re-classify the inventory against Article 6 and Annex III, repeat the conformity assessment on substantial modification, and build the date table per system from Article 113 and the amending regulation.

## 10. Source status

The Regulation entered into force on 1 August 2024 and applies generally from 2 August 2026. The high-risk application dates were extended by the AI Omnibus simplification: Annex III use cases now apply from 2 December 2027, and systems embedded in Annex I products from 2 August 2028. The EUR-Lex document summary records the amending regulation as Regulation (EU) 2026/1744, which also added the prohibited practices concerning non-consensual intimate material and child sexual abuse material, clarified the interplay with EU product safety rules, simplified obligations for small and medium-sized enterprises, revised the AI literacy obligation, and strengthened the supervisory and enforcement powers of the AI Office. This card tracks the consolidated version current at 27 July 2026.

This card is reviewed every 90 days. The next scheduled review is 2027-03-01.
