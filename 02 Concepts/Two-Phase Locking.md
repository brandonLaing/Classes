---
type: concept
courses: [CS470]
aliases: ["2PL", "Strict 2PL", "Locking"]
tags: [database, transactions, concurrency]
---
# Two-Phase Locking

**In one sentence:** A locking protocol where each transaction first **acquires** locks (growing phase) and then **releases** them (shrinking phase), never acquiring after its first release — guaranteeing [[Serializability]].

## Variants
| Variant | Rule | Trade-off |
|---|---|---|
| Basic 2PL | Grow, then shrink | Can deadlock; cascading rollback |
| **Conservative** | Lock everything up front | Deadlock-free |
| **Strict** | Hold write locks until commit | No cascading rollback — most common |
| **Rigorous** | Hold all locks until commit | Simplest |

## Cross-class
A lock is an OS **mutex / binary semaphore** ([[Semaphore]]). 2PL can still [[Deadlock]], handled with wait-die / wound-wait.

## Related
- [[Ch21 - Concurrency Control Techniques#21.2 Two-Phase Locking (2PL)|Ch21 §21.2]] · [[Concurrency & Transactions]]
