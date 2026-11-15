---
type: concept
courses: [CS431]
aliases: ["Critical Sections", "Mutual Exclusion", "Mutex"]
tags: [operating-systems, concurrency]
---
# Critical Section

**In one sentence:** The part of a program that touches shared data and so must never be executed by two processes at once.

## Correctness properties
| Property | Meaning |
|---|---|
| **Mutual exclusion** | At most one process in the CS |
| **No lockout** | Every request is eventually granted |
| **No starvation** | Long-waiting processes eventually get in (stronger) |
| **No deadlock** | The system as a whole keeps progressing |

## Solutions, low → high level
Peterson's algorithm (software, 2 processes) → Test-and-Set (hardware, busy-waits) → [[Semaphore]] (blocks) → [[Monitor]] (language-level).

## Cross-class
A DB [[Transaction]] is a critical section with rollback; **Isolation** in [[ACID Properties]] is mutual exclusion.

## Related
- [[Concurrency#Critical Section|Concurrency]] · [[Race Condition]]
