---
tags: [CS431, operating-systems, parallel-processing, multicore, SMP, NUMA, hyperthreading, MESI, cache-coherence, false-sharing, amdahls-law, gustafsons-law, load-balancing, work-stealing, speedup]
topic: Parallel Processing
type: lecture
course: CS431
---

# Parallel Processing

## What is Parallel Processing?

Parallel processing is what the OS must manage when there is more than one CPU. Adding CPUs changes **what the OS has to do**, not just how fast it does it — scheduling, memory coherence, and load distribution all become fundamentally harder problems.

> [!note]
> 

---

## Concurrency Is Not Parallelism

These two terms are often confused but refer to different things:

| Question | Concurrency | Parallelism |
|----------|-------------|-------------|
| It is a property of | the program's structure | the machine's execution |
| It means | Several activities in progress at once, in any interleaving | Several activities physically executing at the same instant |
| You need it for | Correctness — locks, semaphores, monitors | Speed, and nothing else |
| On one CPU | Yes — it is what a scheduler provides | Impossible |
| Without shared state | No synchronisation needed | Perfect speedup up to the number of cores |

**Critical insight:** Adding cores does not create races — it makes existing ones happen on the first run. Concurrency problems must be solved regardless of whether you ever use more than one core.

> [!note]
> 

---

## The Shapes of Parallel Hardware

They differ in how far apart two processors are.

| Arrangement | What it is | What the OS sees | Cost of sharing |
|-------------|-----------|-----------------|----------------|
| **Multicore** | Several complete cores on one chip, each with private L1/L2, sharing an L3 | One CPU per core | Tens of cycles through the shared cache |
| **Hyperthreading (SMT)** | Two hardware thread contexts sharing one core's execution units | Two CPUs — but NOT independent; two busy threads on one core get roughly one core's throughput | Free, and that is the problem: they compete |
| **SMP** | Several chips, one shared memory, every CPU equidistant from it | One CPU per processor, all interchangeable | Uniform, across a shared bus |
| **NUMA** | Several chips, each with its own attached memory; all of it addressable by all | CPUs grouped into nodes; memory is nearer to some than others | Local ≈ 100 ns; remote often 1.5–2× |
| **Cluster** | Separate machines on a network. No shared memory at all | Nothing — each machine runs its own OS | A message, and microseconds at best |

**Only the middle three (multicore, SMT, SMP, NUMA) are one operating system's problem.** A cluster is a distributed-systems problem; this topic stops at the boundary of a single coherent memory.

> [!note]
> 

> [!question]
> 

---

## Scheduling on Many CPUs

### Single Queue vs. Per-CPU Queue

The fundamental design decision in multiprocessor scheduling, from which everything else follows:

| Property | Single Queue (SQMS) | One Queue per CPU (MQMS) |
|----------|--------------------|-----------------------|
| How it works | Every CPU takes the next job from one shared ready queue | Each CPU has its own ready queue and schedules only from it |
| Load balance | Perfect, automatically — idle CPU always finds work | Not automatic — one queue can be empty while another has four jobs |
| Scalability | Queue needs a lock; every scheduling decision on every CPU takes it. At 64 cores that lock **is** the machine | No shared lock on the common path; scales with core count |
| Cache behaviour | Job runs on a different CPU each time, arrives to a cold cache | Job tends to return to CPU whose cache still holds its data |
| Used by | Early SMP kernels, including Linux before 2.6 | Essentially every modern kernel — with a balancer bolted on to fix the one thing it gets wrong |

**The trade is scalability against balance. Modern kernels choose scalability, then pay to fix the balance.**

> [!note]
> 

### Processor Affinity

A thread running on CPU 0 has its working set in CPU 0's private L1 and L2. Move it to CPU 1 and every cache line must be fetched again — from the shared L3 if lucky, from memory if not. The scheduler is trading a cold cache against an idle core; which wins depends on how long the job has left to run.

- **Soft affinity:** scheduler prefers the same CPU but may migrate under load.
- **Hard affinity:** thread pinned by syscall (`pthread_setaffinity_np`); no migration.

**Measured:** Two identical CPU-bound threads (900 million iterations each) — both pinned to CPU 0: 4.379 s (1.00×); one on CPU 0, one on CPU 1: 2.250 s (**1.95×**). That 1.95× is the ceiling — everything else in this topic is about why real programs don't reach it.

### Load Balancing (for per-CPU queues)

Moving a job is not free — its data is in the wrong cache. But an idle CPU is wasted.

| Mechanism | How | When it happens |
|-----------|-----|----------------|
| **Push migration** | A periodic task checks queues and moves jobs off overloaded CPUs | On a timer, whether or not anything is wrong |
| **Pull migration / work stealing** | An idle CPU looks at the other queues and takes work from the busiest | The moment a CPU runs out of work — exactly when it is cheapest to act |
| **Scheduling domains** | Balance aggressively between hyperthreads on one core, less so between cores, least of all between NUMA nodes | Because migration cost depends on how far the job moves in the memory hierarchy |

> [!note]
> 

> [!question]
> 

---

## The Memory Underneath

### Cache Coherence: the Problem

Each core has a private cache. The same memory can therefore be in several caches at once, and one of them can be wrong.

**Example:** Both core 0 and core 1 hold `x = 5` in their L1. Core 0 writes `x = 6`. Core 1's copy is now stale. No software lock fixes this — the lock itself is a variable in a cache.

**Hardware solution:** Before core 0 may write, it must **invalidate every other copy of that cache line**. The write does not complete until the other caches have acknowledged.

This is **not optional and not visible.** Your program has no instruction that asks for it and no way to switch it off.

> [!note]
> 

### The MESI Protocol

Every cache line in every cache is in one of four states. The protocol is the rules for moving between them.

| State | Meaning | May this core write to it? |
|-------|---------|--------------------------|
| **M — Modified** | This cache has the only copy, and it differs from memory | Yes, immediately — nothing else to do |
| **E — Exclusive** | This cache has the only copy, and it matches memory | Yes — silently becomes M |
| **S — Shared** | Other caches may also hold this line. It matches memory | **Not yet.** Must first tell every other cache to invalidate — and wait |
| **I — Invalid** | This copy is stale and must not be used | No. Any access starts with fetching the line again |

**The only expensive transition is S → M.** A write to a line another core also holds is not a store — it is a conversation. The writing core broadcasts a request for ownership, every other cache invalidates its copy and answers, and only then does the write land.

Reading a shared line is free; **writing** one is not, and the cost grows with the number of cores holding it.

**Rule that governs all parallel data layout:** share for reading as much as you like; write to memory nobody else is touching.

> [!note]
> 

> [!question]
> 

### False Sharing

Two threads, two different variables, no shared data and no lock — and the hardware treats them as shared anyway, because **coherence works on lines, not variables**.

```c
/* PROBLEM: both counters land in ONE 64-byte cache line */
struct { volatile long v; } shared[2];

/* FIX: each counter gets a line of its own */
struct {
    volatile long v;
    char pad[64 - sizeof(long)];   // 56 wasted bytes
} padded[2] __attribute__((aligned(64)));
```

- Thread 0 only writes `v[0]`, Thread 1 only writes `v[1]`.
- In the first layout the variables are 8 bytes apart — same 64-byte cache line.
- Every write by either thread invalidates the other's copy of that line.
- The line **ping-pongs between the two caches, once per increment, for the whole run.**
- The program is correct, uses no locks, and is slow for a reason nothing in the source code mentions.

**Measured (200 million increments each):** both counters in one cache line → 0.458 s (1.36× slower); each padded to its own line → 0.337 s (1.00×). The factor of 1.36× is the *mildest* version — on a 16-core machine where all 16 threads write to one line, the penalty is much larger.

> [!note]
> 

### NUMA: When Memory Has a Distance

Beyond a certain core count, one memory controller cannot serve everyone. Each group of cores gets its own, and every address is still valid from everywhere — just not equally fast.

| Aspect | What changes | What the OS must do about it |
|--------|-------------|------------------------------|
| **Allocation** | A page is physically on one node | Allocate on the node of the thread that first touches it (first-touch policy). Initializing an array in one thread then processing it in many puts all of it on one node |
| **Scheduling** | Migrating a thread to another node leaves its memory behind | Balance within a node freely; across nodes only under real pressure — this is what scheduling domains encode |
| **Measurement** | Remote access is commonly 1.5–2× the latency of local | `numactl --hardware` shows node distances; `numastat` shows how often you are going remote |

> [!note]
> 

---

## The Limits of Speedup

### Speedup and Efficiency

```
speedup    S = T(1) / T(N)   =   time on 1 processor / time on N processors
efficiency E = S / N          =   fraction of each processor actually used
```

| If you see | It means | Called |
|-----------|---------|--------|
| S = N | Every processor fully used. Almost never happens | Linear / perfect speedup |
| S < N | Normal case — something is serial, contended, or waiting on memory | Sublinear |
| S > N | Real, and usually a cache effect: N processors have N times the cache, so the problem now fits | Superlinear |

**Important:** T(1) must be the best serial program, not your parallel program run with one thread. Using the one-thread parallel version hides all the overhead you added — and is how a great many published speedups are obtained.

> [!note]
> 

### Amdahl's Law

If a fraction **p** of the work can be parallelized and the rest cannot, the serial part sets a ceiling that no number of processors can lift.

```
S(N) = ─────────────────        S(∞) = ───────
        (1 − p) + p/N                   (1 − p)
```

| Parallel fraction p | N=2 | N=4 | N=8 | N=16 | N=64 | Ceiling |
|--------------------|-----|-----|-----|------|------|---------|
| 50% | 1.33 | 1.60 | 1.78 | 1.88 | 1.97 | **2×** |
| 75% | 1.60 | 2.29 | 2.91 | 3.37 | 3.82 | **4×** |
| 90% | 1.82 | 3.08 | 4.71 | 6.40 | 8.77 | **10×** |
| 95% | 1.90 | 3.48 | 5.93 | 9.14 | 15.42 | **20×** |
| 99% | 1.98 | 3.88 | 7.48 | 13.91 | 39.26 | **100×** |

**Measured example:** p = 0.903 (serial section: 0.318 s; whole job: 3.267 s). Ceiling = 1/(1−0.903) ≈ 10.3×. Predicted S(2) = 1.823, measured 1.807 — within 1%.

The shortfall from Amdahl's prediction comes from what Amdahl doesn't model: creating threads, the scheduler placing them, and two cores sharing one path to memory. Those costs **grow with N**, which is why real speedup curves fall away from the Amdahl line rather than following it.

> [!note]
> 

> [!question]
> 

### Gustafson's Law

Amdahl fixes the problem size and asks how much faster it gets. Gustafson observed that **nobody buys a bigger machine to run the same small problem faster — they run a bigger problem**.

```
Amdahl    fixed problem, more processors:   S(N) = 1 / ((1−p) + p/N)
Gustafson problem grows with the machine:   S(N) = (1−p) + p·N
```

When the problem scales with the machine, the ceiling moves. At p = 0.903:

| N | Amdahl (same problem, run faster) | Gustafson (bigger problem, same time) |
|---|----------------------------------|--------------------------------------|
| 2 | 1.82 | 1.90 |
| 8 | 4.76 | 7.32 |
| 64 | 9.00 | 57.89 |
| 256 | **9.95** | **231.27** |

> [!note]
> 

---

## Summary

- **More than one CPU changes what the OS has to do, not just how fast it does it.** Concurrency is a property of the program; parallelism is a property of the execution. Adding cores makes existing races happen on the first run.
- **Scheduling: per-CPU queues, then pay to balance them.** Single queue balances perfectly but doesn't scale; per-CPU queues scale and drift out of balance. Push migration, work stealing, and scheduling domains are the repair; affinity is why the repair is applied reluctantly.
- **Memory is where parallel programs actually lose.** Coherence is free to read and expensive to write. False sharing costs correctness nothing and performance everything. NUMA adds distance to the same problem.
- **Speedup has a ceiling, set by the part you did not parallelise.** Amdahl: S(N) = 1/((1−p) + p/N); ceiling 1/(1−p). Gustafson: if the problem grows with the machine, the ceiling moves.

---

## Related Topics

| Topic | Link |
|-------|------|
| CPU Scheduling (single-CPU) | [[CPU Scheduling]] |
| Concurrency & Synchronization | [[Concurrency]] |
| Processes & Threads | [[Processes, Threads & Resources]] |
