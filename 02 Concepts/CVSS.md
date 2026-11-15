---
type: concept
courses: [CS361]
aliases: ["Common Vulnerability Scoring System"]
tags: [security]
---
# CVSS

**In one sentence:** The Common Vulnerability Scoring System — an open standard that rates a vulnerability's **technical severity** from 0.0 to 10.0.

| Score | Rating |
|---|---|
| 0.1–3.9 | Low |
| 4.0–6.9 | Medium |
| 7.0–8.9 | High |
| 9.0–10.0 | Critical |

> [!warning] Severity ≠ risk
> A 9.8 CVSS on a lab machine may matter less than a 7.5 that's in the [[CISA KEV]] catalog and sits on a payment server. Prioritize with severity **and** exploitability **and** asset criticality.

## Related
- [[CVE]] · [[Vulnerability Management]]
