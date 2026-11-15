---
tags: [CS361, cybersecurity, CIA-triad, NIST-CSF, asset-management, security-roles]
type: lecture
course: CS361
week: 1
---
# Week 1 - Cybersecurity Foundations & NIST CSF
*Whitman & Mattord, Principles of Information Security (7e) · Slides: [[Week 1 Introduction to Information Security.pdf]] · [[Week 1 - Cybersecurity Foundations & NIST CSF - MOC|MOC]] · Class notes: [[CS361 2026-08-25]]*

**Objectives:** identify critical assets · map a network topology · communicate the CIA triad and asset management · communicate security issues.

## Introduction
Every organization has information it must protect, and a responsibility to stakeholders to protect it — but there aren't enough security professionals. *"If you're not part of the solution, you're part of the problem."*

## History of Information Security
| Era | Security looked like |
|---|---|
| WWII – mainframes | Physical security + document classification; threats were theft, espionage, sabotage |
| 1990s | Networks connect; the Internet is built on de facto standards; security is low priority |
| Late 1990s–2000s | Corporations integrate security; InfoSec becomes its own discipline |
| 2000–present | Billions of connected systems — your security depends on everyone you connect to; attackers range from hobbyists to cybercrime gangs to nation-states |

## What Is Security?
- "A state of being secure and free from danger or harm; the actions taken to make someone or something secure."
- **CNSS:** "The protection of information and its critical elements, including systems and hardware that use, store, and transmit that information."
- [[Information Security]] includes information-security management, data security and network security.

> [!note] Knowledge check
> *What is security?* → **Being secure and free from danger.** Security doesn't mean losses can't happen — it means they're planned for and survivable. Keeping secrets is only confidentiality, one of three.

## The C.I.A. Triad
[[CIA Triad]] — **Confidentiality, Integrity, Availability.** Now considered inadequate on its own, so it's expanded into the [[Critical Characteristics of Information]].

## Key Information Security Concepts
| Term | Meaning |
|---|---|
| Access | Ability to use, modify or affect a system/object |
| Asset | Organizational resource being protected |
| [[Attack]] | Act that can damage or compromise information/systems |
| Control / safeguard / countermeasure | Mechanism that reduces risk |
| [[Exploit]] | Technique to compromise a system |
| Exposure | Condition of being exposed to harm |
| Loss | Damage, theft or unwanted modification of an asset |
| Protection profile / security posture | The full set of controls an org uses |
| [[Risk]] | Probability something unwanted will happen |
| Subjects & objects | Active agent vs. target of an action |
| [[Threat]] / threat agent / threat event / threat source | Potential danger / who carries it out / the occurrence / the origin |
| [[Vulnerability]] | Weakness in a system or its controls |

## Critical Characteristics of Information
The value of information comes from: **confidentiality, integrity, availability, accuracy, authenticity, utility, possession** → [[Critical Characteristics of Information]]. The **CNSS security model** (McCumber cube) crosses these goals with information states (storage, processing, transmission) and safeguards (policy, education, technology).

## Components of an Information System
An IS is the whole set of **hardware, software, data, people, procedures and networks** that let a business use information. Each has its own security requirements → [[Information System Components]].

## Balancing Security and Access
Perfect security is impossible — **security is a process, not a goal.** Balance protection against availability: allow reasonable access while guarding against threats.

## Approaches to Implementation
[[Top-Down vs Bottom-Up Security]]
- **Bottom-up** — sysadmins improve their own systems. Advantage: technical expertise. Seldom works: lacks participant support and organizational staying power.
- **Top-down** — initiated by upper management, who issue policy, set goals and assign accountability. Most successful when paired with a formal **SDLC**.

## Security Professionals and the Organization
[[Security Roles & Data Responsibilities]]
- **CIO** — senior technology officer; advises executives on strategic planning for information.
- **CISO** — responsible for assessing, managing and implementing InfoSec; usually reports to the CIO.
- **Project team:** champion, team leader, policy developers, risk assessment specialists, security professionals, sysadmins, end users.
- **Data owners** (senior management) · **custodians** (run the systems) · **trustees** (appointed by owners) · **users**.
- **Communities of interest:** InfoSec, IT, and general management.

## Art, Science, or Social Science?
- **Art** — no hard rules or complete manual.
- **Science** — systems are engineered; faults have specific causes and could be fixed with enough time.
- **Social science** — security begins and ends with people; administrators can reduce risk from end users.

## Why Cybersecurity?
- Average data breach cost **> $4.45M (IBM, 2024)**.
- A connected device is attacked **every 39 seconds** (automated scanning).
- Security has moved from optional IT concern to **core business strategy**.

## NIST Cybersecurity Framework 2.0
[[NIST CSF 2.0]] — voluntary guidance: a taxonomy of high-level outcomes for any org; doesn't prescribe actions.
- **Core** — Functions → Categories → Subcategories.
- **Organizational Profiles** — current vs. target posture; prioritize the gap.
- **Tiers** — rigor of risk governance, Tier 1 *Partial* → Tier 4 *Adaptive*.

| Function | Purpose |
|---|---|
| **Govern (GV)** | Set, communicate and monitor risk strategy and policy; tie to enterprise risk management |
| **Identify (ID)** | Understand assets, suppliers and risks |
| **Protect (PR)** | Safeguards: identity, access control, data security, training |
| **Detect (DE)** | Find and analyze attacks |
| **Respond (RS)** | Contain incidents |
| **Recover (RC)** | Restore assets and operations |

## Asset Management (ID.AM)
[[Asset Management (ID.AM)]] — *you can't protect what you don't know you have.*

| Code | Inventory | Small-business example |
|---|---|---|
| ID.AM-01 | Hardware | Cash register, laptop, barcode scanner |
| ID.AM-02 | Software, services, systems | Windows 11, QuickBooks, Shopify |
| ID.AM-03 | Network communication & data flows | POS syncs to cloud |
| ID.AM-04 | Supplier services | Cloud CRM, vendor payment portal |
| ID.AM-05 | Prioritize by classification, criticality, impact | |
| ID.AM-07 | Data and metadata inventories | |
| ID.AM-08 | Lifecycle management | |

**Mapping example — front-desk laptop at a dental office:** the laptop (01) runs Windows 10, Chrome and Dentrix (02), sends PHI to a cloud EHR over Wi-Fi (03), depends on Carbonite backup (04), is used by front-desk staff and Dr. Lin (users), and has an outdated OS and unverified extensions (vulnerabilities).

## Using the CSF
**Understand & assess** posture · **prioritize** actions by mission · **communicate** risk in a common language between executives, managers and practitioners.

## Course Roadmap
1 Foundations & CSF Identify · 2 Threat Landscape & ATT&CK · 3 Governance & Compliance · 4 Risk Mgmt & Secure-by-Design · 5 Network Defense-in-Depth · 6 AppSec (OWASP) · 7 Cryptography · 8 Midterm · 9 Identity & AuthN/AuthZ · 10 Cloud & Containers · 11 AI/LLM Blue-Team · 12 Monitoring (CCDC) · 13 IR & Forensics · 14 Pen-testing (NCAE) · 15 Resilience + Capstone · 16 Final

## Related Topics
- [[Week 2 - Threat Landscape & MITRE ATT&CK]]
- [[Security Across the Stack]] · [[Security and Protection]] (CS431) · [[Ch30 - Database Security]] (CS470)
