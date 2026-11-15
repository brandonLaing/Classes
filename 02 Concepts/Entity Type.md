---
type: concept
courses: [CS470]
aliases: ["Entity Set", "Entity", "Key Attribute", "Strong Entity"]
tags: [database, design]
---
# Entity Type

**In one sentence:** A set of entities that share the same attributes (e.g. EMPLOYEE); the **entity set** is the collection of all such entities currently in the database.

| Term | Meaning |
|---|---|
| Entity | A thing in the miniworld with independent existence (a particular employee) |
| Entity type | The "schema" — name + attributes (EMPLOYEE) |
| Entity set / collection | The current entities of that type (the "state") |
| **Key attribute** | Attribute whose values are distinct for each entity (Ssn); underlined in ER diagrams |

An entity type can have more than one key; a composite key must be minimal.

## Strong vs. weak
A strong entity type has its own key; a [[Weak Entity Type]] doesn't.

## Related
- [[ER Model]] · [[Attribute]] · [[Ch3 - ER Model#2. Entities and Entity Types|Ch3 §2]]
