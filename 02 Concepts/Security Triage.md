---
type: concept
courses: [CS361]
aliases: ["Triage"]
tags: [security, process]
---
# Security Triage

**In one sentence:** Quickly examining a system to decide what's wrong, what's suspicious and how serious it is — like an ER doctor triaging patients.

## Checklist
| Look at | Suspicious signs |
|---|---|
| User accounts | New accounts (`helpdesk99`), odd hours, foreign IPs |
| Processes | System names running from the wrong place (`svchost.exe` in Downloads) → masquerading |
| Network | Unknown external IPs, large outbound transfers |
| File system | New executables in temp or user folders |
| Logs | Failed logins, disabled logging, gaps |
| Configuration | Default credentials, unneeded services, missing patches |

## Cross-class
Knowing where real processes live and what they run as is CS431 material → [[Processes, Threads & Resources]] and [[Security and Protection#Unix Permissions — ACL in Nine Bits|permissions]].

## Related
- [[Attack-Path Analysis]] · [[Quiz-StudyNotes#6. Security Triage|study notes §6]]
