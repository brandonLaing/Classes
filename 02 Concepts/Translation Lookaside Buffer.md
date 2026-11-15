---
type: concept
courses: [CS431]
aliases: ["TLB"]
tags: [operating-systems, memory]
---
# Translation Lookaside Buffer

**In one sentence:** A small, fast hardware cache of recent page-table entries so most address translations skip the extra memory access.

## How it works
1. Look up page number in the TLB.
2. **Hit** → frame number immediately.
3. **Miss** → read page table in memory, then cache the entry.

Effective access time ≈ hit ratio × (TLB + memory) + miss ratio × (TLB + 2 × memory). Locality makes hit ratios high.

## Cross-class
Same idea as the DBMS buffer pool keeping hot blocks in memory → [[Ch16 - Disk Storage, Basic File Structures, and Hashing#16.4 Buffer Management|CS470 §16.4]]; and as a KV-cache in LLM inference.

## Related
- [[Memory Management#Translation Lookaside Buffer (TLB)|Memory Management]] · [[Paging]]
