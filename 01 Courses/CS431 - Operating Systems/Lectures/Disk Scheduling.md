---
tags: [CS431, operating-systems, disk-scheduling, HDD, FCFS, SSTF, SCAN, C-SCAN, LOOK, C-LOOK, seek-time, throughput]
topic: Disk Scheduling
type: lecture
course: CS431
---

# Disk Scheduling

## Why Disk Scheduling?

A **Hard Disk Drive (HDD)** has physical moving parts: a read/write head that must physically travel to the right track and then wait for the right sector to spin underneath it. The mechanical latency this introduces is orders of magnitude slower than CPU speeds — which is why the OS must intelligently order disk requests.

**SSDs** have no moving parts. Scheduling is less critical, but still beneficial for batching and wear levelling.

> [!note]
> 

---

## HDD Physical Structure

A disk is a stack of platters, each with two surfaces. Data is organised as:

- **Tracks** — concentric circular paths on each surface
- **Sectors** — the smallest addressable unit; a slice of a track (typically 512 B or 4 KB)
- **Read/write head** — moves radially across the surface; one head per surface, all heads move together

### The Three Components of Disk Access Time

```
Access Time = Seek Time + Rotational Delay + Transfer Time
```

| Component | What it is | Typical value (7200 RPM) |
|-----------|-----------|--------------------------|
| **Seek time** | Time for the head to move to the target track | ~9 ms average |
| **Rotational delay** | Time for the target sector to spin under the head | ~4.17 ms average (half revolution) |
| **Transfer time** | Time to read/write the sector as it passes | ~0.04 ms |

**Seek time dominates** — roughly **68%** of total access time on a typical 7200 RPM drive.

> [!note]
> 

> [!question]
> 

### Random vs. Sequential Performance

| Access Pattern | Effective throughput |
|---------------|---------------------|
| Random (1 sector/seek) | ~0.31 MB/s |
| Sequential (full tracks) | ~100 MB/s |

The ~320× difference is entirely explained by seek and rotational latency. Sequential I/O amortises the mechanical cost over many transferred bytes.

> [!note]
> 

---

## What Disk Scheduling Optimises

The disk scheduler sits between the process making I/O requests and the hardware. It reorders pending requests to:

1. **Minimise head movement** — fewer tracks traversed → lower seek time
2. **Improve throughput** — more requests served per second
3. **Ensure fairness** — no request waits indefinitely (starvation prevention)

The trade-off is always between **efficiency** (minimise movement) and **fairness** (every request eventually served).

> [!note]
> 

---

## Reference Example

All six algorithms below use the same scenario:

- **Disk tracks:** 0–199
- **Initial head position:** 53
- **Request queue (arrival order):** 98, 183, 37, 122, 14, 124, 65, 67
- **Head moving toward higher tracks** at start (for directional algorithms)

---

## FCFS — First-Come, First-Served

**Rule:** service requests in the order they arrive in the queue.

```
Head: 53 → 98 → 183 → 37 → 122 → 14 → 124 → 65 → 67
Total head movement: 640 tracks
```

**Properties:**

| Property | Value |
|----------|-------|
| Algorithm | Arrival order |
| Total movement | 640 tracks |
| Fairness | Perfect — no starvation |
| Starvation | None |
| Efficiency | Poor — head thrashes back and forth |
| Best use | Light loads; sequential workloads |

> [!note]
> 

> [!question]
> 

---

## SSTF — Shortest Seek Time First

**Rule:** always service the pending request closest to the current head position.

```
Head: 53 → 65 → 67 → 37 → 14 → 98 → 122 → 124 → 183
Total head movement: 236 tracks
```

**Properties:**

| Property | Value |
|----------|-------|
| Algorithm | Greedy — nearest neighbour |
| Total movement | 236 tracks |
| Fairness | Biased toward middle of disk |
| Starvation | Real risk for requests far from cluster |
| Efficiency | Much better than FCFS |
| Best use | Low concurrency; with aging to prevent starvation |

**Starvation mechanism:** if new requests keep arriving near the current head position, a distant request never gets served.

> [!note]
> 

> [!question]
> 

---

## SCAN — The Elevator Algorithm

**Rule:** the head sweeps in one direction, servicing all requests it passes; when it reaches the **physical end of the disk**, it reverses and sweeps back.

```
Head: 53 → 37 → 14 → 0 (end) → 65 → 67 → 98 → 122 → 124 → 183
Total head movement: 236 tracks
```

*(Head travels down to track 0, then sweeps up through all remaining requests.)*

**Properties:**

| Property | Value |
|----------|-------|
| Algorithm | Bidirectional sweep to physical ends |
| Total movement | 236 tracks |
| Fairness | No starvation; favours middle tracks |
| Starvation | None |
| Weakness | Wastes travel to physical end even with no requests there |
| Best use | Classic; basis for LOOK |

**Why middle tracks are favoured:** tracks near the middle are passed twice per sweep (once going each way), while tracks near the ends are passed only once.

> [!note]
> 

> [!question]
> 

---

## C-SCAN — Circular SCAN

**Rule:** the head sweeps in **one direction only**, servicing requests. When it reaches the **physical end**, it immediately jumps back to the **other end** (track 0) without servicing requests on the return trip, then begins sweeping again.

```
Head: 53 → 65 → 67 → 98 → 122 → 124 → 183 → (jump to 0) → 14 → 37
Total head movement: 382 tracks
```

**Properties:**

| Property | Value |
|----------|-------|
| Algorithm | One-directional sweep; reset to track 0 |
| Total movement | 382 tracks |
| Fairness | Uniform wait times across all tracks |
| Starvation | None |
| Weakness | More total movement than SCAN; still visits physical ends |
| Best use | When uniform latency matters more than raw efficiency |

The return sweep (track 0 jump) costs extra movement but eliminates the middle-track bias of SCAN.

> [!note]
> 

> [!question]
> 

---

## LOOK

**Rule:** like SCAN, but the head **reverses at the last request** in each direction rather than travelling to the physical end of the disk.

```
Head: 53 → 37 → 14 (reverse here, not 0) → 65 → 67 → 98 → 122 → 124 → 183
Total head movement: 208 tracks
```

*(SCAN would have continued from 14 down to track 0 — 14 extra tracks of wasted travel.)*

**Properties:**

| Property | Value |
|----------|-------|
| Algorithm | Bidirectional sweep to last request in each direction |
| Total movement | 208 tracks |
| Fairness | No starvation; slight middle-track bias |
| Starvation | None |
| Advantage over SCAN | Eliminates wasted travel past last request |
| Best use | **General-purpose operating systems** |

> [!note]
> 

> [!question]
> 

---

## C-LOOK — Circular LOOK

**Rule:** like C-SCAN, but the head **jumps back to the lowest-numbered pending request** rather than track 0.

```
Head: 53 → 65 → 67 → 98 → 122 → 124 → 183 → (jump to 14) → 37
Total head movement: 322 tracks
```

*(C-SCAN would have jumped all the way to track 0 — 14 extra tracks of wasted travel.)*

**Properties:**

| Property | Value |
|----------|-------|
| Algorithm | One-directional sweep; jump to lowest pending request |
| Total movement | 322 tracks |
| Fairness | Uniform wait times |
| Starvation | None |
| Advantage over C-SCAN | Eliminates wasted travel to track 0 |
| Best use | **What most real schedulers approximate** (Linux deadline, mq-deadline) |

> [!note]
> 

> [!question]
> 

---

## Algorithm Comparison

| Algorithm | Rule | Total movement | Fairness | Starvation | Used in practice |
|-----------|------|---------------|---------|-----------|-----------------|
| **FCFS** | Arrival order | 640 | Perfect | None | Light/sequential loads |
| **SSTF** | Always nearest | 236 | Biased to middle | **Real risk** | Rarely alone; add aging |
| **SCAN** | Sweep to physical ends, reverse | 236 | Favours middle | None | Classic elevator |
| **C-SCAN** | One way, jump to track 0 | 382 | Uniform | None | Predictable latency |
| **LOOK** | Sweep to last request, reverse | 208 | Favours middle | None | **General-purpose OSes** |
| **C-LOOK** | One way, jump to lowest request | 322 | Uniform | None | **Most real schedulers** |

> [!note]
> 

---

## Choosing a Scheduling Algorithm

| Situation | Best choice |
|-----------|------------|
| Light or mostly-sequential workload | FCFS |
| Low concurrency; want short seeks | SSTF (add aging to prevent starvation) |
| General-purpose OS, mixed workload | **LOOK** |
| Predictable, uniform latency needed | **C-LOOK** |
| Database or latency-sensitive I/O | Deadline scheduler (C-LOOK + deadlines) |

### What Real Schedulers Do

Real OS schedulers (Linux `deadline`, `mq-deadline`, `bfq`) go beyond a single algorithm:

- **Batch nearby requests** together before committing to a sweep direction
- **Add explicit deadlines** — a request will be served by time T regardless of position (prevents starvation without aging)
- **Separate reads and writes** — reads are usually latency-sensitive; writes can be buffered and batched
- **Approximate C-LOOK** for the actual head movement pattern

> [!note]
> 

> [!question]
> 

---

## HDD vs. SSD Scheduling

| | HDD | SSD |
|--|-----|-----|
| Moving parts | Yes | No |
| Scheduling critical? | Yes — seek dominates | Less critical |
| Random vs. sequential gap | Huge (~320×) | Small or none |
| Scheduling benefit | Massive | Batching, wear levelling |

For SSDs, the OS may still reorder requests for write coalescing and to reduce write amplification, but the enormous seek-time penalty of HDDs disappears.

> [!note]
> 

---

## Summary

- **Seek time dominates** disk access (~68% on 7200 RPM). Scheduling exists to minimise it.
- **FCFS** is fair but inefficient. **SSTF** is efficient but risks starvation.
- **SCAN/LOOK** are bidirectional sweeps. LOOK is strictly better than SCAN — it stops at the last request rather than the disk end.
- **C-SCAN/C-LOOK** trade some efficiency for uniform access times. C-LOOK is strictly better than C-SCAN.
- **LOOK** is the general-purpose default. **C-LOOK** is what real Linux schedulers approximate.
- Real schedulers add deadlines, batching, and read/write separation on top of the core sweep algorithm.

---

## Related Topics

| Topic | Link |
|-------|------|
| File System | [[File System]] |
| Virtual Memory | [[Virtual Memory]] |
| I/O Systems | [[I-O Systems]] |
