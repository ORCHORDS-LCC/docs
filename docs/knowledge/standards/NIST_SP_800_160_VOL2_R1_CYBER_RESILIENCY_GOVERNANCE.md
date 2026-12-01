# NIST SP 800-160 Volume 2 Revision 1 Cyber Resiliency Engineering Governance

## 1. Scope

This card governs the use of NIST SP 800-160, Volume 2, Revision 1, *Developing Cyber-Resilient Systems: A Systems Security Engineering Approach*, by organisations that engineer, acquire or operate systems whose trustworthiness must survive adversary activity, natural disasters and structural failures. The publication covers cyber resiliency engineering as a discipline applied alongside systems security engineering and resilience engineering. It sets out the constructs, the analysis process and the design principles used to architect, design, develop, implement, maintain and sustain systems that can anticipate, withstand, recover from and adapt to adverse conditions. It is used together with SP 800-160 Volume 1 (systems security engineering), ISO/IEC/IEEE 15288:2015 (systems life cycle processes) and SP 800-37 (risk management).

## 2. Normative references

- NIST SP 800-160, Volume 2, Revision 1, *Developing Cyber-Resilient Systems: A Systems Security Engineering Approach*, final, December 2021. https://csrc.nist.gov/pubs/sp/800/160/v2/r1/final
- NIST SP 800-160, Volume 1, Revision 1, *Engineering Trustworthy Secure Systems*. https://csrc.nist.gov/pubs/sp/800/160/v1/r1/final
- ISO/IEC/IEEE 15288:2015, *Systems and software engineering — Systems life cycle processes*.
- NIST SP 800-37, *Risk Management Framework for Information Systems and Organizations — A System Life Cycle Approach for Security and Privacy*. https://csrc.nist.gov/pubs/sp/800/37/r2/final
- NIST SP 800-53 Rev. 5, *Security and Privacy Controls for Information Systems and Organizations*. https://csrc.nist.gov/pubs/sp/800/53/r5/final
- NIST SP 800-30 Rev. 1, *Guide for Conducting Risk Assessments*. https://csrc.nist.gov/pubs/sp/800/30/r1/final

## 3. Terms and definitions

- **Cyber resiliency**: the ability of a system to anticipate, withstand, recover from and adapt to adverse conditions, stresses, attacks or compromises that use or are enabled by cyber resources.
- **Adversity**: adverse conditions, stresses, attacks or compromises on cyber resources. The publication notes that adversity includes stealthy, persistent, sophisticated and well-resourced adversaries.
- **Cyber resiliency goal**: the top-level construct of the framework; four are defined in Table 2 of the publication.
- **Cyber resiliency objective**: a specific statement of what a system is intended to achieve in its operational environment; eight are defined in Table 3 of the publication.
- **Cyber resiliency technique**: a set or class of practices for achieving the goals and objectives; fourteen are defined in the publication.
- **Implementation approach**: a subset of the technologies and processes within a technique, distinguished by how the capabilities are implemented or the outcomes achieved.
- **Design principle**: a distillation of experience that guides design decisions and analysis; the publication distinguishes strategic, structural and implementation-level principles.

## 4. Source status

The publication is final, dated December 2021, and carries DOI 10.6028/NIST.SP.800-160v2r1 (https://doi.org/10.6028/NIST.SP.800-160v2r1). It superseded SP 800-160 Volume 2 (November 2019) on 9 December 2021. Volume 2 has been read for this card on 2026-12-01; the PDF at https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-160v2r1.pdf was the source for the construct names and the analysis steps below.

## 5. The four cyber resiliency goals

Table 2 of the publication defines the goals, each stated as a single line:

| Goal | Description |
|---|---|
| Anticipate | Maintain a state of informed preparedness for adversity. |
| Withstand | Continue essential mission or business functions despite adversity. |
| Recover | Restore mission or business functions during and after adversity. |
| Adapt | Modify mission or business functions and/or supporting capabilities in response to predicted changes in the technical, operational or threat environments. |

The publication states that detection is not required for the Withstand goal to be meaningful and achievable, because adversary activity may go undetected or be misattributed.

## 6. The eight cyber resiliency objectives

Table 3 of the publication defines the objectives, which are the starting point for cyber resiliency engineering analysis: Prevent or Avoid; Prepare; Continue; Constrain; Reconstitute; Understand; Transform; Re-Architect. Objectives support interpretation, prioritisation and assessment, and may be tailored to an organisation's missions and business functions or refined into sub-objectives. Each objective discussion names the areas it applies to, for example Constrain to critical or high-value assets and Continue to essential functions and their dependencies.

## 7. The fourteen cyber resiliency techniques

The publication lists the techniques that make up the cyber resiliency engineering framework:

1. Adaptive Response; 2. Analytic Monitoring; 3. Contextual Awareness; 4. Coordinated Protection; 5. Deception; 6. Diversity; 7. Dynamic Positioning; 8. Non-Persistence; 9. Privilege Restriction; 10. Realignment; 11. Redundancy; 12. Segmentation; 13. Substantiated Integrity; 14. Unpredictability.

The publication states that twelve of the fourteen can be applied to adversarial or non-adversarial threats, and that Deception and Unpredictability are the techniques specific to adversarial threats. It also states that Unpredictability is always applied in conjunction with another technique, for example with Dynamic Positioning.

## 8. The tailorable analysis process

Table 5 of the publication sets out five analysis steps, each with a motivating question:

| Step | Motivating question |
|---|---|
| Understand the context | How do stakeholder concerns and priorities translate into cyber resiliency constructs and priorities? |
| Establish the initial cyber resiliency baseline | How well is the system doing with respect to the aspects of cyber resiliency that matter to stakeholders? |
| Analyse the system | How do cyber risks affect mission, business or operational risks? |
| Define and analyse specific alternatives | How can mission or operational resilience be improved by improving cyber resiliency? |
| Develop recommendations | What is the recommended plan of action? |

The publication states that organisations can select, adapt and use some or all of the constructs and apply them to the technical, operational and threat environments for which systems need to be engineered.

## 9. Design principles and their relation to risk management

Appendix D of the publication presents strategic cyber resiliency design principles in Table D-6, structural principles in Table D-9, and implementation-level principles in the same appendix. Table D-7 relates each strategic design principle to the risk framing elements of a risk management strategy, pairing threat assumptions, risk response constraints and risk response priorities with the analytic practices that support the principle. Table D-14 maps strategic design principles to the cyber resiliency objectives.

## 10. Governance workflow and controls

1. Establish the essential missions or business functions the system supports, and identify the supporting processes, systems, services, networks and infrastructures on which they depend.
2. Tailor the cyber resiliency objectives to those missions and record the tailoring, including which objectives do not apply and why.
3. Select the cyber resiliency techniques and the strategic, structural and implementation-level design principles that address the prioritised objectives.
4. Run the five-step analysis process, recording the context, the baseline, the analysis of critical resources, sources of fragility and attack surfaces, and the assessed alternatives.
5. Record the plan of action, the owners, the schedule and the residual risk, and feed the result into the risk management strategy and the authorisation evidence.

## 11. Validation and evidence

- The tailored set of cyber resiliency objectives, with the tailoring rationale and the prioritisation record.
- The selected techniques, approaches and design principles, with the reasons each was chosen and the conflicts resolved between techniques.
- The completed analysis steps: context record, initial baseline, system analysis, alternative analysis and recommendation.
- The traceability from each recommended action to the objective and goal it serves, and from each to the corresponding SP 800-53 Rev. 5 control where one applies.
- The plan of action, with the residual risk accepted by a named owner and the review date.

## 12. Failure correction

Recurring defects are a cyber resiliency claim made without a completed analysis, an objective list that still carries the publication's example wording rather than the organisation's own missions, a technique list adopted wholesale with no prioritisation, and a plan of action with no named owner. Corrective actions are to rerun the analysis from the context step, restate the objectives against the organisation's own missions, record the prioritisation of techniques with the trade-offs named, and attach an owner and a review date to every recommended action.

This card is reviewed every 180 days. The next scheduled review is 2027-05-30.
