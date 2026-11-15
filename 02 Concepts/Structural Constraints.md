---
type: concept
courses: [CS470]
aliases: ["Cardinality Ratio", "Participation Constraint", "min-max Notation", "Structural Constraint", "Total Participation"]
tags: [database, design]
---
# Structural Constraints

**In one sentence:** The rules on a [[Relationship Type]] — **cardinality ratio** (how many) and **participation** (must every entity take part?) — or the combined **(min, max)** notation.

## Cardinality ratio (binary)
| Ratio | Example |
|---|---|
| 1:1 | EMPLOYEE *manages* DEPARTMENT |
| 1:N | DEPARTMENT *has* EMPLOYEEs |
| M:N | EMPLOYEE *works on* PROJECT |

## Participation
- **Total** (existence dependency) — every entity must participate → double line.
- **Partial** — some may not → single line.

## (min, max) notation
Each participant gets (min, max): min = 0 → partial, min ≥ 1 → total; max = 1 or N. Note: it's read the *opposite* way from the ratio labels.

## Related
- [[Ch3 - ER Model#5. Constraints on Relationships|Ch3 §5]] · [[ER Model]]
