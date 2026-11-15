---
type: concept
courses: [CS431]
aliases: ["Page Fault", "Demand Paging", "LRU", "Belady's Anomaly", "Thrashing"]
tags: [operating-systems, memory]
---
# Page Replacement

**In one sentence:** When a page fault occurs and memory is full, the OS must choose a victim page to evict — the goal is to minimize future page faults.

## Demand paging
Pages are loaded only when referenced; a reference to a non-resident page causes a **page fault** (a trap).

## Algorithms
| Algorithm | Evicts | Notes |
|---|---|---|
| **OPT** | Page not used for the longest time in the future | Optimal; needs the future — benchmark only |
| **FIFO** | Oldest loaded page | Simple; suffers **Belady's anomaly** (more frames → more faults) |
| **LRU** | Least recently used page | Good; expensive to implement exactly |
| LRU approximations (clock / second chance, aging) | Approximately LRU | What real systems use |

## Thrashing
Too little memory per process → constant faulting, CPU utilization collapses. Fix with load control (L = S model) or working-set allocation.

## Cross-class
DBMS buffer replacement faces the same choice → [[Ch16 - Disk Storage, Basic File Structures, and Hashing#16.4 Buffer Management|CS470]].

## Related
- [[Virtual Memory#Page Replacement Goal|Virtual Memory]] · [[Virtual Memory#Belady's Anomaly|Belady]] · [[Virtual Memory#Thrashing|Thrashing]]
