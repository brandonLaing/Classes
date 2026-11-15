---
type: bridge
courses: [CS361, CS431, CS470, CS304]
---
# Security Across the Stack

> **The shared idea:** the same goals ([[CIA Triad]]) and the same tools ([[Access Control]], authentication, encryption) show up at every layer — organization, OS, database — plus the ethical question of what *should* be protected.

| Layer | Class | Focus | Notes |
|---|---|---|---|
| Organization & threats | CS361 | Business goals → processes → assets; NIST CSF; threat actors; MITRE ATT&CK; CVE/KEV | [[Week 1 - Cybersecurity Foundations & NIST CSF]] · [[Week 2 - Threat Landscape & MITRE ATT&CK]] · [[Quiz-StudyNotes]] |
| Operating system | CS431 | Malware, buffer overflows, authentication, access matrix | [[Security and Protection]] |
| Database | CS470 | DAC/MAC/RBAC, SQL injection, inference control, encryption | [[Ch30 - Database Security]] |
| Society | CS304 | Privacy, ethical theories applied to tech | [[CS304 - Computer Ethics]] |

## Same idea
- **Phishing** (CS361 [[Quiz-StudyNotes#3. Phishing — Social Engineering Attacks|§3]]) ↔ **spoofing & phishing** (CS431 [[Security and Protection#Deception: Spoofing and Phishing|Deception]]).
- **Configuration weaknesses** (CS361 [[Quiz-StudyNotes#5. Configuration Weaknesses|§5]]) ↔ default permissions / over-granted rights in DAC.
- **Injection**: buffer overflow (CS431 [[Security and Protection#Exploits: Buffer Overflow|Exploits]]) and SQL injection (CS470 [[Ch30 - Database Security#30.10 SQL Injection|§30.10]]) are both "data interpreted as code".

## Where they differ
- CS361 starts **top-down** from business goals; CS431/CS470 start **bottom-up** from mechanisms.
- CS470 adds **privacy vs. precision** and inference attacks on statistics — [[Ch30 - Database Security#30.11 Statistical Database Security and Inference Control|§30.11]].

## Open questions
- Where does each MITRE ATT&CK tactic land in the OS / DB mechanisms?

## Concept notes
[[CIA Triad]] · [[Access Control]] · [[Threat]] · [[Vulnerability]] · [[Exploit]] · [[Phishing]] · [[MITRE ATT&CK]] · [[SQL Injection]] · [[Kernel Mode and User Mode]] · [[Security Roles & Data Responsibilities]] · [[Social Contract Theory]]
