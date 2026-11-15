---
type: concept
courses: [CS470]
aliases: ["Integrity Constraints", "Domain Constraint", "Entity Integrity Constraint", "Referential Integrity Constraint", "Inherent Constraint", "Schema-Based Constraint", "Application Constraint"]
tags: [database, relational]
---
# Relational Integrity Constraints

**In one sentence:** Rules every valid database state must obey — built into the model, declared in the schema, or enforced by applications.

## Three kinds
| Kind | Where | Example |
|---|---|---|
| **Inherent** (implicit) | Built into the model | No duplicate tuples |
| **Schema-based** (explicit) | Declared in DDL | Domain, key, NOT NULL, entity & referential integrity |
| **Application-based** (semantic / business rules) | Enforced by programs or triggers | "Salary ≤ supervisor's salary" |

## Schema-based constraints
| Constraint | Rule |
|---|---|
| **Domain** | Every value is atomic and from the attribute's domain |
| **Key** | No two tuples share a key value ([[Keys (Relational Model)]]) |
| **Entity integrity** | Primary key values cannot be NULL |
| **Referential integrity** | A foreign key value must match an existing primary key in the referenced relation, or be NULL |

## Violations
How [[Relational Update Operations]] can break each one.

## Related
- [[Ch5 - Relational Model#5.3 Relational Model Constraints|Ch5 §5.3]] · [[Ch5 - Relational Model#5.6 Entity Integrity and Referential Integrity|§5.6]]
