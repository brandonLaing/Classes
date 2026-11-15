---
type: concept
courses: [CS361]
aliases: ["KEV", "Known Exploited Vulnerabilities"]
tags: [security]
---
# CISA KEV

**In one sentence:** CISA's Known Exploited Vulnerabilities catalog — a curated list of [[CVE|CVEs]] confirmed to be actively exploited by real attackers.

## Why it matters
- A small, critical subset of all CVEs — "what matters **now**."
- Each entry has a mandatory remediation due date for US federal agencies (strong advice for everyone).

## Workflow
```
Scanner finds CVE → in KEV? → yes: fix immediately
                            → no:  rank by CVSS × asset criticality
```

**Policy recommendation:** treat every KEV entry as top priority, and automate the KEV check in your tooling. Make sure the team knows the difference between "high-severity CVE" and "KEV entry."

## Related
- [[CVSS]] · [[Vulnerability Management]] · [[Week 2 - Threat Landscape & MITRE ATT&CK#Blended CVE → KEV workflow|Week 2]]
