---
tags: [CS431, operating-systems, memory-management, paging, segmentation, TLB, relocation, fragmentation, MMU, page-table, MOC]
topic: Memory Management
type: moc
course: CS431
---

# Memory Management — Map of Contents

## Core Concepts
- [[Memory Management#The Five Requirements|5 Requirements]]
- [[Memory Management#Logical vs Physical Memory|Logical vs Physical (MMU)]]
- [[Memory Management#The Program Transformation Pipeline|Program Transformation Pipeline]]
- [[Memory Management#Relocation|Relocation — Static vs Dynamic, Three Registers]]
- [[Memory Management#Protection|Protection — Base + Bound]]
- [[Memory Management#Physical Organization — Fragmentation|Fragmentation — Internal & External]]
- [[Memory Management#Allocation Strategies|Allocation Strategies (First/Next/Best/Worst-Fit)]]
- [[Memory Management#Solutions to Fragmentation|Swapping & Compaction]]
- [[Memory Management#Paging|Paging — Pages, Frames, Page Table]]
- [[Memory Management#How Paging Translates Addresses|Address Translation]]
- [[Memory Management#Limitations of Paging|Paging Limitations & Page Table Size]]
- [[Memory Management#Segmentation|Segmentation]]
- [[Memory Management#Segmentation vs Paging|Segmentation vs Paging]]
- [[Memory Management#Combining Segmentation with Paging|Combined Segmentation + Paging]]
- [[Memory Management#Translation Lookaside Buffer (TLB)|TLB]]

---

## 5 Requirements

| # | Requirement | Core problem |
|---|-------------|-------------|
| 1 | **Logical vs Physical** | Programs use virtual addresses; hardware translates to physical |
| 2 | **Relocation** | Process may land anywhere in physical memory; addresses must still work |
| 3 | **Protection** | Processes must not access each other's memory |
| 4 | **Sharing** | One physical copy of shared code (DLLs) for multiple processes |
| 5 | **Physical Organization** | Allocate/free memory efficiently; fight fragmentation |

---

## Static vs Dynamic Relocation

| | Static | Dynamic |
|--|--------|---------|
| When | Load time — loader rewrites addresses | Runtime — hardware adds base register every access |
| Load module changed? | Yes | No |
| Can process move? | No | Yes |
| Hardware needed | None | Base register |

**Three-register relocation:** CR (code), DR (data), FR (frame/stack) — each memory region gets its own base register, enabling independent placement.

---

## Allocation Strategies

| Strategy | Rule | Speed | Fragmentation |
|----------|------|-------|--------------|
| **First-Fit** | First hole that fits | Fast | External — early in memory |
| **Next-Fit** | First-Fit from last position | Fast | External — toward end |
| **Best-Fit** | Smallest hole that fits | Slow | Creates tiny unusable holes |
| **Worst-Fit** | Largest hole | Slow | May leave usable holes; rarely used |

First-Fit generally preferred in practice.

---

## Fragmentation Types

| Type | Cause | Where it wastes |
|------|-------|----------------|
| **Internal** | Allocated block > requested size | Inside the allocated region |
| **External** | Free space scattered across many small holes | Between allocated regions |

**Fixes:** swapping (move process to disk temporarily) · memory compaction (shift contents; expensive) · paging (eliminates external entirely) · segmentation (reduces internal)

---

## Paging Quick Reference

```
page size = 2^k bytes

p = logical_address >> k          # page number
w = logical_address & (2^k - 1)   # offset (low k bits)
physical_address = (f << k) | w   # f = page_table[p]
```

**Key insight:** only p is translated. w is copied through untouched.

| Page size | Offset bits | Pages in 32-bit space | Table size (4 B/entry) |
|-----------|------------|----------------------|----------------------|
| 1 KB | 10 | 4,194,304 | 16 MB |
| **4 KB** | **12** | **1,048,576** | **4 MB** |
| 8 KB | 13 | 524,288 | 2 MB |
| 4 KB (64-bit) | 12 | 2⁵² | 16 petabytes |

---

## Paging Worked Example

16-bit addresses · 4 KB pages · page table: p0→frame 0x07, p1→0x2A, p2→0x13, p3→invalid

**Translate 0x2F1A:**
1. Split: `p = 0x2, w = 0xF1A`
2. Look up: page 2 → frame `f = 0x13`
3. Concatenate: `PA = 0x13F1A` (= 19 × 4096 + 3866 = 81,690)

---

## Paging Limitations

| Limitation | Detail |
|-----------|--------|
| **Internal fragmentation** | Last page rarely full; avg. waste = half a page |
| **Large page tables** | 32-bit/4 KB = 4 MB per process; 64-bit = 16 PB per process |

Solutions: multilevel page tables · inverted page tables · **TLB**

---

## Segmentation Quick Reference

```
logical address = (s, w)

segment_table[s] = (sa, sze)   # base address, size
if w >= sze: error              # out-of-bounds check
physical = sa + w
```

| Segment | Typical contents |
|---------|----------------|
| 0 | Code (text) |
| 1 | Data |
| 2 | Stack |
| 3 | Heap |

---

## Segmentation vs Paging

| Feature | Paging | Segmentation |
|---------|--------|-------------|
| Unit size | Fixed | Variable |
| Chosen by | OS | Programmer/compiler |
| Purpose | Physical fit | Logical structure |
| Fragmentation | **Internal** | **External** |
| Protection | Per-page bits | Per-segment |
| Address | (p, w) — offset can't leave page | (s, w) — offset checked vs. segment length |

Neither replaces the other: paging solves a physical problem; segmentation exposes a logical structure.

---

## Combined Segmentation + Paging

```
Address = (s, p, w)

1. Segment Table[s] → page table pointer PT, segment size sze
2. Check (p,w) ≥ sze → error if out of bounds
3. Page Table[p] → frame number f
4. Physical address = (f, w)
```

Overhead: one page table **per segment** per process. TLB is essential to keep this affordable.

---

## TLB Quick Reference

| Event | Accesses | What happens |
|-------|----------|-------------|
| **Hit** | 1 (data) | Frame in TLB → use directly |
| **Miss** | 2 (page table + data) | Read page table → load entry → access data |

- Size: 64–1,024 entries; fully associative; searched in 1 cycle
- Works due to **locality** — most references hit the same handful of pages
- Context switch: **flush** TLB (cold start) or use **ASID** tags (entries coexist, no flush)

---

## Related Topics

| Topic | Link |
|-------|------|
| Virtual Memory | [[Virtual Memory]] |
| Processes & Threads | [[Processes, Threads & Resources]] |
| CPU Scheduling | [[CPU Scheduling]] |
