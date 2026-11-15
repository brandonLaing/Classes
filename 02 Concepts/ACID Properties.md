---
type: concept
courses: [CS470]
aliases: ["ACID", "Atomicity", "Isolation", "Durability"]
tags: [database, transactions]
---
# ACID Properties

**In one sentence:** The four guarantees every [[Transaction]] must provide: **Atomicity, Consistency, Isolation, Durability**.

| Property | Meaning | Enforced by |
|---|---|---|
| **Atomicity** | All or nothing | Recovery system |
| **Consistency** | Moves the DB from one valid state to another | Application logic + constraints |
| **Isolation** | Intermediate results invisible to other transactions | Concurrency control |
| **Durability** | Committed changes survive failures | Recovery (log + checkpoints) |

## Cross-class
- **Isolation** is the DB name for **mutual exclusion** ([[Concurrency#Critical Section|CS431]]).
- **Integrity** in the [[CIA Triad]] is a security goal; **consistency** here is a correctness goal — related but different.

## Related
- [[Ch20 - Introduction to Transaction Processing#20.8 ACID Properties|Ch20 §20.8]] · [[Concurrency & Transactions]]
