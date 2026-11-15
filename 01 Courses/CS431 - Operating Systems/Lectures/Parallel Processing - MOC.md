---
tags: [CS431, operating-systems, parallel-processing, multicore, SMP, NUMA, MESI, false-sharing, amdahls-law, gustafsons-law, MOC]
topic: Parallel Processing
type: moc
course: CS431
---

# Parallel Processing — Map of Contents

## Core Concepts
- [[Parallel Processing#Concurrency Is Not Parallelism|Concurrency vs. Parallelism]]
- [[Parallel Processing#The Shapes of Parallel Hardware|Parallel Hardware Shapes (Multicore, SMT, SMP, NUMA)]]
- [[Parallel Processing#Scheduling on Many CPUs|Single-Queue vs. Per-CPU Queue Scheduling]]
- [[Parallel Processing#Processor Affinity|Processor Affinity & Migration Cost]]
- [[Parallel Processing#Load Balancing|Load Balancing: Push, Pull, Work Stealing]]
- [[Parallel Processing#Cache Coherence the Problem|Cache Coherence]]
- [[Parallel Processing#The MESI Protocol|MESI Protocol]]
- [[Parallel Processing#False Sharing|False Sharing]]
- [[Parallel Processing#NUMA When Memory Has a Distance|NUMA]]
- [[Parallel Processing#Speedup and Efficiency|Speedup & Efficiency]]
- [[Parallel Processing#Amdahl's Law|Amdahl's Law]]
- [[Parallel Processing#Gustafson's Law|Gustafson's Law]]

---

## Concurrency vs. Parallelism

| | Concurrency | Parallelism |
|--|------------|-------------|
| Property of | Program structure | Machine execution |
| Purpose | Correctness | Speed |
| On one CPU | Yes (scheduler) | Impossible |
| Without shared state | No sync needed | Perfect speedup up to #cores |

Adding cores doesn't create races — it makes existing ones happen on the first run.

---

## Parallel Hardware Shapes

| Arrangement | OS sees | Sharing cost |
|-------------|---------|-------------|
| **Multicore** | 1 CPU/core | Tens of cycles (shared L3) |
| **Hyperthreading (SMT)** | 2 CPUs/core (NOT independent) | Free but compete; 2 busy threads ≈ 1 core throughput |
| **SMP** | 1 CPU/chip, all interchangeable | Uniform (shared bus) |
| **NUMA** | CPUs in nodes; memory not equidistant | Local ≈100 ns; remote ≈1.5–2× |
| **Cluster** | Each machine its own OS | Message (µs) — NOT one OS's problem |

---

## SQMS vs. MQMS

| | Single Queue (SQMS) | Per-CPU Queues (MQMS) |
|--|--------------------|-----------------------|
| Load balance | Perfect (automatic) | Not automatic → need balancer |
| Scalability | Lock on every decision → bottleneck | No shared lock → scales |
| Cache | Cold cache (job migrates) | Warm cache (affinity) |
| Used by | Linux < 2.6 | All modern kernels |

---

## Load Balancing Mechanisms

| Mechanism | Trigger | How |
|-----------|---------|-----|
| **Push migration** | Timer | Periodic task moves jobs off overloaded CPUs |
| **Pull migration / Work stealing** | CPU goes idle | Idle CPU steals from busiest queue |
| **Scheduling domains** | Always | Balance aggressively within core, reluctantly across NUMA nodes |

Migration cost = cold cache. Job's L1/L2 data must be re-fetched from L3 or memory.

---

## MESI Protocol States

| State | Exclusive? | Matches memory? | May write? |
|-------|-----------|----------------|-----------|
| **M** odified | Yes | No | Yes (immediately) |
| **E** xclusive | Yes | Yes | Yes (becomes M silently) |
| **S** hared | No | Yes | **No** — must invalidate others first (expensive) |
| **I** nvalid | — | — | No — must fetch line first |

Only expensive transition: **S → M** (write to shared line = broadcast invalidate + wait for ACKs).

---

## False Sharing

**Cause:** Two variables on the same 64-byte cache line written by different cores.
**Effect:** Every write by either core invalidates the other's copy → line ping-pongs between caches.
**Fix:** Pad each hot variable to fill a full cache line.

```c
struct {
    volatile long v;
    char pad[64 - sizeof(long)];    // 56 wasted bytes
} padded[N] __attribute__((aligned(64)));
```

**Measured:** 1.36× slowdown on 2 cores from false sharing alone. Worse with more cores.

---

## NUMA Quick Reference

| Aspect | Problem | OS Solution |
|--------|---------|-------------|
| Allocation | Page physically on one node | First-touch policy: allocate on thread's node |
| Scheduling | Migration leaves memory behind | Balance within node first; cross-node only under pressure |
| Measurement | Remote = 1.5–2× local latency | `numactl --hardware`, `numastat` |

---

## Speedup and Efficiency

```
S = T(1) / T(N)     (T(1) = best serial program, NOT parallel code on 1 thread)
E = S / N
```

| S vs. N | Meaning |
|---------|---------|
| S = N | Linear / perfect speedup (almost never) |
| S < N | Sublinear (normal — serial portion or contention) |
| S > N | Superlinear (cache effect: N× cache → problem fits) |

---

## Amdahl's Law

```
S(N) = 1 / ((1−p) + p/N)       ceiling: S(∞) = 1/(1−p)
```

| p | Ceiling |
|---|---------|
| 50% | 2× |
| 90% | 10× |
| 95% | 20× |
| 99% | 100× |

Measured: p=0.903 → ceiling ≈10.3×. Predicted S(2)=1.823, actual 1.807 (within 1%).

Real curves fall below Amdahl because thread creation, scheduling, and shared memory bandwidth are not modeled — and grow with N.

---

## Gustafson's Law

```
S(N) = (1−p) + p·N     (problem scales with machine)
```

| Law | Assumption | At p=0.903, N=256 |
|-----|-----------|------------------|
| Amdahl | Fixed problem size | 9.95× |
| Gustafson | Problem grows with machine | 231.27× |

Amdahl asks "how much faster?" Gustafson asks "how much bigger a problem in the same time?"

---

## Related Topics

| Topic | Link |
|-------|------|
| CPU Scheduling | [[CPU Scheduling]] |
| Concurrency | [[Concurrency]] |
| Processes & Threads | [[Processes, Threads & Resources]] |
