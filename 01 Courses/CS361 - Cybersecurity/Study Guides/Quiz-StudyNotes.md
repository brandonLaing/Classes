---
type: study-guide
course: CS361
---

# InfoSec Quiz Study Notes
## Topics: CIA Triad · Phishing · MITRE ATT&CK · Configuration Weaknesses · Security Triage · Attack-Path Analysis

---

## 1. CIA Triad — The Foundation of InfoSec

The three core properties every security decision is measured against:

| Property | What it means | Violated when... |
|---|---|---|
| **Confidentiality** | Only authorized people can see data | Unauthorized person accesses/views data |
| **Integrity** | Data is accurate and unmodified | Data is tampered with, corrupted, or altered |
| **Availability** | Systems and data are accessible when needed | System goes down, ransomware locks files, DoS attack |

**Memory trick:** "CIA" — wrong People (C), wrong Data (I), no Access (A)

### Scenario Examples
- Hospital records show wrong medication dosages → **Integrity** (data was changed)
- Ransomware encrypts all files → **Availability** (can't access anything)
- Attacker steals employee credentials → **Confidentiality** (wrong person has the info)
- Attacker STEALS data AND encrypts it → **Confidentiality + Availability**

### 7 Characteristics of Information (extended CIA)
CIA + Accuracy, Authenticity, Utility, Possession

---

## 2. Key Vocabulary

| Term | Definition |
|---|---|
| **Threat** | Potential event that could harm an asset |
| **Threat Agent** | The person/thing carrying out the threat (hacker, storm, employee) |
| **Vulnerability** | A weakness in a system that could be exploited |
| **Exploit** | The act of taking advantage of a vulnerability |
| **Attack** | Intentional act to harm a system |
| **Asset** | Anything of value (data, hardware, people, processes) |
| **Risk** | Likelihood × Impact of a threat exploiting a vulnerability |
| **Countermeasure** | A control put in place to reduce risk |
| **Exposure** | Being open to potential harm |

---

## 3. Phishing — Social Engineering Attacks

**Phishing** = tricking people into giving up credentials or clicking malicious content by pretending to be trustworthy.

### Types to Know

| Type | Description |
|---|---|
| **Phishing** | Mass blast email to thousands of random people |
| **Spearphishing** | Targeted attack on a specific person — researched and personalized |
| **Spearphishing Link** | Email contains link to a FAKE login page to steal credentials |
| **Spearphishing Attachment** | Email contains malicious file (fake invoice, fake doc) |
| **Vishing** | Voice phishing — phone calls pretending to be IT support, etc. |

### Red Flags to Spot Phishing
- Sender domain doesn't match who they claim to be (`it-support@company-helpdesk.net` vs `company.com`)
- Creates urgency ("Your account will be deleted in 24 hours!")
- Asks for credentials, payment, or personal info
- Generic greeting ("Dear Customer" instead of your name)
- Links that go to unexpected URLs (hover before clicking)
- Unexpected attachments

### MITRE ATT&CK Classification
- Phishing = **Technique** under the **Initial Access** tactic
- Sub-techniques: Spearphishing Link (T1566.002), Spearphishing Attachment (T1566.001)

---

## 4. MITRE ATT&CK Framework

**Full name:** Adversarial Tactics, Techniques, and Common Knowledge

### The Three Levels

| Level | = The... | Example |
|---|---|---|
| **Tactic** | WHY (the goal) | Initial Access |
| **Technique** | HOW (the method) | Phishing |
| **Sub-technique** | More specific HOW | Spearphishing Link |
| **Procedure** | Real-world implementation by known actor | APT28 using spearphishing to target elections |

### Key Tactics — In Attack Order

| # | Tactic | What the attacker is doing |
|---|---|---|
| 1 | **Initial Access** | Getting into the network |
| 2 | **Execution** | Running malicious code |
| 3 | **Persistence** | Making sure they can come back |
| 4 | **Privilege Escalation** | Getting more powerful access |
| 5 | **Defense Evasion** | Hiding from detection |
| 6 | **Credential Access** | Stealing passwords/tokens |
| 7 | **Lateral Movement** | Spreading to other systems |
| 8 | **Exfiltration** | Stealing data out of the network |
| 9 | **Impact** | Ransomware, destruction, disruption |

### Important Distinctions
- **Persistence** = creating backdoor accounts, malware that survives reboot
- **Privilege Escalation** = taking an existing account and gaining MORE access
- **Exfiltration** = data is COPIED OUT (stolen)
- **Impact** = ransomware (data stays but is locked) — NOT the same as exfiltration

### ATT&CK Framework Versions
- **ATT&CK for Enterprise** — Windows, macOS, Linux, Cloud
- **ATT&CK for Mobile** — iOS, Android
- **ATT&CK for ICS** — Industrial control systems

### Practical Uses
- Threat Intelligence (what tactics is a known group using?)
- Defense Gap Analysis (which tactics are we NOT protected against?)
- Threat Hunting (proactively looking for signs of these tactics)
- Adversary Emulation (red team testing)

---

## 5. Configuration Weaknesses

**Definition:** Security problems caused by HOW a system was set up, not a flaw in the software itself.

**Key stat: 80% of breaches involve misconfiguration.**

### Common Configuration Weaknesses

| Weakness | Example |
|---|---|
| **Default credentials** | Admin account still using `admin`/`password` |
| **Excessive permissions** | Regular user has admin rights they don't need |
| **Unnecessary open ports** | Services running that nobody uses = more attack surface |
| **Disabled security features** | Firewall turned off "temporarily" and forgotten |
| **Unpatched software** | Running old software with known CVEs |
| **No logging/monitoring** | Attacker activity goes unnoticed |

### Misconfiguration vs. Vulnerability
- **Vulnerability** = weakness in the CODE/software itself (needs vendor patch)
- **Misconfiguration** = weakness in how it was SET UP (needs admin to fix settings)
- Misconfiguration IS a type of vulnerability — it's a subset

### Secure Design Principles (from lectures)

**Principle 1: Least Privilege**
- Users, programs, and processes get ONLY the minimum permissions needed
- Example: Accounting intern needs read-only access to ONE table, not full database admin
- Limits "blast radius" if account is compromised

**Principle 2: Defense in Depth**
- Layer multiple security controls — if one fails, the next catches it
- Avoids single point of failure
- Castle analogy: moat + outer wall + archers = defense in depth (not just one massive wall)
- Layers can be: Physical (locks, guards), Technical (firewalls, antivirus), Administrative (policies, training)

**Principle 3: Fail Securely (Fail-Closed)**
- When a system fails, it should default to the SECURE state
- Fail-secure/fail-closed = locks down when it fails (server room door stays locked during power outage)
- Fail-open = unlocks when it fails (fire door — safety reason)
- For SECURITY systems: always fail-closed

---

## 6. Security Triage

**Definition:** Quickly examining a system to identify what's wrong, what's suspicious, and how serious it is. Like an ER doctor triaging patients.

### What to Look For (Triage Checklist)

| Category | Suspicious Signs |
|---|---|
| **User Accounts** | Unexpected new accounts, accounts with names like `svc_backup` or `helpdesk99`, logins at unusual hours, logins from foreign IPs |
| **Running Processes** | Processes running from wrong locations (e.g., `svchost.exe` in `C:\Users\Downloads\` instead of `C:\Windows\System32\`) |
| **Network Activity** | Connections to unknown external IPs, large data transfers out |
| **File System** | New executable files in temp/user folders, files accessed that shouldn't be |
| **Logs** | Failed login attempts, disabled logging, gaps in log history |
| **Configuration** | Default credentials still active, unnecessary services running, missing patches |

### Process Investigation
- Legitimate Windows processes (svchost.exe, lsass.exe) should ONLY run from `C:\Windows\System32\`
- If you see a legit-sounding process name running from Downloads, Temp, or AppData → **Masquerading** (Defense Evasion tactic)
- Check: Who is the process running as? What permissions does it have?

---

## 7. Attack-Path Analysis

**Definition:** Tracing how an attacker moved through a system step by step, connecting the evidence to build a timeline.

### The Attack Path (Kill Chain) in Order

```
Initial Access → Persistence → Privilege Escalation → Defense Evasion → Lateral Movement → Exfiltration → Impact
```

### Full Example Attack Path

| Time | Event | MITRE Tactic |
|---|---|---|
| Monday | Employee receives phishing email, clicks fake login link, enters credentials | **Initial Access** |
| Monday | Attacker logs in from foreign IP using stolen credentials | **Initial Access** |
| Tuesday | Attacker creates new admin account `helpdesk99` | **Persistence** |
| Wednesday | Attacker renames malware `svchost.exe` to blend in | **Defense Evasion** |
| Thursday | Attacker logs into another server using the admin account | **Lateral Movement** |
| Friday | 10,000 HR records copied to external server | **Exfiltration** |
| Friday | All files encrypted, ransom note left | **Impact** |

### CIA Violations in This Path
- Stolen credentials → **Confidentiality**
- Records copied out → **Confidentiality**
- Files encrypted → **Availability**
- If records were altered → **Integrity**

---

## 8. CVE & Vulnerability Management

### CVE System
- **CVE** = Common Vulnerabilities and Exposures
- Format: `CVE-YEAR-NUMBER` (e.g., CVE-2024-1234)
- Every known vulnerability gets a unique CVE ID

### The Ecosystem

| Tool | What it does |
|---|---|
| **NVD** (National Vulnerability Database) | U.S. gov database that enriches CVEs with details |
| **CVSS Score** (0–10) | How severe is the vulnerability? 9–10 = critical |
| **CWE** | Root cause category (e.g., "buffer overflow") |
| **EPSS Score** | Probability (%) vulnerability will be exploited in next 30 days |
| **CISA KEV** | Known Exploited Vulnerabilities — actively being used NOW by attackers |

### CISA KEV = Most Important
- If it's on KEV, attackers are using it RIGHT NOW
- Federal agencies must patch KEV items by deadline
- Prioritize KEV over high CVSS score alone

### Vulnerability Management Lifecycle
1. **Identify & Assess** — scan for vulnerabilities, gather CVE data
2. **Prioritize** — use CVSS + KEV + EPSS to decide what to fix first
3. **Remediate or Mitigate** — Remediate = patch/fix it; Mitigate = reduce risk when you can't fix yet
4. **Verify & Report** — confirm fix worked, document everything

---

## 9. Threat Actor Types

| Type | Motivation | Characteristics |
|---|---|---|
| **Nation-State** | Espionage, sabotage, warfare | Most sophisticated, massive resources |
| **Cybercrime Gang** | Financial gain | Often use RaaS (Ransomware-as-a-Service) |
| **Insider Threat** | Malicious or negligent | Already inside — hardest to detect |
| **Script Kiddie** | Notoriety, fun | Low skill, uses pre-made tools |

---

## 10. Quick-Reference Cheat Sheet

### "What tactic is this?" — Fast Lookup

| Scenario | Tactic |
|---|---|
| Phishing email sent | Initial Access |
| New backdoor account created | Persistence |
| Malware renamed to look like legit process | Defense Evasion |
| Regular user gains admin rights | Privilege Escalation |
| Attacker moves from PC to server | Lateral Movement |
| Data sent to attacker's server | Exfiltration |
| Ransomware encrypts files | Impact |

### "Which CIA property?" — Fast Lookup

| Scenario | CIA |
|---|---|
| Data stolen/leaked | Confidentiality |
| Data modified/corrupted | Integrity |
| System down/files locked | Availability |
| Ransomware (no theft, just locked) | Availability |
| Ransomware + data stolen | Confidentiality + Availability |

### MITRE ATT&CK Levels Memory Aid
- **T**actics = **T**he WHY
- **Te**chniques = **Te**lls you HOW
- **Sub**-techniques = **Sub**set, more specific HOW
- **P**rocedures = **P**ractical real-world example

---

*Notes compiled from Weeks 1–4 lectures: Introduction to InfoSec, Threat Landscape & MITRE ATT&CK, Governance Policy & Compliance, Risk Management & Secure by Design.*
