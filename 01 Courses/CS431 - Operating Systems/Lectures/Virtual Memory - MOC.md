---
tags: [CS431, operating-systems, virtual-memory, demand-paging, page-fault, page-replacement, OPT, FIFO, LRU, aging, second-chance, thrashing, belady, MOC]
topic: Virtual Memory
type: moc
course: CS431
---

# Virtual Memory — Map of Contents

## Core Concepts
- [[Virtual Memory#What is Virtual Memory?|Virtual Memory Overview]]
- [[Virtual Memory#Demand Paging|Demand Paging — Present Bit & Page Fault 6 Steps]]
- [[Virtual Memory#The Modified Dirty Bit|Modified/Dirty Bit]]
- [[Virtual Memory#Reference Strings|Reference Strings — Miss vs. Hit]]
- [[Virtual Memory#OPT — The Optimal Algorithm|OPT — Optimal (Benchmark)]]
- [[Virtual Memory#FIFO — First-In First-Out|FIFO]]
- [[Virtual Memory#Beladys Anomaly|Belady's Anomaly]]
- [[Virtual Memory#LRU — Least Recently Used|LRU]]
- [[Virtual Memory#Aging Algorithm|Aging Algorithm (LRU Approx.)]]
- [[Virtual Memory#Second-Chance Clock Algorithm|Second-Chance / Clock (LRU Approx.)]]
- [[Virtual Memory#Frame Allocation|Frame Allocation Strategies]]
- [[Virtual Memory#Thrashing|Thrashing]]
- [[Virtual Memory#Load Control — The L = S Model|L = S Load Control Model]]
- [[Virtual Memory#Page Size Trade-offs|Page Size Trade-offs]]

---

## Page Fault — Six Steps

```
1. Trap to OS — save process state
2. Determine which page was accessed
3. Locate page on disk
4. Find/evict a frame
5. Load page → update page table entry
6. Restart faulting instruction
```

---

## Page Table Entry Bits

| Bit | Name | Meaning |
|-----|------|---------|
| P | Present | 1 = in a frame; 0 = on disk → fault |
| M | Modified/Dirty | 1 = written; must write to disk on eviction |

---

## Replacement Algorithm Comparison

| Algorithm | Rule | Belady's? | Practical? | Notes |
|-----------|------|-----------|-----------|-------|
| **OPT** | Replace page used furthest in future | No | No | Benchmark only |
| **FIFO** | Replace oldest (arrival order) | **Yes** | Yes | Arrival ≠ recency |
| **LRU** | Replace least recently used | No | No | Stack algo; approx. in practice |
| **Aging** | Shift r-bit into aging register; evict smallest | No | Yes | Fine-grained; common |
| **Second-Chance** | r=1 → reset + skip; r=0 → evict | No | Yes | Coarse; very cheap |

**Stack algorithms** (OPT, LRU): more frames can never increase faults.

---

## Belady's Anomaly — Lecture Example

Reference string: `1 2 3 4 1 2 5 1 2 3 4 5`

| Frames | FIFO faults |
|--------|------------|
| 3 | **9** |
| 4 | **10** ← more frames, more faults |

OPT and LRU never exhibit this.

---

## Aging Algorithm (Pseudocode)

```
Every periodic tick:
  For each page:
    aging_reg >>= 1            # shift right
    aging_reg |= (r_bit << MSB)  # OR r-bit into high bit
    r_bit = 0                  # clear r-bit

On fault: evict page with SMALLEST aging register
```

---

## Second-Chance Algorithm

```
Clock hand scans circular list of pages:
  If r = 1 → set r = 0; advance hand (second chance)
  If r = 0 → EVICT this page; place new page here; advance
```

Coarser than Aging; only distinguishes accessed vs. not-since-last-scan.

---

## Frame Allocation Strategies

| Strategy | Rule |
|----------|------|
| **Equal** | M frames / n processes (ignores size) |
| **Proportional** | Frames ∝ process size |
| **Priority-weighted** | Frames ∝ process priority |

**Hardware minimum:** each process needs at least enough frames to execute one instruction without immediately re-faulting.

| Policy | Description | Risk |
|--------|-------------|------|
| **Local replacement** | Fault replaces own pages only; frame count fixed | Idle frames in low-demand processes |
| **Global replacement** | Fault can evict any frame, any process | One process's shortage spreads system-wide |

---

## Thrashing

**Cause:** Working set > physical memory available.

**Signal:** CPU utilisation falls while disk is busy — processes all waiting on page faults, not running.

**Fix:** reduce load — suspend a process. No replacement algorithm alone can fix thrashing.

---

## L = S Load Control Model

| Condition | Meaning | Action |
|-----------|---------|--------|
| **L > S** | Paging device idle; faults rare | Admit another process |
| **L = S** | Peak throughput | Hold |
| **L < S** | Faults faster than serviced; queue grows | **Suspend a process** |

**The trap:** L < S → CPU utilisation drops → scheduler admits more → worse. Load control breaks the loop.

---

## Page Size Trade-offs

| | Small pages | Large pages |
|--|------------|-------------|
| Internal fragmentation | Less | More |
| Page table size | Larger | Smaller |
| Page faults | More | Fewer |

**Practice:** 4 KB default. Huge pages (2 MB, 1 GB) for workloads touching large contiguous regions.

---

## Related Topics

| Topic | Link |
|-------|------|
| Memory Management | [[Memory Management]] |
| Processes & Threads | [[Processes, Threads & Resources]] |
| CPU Scheduling | [[CPU Scheduling]] |
