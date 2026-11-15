---
type: concept
courses: [CS361]
aliases: ["ATT&CK", "MITRE ATTACK", "Kill Chain"]
tags: [security, framework]
---
# MITRE ATT&CK

**In one sentence:** MITRE's Adversarial Tactics, Techniques, and Common Knowledge — a global knowledge base of real attacker behavior used as a common language for defenders.

## Structure
A matrix: **tactics** are the columns (the attacker's goals); **techniques** fill each column (how they achieve them) → [[TTPs]].

Common tactic order (see [[Attack-Path Analysis]]):
```
Initial Access → Persistence → Privilege Escalation → Defense Evasion → Lateral Movement → Exfiltration → Impact
```

## Uses
| Use | How |
|---|---|
| Threat intelligence | Standard way to describe campaigns |
| Gap analysis | Map controls onto the matrix to find blind spots |
| Threat hunting | Search logs for specific techniques |
| Red teaming | Emulate real adversaries |

## Versions
Enterprise · Mobile · ICS

## Cross-class
The same "known behaviors" idea shows up in LLM security: [[AI Agent|agents]] that take actions can be mapped to attacker tactics too.

## Related
- [[Week 2 - Threat Landscape & MITRE ATT&CK#MITRE ATT&CK|Week 2]] · [[Quiz-StudyNotes#4. MITRE ATT&CK Framework|study notes §4]]
