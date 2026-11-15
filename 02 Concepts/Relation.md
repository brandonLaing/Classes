---
type: concept
courses: [CS470]
aliases: ["Tuple", "Relation Schema", "Relation State", "Domain", "Degree", "Cardinality", "Table"]
tags: [database, relational]
---
# Relation

**In one sentence:** The relational model's table — a set of **tuples** (rows), each an ordered list of values drawn from the **domains** of its **attributes** (columns).

| Formal term | Informal | Meaning |
|---|---|---|
| Relation | Table | Set of tuples |
| Tuple | Row | One record |
| [[Attribute]] | Column header | Role played by a domain |
| **Domain** | Data type | Set of atomic values (e.g. 9-digit Ssn) |
| **Relation schema** R(A₁…Aₙ) | Table definition | Name + attributes — the intension |
| **Relation state** r(R) | Table contents | Current set of tuples — the extension |
| **Degree (arity)** | Number of columns | n |
| **Cardinality** | Number of rows | size of r(R) |

## Characteristics
- Tuples are **unordered** (it's a set) and **distinct**.
- Values are **atomic** (flat — no nested or multivalued).
- NULL = unknown or not applicable.

## Related
- [[Keys (Relational Model)]] · [[Relational Integrity Constraints]] · [[Ch5 - Relational Model#5.1 Relational Model Concepts|Ch5 §5.1]]
