# lgpd-brazil-compliance

**Issue:** Brazil Lei Geral de Protecao de Dados (Law 13.709/2018) compliance requirements
**Date:** 2026-08-11
**Status:** documented

## Status correction

Earlier revisions of this card said the Encarregado is mandatory regardless of company size,
described the breach notification as a "reasonable timeframe (target 72 hours)", said Brazil has
no formal adequacy list, said RIPD is "required for high-risk processing", and advised modelling
international-transfer clauses on GDPR SCCs. Corrected on 2026-12-24 against Lei 13.709/2018
(LGPD) and ANPD resolutions: the breach period is **three business days** (Resolução CD/ANPD
nº 15/2024, Arts. 4, 6 and 9); micro and small processing agents are not required to appoint an
Encarregado but must provide a communication channel (Resolução CD/ANPD nº 2/2022, Art. 11;
Resolução CD/ANPD nº 18/2024, Art. 3(3)); ANPD regulates international transfers under
Resolução CD/ANPD nº 19/2024 and has recognised the European Union as providing an adequate level
of protection (Resolução CD/ANPD nº 32, 26 January 2026); ANPD **may require** a RIPD (LGPD
Art. 38) rather than its being automatically required for all high-risk processing.

## Symptom / Context
LGPD applies to any organization processing personal data of individuals in Brazil (Art. 3),
regardless of the organization's location. Enforced by ANPD (Autoridade Nacional de Protecao de
Dados).

## Pattern / Solution
Lawful bases under LGPD Art. 7 (ten bases):
- Consent (I); compliance with a legal or regulatory obligation (II); processing by the public
  administration in execution of public policies (III); studies by research bodies with
  anonymisation where possible (IV); performance of a contract or pre-contractual steps (V);
  exercise of rights in judicial, administrative or arbitral proceedings (VI); protection of life
  or physical safety (VII); health protection in procedures by health professionals, health
  services or health authorities (VIII); legitimate interests of the controller or a third party
  (IX); credit protection (X).

Processing of **sensitive data** (Art. 5(II): racial or ethnic origin, religious conviction,
political opinion, membership of a trade union or of a religious, philosophical or political
organisation, health or sexual life data, and genetic or biometric data linked to a natural person)
requires one of the Art. 11 bases: specific and highlighted consent, or one of the
Art. 11(II) exceptions (legal/regulatory obligation; public administration; research; rights in
contract/proceedings; life; health; fraud prevention and security in identification/authentication).
A separate list is needed because the Art. 7 bases do not all apply to sensitive data.

Key compliance steps:
- Map all personal data flows involving Brazilian residents
- Identify lawful basis for each processing activity (document in ROPA equivalent — LGPD Art. 37)
- Appoint Encarregado (DPO equivalent): the controller must appoint one and publish the identity and
  contact details, preferably on its website (Art. 41(1)). Small processing agents may be dispensed
  under Resolução CD/ANPD nº 2/2022 (Art. 11), in which case they must provide a channel for data
  subject communications; the Encarregado may be a natural or legal person and must be able to
  communicate in Portuguese (Resolução CD/ANPD nº 18/2024, Arts. 12–13)
- Privacy notice in clear language covering: controller identity, purposes, legal basis, rights,
  contact. (ANPD's guidance and the Encarregado's Portuguese-language duty shape the language in
  practice; the statute does not prescribe a single language for the notice)
- Data subject rights: confirmation/access within **15 days** (Art. 19(II)); simplified confirmation
  immediately (Art. 19(I)); other rights under Art. 18 must be met free of charge, within the
  deadlines set by regulation (Art. 18(5))
- International transfers (Art. 33): adequacy (I — ANPD has recognised the EU as adequate by
  Resolução CD/ANPD nº 32/2026); contractual clauses, binding corporate rules, seals, certificates
  or codes of conduct under the 2024 Transfer Regulation (Resolução CD/ANPD nº 19/2024); or one of
  the specific Art. 33 cases (legal cooperation, life, ANPD authorisation, international agreement,
  public policy, specific and highlighted consent, or the Art. 7(II), (V) and (VI) bases)
- Breach notification: notify ANPD **and** the data subject within **three business days** when the
  incident may cause relevant risk or damage (LGPD Art. 48; Resolução CD/ANPD nº 15/2024, Arts. 6
  and 9)
- RIPD (Data Protection Impact Report): ANPD **may determine** that the controller prepares one
  (LGPD Art. 38), including for sensitive data. Keep one ready for high-risk processing; it must
  describe data types, collection and security methodology, and mitigations
- Records of processing operations must be kept (LGPD Art. 37)

Penalties (LGPD Art. 52): warning with a deadline for corrective measures; simple fine of up to 2%
of the private legal entity's, group's or conglomerate's revenue **in Brazil** in the previous
fiscal year (excluding taxes), capped at R$ 50 000 000 per infraction; daily fine up to the same
total; publicising the infraction; blocking or deletion of the personal data; partial suspension of
the database for up to six months (extendable); suspension of the processing activity for up to
six months (extendable); partial or total prohibition of processing activities. ANPD's first
sanction was applied in June 2023, with further sanctions since.

## Gotchas
- "Credit protection" (Art. 7 X) is specific to LGPD's list and allows credit bureaus to process
  data without consent for that purpose; it does not displace the other obligations of the law.
- ANPD continues to issue secondary regulations — monitor the ANPD site for updates (for example
  the 2024 regulation on the Encarregado, the 2024 international-transfer regulation and the 2026
  adequacy resolutions).
- Use the ANPD standard contractual clauses and adequacy decisions under the 2024 Transfer
  Regulation; do not assume GDPR SCCs apply.
- The Encarregado may be a natural person or a legal entity (Res. CD/ANPD nº 18/2024, Art. 12),
  but the controller must still publish a real identity and contact channel.

## Related
- `gdpr-international-transfers-schrems2.md`
- `cross-border-data-transfer-mechanisms.md`
