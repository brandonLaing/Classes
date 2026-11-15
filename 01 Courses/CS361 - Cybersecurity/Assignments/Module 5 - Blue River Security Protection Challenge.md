---
type: assignment
course: CS361
status: draft
points: 20
submission: Canvas — one report per group
---
# Module 5 — Blue River Security Protection Challenge
*Group activity · 20 pts · submit one report per group via Canvas* · [[CS361 - Cybersecurity]]

> [!todo] Before submitting
> - [ ] Add all group member names, team #, section, and date to the Team Information table
> - [ ] Group reviews wording and ticks "All team members reviewed"
> - [ ] Submit on Canvas

**Report:** [[Blue_River_Report.docx]]

## The scenario
Blue River Accounting Services: a 35-person firm doing payroll, accounting and client financial records. Two-person IT team, **$20,000** quarterly budget, and the payroll/accounting service **can't be down for more than 15 minutes during business hours**.

## Our decisions
**Top 3 [[Risk|risks]]**
1. **R1** — password-only VPN while staff are being hit by [[Phishing]] (Critical, actively exploited)
2. **R3** — backups online and never restore-tested (ransomware could take out the recovery path)
3. **R4** — admin uses the same privileged account for email/web ([[Access Control]] / least privilege)

**$19,000 / $20,000 plan**
| Control | Cost | Risk | Role | Where it breaks the attack path |
|---|---|---|---|---|
| MFA for VPN/remote access | $5,000 | R1 | Prevent | stolen password → VPN login |
| Immutable/offline backups + restore testing | $7,000 | R3 | Recover | encrypt data + backups → no recovery |
| Separate privileged accounts | $4,000 | R4 | Prevent | phished user → admin rights |
| Phishing/awareness training | $3,000 | R1, R4 | Prevent / Detect | phishing email → credentials entered |

**Deferred:** endpoint detection + monitoring ($6k, R6), plus segmentation (R2) and the web-server rebuild (R5). Stopgaps: daily manual log review and firewall rules blocking guest Wi-Fi from internal networks.

## Threat-protection model (R1), short version
[[Attack-Path Analysis|Attack path]]: phish → stolen VPN password → internal access → admin takeover → ransomware on file server + backups → payroll halted.
- **Prevent:** MFA (number matching), training, separate admin accounts
- **Detect:** daily VPN/M365 sign-in log review, users report phish/unexpected MFA prompts, alerts on direct-deposit changes
- **Respond:** disable account, revoke sessions, reset + re-enroll MFA, isolate laptop
- **Recover:** reverse payroll changes, restore from immutable backup, reimage
- **Verify:** password-only VPN login is denied; 100% MFA enrollment report; phishing-simulation rates
- **Residual:** MFA fatigue, session-cookie theft, compromised laptop; detection is still manual
- [[NIST CSF 2.0]] functions: Govern, Identify, Protect, Detect, Respond, Recover

## 15-minute availability constraint
Controls stay the same; **how we roll them out** changes: staged rollout after hours, avoiding payroll days, a rollback under 5 minutes, a break-glass admin account, and restore tests on an isolated system. If MFA can't be enforced right away, the stopgaps are password resets, device and country restrictions, and twice-daily log review.

## Concepts used
[[Risk]] · [[Threat]] · [[Vulnerability]] · [[Phishing]] · [[Attack-Path Analysis]] · [[Access Control]] · [[NIST CSF 2.0]] · [[Threat Actor]]
