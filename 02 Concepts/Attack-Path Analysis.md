---
type: concept
courses: [CS361]
aliases: ["Attack Path"]
tags: [security, process]
---
# Attack-Path Analysis

**In one sentence:** Tracing an attacker's steps through a system in order, tying each piece of evidence to a [[MITRE ATT&CK]] tactic to build a timeline.

## Tactic order
```
Initial Access → Persistence → Privilege Escalation → Defense Evasion → Lateral Movement → Exfiltration → Impact
```

## Example
| When | Evidence | Tactic | CIA hit |
|---|---|---|---|
| Mon | [[Phishing]] email → stolen credentials | Initial Access | C |
| Tue | New admin account `helpdesk99` | Persistence | |
| Wed | Malware renamed `svchost.exe` | Defense Evasion | |
| Thu | Login to a second server | Lateral Movement | |
| Fri | 10,000 HR records copied out | Exfiltration | C |
| Fri | Files encrypted, ransom note | Impact | A |

## Related
- [[Security Triage]] · [[CIA Triad]] · [[Quiz-StudyNotes#7. Attack-Path Analysis|study notes §7]]
