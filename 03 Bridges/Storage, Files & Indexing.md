---
type: bridge
courses: [CS431, CS470]
---
# Storage, Files & Indexing

> **The shared idea:** data lives in fixed-size blocks on a slow device; everything above is about finding the right block with as few disk accesses as possible.

| Class | Focus | Notes |
|---|---|---|
| CS431 | Blocks, allocation (contiguous / linked / indexed), i-nodes, free space | [[File System]] |
| CS431 | Ordering disk requests (FCFS, SSTF, SCAN, LOOK) | [[Disk Scheduling]] |
| CS470 | Records, blocking factor, heap vs. sorted files, hashing, RAID, buffers | [[Ch16 - Disk Storage, Basic File Structures, and Hashing]] |
| CS470 | Cost of queries in block accesses; external sorting; joins | [[Ch18 - Algorithms for Query Processing and Optimization]] |

## Same idea
- **Disk as a block array** ([[File System#The Disk as a Block Array|CS431]]) ↔ **blocking and blocking factor** ([[Ch16 - Disk Storage, Basic File Structures, and Hashing#16.6 Blocking and Blocking Factor|CS470 §16.6]]).
- **HDD geometry** — seek time and rotational latency — drives both [[Disk Scheduling#HDD Physical Structure|disk scheduling]] and [[Ch16 - Disk Storage, Basic File Structures, and Hashing#16.3 Magnetic Disk Devices|DB file design]].
- **Buffering**: OS page cache ([[Virtual Memory]]) ↔ DBMS buffer manager ([[Ch16 - Disk Storage, Basic File Structures, and Hashing#16.4 Buffer Management|§16.4]]).
- **Indexed allocation / i-node** ≈ a tiny index structure — precursor to DB indexes.

## Where they differ
- The OS doesn't know what's *in* a file; the DB knows record structure and can hash or sort by key.
- DB query cost ([[Ch18 - Algorithms for Query Processing and Optimization#18.3 Measures of Query Cost|§18.3]]) is measured in block transfers — the same thing disk scheduling tries to minimize.

## Open questions
- Why do many DBMSs bypass the OS page cache (direct I/O)?

## Concept notes
[[Paging]] · [[Translation Lookaside Buffer]] · [[Fragmentation]] · [[Page Replacement]] · [[i-node]] · [[Database Catalog]] · [[Normalization]]
