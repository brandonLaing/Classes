---
type: concept
courses: [CS361, CS431, CS470]
aliases: [Confidentiality Integrity Availability, CIA]
tags: [security, fundamentals]
---
# CIA Triad

**In one sentence:** The three properties every security decision is measured against — **Confidentiality**, **Integrity**, **Availability**.

| Property | Means | Violated when |
|---|---|---|
| Confidentiality | Only authorized parties can read data | Data is disclosed to the wrong party |
| Integrity | Data is accurate and unmodified | Data is altered without authorization |
| Availability | Data and systems are usable when needed | Service is disrupted (e.g. DoS, ransomware) |

## How each class uses it
- **CS361** — the foundation of infosec ([[Week 1 - Cybersecurity Foundations & NIST CSF#The C.I.A. Triad|Week 1]], expanded into [[Critical Characteristics of Information]]); first day of class ([[CS361 2026-08-25]]) and [[Quiz-StudyNotes#1. CIA Triad — The Foundation of InfoSec|Quiz Study Notes §1]]
- **CS431** — the OS's security goals: [[Security and Protection#The CIA Triad — Security's Core Goals|Security and Protection → CIA Triad]]
- **CS470** — database security threats map onto loss of confidentiality, integrity and availability: [[Ch30 - Database Security]]

## Related
- [[Access Control]] · [[Security Across the Stack]]
