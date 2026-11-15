---
type: concept
courses: [CS431, CS470, CS361]
aliases: [DAC, MAC, RBAC, Authorization]
tags: [security]
---
# Access Control

**In one sentence:** Deciding which subjects (users, processes, roles) may perform which operations on which objects — and who gets to set those rules.

## The three policy models
| Model | Who decides | Weakness / trade-off |
|---|---|---|
| **DAC** — Discretionary | The object's owner | A program you run inherits all your rights (Trojans) |
| **MAC** — Mandatory | A central authority via security labels | Rigid; users cannot share |
| **RBAC** — Role-Based | Rights attach to roles; users get roles | Needs careful role design |

## How each class uses it
- **CS431** — protecting files and processes: [[Security and Protection#The Access Matrix|Access Matrix]], [[Security and Protection#Unix Permissions — ACL in Nine Bits|Unix permissions]], [[Security and Protection#Who Sets the Policy? DAC, MAC, RBAC|DAC / MAC / RBAC]]
- **CS470** — protecting tables and rows: [[Ch30 - Database Security#30.6 Discretionary Access Control (DAC)|DAC with GRANT/REVOKE]], [[Ch30 - Database Security#30.7 Mandatory Access Control (MAC)|MAC]], [[Ch30 - Database Security#30.8 Role-Based Access Control (RBAC)|RBAC]], [[Ch30 - Database Security#30.9 Label-Based (Row-Level) Security|row-level security]]
- **CS361** — authentication vs. authorization ([[CS361 2026-08-25]])

## Related
- [[CIA Triad]] · [[Security Across the Stack]]
