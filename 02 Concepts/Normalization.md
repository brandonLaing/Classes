---
type: concept
courses: [CS470]
aliases: ["Normal Forms", "1NF", "2NF", "3NF", "BCNF", "Update Anomalies", "Denormalization"]
tags: [database, design]
---
# Normalization

**In one sentence:** Decomposing relations, guided by [[Functional Dependency|functional dependencies]] and keys, to remove redundancy and update anomalies.

## Normal forms
| Form | Rule |
|---|---|
| **1NF** | Atomic values only — no multivalued or nested attributes |
| **2NF** | 1NF + no non-prime attribute is **partially** dependent on a key |
| **3NF** | 2NF + no non-prime attribute is **transitively** dependent on a key |
| **BCNF** | For every non-trivial X → A, X is a superkey |
| **4NF** | No non-trivial multivalued dependencies except on superkeys |
| **5NF** | No join dependencies except those implied by keys |

## Why
Update anomalies — insertion, deletion and modification — plus wasted space. **Denormalization** deliberately goes back for read performance.

## Cross-class
Normalizing avoids storing the same fact twice — the same reason this vault keeps one concept note per idea and links to it from every class.

## Related
- [[Keys (Relational Model)]] · [[Ch14 - Normalization#14.13 Normal Form Summary Table|Ch14 summary]]
