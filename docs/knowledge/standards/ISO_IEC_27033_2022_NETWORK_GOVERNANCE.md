---
title: ISO/IEC 27033 Network Security Governance
owner: Knowledge Engineering
status: approved
classification: public
last-reviewed: 2026-09-05
review-cycle: 180 days
next-review: 2027-03-04
source: ISO/IEC 27033 series — Network security; ISO/IEC 27033-1:2015 (Overview and concepts); ISO/IEC 27033-2:2012 (Guidelines for the design and implementation of network security); ISO/IEC 27033-3:2010 (Reference networking scenarios — Threats, design techniques and control issues); ISO/IEC 27033-4:2014 (Securing communications between networks using security gateways); ISO/IEC 27033-5:2013 (Securing communications across networks using Virtual Private Networks); ISO/IEC 27033-6:2016 (Securing wireless IP network access); ISO/IEC 27033-7:2023 (Guidelines for network virtualization security); https://www.iso.org/standard/63461.html
---

# ISO/IEC 27033 Network Security Governance

## Status correction

The file name of this card retains `2022` so that existing cross-references keep resolving; no part of the series has a 2022 edition. Earlier revisions of this card listed ISO/IEC 27033-2:2022, ISO/IEC 27033-3:2022, ISO/IEC 27033-5:2024, and ISO/IEC 27033-7:2024. None of those editions exist. The editions below were checked against the ISO catalogue on 2026-12-12 and are corrected in this card. Corrected on 2026-12-12.

## Scope

This card governs how `orchords-docs` evaluates network security against the ISO/IEC 27033 series. It is the reference input for any KB card that describes a network architecture, security gateway, VPN, wireless network, or network virtualization.

## Why this card exists

ISO/IEC 27033 is the network-security overlay of ISO/IEC 27002. It prescribes design, implementation, and operational security for networks. Without an explicit card, the KB cites network security practices that do not survive a network-security audit.

## Document set

| Part | Edition | Title | ISO catalogue ID | Status |
|---|---|---|---|---|
| 27033-1 | 2015 (2nd edition) | Overview and concepts | 63461 | Published |
| 27033-2 | 2012 (1st edition) | Guidelines for the design and implementation of network security | 51581 | Published; confirmed 2018, still current |
| 27033-3 | 2010 (1st edition) | Reference networking scenarios — Threats, design techniques and control issues | 51582 | Published |
| 27033-4 | 2014 (1st edition) | Securing communications between networks using security gateways | 51583 | Published; confirmed 2025 |
| 27033-5 | 2013 (1st edition) | Securing communications across networks using Virtual Private Networks (VPNs) | 51584 | Published; confirmed 2025 |
| 27033-6 | 2016 (1st edition) | Securing wireless IP network access | 51585 | Published |
| 27033-7 | 2023 (1st edition) | Guidelines for network virtualization security | 80972 | Published |

References: `https://www.iso.org/standard/63461.html` (Part 1).

## Part-by-part binding

The bindings below are this card's interpretation of each part's subject matter. They are not quotations from the standards; read the operative part before treating a specific control as required by it.

### Part 2 — Design and implementation

Network security design must address:

- **Network architecture**: segmentation, zones, conduits (per IEC 62443).
- **Network security controls**: firewall, IDS/IPS, DPI, DPI-SSL/TLS, NAC.
- **Network monitoring**: SNMP, sFlow, NetFlow, IPFIX, telemetry streaming (gNMI).
- **Network device hardening**: disable unused services, OS hardening.
- **Network change management**: PR-based change control, staging validation.
- **Network resilience**: redundancy, BGP multi-path, ECMP.

### Part 3 — Reference scenarios

| Scenario | Description | Required controls |
|---|---|---|
| SOHO | small office / home office | firewall, anti-malware, secure router |
| Enterprise | corporate network | segmentation, NAC, IDS/IPS, secure gateways |
| Cloud | IaaS / PaaS / SaaS | provider's controls + customer's controls (per ISO/IEC 27017) |
| OT | industrial network | per IEC 62443 (zones, conduits, SL-T) |
| IoT | constrained devices | per ETSI EN 303 645, ISO/IEC 30141 |

### Part 4 — Security gateways

Security gateways (firewalls, IDS/IPS, WAF, secure mail gateways) must be:

- Configured per default-deny policy.
- Audited per access log review.
- Updated per vendor's security update policy.
- Tested per penetration testing schedule.

### Part 5 — Virtual private networks (VPNs)

VPNs are governed by Part 5:

- IPsec: IKEv2 (RFC 7296), ESP, AES-256-GCM or ChaCha20-Poly1305.
- WireGuard: Curve25519, ChaCha20-Poly1305.
- OpenVPN: TLS 1.3, AES-256-GCM.
- AlwaysOn: split tunnel forbidden for sensitive workloads.
- AlwaysOn: full tunnel required.

### Part 6 — Wireless networks

- WPA3-Enterprise mandatory for enterprise Wi-Fi.
- WPA3-Personal mandatory for SOHO Wi-Fi.
- 802.11w (Management Frame Protection) mandatory.
- 802.11r (Fast BSS Transition) optional.
- 802.11k (Neighbor Reports) optional.

### Part 7 — Network virtualization

- Virtual network isolation: VLAN, VRF, VxLAN, Geneve.
- SDN security: encrypted control plane (TLS 1.3), authenticated API.
- Container network: Cilium CNI with eBPF, Calico, Weave.
- Network policy: default-deny, least privilege.

## Mandatory pre-flight (before adopting a new network component)

1. Network architecture is documented (zones, conduits).
2. Network security controls are documented (firewall, IDS/IPS, NAC).
3. Network monitoring is wired.
4. Network device hardening is documented.
5. Network change management is in place.
6. Network resilience is documented.

## Cross-reference

| Domain | Card |
|---|---|
| Routing | `BGP_RFC_4271_VERSION_GOVERNANCE.md`, `RPKI_RFC_8210_VERSION_GOVERNANCE.md`, `BGPSEC_RFC_8209_VERSION_GOVERNANCE.md`, `MANRS_GOVERNANCE.md` |
| VPN | `IPSEC_IKEV2_RFC_7296_VERSION_GOVERNANCE.md` |
| Wireless | (WPA3) Part 6 binding |
| OT | `IEC_62443_2024_IACS_GOVERNANCE.md`, `OT_SEGMENTATION_PLAYBOOK.md` |
| IoT | `ISO_IEC_30141_2018_IOT_GOVERNANCE.md`, `ETSI_EN_303_645_CYBER_GOVERNANCE.md` |

## Self-attestation cycle

Every 180 days:

1. Walk every network reference card.
2. Confirm conformance to the 27033 parts.
3. Confirm network architecture is current.
4. Update the next-review date.

## Sources

- ISO/IEC 27033-1:2015: `https://www.iso.org/standard/63461.html`
- ISO/IEC 27033-2:2012: `https://www.iso.org/standard/51581.html`
- ISO/IEC 27033-3:2010: `https://www.iso.org/standard/51582.html`
- ISO/IEC 27033-4:2014: `https://www.iso.org/standard/51583.html`
- ISO/IEC 27033-5:2013: `https://www.iso.org/standard/51584.html`
- ISO/IEC 27033-6:2016: `https://www.iso.org/standard/51585.html`
- ISO/IEC 27033-7:2023: `https://www.iso.org/standard/80972.html`
