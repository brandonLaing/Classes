---
type: concept
courses: [CS470]
aliases: ["Functional Dependencies", "FD", "Partial Dependency", "Transitive Dependency"]
tags: [database, design]
---
# Functional Dependency

**In one sentence:** X → Y means the values of attributes X uniquely determine the values of Y: any two tuples that agree on X must agree on Y.

## Examples (COMPANY)
- Ssn → Ename
- Pnumber → {Pname, Plocation}
- {Ssn, Pnumber} → Hours

## Types
| Type | Meaning |
|---|---|
| Trivial | Y ⊆ X |
| **Full** | Removing any attribute from X breaks it |
| **Partial** | Some proper subset of X also determines Y (violates 2NF) |
| **Transitive** | X → Z → Y via a non-key Z (violates 3NF) |

An FD is a property of the **schema's meaning**, not of one particular state.

## Related
- [[Normalization]] · [[Ch14 - Normalization#14.3 Functional Dependencies|Ch14 §14.3]]
