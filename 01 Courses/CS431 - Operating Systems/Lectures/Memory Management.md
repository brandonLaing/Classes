---
tags: [CS431, operating-systems, memory-management, paging, segmentation, TLB, relocation, fragmentation, MMU, page-table, virtual-memory]
topic: Memory Management
type: lecture
course: CS431
---

# Memory Management

## What is Memory Management?

The OS must manage main memory — keeping track of which parts are in use, allocating memory to processes that need it, and deallocating it when they are done. The fundamental tension: a program's view of memory is simple and linear; physical memory is shared, fragmented, and finite. Everything in this topic follows from that gap.

**Three goals:**
- **Abstraction:** give each process the illusion of its own address space
- **Protection:** prevent processes from accessing each other's memory
- **Efficiency:** use physical memory well and translate addresses quickly

> [!note]
> 

---

## The Five Requirements

| Requirement | What it means |
|-------------|--------------|
| **1. Logical vs Physical** | The OS translates the address a program uses (logical) into where data actually sits in RAM (physical) |
| **2. Relocation** | A program may be loaded at any physical address; all its internal addresses must still work |
| **3. Protection** | A process must not be able to read or write another process's memory |
| **4. Sharing** | Multiple processes that use the same code (e.g., a DLL) should share one physical copy |
| **5. Physical Organization** | The OS must decide how to lay programs out in memory and handle gaps as they appear and disappear |

> [!note]
> 

> [!question]
> 

---

## Logical vs Physical Memory

The **MMU (Memory Management Unit)** is a hardware device that translates logical (virtual) addresses to physical addresses at runtime.

```
CPU → [logical address] → MMU → [physical address] → RAM
```

Every address a program generates is a **logical address**. The program never sees the physical address — the hardware translates it transparently on every single memory access.

> [!note]
> 

---

## The Program Transformation Pipeline

A program passes through several transformations before it runs in memory:

```
Source module
    ↓ (compiler)
Object module        ← machine code, unresolved external references
    ↓ (linker)
Load module          ← on disk; all references resolved; relocatable
    ↓ (loader)
Load module in memory ← placed at a specific physical address
    +
System libraries     ← linked in statically or dynamically at load/run time
```

The linker resolves references between modules. The loader places the finished load module into physical memory and performs any final address adjustment.

> [!note]
> 

---

## Relocation

When a program is placed in memory, all addresses in its instructions and data must reflect where it actually landed — not where the linker assumed it would go.

**Basic relocation:**
```
physical address = logical address + base register
Example: logical 346 + base 14000 = physical 14346
```

### Static vs Dynamic Relocation

| | Static Relocation | Dynamic Relocation |
|---|---|---|
| When | At load time — loader adjusts all addresses before execution begins | At runtime — hardware adds base register on every access |
| Load module changed? | Yes — addresses rewritten | No — module copied as-is |
| Flexibility | Low — once placed, cannot move | High — process can be moved; supports sharing |
| Hardware needed | None (loader does it) | Base register in hardware |

### Three-Register Relocation

For more flexible programs, three separate registers track different regions:

| Register | Covers |
|----------|--------|
| **CR** — Code Register | Code (text) segment |
| **DR** — Data Register | Data segment |
| **FR** — Frame Register | Stack/frame segment |

Each memory reference is automatically adjusted by the register corresponding to the region being accessed, allowing code, data, and stack to be placed independently in physical memory.

> [!note]
> 

> [!question]
> 

---

## Protection

To enforce that a process cannot access memory outside its own region, the hardware uses **base and bound (limit) registers**:

- **Base register:** lowest physical address the process may access
- **Bound register:** size of the process's region (or highest address)

On every memory access, the hardware checks:
```
base ≤ physical address < base + bound
```

If the check fails, the hardware raises an exception (segmentation fault). This is entirely automatic — the OS sets the registers on context switch, and the hardware enforces the rule on every access.

> [!note]
> 

---

## Sharing

When multiple processes run the same program (or share a library), there is no reason to store multiple physical copies of the read-only code. The OS can point multiple page table entries (or load-module sections) at the same physical frames.

**Dynamic Link Libraries (DLLs):** one physical copy of library code shared by all processes that use it. Each process has its own data, but the code section is shared. Both static and dynamic relocation support this.

> [!note]
> 

---

## Physical Organization — Fragmentation

When the OS manages memory as variable-size contiguous partitions, two kinds of wasted space emerge:

| Type | Cause | Effect |
|------|-------|--------|
| **Internal fragmentation** | Allocated block is larger than what was requested; the excess sits inside the partition | Space wasted within an allocated region — unusable by anyone |
| **External fragmentation** | Total free space is enough to satisfy a request, but it is split into small, non-contiguous holes | A process cannot be allocated memory even though enough bytes exist in total |

---

## Allocation Strategies

When a process requests memory, the OS must choose which free hole to use. Four classic strategies:

| Strategy | How It Works | Speed | Space Efficiency | Fragmentation Tendency |
|----------|-------------|-------|-----------------|----------------------|
| **First-Fit** | Allocates the first hole that fits | Fast | Moderate | External fragmentation early in memory |
| **Next-Fit** | Like First-Fit but resumes search from where the last allocation ended | Fast | Moderate | Fragmentation accumulates toward end |
| **Best-Fit** | Chooses the smallest hole that fits | Slow (must scan all) | Good initially | Creates many tiny unusable holes — ages badly |
| **Worst-Fit** | Allocates from the largest available hole | Slow | Poor | May leave usable holes; rarely used in practice |

**First-Fit is generally preferred** — it is fast and performs at least as well as the others in practice.

> [!note]
> 

> [!question]
> 

---

## Solutions to Fragmentation

### Swapping

**Swapping** temporarily removes a process from memory, saves it to disk (secondary storage), and reloads it later when needed.

- Frees up a contiguous region that can be reused
- Excessive swapping leads to **thrashing** — the OS spends more time swapping than running processes

```
Main Memory ←—— Swapped In ——— Secondary Memory
Main Memory ——— Swapped Out ——→ Secondary Memory
```

### Memory Compaction

**Compaction** shifts the contents of memory to consolidate all free space into a single large, contiguous block.

- Eliminates scattered holes by moving live processes
- Improves ability to satisfy large allocation requests
- Expensive: requires copying large amounts of data and updating all addresses

> [!note]
> 

---

## Paging

### Principles of Paging

Paging eliminates external fragmentation by making the unit of allocation **fixed-size**.

| Term | Definition |
|------|-----------|
| **Page** | A fixed-size contiguous block of a process's **logical** address space |
| **Page frame** | A fixed-size contiguous block of **physical** memory |
| **Page table** | A per-process mapping from page numbers to frame numbers |

Every page is the same size as every frame, so any page can go into any free frame. There is no contiguity requirement in physical memory — the OS simply assigns frames as they become available.

> [!note]
> 

### How Paging Translates Addresses

A logical address is a single binary number. The hardware splits it positionally into two fields:

```
logical address = [ page number p | offset w ]
```

**Translation steps:**
1. Given logical address, extract **p** (high bits) and **w** (low bits)
2. Use **p** to index the page table → retrieve frame number **f**
3. Physical address = (**f**, **w**): concatenate frame number and unchanged offset

```
p = logical_address >> k          # k = log2(page_size)
w = logical_address & (2^k - 1)   # low k bits
physical_address = (f << k) | w   # f = page_table[p]
```

**Why pages are always a power of two:** division and remainder become a shift and a mask — free in hardware, on the critical path of every memory reference. The offset **w** is never modified — it is copied straight through.

> [!note]
> 

### Address Translation Example

| Page size | Offset bits | Page number bits (32-bit address) |
|-----------|------------|----------------------------------|
| 1 KB = 2¹⁰ | 10 | 22 bits → ~4 million pages |
| **4 KB = 2¹²** | **12** | **20 bits → 1,048,576 pages** |
| 8 KB = 2¹³ | 13 | 19 bits → 524,288 pages |

**Worked example** — 16-bit logical addresses, 4 KB pages (12-bit offset), 1 MB physical memory (20-bit physical addresses, 256 frames):

| Page p | Valid | Frame f |
|--------|-------|---------|
| 0 | 1 | 0x07 |
| 1 | 1 | 0x2A |
| 2 | 1 | **0x13** |
| 3 | 0 | — |

**Translate LA = 0x2F1A:**
1. Split: 4 KB pages → 12-bit offset → low three hex digits. `0x2F1A → p = 0x2, w = 0xF1A`
2. Look up: page 2 is valid, frame **f = 0x13** (decimal 19)
3. Concatenate: `PA = 0x13F1A` — check: 19 × 4096 + 3866 = 77,824 + 3866 = 81,690 = 0x13F1A ✓

> [!question]
> 

### Bound Checking with Valid/Invalid Bits

Each page table entry carries a **valid/invalid bit**:
- **Valid:** the page is currently in memory and the frame number is meaningful
- **Invalid:** the page is not loaded (used by virtual memory) or the address is out of range — any access triggers a trap

### Limitations of Paging

**Internal fragmentation:** the last page of a process is rarely full.
- Page size 4 KB, process needs 10,000 bytes → needs 3 pages = 12,288 bytes → wastes **2,288 bytes**
- On average a process wastes half a page
- Smaller pages waste less but need a bigger page table (the trade-off)

**Large page tables:** every process needs its own page table in memory.

| Address space | Page size | Page table entries | Memory per process |
|--------------|-----------|-------------------|-------------------|
| 32-bit | 4 KB | 2²⁰ = 1,048,576 | **4 MB per process** |
| 32-bit | 8 KB | 2¹⁹ = 524,288 | 2 MB per process |
| 64-bit | 4 KB | 2⁵² entries | **16 petabytes per process** |

100 processes on a 32-bit machine with 4 KB pages need 400 MB of page tables before a single byte of program data is stored — and almost every entry is unused, because almost no process fills a 4 GB address space.

**Solutions:** Multilevel page tables, inverted page tables, TLBs.

> [!note]
> 

---

## Segmentation

### Principles of Segmentation

Segmentation takes the opposite approach from paging: instead of equal-sized units chosen by the OS, **segments** are variable-size units chosen by the programmer or compiler.

A program is naturally divided into logical regions:
- Code (text) segment
- Data segment
- Stack segment
- Heap segment

The OS tracks each segment in a **segment table** — one entry per segment, containing its **base address** and **size**.

### Translating Segmented Addresses

Logical address = **(segment number s, offset w)**

**Translation steps:**
1. Access segment table at entry **s** — retrieve base address **sa** and size **sze**
2. If **w ≥ sze** → illegal address → exception (cannot go past end of segment)
3. Physical address = **sa + w**

```
logical (s, w) → segment table[s] → (sa, sze) → check w < sze → physical = sa + w
```

> [!note]
> 

> [!question]
> 

---

## Segmentation vs Paging

**Neither replaces the other.** They solve different problems.

| Feature | Paging | Segmentation |
|---------|--------|-------------|
| **Unit size** | Fixed (OS chooses page size) | Variable (programmer/compiler chooses) |
| **Chosen by** | The OS — the program never sees a page boundary | The programmer or compiler — code, data, stack, heap |
| **Purpose** | Physical: make any process fit anywhere in memory | Logical: match the program's own structure |
| **Fragmentation** | **Internal** — the last page of a process is rarely full | **External** — variable-size holes appear between segments |
| **Protection** | Per-page read/write/execute bits | Per-segment, so stack, code, and heap can differ |
| **Address** | (p, w) — offset can never leave the page | (s, w) — offset must be checked against segment length |

> [!note]
> 

---

## Combining Segmentation with Paging

Get the benefits of both: segments for logical structure, pages for physical placement without external fragmentation.

**Structure:**
1. Divide the program into segments
2. Divide each segment into pages
3. Map pages to frames

**Address = (s, p, w)** — segment number, page number within segment, offset within page

**Translation pipeline:**
```
CPU → (s, p, w)
  → Segment Table[s] → get page table pointer PT and segment size sze
  → Check (p, w) ≥ sze → error if out of bounds
  → Page Table[p] → get frame number f
  → Physical address = (f, w)
```

**Overhead:** every process now has multiple page tables (one per segment), increasing memory usage for the tables themselves. The TLB mitigates this cost.

> [!note]
> 

---

## Translation Lookaside Buffer (TLB)

The fundamental problem with any page-table scheme: accessing the page table is a **memory access before every memory access**. Without a cache, every load and store takes at least twice as long.

The **TLB** is a small, fast, fully-associative hardware cache of recent page-table entries.

| Event | What happens | Memory accesses |
|-------|-------------|----------------|
| **TLB hit** | Frame number found in TLB → use it directly | **1** (data only) |
| **TLB miss** | Frame not in TLB → read page table from memory, load entry into TLB, then access data | **2** (page table + data) |

**Properties:**
- Typically 64 to 1,024 entries — far smaller than the page table
- Searched in parallel in one cycle (fully associative)
- Works because of **locality**: a program spends most of its time in a handful of pages, so a handful of TLB entries covers most references

**Context switch problem:** TLB entries belong to the running process. On a context switch:
- **Flush the TLB** — new process starts with all misses (cold start)
- **OR** tag entries with an **Address Space ID (ASID)** — entries from multiple processes coexist; no flush needed

> [!note]
> 

> [!question]
> 

---

## Summary

- **Memory management closes the gap** between a program's simple view and physical memory's shared, fragmented reality. The MMU translates every address transparently.
- **Five requirements drive the design:** logical/physical separation, relocation, protection, sharing, physical organization. Contiguous allocation meets them badly — every fit policy leaves external fragmentation, and compaction is the expensive cure.
- **Paging trades external fragmentation for internal.** Fixed-size pages fit any frame; external fragmentation disappears and the last page is partly wasted. Translation is a shift and a mask: p indexes the page table, w is copied through.
- **Segmentation matches the program's own structure.** Variable-size segments give per-segment protection and sharing, and bring external fragmentation back. Paging each segment gets both properties, at one page table per segment.
- **The TLB is what makes any of it affordable.** Without it, every memory reference costs two. With it, the common case costs one.

---

## Related Topics

| Topic | Link |
|-------|------|
| Virtual Memory | [[Virtual Memory]] |
| Processes & Threads | [[Processes, Threads & Resources]] |
| CPU Scheduling | [[CPU Scheduling]] |
