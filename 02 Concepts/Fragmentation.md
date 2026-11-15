---
type: concept
courses: [CS431]
aliases: ["External Fragmentation", "Internal Fragmentation", "First-Fit", "Best-Fit"]
tags: [operating-systems, memory]
---
# Fragmentation

**In one sentence:** Wasted memory (or disk) space — either scattered free holes too small to use (**external**) or unused space inside allocated blocks (**internal**).

| Type | Cause | Seen with | Fix |
|---|---|---|---|
| External | Variable-size allocations leave holes | Segmentation, contiguous allocation | Compaction, [[Paging]] |
| Internal | Fixed-size blocks larger than needed | Paging, disk blocks | Smaller pages/blocks (more overhead) |

Allocation strategies for variable partitions: first-fit, next-fit, best-fit, worst-fit.

## Cross-class
Disk files have the same problem: contiguous allocation fragments → [[File System#Contiguous Allocation|File System]]; DB records vs. block size → [[Ch16 - Disk Storage, Basic File Structures, and Hashing#16.6 Blocking and Blocking Factor|CS470 blocking factor]].

## Related
- [[Memory Management#Physical Organization — Fragmentation|Memory Management]] · [[Memory Management#Allocation Strategies|allocation strategies]]
