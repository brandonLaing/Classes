---
type: concept
courses: [CS470]
aliases: ["Relationship", "Relationship Set", "Recursive Relationship"]
tags: [database, design]
---
# Relationship Type

**In one sentence:** An association among entity types (e.g. WORKS_FOR between EMPLOYEE and DEPARTMENT); the relationship set is the current set of such associations.

## Properties
- **Degree** — number of participating entity types (binary = 2, ternary = 3).
- **Role names** — what each participant does; required for **recursive** relationships (SUPERVISION: supervisor/supervisee, both EMPLOYEE).
- Relationships can have their own attributes (Hours on WORKS_ON).
- Constrained by [[Structural Constraints]].

## Design choice
Attribute or relationship? If it refers to another entity type, make it a relationship.

## Related
- [[ER Model]] · [[Ch3 - ER Model#4. Relationship Types and Sets|Ch3 §4]] · mapping in [[Ch9 - Relational DB Design]]
