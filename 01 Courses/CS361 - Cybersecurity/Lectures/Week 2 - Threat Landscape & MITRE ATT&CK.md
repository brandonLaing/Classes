---
tags: [CS361, cybersecurity, threats, threat-actors, MITRE-ATTACK, CVE, KEV, vulnerability-management]
type: lecture
course: CS361
week: 2
---
# Week 2 - Threat Landscape & MITRE ATT&CK
*Slides: [[Week 2 Threat Landscape & MITRE ATT&CK.pdf]] · [[Week 2 - Threat Landscape & MITRE ATT&CK - MOC|MOC]] · Class notes: [[CS361 2026-09-01]] · Study: [[Quiz-StudyNotes]]*

## Need for Information Security
The mission of an InfoSec program is to keep information assets **safe and useful**. InfoSec performs four functions:
1. Protect the organization's ability to function
2. Protect the data it collects and uses
3. Enable safe operation of applications
4. Safeguard technology assets

> [!important] Business needs first
> When security needs and business needs collide, **business wins** — without the business, the information loses its value. Balance protection with the organization's needs. (Matches your class note: *know the business goal, processes and procedures, and IT assets.*)

## Threats and Attacks
| Term | Definition |
|---|---|
| [[Threat]] | A potential risk to an asset's loss of value |
| [[Attack]] | An intentional or unintentional act that can damage or compromise information and systems |
| [[Exploit]] | A technique used to compromise a system |
| [[Vulnerability]] | A potential weakness in an asset or its defenses |

## The 12 Categories of Threats
| Category | Examples |
|---|---|
| Compromises to intellectual property | Piracy, copyright infringement |
| Deviations in quality of service | ISP, power, WAN outages |
| Espionage or trespass | Unauthorized access / data collection |
| Forces of nature | Fire, flood, earthquake, lightning |
| Human error or failure | Accidents, employee mistakes |
| Information extortion | Blackmail, disclosure |
| Sabotage or vandalism | Destroying systems or data |
| Software attacks | Viruses, worms, macros, DoS |
| Technical hardware failures | Equipment failure |
| Technical software failures | Bugs, unknown loopholes |
| Technological obsolescence | Outdated technology |
| Theft | Taking equipment or information |

## Why Study Threats?
- Breach cost **> $4.45M** (2024) · an attack **every 39 seconds** · SMBs are **43%** of targets.

## Threat Actor Types
[[Threat Actor]]
| Actor | Motive |
|---|---|
| **Nation-state** | Espionage, cyberwarfare |
| **Cybercrime gang** | Money — e.g. Ransomware-as-a-Service (the MGM Resorts breach) |
| **Insider** | Malicious or negligent employees |
| **Script kiddie** | Low-skill attackers using prebuilt tools |

---

## MITRE ATT&CK
[[MITRE ATT&CK]] — **Adversarial Tactics, Techniques, and Common Knowledge.** A global knowledge base of real-world adversary behavior; a common language that goes beyond indicators of compromise (IOCs) to *how and why* attackers operate.

### Tactics, Techniques and Procedures
[[TTPs]]
| Level | Question | Example |
|---|---|---|
| **Tactic** (matrix column) | *Why* — the adversary's goal | Initial Access, Persistence, Defense Evasion, Lateral Movement |
| **Technique** (+ sub-technique) | *How* | Phishing → Spearphishing Attachment / Link |
| **Procedure** | Real-world implementation | "APT29 used a specific spearphishing attachment for Initial Access" |

### Uses
- **Threat intelligence** — standard way to document and share reports
- **Defense gap analysis** — map your controls (EDR, firewall) onto the matrix to find blind spots
- **Threat hunting** — proactively search logs for techniques used against your industry
- **Adversary emulation / red teaming** — realistic tests, better than a generic scan

### Versions
**Enterprise** (Windows, macOS, Linux, cloud) · **Mobile** (iOS, Android) · **ICS** (operational technology, critical infrastructure)

**Takeaways:** threat-informed defense focuses on adversary *behavior*, not tools. Educate the team, map your posture, prioritize the techniques relevant to your industry, and integrate ATT&CK into hunting and incident response.

---

## Prioritizing Vulnerabilities with Threat-Informed Data

### The problem
Thousands of new vulnerabilities each year — you can't patch them all. Move from "fix everything" to **"fix what matters most."**

### The CVE ecosystem
[[CVE]]
| Component | What it is |
|---|---|
| **CVE** | Standard ID for a publicly disclosed flaw: `CVE-YYYY-NNNN` — the "what" |
| **NVD** | National Vulnerability Database — adds severity, weakness type, affected products |
| **[[CVSS]]** | Severity score 0.0–10.0 — "how bad technically" |
| **CWE** | Root-cause category (e.g. SQL injection) |
| **EPSS** | Probability of exploitation in the next 30 days |
| **[[CISA KEV]]** | CVEs confirmed exploited in the wild, with remediation due dates — "what matters *now*" |

### Vulnerability management lifecycle
[[Vulnerability Management]]
1. **Identify** — asset inventory; scanners (Nessus, Qualys, OpenVAS); shift-left code scanning (**SAST** for source code, **SCA** for third-party libraries)
2. **Prioritize** — CVSS severity + exploitability (EPSS, KEV) + asset criticality + threat intel
3. **Remediate / mitigate** — patch, upgrade, fix code; otherwise harden config or add compensating controls; or **accept risk** for low-impact issues
4. **Verify & report** — re-scan to confirm

### Blended CVE → KEV workflow
```
Scan finds CVE → check CISA KEV
   ├─ In KEV     → critical, fix now
   └─ Not in KEV → prioritize by CVSS × asset criticality
→ Remediate → Re-scan to verify
```

### Integration
Shift-left in the SDLC (SAST/SCA in CI/CD) · DevSecOps · SOC alert context · SIEM threat-intel feeds.

### Trends
AI/ML prediction (EPSS) and automated remediation; the CVE Foundation taking over from MITRE; more global data sharing.

## Related Topics
- [[Week 1 - Cybersecurity Foundations & NIST CSF]]
- [[Quiz-StudyNotes]] — phishing, triage, attack-path analysis
- [[Security Across the Stack]] · SQL injection in [[Ch30 - Database Security#30.10 SQL Injection|CS470]] · buffer overflow in [[Security and Protection#Exploits: Buffer Overflow|CS431]]
