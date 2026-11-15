---
type: concept
courses: [CS470]
aliases: ["Transactions", "Commit", "Rollback"]
tags: [database, transactions]
---
# Transaction

**In one sentence:** A logical unit of database processing — a sequence of reads and writes that must execute **all or nothing** and leave the database consistent.

## Key ideas
- Bounded by BEGIN and COMMIT (success) or ABORT/ROLLBACK (failure).
- Must satisfy the [[ACID Properties]].
- Many transactions run concurrently → need concurrency control ([[Serializability]], [[Two-Phase Locking]]).
- Failures are handled by recovery using the **system log**.

## States
Active → Partially committed → Committed · or → Failed → Terminated (see [[Ch20 - Introduction to Transaction Processing#20.6 Transaction States|§20.6]])

## Cross-class
A transaction in a DB is like a **critical section** in an OS — but with rollback → [[Concurrency & Transactions]].

## Related
- [[Ch20 - Introduction to Transaction Processing]] · [[Ch5 - Relational Model#5.9 The Transaction Concept|Ch5 §5.9]]
