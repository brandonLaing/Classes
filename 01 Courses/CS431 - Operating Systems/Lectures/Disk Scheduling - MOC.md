---
tags: [CS431, operating-systems, disk-scheduling, HDD, FCFS, SSTF, SCAN, C-SCAN, LOOK, C-LOOK, seek-time, MOC]
topic: Disk Scheduling
type: moc
course: CS431
---

# Disk Scheduling — Map of Contents

## Core Concepts
- [[Disk Scheduling#Why Disk Scheduling?|Why Disk Scheduling?]]
- [[Disk Scheduling#HDD Physical Structure|HDD Structure — Tracks, Sectors, Head]]
- [[Disk Scheduling#The Three Components of Disk Access Time|Access Time = Seek + Rotation + Transfer]]
- [[Disk Scheduling#Random vs Sequential Performance|Random vs. Sequential Throughput]]
- [[Disk Scheduling#What Disk Scheduling Optimises|Optimisation Goals]]
- [[Disk Scheduling#FCFS — First-Come First-Served|FCFS]]
- [[Disk Scheduling#SSTF — Shortest Seek Time First|SSTF]]
- [[Disk Scheduling#SCAN — The Elevator Algorithm|SCAN]]
- [[Disk Scheduling#C-SCAN — Circular SCAN|C-SCAN]]
- [[Disk Scheduling#LOOK|LOOK]]
- [[Disk Scheduling#C-LOOK — Circular LOOK|C-LOOK]]
- [[Disk Scheduling#Choosing a Scheduling Algorithm|Choosing an Algorithm]]

---

## Disk Access Time

```
Access Time = Seek Time + Rotational Delay + Transfer Time
```

| Component | Typical (7200 RPM) | % of total |
|-----------|-------------------|-----------|
| Seek time | ~9 ms average | **68%** |
| Rotational delay | ~4.17 ms average | ~31% |
| Transfer time | ~0.04 ms | ~1% |

**Random:** ~0.31 MB/s · **Sequential:** ~100 MB/s → ~320× difference

---

## Algorithm Comparison

Reference: head = 53, queue = {98, 183, 37, 122, 14, 124, 65, 67}, tracks 0–199, moving toward higher tracks

| Algorithm | Rule | Total movement | Starvation | Use case |
|-----------|------|---------------|-----------|---------|
| **FCFS** | Arrival order | **640** | None | Light/sequential |
| **SSTF** | Always nearest | 236 | **Real risk** | Low concurrency + aging |
| **SCAN** | Sweep to physical ends | 236 | None | Classic elevator |
| **C-SCAN** | One way; jump to track 0 | 382 | None | Uniform latency |
| **LOOK** | Sweep to last request | **208** ← least | None | **General-purpose OS** |
| **C-LOOK** | One way; jump to lowest request | 322 | None | **Real schedulers** |

---

## Head Movement Order

```
FCFS:   53→98→183→37→122→14→124→65→67              = 640
SSTF:   53→65→67→37→14→98→122→124→183              = 236
SCAN:   53→37→14→0→65→67→98→122→124→183            = 236
C-SCAN: 53→65→67→98→122→124→183→[jump 0]→14→37     = 382
LOOK:   53→37→14→[rev]→65→67→98→122→124→183        = 208
C-LOOK: 53→65→67→98→122→124→183→[jump 14]→37       = 322
```

---

## SCAN vs. LOOK vs. C-LOOK

| | SCAN | LOOK | C-LOOK |
|--|------|------|--------|
| Direction | Both | Both | One-way |
| Reversal point | Physical end (track 0 or 199) | Last pending request | Jump to lowest request |
| Wasted travel | Yes (past last request) | **No** | **No** |
| Uniformity | Middle-biased | Middle-biased | **Uniform** |

---

## Choosing

| Situation | Algorithm |
|-----------|-----------|
| Light/sequential load | FCFS |
| Want short seeks, low concurrency | SSTF + aging |
| General-purpose mixed workload | **LOOK** |
| Predictable uniform latency | **C-LOOK** |
| Real Linux scheduler (deadline, mq-deadline) | C-LOOK + deadlines + read/write separation |

---

## HDD vs. SSD

| | HDD | SSD |
|--|-----|-----|
| Moving parts | Yes | No |
| Seek time penalty | Severe | None |
| Scheduling essential | Yes | Less critical |
| Random vs. sequential gap | ~320× | Near zero |

---

## Related Topics

| Topic | Link |
|-------|------|
| File System | [[File System]] |
| Virtual Memory | [[Virtual Memory]] |
| Memory Management | [[Memory Management]] |
