---
tags: [CS431, operating-systems, virtual-memory, demand-paging, page-fault, page-replacement, OPT, FIFO, LRU, aging, second-chance, thrashing, working-set, frame-allocation, belady]
topic: Virtual Memory
type: lecture
course: CS431
---

# Virtual Memory

## What is Virtual Memory?

Virtual memory decouples the address space from the physical machine. A process can be larger than physical memory because **only the pages it is actively using need to be resident in RAM at any moment**. The rest stays on disk and is fetched on demand.

This extends paging: instead of requiring an entire process to be in memory before it can run, the OS brings pages in only when they are touched.

> [!note]
> 

---

## Demand Paging

### The Present Bit

Each page table entry contains a **present bit** (also called a valid bit):
- **1 (present):** the page is in a frame in physical memory — translate normally
- **0 (not present):** the page is on disk — accessing it triggers a **page fault**

The page table entry for a not-present page stores the disk address where the page lives, not a frame number.

### The Page Fault Handler — Six Steps

When the MMU sees a page table entry with present = 0, it raises a trap to the OS:

```
1. Trap to OS — save process state (PC, registers)
2. Determine which page was accessed (check saved PC / faulting address)
3. Locate page on disk (disk address in page table entry)
4. Find a free frame (or evict a page to make one)
5. Load the page from disk into the free frame; update page table entry
6. Restart the faulting instruction — now it will succeed
```

Step 4–5 is the expensive part: a disk access costs milliseconds.

> [!note]
> 

> [!question]
> 

### The Modified (Dirty) Bit

Each page table entry also carries a **modified bit** (dirty bit):
- Set to **1** whenever the process writes to the page
- **Clean page (modified = 0):** can be evicted without writing to disk — the disk copy is still valid
- **Dirty page (modified = 1):** must be written back to disk before eviction — the disk copy is stale

Minimising page writes is the second goal of replacement policy (after minimising faults), because a clean eviction costs one disk access; a dirty eviction costs two.

> [!note]
> 

---

## Reference Strings

A **reference string** is the ordered list of page numbers a process accesses over time. It is the input to any page replacement algorithm.

| Term | Meaning |
|------|---------|
| **Miss** | The accessed page is not resident — causes a page fault |
| **Hit** | The accessed page is already in a frame — no fault |

**General principle:** fewer frames → more misses → more page faults. The goal of replacement policy is to choose which page to evict so that future misses are minimised.

> [!note]
> 

---

## Page Replacement Goal

When a page fault occurs and no free frame is available, the OS must **evict** a page. The goals are:

1. **Minimise future page faults** — evict the page least likely to be needed soon
2. **Minimise disk writes** — prefer to evict clean pages; avoid writing dirty pages unnecessarily

Every replacement algorithm is evaluated against these two goals on a given reference string.

---

## OPT — The Optimal Algorithm

**Rule:** replace the page whose next use is furthest in the future.

```
Reference string: 2  3  2  1  5  2  4  5  3  2  5  2
Frames: 3

Access 1 → fault; Access 2 → fault; ...
When a fault occurs with full frames: evict whichever page is used furthest ahead.
Result: theoretical minimum number of faults on any reference string
```

**Properties:**
- Produces the minimum possible fault rate — the benchmark all other algorithms are measured against
- **Not implementable in practice** — requires knowledge of the future
- Used only as a lower bound for simulation studies

> [!note]
> 

> [!question]
> 

---

## FIFO — First-In, First-Out

**Rule:** always evict the page that has been in memory the longest (arrival order).

```
Track pages in a queue — oldest at the front.
On a fault with full frames: remove the page at the front; insert new page at back.
```

**Properties:**
- Simple; no hardware support needed — just a timestamp or queue pointer
- Uses arrival order, which has nothing to do with recency of use
- Subject to **Belady's anomaly**: more frames can produce more faults

**Example** (from lecture, 3 frames): 4 page faults on reference string 2 3 2 1 5 2 4 5 3 2 5 2

> [!note]
> 

---

## Belady's Anomaly

**Definition:** with FIFO replacement, adding more frames can *increase* the number of page faults on some reference strings.

**Lecture example** — reference string: `1 2 3 4 1 2 5 1 2 3 4 5`

| Frames | Page faults |
|--------|------------|
| 3 | **9** |
| 4 | **10** (more frames → more faults!) |

**Why it happens:** FIFO evicts by arrival order, not by use. Adding a frame changes *which* pages are oldest, and can displace pages that will be needed soon.

**Stack algorithms** (OPT, LRU) never exhibit Belady's anomaly: the set of pages resident with N+1 frames is always a superset of the set with N frames, so more frames can never increase faults.

> [!note]
> 

> [!question]
> 

---

## LRU — Least Recently Used

**Rule:** evict the page that has not been used for the longest time.

```
Maintain an ordered structure — on every access, move the accessed page to the "most recent" end.
On a fault with full frames: evict from the "least recent" end.
```

**Properties:**
- Approximates OPT closely (locality of reference makes recency a good predictor of future use)
- A **stack algorithm** — no Belady's anomaly
- More frames cannot hurt

**Example** (from lecture, same reference string, 3 frames): only **1 page fault** — significantly better than FIFO.

### Why LRU Is Impractical in Hardware

True LRU requires **timestamping every single memory access** and maintaining a full access history. On a modern CPU executing billions of instructions per second, this overhead is unacceptable. Real systems use hardware-assisted approximations instead.

> [!note]
> 

---

## Approximations of LRU

Both approaches use the **reference bit (r-bit)**: a hardware bit in the page table entry that the MMU sets to 1 whenever the page is accessed. Software periodically reads and resets it.

### Aging Algorithm

Gives each page an **aging register** — a multi-bit counter that summarises recent access history.

```
Periodically (e.g., every 20 ms):
  For each page:
    1. Shift aging register RIGHT by 1 bit
    2. OR the current r-bit into the leftmost (high) bit
    3. Clear the r-bit

On a page fault: evict the page with the SMALLEST aging register value.
```

**Intuition:** recent references appear in the high-order bits; older ones drift toward zero. A page not accessed for a long time has a very small register.

**Properties:**
- Fine-grained — each periodic tick records one bit of history
- Cheap: one shift and one OR per page per tick
- Naturally approximates LRU over time

> [!note]
> 

> [!question]
> 

### Second-Chance (Clock) Algorithm

A **coarse-grained** approximation of LRU. Pages are arranged in a circular list (the "clock"); a pointer scans around.

```
On a page fault (with full frames):
  Inspect the page at the clock hand:
    If r = 1: reset r to 0; advance hand (page gets a "second chance")
    If r = 0: evict this page; insert new page here; advance hand
```

**Intuition:** a page with r=1 was recently used — give it another pass. A page that has not been accessed since the last scan (r=0) is evicted.

**Properties:**
- Very cheap — only one bit of state per page
- Coarser than Aging (only distinguishes "referenced since last scan" from "not")
- Used in many real operating systems due to simplicity and low hardware cost

> [!note]
> 

---

## Frame Allocation

When multiple processes run simultaneously, the OS must decide **how many frames each process gets**.

### Allocation Strategies

| Strategy | Rule |
|----------|------|
| **Equal allocation** | Each of n processes gets M/n frames (M total frames), regardless of size |
| **Proportional allocation** | Frames distributed in proportion to process size — larger processes get more |
| **Priority-weighted** | Frames distributed by process priority — high-priority processes get more |

Every process also has a **hardware minimum**: the minimum number of frames it needs to execute one instruction without causing another immediate fault. (A single instruction can reference multiple operands — the minimum is at least that many.)

### Global vs. Local Replacement

| | Local Replacement | Global Replacement |
|--|------------------|--------------------|
| **What it means** | A faulting process can only evict one of its own pages | A faulting process can evict any frame, from any process |
| **Effect** | Each process's frame count is fixed | Frames flow to where demand is highest |
| **Risk** | Underutilised frames sit idle in a low-demand process | One process's heavy demand steals frames from others — a single process's shortage becomes everyone's |
| **Use** | More predictable per-process performance | Higher overall throughput; used by most real OSes |

> [!note]
> 

> [!question]
> 

---

## Thrashing

**Thrashing** occurs when the system spends more time handling page faults than doing useful computation.

**Cause:** a process's (or the system's combined) **working set** — the set of pages actively in use — exceeds the physical memory available to it. Every page needed is evicted before it can be reused.

```
Performance drops when:
  - Working set > available physical memory for that process
  - Too many processes compete for the same limited frames
```

The OS must balance **concurrency** (running many processes) against **memory needs** (each process needs enough frames to make progress).

> [!note]
> 

---

## Load Control — The L = S Model

A principled way to detect and respond to thrashing by comparing two rates:

- **L** — page fault rate (faults per unit time arriving at the paging device)
- **S** — page service rate (faults per unit time the paging device can handle)

| Condition | Interpretation | Action |
|-----------|---------------|--------|
| **L > S** | Faults are rare; paging device is idle; CPU waiting | **Admit another process** |
| **L = S** | Paging device just busy enough — peak throughput | Stay the course |
| **L < S** | Faults arrive faster than they can be served; queue growing | **Suspend a process** |

### The Collapse Trap

When L < S, CPU utilisation falls (processes are all waiting for disk). A naive scheduler reads low CPU utilisation as spare capacity and admits another process — which makes the situation worse. **Load control exists to break this loop**: when L < S, the correct action is to reduce load (suspend a process), not increase it.

```
CPU Utilisation
     |     *(peak: L = S)
     |   *   *
     |  *       * ← Thrashing zone (L < S)
     | *
     |*
     +-------------------→ Number of concurrent processes
           L>S      L<S
        (admit)  (suspend)
```

> [!note]
> 

> [!question]
> 

---

## Page Size Trade-offs

Choosing a page size involves a fundamental trade-off:

| | Small pages | Large pages |
|--|------------|-------------|
| **Internal fragmentation** | Less — last page is smaller | More — large last page mostly wasted |
| **Page table size** | Larger — more entries | Smaller — fewer entries |
| **Page faults** | More — each page covers less data | Fewer — each fault loads more data |
| **Disk transfer efficiency** | Less efficient per fault | More efficient per fault |

**In practice:** 4 KB is the near-universal default. Modern systems additionally support **huge pages** (2 MB and 1 GB) for workloads that touch large contiguous regions (databases, scientific computation) — they reduce TLB pressure and page-fault overhead at the cost of more internal fragmentation.

> [!note]
> 

---

## Summary

- **Virtual memory decouples the address space from the machine.** A process runs with only part of itself resident. Demand paging brings a page in when it is touched; a page fault is that event, and it costs a disk access.
- **Replacement policy decides which page leaves.** OPT is the unreachable benchmark. LRU approximates it well and is too costly to build exactly, so real systems use Aging or Second-Chance. FIFO evicts by arrival order, which is unrelated to use.
- **Belady's anomaly is FIFO's fatal flaw.** On one reference string FIFO takes 9 faults with 3 frames and 10 with 4. OPT and LRU are stack algorithms — more frames can only help.
- **Allocation decides how many frames each process gets.** Equal, proportional, or priority-weighted, with a hardware minimum. Global replacement moves frames to where demand is, but lets one process's shortage become everyone's.
- **Thrashing is a load problem, not a replacement problem.** No replacement algorithm can fix too many processes for the memory available. The L = S model, working set, and page-fault frequency all end in the same action: suspend a process.

---

## Related Topics

| Topic | Link |
|-------|------|
| Memory Management | [[Memory Management]] |
| Processes & Threads | [[Processes, Threads & Resources]] |
| CPU Scheduling | [[CPU Scheduling]] |
