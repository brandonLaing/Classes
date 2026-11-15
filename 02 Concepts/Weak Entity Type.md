---
type: concept
courses: [CS470]
aliases: ["Weak Entity", "Partial Key", "Identifying Relationship", "Owner Entity Type"]
tags: [database, design]
---
# Weak Entity Type

**In one sentence:** An entity type with no key of its own, identified by being related to an **owner** entity through an **identifying relationship**.

## Parts
| Term | Meaning |
|---|---|
| Owner (identifying) entity type | The strong entity it depends on (EMPLOYEE) |
| **Identifying relationship** | Links weak entity to owner (DEPENDENTS_OF) — double diamond |
| **Partial key** | Attribute that is unique only *within* one owner (Dependent_name) — dashed underline |

A weak entity always has **total participation** in its identifying relationship.

**Full key** = owner's key + partial key → (Essn, Dependent_name).

## Example
DEPENDENT in the [[COMPANY Database]]. Mapped to relations in [[Ch9 - Relational DB Design#9.4 Step 2 — Weak Entity Types|Ch9 step 2]].

## Related
- [[Entity Type]] · [[Ch3 - ER Model#7. Weak Entity Types|Ch3 §7]]
