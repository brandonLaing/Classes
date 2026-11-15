---
type: bridge
courses: [CS431, CS470]
---
# Concurrency & Transactions

> **The shared idea:** many actors touching shared data at once need rules so the result is the same as if they had taken turns.

| Class | What it's called there | Notes |
|---|---|---|
| CS431 | Race conditions, critical sections, semaphores, monitors | [[Concurrency]] · [[Concurrency - MOC]] |
| CS431 | Deadlock | [[Deadlocks]] |
| CS470 | Transactions, schedules, serializability, isolation | [[Ch20 - Introduction to Transaction Processing]] |
| CS470 | Locking (2PL), timestamps, MVCC | [[Ch21 - Concurrency Control Techniques]] |

## Same idea
- A **race condition** (CS431) is the OS name for a **lost update / dirty read** (CS470 [[Ch20 - Introduction to Transaction Processing#20.4 Why Concurrency Control is Needed|§20.4]]).
- **Mutual exclusion on a critical section** ≈ **exclusive lock on a data item**.
- [[Deadlock]] appears in both, with the same four conditions.

## Where they differ
- OS protects *short* critical sections of code; a DB protects *long-running* transactions across many items.
- DBs add **recovery** (logs, rollback) so an aborted transaction leaves no trace — [[Ch20 - Introduction to Transaction Processing#20.5 Recovery Concepts|§20.5]]. OS synchronization has no built-in undo.
- DB correctness is defined as **serializability** ([[Ch20 - Introduction to Transaction Processing#20.11 Serializability|§20.11]]); OS correctness is the four critical-section properties ([[Concurrency#Critical Section|Critical Section]]).

## Open questions
- Is a DB lock manager implemented using OS mutexes/semaphores underneath?
- How does MVCC relate to copy-on-write in [[Virtual Memory]]?

## Concept notes
[[Race Condition]] · [[Critical Section]] · [[Semaphore]] · [[Monitor]] · [[Deadlock]] · [[Transaction]] · [[ACID Properties]] · [[Serializability]] · [[Two-Phase Locking]]
