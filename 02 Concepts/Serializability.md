---
type: concept
courses: [CS470]
aliases: ["Conflict Serializability", "Precedence Graph", "Serializable Schedule"]
tags: [database, transactions]
---
# Serializability

**In one sentence:** A concurrent schedule is correct if it's equivalent to some **serial** schedule (transactions run one after another).

## Kinds
- **Conflict serializable** — can be turned into a serial schedule by swapping non-conflicting operations. Test: build a **precedence (serialization) graph**; no cycle ⇒ conflict serializable.
- **View serializable** — weaker, harder to test.

Two operations **conflict** if they're from different transactions, access the same item, and at least one is a write.

## In practice
DBMSs don't test schedules after the fact — they use protocols that guarantee serializability, like [[Two-Phase Locking]].

## Cross-class
A cycle in the precedence graph is like a cycle in a resource allocation graph → [[Deadlock]].

## Related
- [[Ch20 - Introduction to Transaction Processing#20.11 Serializability|Ch20 §20.11]] · [[Ch20 - Introduction to Transaction Processing#20.12 Serialization (Precedence) Graphs|§20.12]] · [[Concurrency & Transactions]]
