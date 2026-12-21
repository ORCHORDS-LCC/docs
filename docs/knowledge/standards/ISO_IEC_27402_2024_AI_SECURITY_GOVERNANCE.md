---
title: ISO/IEC 27090:2026 AI Security Governance
owner: Knowledge Engineering
status: approved
classification: public
last-reviewed: 2026-09-05
review-cycle: 180 days
next-review: 2027-03-04
source: ISO/IEC 27090:2026 (first edition, 2026-10) — "Cybersecurity — Artificial intelligence (AI) — Addressing security threats and compromises to AI systems"; https://www.iso.org/standard/27090
---

# ISO/IEC 27090:2026 AI Security Governance

## Status correction

The file name of this card retains `27402` and `2024` so that existing cross-references keep resolving. ISO/IEC 27402 is not an AI security standard. ISO/IEC 27402:2023 is *Cybersecurity — IoT security and privacy — Device baseline requirements* (first edition, 2023-11, catalogue ID 80136): https://www.iso.org/standard/80136.html.

The AI cybersecurity standard is ISO/IEC 27090:2026, *Cybersecurity — Artificial intelligence (AI) — Addressing security threats and compromises to AI systems* (first edition, 2026-10, catalogue ID 56581): https://www.iso.org/standard/27090.

Earlier revisions of this card attributed a clause structure (Clauses 5 to 10), an asset enumeration, a threat-category enumeration, and a control set (A.5.1, A.6.1, A.6.2, A.7.1 to A.7.14) to "ISO/IEC 27402:2023". No such edition exists, and none of those identifiers could be traced to a published ISO document. They were removed rather than re-attributed to another standard. Corrected on 2026-12-12.

## Scope

This card governs how the knowledge base evaluates the security posture of AI systems (LLM, classifier, recommender, generative model, agent) and of the infrastructure that supports them (training, inference, retrieval). It is the reference input for any card that cites an AI system.

This card is governance guidance. It does not reproduce ISO/IEC 27090:2026, does not assert conformance to it, and does not replace the operative text. Clause-level content of the standard is not restated here because it could not be verified from the public sources consulted; where a clause reference is needed, read the published standard.

## What the standard covers

The ISO catalogue entry for ISO/IEC 27090:2026 (read 2026-12-12) records edition 1, publication date 2026-10, stage 60.60, under ISO/IEC JTC 1/SC 27. ISO describes the document as guidance on understanding, detecting, and mitigating security threats specific to AI systems throughout their life cycle, addressing threats such as data poisoning and model theft, while recognizing that established cybersecurity practices remain essential.

## Why this card exists

AI systems add an attack surface that general information-security controls do not describe: prompt and retrieval injection, model inversion, training-data extraction, membership inference, poisoning, backdoors, model theft, and agent hijack. Cards that cite an AI system under generic ISO/IEC 27002 controls alone miss that surface.

## Threat surface every AI reference card must cover

The categories below are taken from the public AI-security sources listed under Sources. They are not quoted from ISO/IEC 27090:2026.

| Threat | Description |
|---|---|
| Prompt injection | attacker-controlled content overrides the system prompt |
| Indirect prompt injection | attacker-controlled content in retrieved data overrides the system prompt |
| Model inversion | attacker reconstructs training data from model outputs |
| Training-data extraction | attacker extracts verbatim training data |
| Membership inference | attacker infers whether a record was in the training data |
| Adversarial inputs | small perturbations cause misclassification |
| Backdoor trigger | a specific input pattern triggers misbehavior |
| Model poisoning | attacker tampers with training data or the training process |
| Supply chain | attacker substitutes an upstream model or dataset artifact |
| Model theft | attacker extracts model weights through repeated queries |
| Agent hijack | attacker controls an agent through prompt or tool injection |
| Excessive agency | an agent performs actions beyond its intended scope |

## Assets that require an explicit threat model

- Model weights.
- Training data.
- Validation and test data.
- Production prompts.
- Production completions.
- Embeddings.
- Retrieval index content.
- Tool descriptions and function-calling schemas.
- Agent state, including memory, scratchpad, and conversation history.

## Governance obligations

These obligations are this card's own. They are not quotations from ISO/IEC 27090:2026.

- Every AI reference card documents a threat model covering the categories above.
- Adversarial evaluation runs before each major release; this card sets a minimum of eight hours of dedicated adversarial work per release.
- A continuous evaluation suite covers prompt injection, jailbreak, hallucination, and bias regressions.
- Model artifacts are signed and their provenance is documented.
- Output filtering is in place before a model is exposed to untrusted input.
- Agents carry a documented tool-call allowlist, with human approval for high-risk actions.
- AI-specific incident handling is bound to `INCIDENT_POSTMORTEM_REVIEW_PLAYBOOK.md` and to the incident-management cards.

## Mandatory pre-flight (before adopting a new AI system in a reference card)

1. An AI impact assessment is filed (see ISO/IEC 42001:2023).
2. The threat model covers every category listed above.
3. Adversarial evaluation results are documented.
4. The model artifact is signed and provenance is documented.
5. Output filtering is in place.
6. The agent action allowlist is documented, if the system is an agent.
7. The continuous evaluation suite is wired.

## Cross-reference

- ISO/IEC 27090:2026 and ISO/IEC 42001:2023: 27090 addresses security threats and compromises to AI systems; 42001 specifies management-system requirements for the organization that develops or uses them.
- ISO/IEC 27090:2026 and ISO/IEC 27002:2022: the catalogue entry for 27090 states that established cybersecurity practices remain essential, so the 27002 control set stays the baseline.
- ISO/IEC 27090:2026 and ISO/IEC 23053:2022: 23053 provides the framework and terminology for AI systems using machine learning.
- NIST AI Risk Management Framework, operationalised through the NIST AI Resource Center.
- MITRE ATLAS, a knowledge base of adversary tactics and techniques involving AI.
- OWASP Top 10 for Large Language Model Applications, for application-level LLM risk.
- NIST AI 100-2 E2025, for adversarial machine learning taxonomy and terminology.

## Self-attestation cycle

Every 180 days:

1. Walk every AI reference card and confirm the obligations above are documented.
2. Confirm threat models cover every category listed above.
3. Confirm adversarial evaluation was run in the prior cycle.
4. Update the next-review date.

## Sources

- ISO/IEC 27090:2026, *Cybersecurity — Artificial intelligence (AI) — Addressing security threats and compromises to AI systems*: https://www.iso.org/standard/27090
- ISO/IEC 27402:2023, *Cybersecurity — IoT security and privacy — Device baseline requirements*: https://www.iso.org/standard/80136.html
- ISO/IEC 42001:2023, *Information technology — Artificial intelligence — Management system*: https://www.iso.org/standard/81230.html
- ISO/IEC 23053:2022, *Framework for Artificial Intelligence (AI) Systems Using Machine Learning (ML)*: https://www.iso.org/standard/74438.html
- NIST AI Resource Center (AI RMF): https://airc.nist.gov/
- NIST AI 100-2 E2025, *Adversarial Machine Learning: A Taxonomy and Terminology of Attacks and Mitigations*: https://csrc.nist.gov/pubs/ai/100/2/e2025/final
- MITRE ATLAS: https://atlas.mitre.org/
- OWASP Top 10 for Large Language Model Applications: https://owasp.org/projects/top-10-for-large-language-model-applications
