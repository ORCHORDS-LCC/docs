# EU NIS2 Implementing Regulation 2024/2690 Governance

## 1. Scope

This card governs Commission Implementing Regulation (EU) 2024/2690, the first implementing act under the NIS2 Directive (Directive (EU) 2022/2555). The Regulation lays down the technical and methodological requirements of the cybersecurity risk-management measures referred to in Article 21(2) of the NIS2 Directive, and further specifies the cases in which an incident is considered significant for the purposes of Article 23(3) of that Directive.

It applies to the "relevant entities" named in Article 1: DNS service providers, TLD name registries, cloud computing service providers, data centre service providers, content delivery network providers, managed service providers, managed security service providers, providers of online market places, providers of online search engines, providers of social networking services platforms, and trust service providers. It does not restate the wider NIS2 obligations for other essential and important entities.

## 2. Normative references

- Commission Implementing Regulation (EU) 2024/2690 of 17 October 2024, OJ L, 2024/2690, 18.10.2024, ELI http://data.europa.eu/eli/reg_impl/2024/2690/oj (text read 1 December 2026 at https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:32024R2690).
- Directive (EU) 2022/2555 (NIS2 Directive), OJ L 333, 27.12.2022, p. 80, ELI http://data.europa.eu/eli/dir/2022/2555/oj, in particular Articles 21(2), 21(5), first subparagraph, and 23(3) and 23(11), second subparagraph.
- Regulation (EU) 2019/881 (Cybersecurity Act), ELI http://data.europa.eu/eli/reg/2019/881/oj, referred to in recital 17 for European cybersecurity certificates and EU statements of conformity.
- Commission Implementing Regulation (EU) 2018/151, repealed by Article 15 of the Regulation.
- Standards named in recital 3 as the basis of the Annex: ISO/IEC 27001, ISO/IEC 27002, ETSI EN 319 401, and CEN/TS 18026:2024.
- Commission summary page: https://digital-strategy.ec.europa.eu/en/library/nis2-commission-implementing-regulation-critical-entities-and-networks

## 3. Terms and definitions

- **Relevant entity**: The eleven categories of entity listed in Article 1 of the Regulation.
- **Significant incident**: An incident meeting one or more of the criteria in Article 3(1) of the Regulation, which is the significance test applied under Article 23(3) of the NIS2 Directive.
- **Recurring incident**: Incidents that individually are not significant but collectively meet Article 4 of the Regulation.
- **Management bodies**: The body that formally approves the policy on the security of network and information systems, as required by point 1.1.1(k) of the Annex.
- **User**: Any legal or natural person with access to the entity's network and information systems, as stated in recital 10.

## 4. Source status

The Regulation is in force. It was published in the Official Journal on 18 October 2024 and, under Article 16, enters into force on the twentieth day following publication, which gives 7 November 2024. The text read for this card is the version published in OJ L, 2024/2690, 18.10.2024. The Regulation repealed Commission Implementing Regulation (EU) 2018/151, which had applied the older NIS1 significance criteria to digital service providers.

## 5. Subject matter and proportionality

Article 1 sets the subject matter. Article 2(1) places the technical and methodological requirements of the Article 21(2), points (a) to (j), measures in the Annex to the Regulation. Article 2(2) requires the relevant entities to ensure a level of security appropriate to the risks, taking due account of their exposure to risk, their size, the likelihood of incidents and their severity including societal and economic impact. Where the Annex says a requirement applies "where appropriate", "where applicable" or "to the extent feasible", and the entity judges it inapplicable or infeasible, Article 2(2) requires the entity to document its reasoning in a comprehensible manner.

## 6. Annex structure

The Annex carries thirteen numbered sections, each mapped to a point of Article 21(2) of the Directive:

1. Policy on the security of network and information systems, point (a).
2. Risk management policy, point (a), with the risk management framework, compliance monitoring and independent review.
3. Incident handling, point (b), covering the incident handling policy, monitoring and logging, event reporting, event assessment and classification, incident response and post-incident reviews.
4. Business continuity and crisis management, point (c).
5. Supply chain security, point (d), including the policy and the registry of suppliers and service providers.
6. Security in network and information systems acquisition, development and maintenance, point (e).
7. Policies and procedures to assess the effectiveness of cybersecurity risk-management measures, point (f).
8. Basic cyber hygiene practices and security training, point (g).
9. Cryptography, point (h).
10. Human resources security, point (i).
11. Access control, points (i) and (j).
12. Asset management, point (i).
13. Environmental and physical security, point (j).

## 7. Significant incident criteria

Article 3(1) applies the criteria horizontally. An incident is significant where one or more of the following is met: direct financial loss exceeding EUR 500 000 or 5 per cent of total annual turnover in the preceding financial year, whichever is lower; exfiltration of trade secrets as set out in Article 2, point (1), of Directive (EU) 2016/943; death of a natural person; considerable damage to a natural person's health; a successful, suspectedly malicious and unauthorised access to network and information systems capable of causing severe operational disruption; the recurring-incident test in Article 4; or the entity-type tests in Articles 5 to 14.

Article 3(2) provides that scheduled interruptions of service and planned consequences of scheduled maintenance are not significant incidents.

Article 4 treats incidents as collectively significant where they have occurred at least twice within six months, have the same apparent root cause, and collectively meet Article 3(1)(a).

Articles 5 to 14 set entity-type criteria. For example, Article 7 for cloud computing service providers requires complete unavailability of a cloud computing service for more than 30 minutes, or limited availability for more than 5 per cent of the service's users in the Union, or more than 1 million users, whichever is smaller, for more than one hour, or compromise of the integrity, confidentiality or authenticity of data. Article 14 sets the trust service provider criteria, which count users and relying parties, and require a trust service to be completely unavailable for more than 20 minutes.

Article 3(3) requires the entity to count both contracted customers and the natural and legal persons associated with business customers when calculating the number of impacted users for Articles 7 and 9 to 14.

## 8. Governance workflow and controls

1. Determine which of the eleven entity categories the organisation falls into, and record the reasoning.
2. Map each Annex section to the entity's own control set, and record the gaps.
3. Document the reasoning wherever a requirement is judged inapplicable or infeasible, as Article 2(2) requires.
4. Maintain the Article 4 recurring-incident register, counting incidents by apparent root cause over a rolling six months.
5. Maintain the user-impact counting method required by Article 3(3), including associated persons of business customers.
6. Test the significant-incident criteria against the entity-type tests that apply, and keep the assessment record.

## 9. Validation and evidence

- The scoping record naming the entity category and the Annex sections that apply.
- The control mapping per Annex section, with the evidence for each requirement.
- The documented proportionality reasoning for every requirement judged inapplicable or infeasible.
- The risk assessment, risk treatment plan and compliance monitoring records under Annex points 2.1 and 2.2.
- The independent review results under Annex point 2.3, including the segregation-of-duties argument where the entity is too small to segregate.
- The logging, event classification and incident response records under Annex point 3.
- The business impact analysis, backup and recovery test records under Annex point 4.
- The recurring-incident register and the significant-incident assessment records.

## 10. Failure correction

Recurring defects are a significant-incident decision taken from the Directive's general test alone and not from the entity-type criteria, a recurring-incident count maintained without the root-cause link, a user-impact count that omits associated persons of business customers, a scheduled-maintenance outage reported as significant, and an inapplicable requirement dropped without the documented reasoning. Corrective actions are to re-run the assessment against the applicable entity-type article, rebuild the recurring-incident register, apply the Article 3(3) counting rule, and record the reasoning for each waived requirement.

This card is reviewed every 90 days. The next scheduled review is 2027-03-01.
