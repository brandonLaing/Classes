---
type: concept
courses: [CS431]
aliases: ["Page Table", "Pages and Frames"]
tags: [operating-systems, memory]
---
# Paging

**In one sentence:** Memory management that splits a process's logical memory into fixed-size **pages** and physical memory into same-size **frames**, mapped through a **page table**.

## Address translation
```
logical address = (page number p, offset d)
frame f = page_table[p]
physical address = f × page_size + d
```

## Trade-offs
- ✅ No external fragmentation; easy allocation
- ❌ Internal fragmentation (last page partly empty); page-table size; extra memory access per lookup → [[Translation Lookaside Buffer]]

## Paging vs. segmentation
Segmentation uses variable-size logical units (code, stack); paging uses fixed-size blocks. Many systems combine them.

## Cross-class
Fixed-size pages ↔ fixed-size **disk blocks** in file systems and databases → [[Storage, Files & Indexing]].

## Related
- [[Memory Management#Paging|Memory Management]] · [[Virtual Memory]] · [[Fragmentation]]
