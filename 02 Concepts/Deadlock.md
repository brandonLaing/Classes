---
type: concept
courses: [CS431, CS470]
aliases: [Deadlocks, Circular Wait]
tags: [concurrency]
---
# Deadlock

**In one sentence:** A set of processes (or transactions) each holding a resource another needs, so none can ever proceed — a circular wait.

## Four necessary conditions (Coffman)
1. Mutual exclusion
2. Hold and wait
3. No preemption
4. Circular wait

Break any one → no deadlock.

## How each class uses it
- **CS431** — processes and OS resources: [[Deadlocks#The Four Necessary Conditions|conditions]], [[Deadlocks#Resource Allocation Graphs|resource allocation graphs]], [[Deadlocks#The Banker's Algorithm|Banker's algorithm]], [[Deadlocks#Deadlock Recovery|recovery]]
- **CS470** — transactions and locks: [[Ch21 - Concurrency Control Techniques#21.3 Deadlock|Ch21 §21.3]] — conservative 2PL, lock ordering, wait-die, wound-wait

## Same idea, different vocabulary
| CS431 | CS470 |
|---|---|
| process | transaction |
| resource | lock on a data item |
| resource allocation graph | wait-for graph |
| kill a process | abort / roll back a transaction |
| resource ordering | lock ordering |

## Related
- [[Concurrency & Transactions]]
