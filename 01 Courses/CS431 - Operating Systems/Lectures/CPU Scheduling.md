---
tags: [CS431, operating-systems, scheduling, FIFO, SJF, SRT, priority, preemptive, non-preemptive]
topic: CPU Scheduling
type: lecture
course: CS431
---

# CPU Scheduling

## What is CPU Scheduling?

**CPU scheduling** is the OS mechanism that decides **which process gets the CPU** and **for how long**.

**Goals:**
- Keep the system running smoothly
- Maximize CPU utilization
- Minimize waiting times

The scheduler runs every time a process blocks, terminates, or a time slice expires — it picks the next process from the Ready List.

> [!note]
> 

---

## Long-Term vs Short-Term Scheduling

| Type | Also Called | Scope | Frequency | Purpose |
|------|-------------|-------|-----------|---------|
| **Long-term** | Job scheduler | Admits processes to the system | Infrequent | Controls degree of multiprogramming; system load balancing |
| **Short-term** | CPU scheduler | Picks next process from RL | Every few ms | CPU responsiveness |

> [!note]
> 

---

## Non-Preemptive Scheduling

A **non-preemptive** scheduler lets the running process hold the CPU until it voluntarily gives it up (blocks or terminates).

**When CPU is released:**
- Process finishes
- Process blocks (I/O request, resource request)

**Common algorithms:** FIFO, SJF

**Advantages:**
- Simpler to implement
- Lower context-switch overhead

**Disadvantages:**
- Poor interactivity — long jobs can monopolize CPU
- Risk of starvation for short jobs

**Best for:** Batch processing systems

> [!note]
> 

> [!question]
> 

---

## Preemptive Scheduling

A **preemptive** scheduler can interrupt a running process and switch to a higher-priority one.

**Preemption triggers:**
- A new higher-priority process enters the Ready List
- An unblocked process now has higher priority than the running one
- The current time slice (quantum) expires

**Common algorithms:** SRT, Round Robin, EDF

**Advantages:**
- Better responsiveness for interactive users
- Prevents CPU monopolization

**Disadvantages:**
- Higher context-switch overhead
- More complex to implement

**Best for:** Interactive and real-time systems

> [!note]
> 

> [!question]
> 

---

## Priority

Every process has a **priority** — a numerical value the scheduler uses to rank processes on the Ready List. The highest-priority process gets the CPU.

**SJF, SRT, and Rate Monotonic are all priority scheduling in disguise** — they each define priority as a function of a different parameter.

### Static vs Dynamic Priority

| | **Static** | **Dynamic** |
|---|---|---|
| **Set** | Once, at process creation | Recomputed as the process runs |
| **Based on** | Process class, user, purchased service level | Observed behavior: burst length, waiting time, I/O ratio |
| **Strength** | Trivial to implement and reason about | Adapts to workloads it was not designed for |
| **Weakness** | **Starvation** — a low-priority process may never run | Bookkeeping cost on every scheduling decision |

### Priority Parameters

| Parameter | Effect | Used In |
|-----------|--------|---------|
| CPU burst length | Shorter → higher priority | SJF, SRT |
| Arrival time | Earlier → higher priority | FIFO |
| Remaining CPU time | Less remaining → higher priority | SRT |
| Waiting time | Longer wait → raise priority (aging) | Dynamic priority |
| Attained CPU time | More CPU used → lower priority | Dynamic priority |
| External priority | Assigned by admin/user | Static priority |
| Deadline | Earlier deadline → higher priority | EDF |
| Period | Shorter period → higher priority | Rate Monotonic |

> [!note]
> 

---

## Scheduling Categories

| Category | Goal | Key Metrics | Typical Algorithm |
|----------|------|------------|-------------------|
| **Batch** | Maximize throughput; minimize turnaround | Throughput, TAT | FIFO, SJF |
| **Interactive** | Low response time; high fairness | Response time, waiting time | Round Robin, SRT |
| **Real-Time** | Guarantee deadlines; predictability | Deadline miss rate | EDF, Rate Monotonic |

**All systems care about:** maximizing CPU utilization and throughput; minimizing waiting time, turnaround time, and response time.

> [!note]
> 

---

## Batch Scheduling Goals

| Goal | Definition |
|------|------------|
| **Throughput** | Maximize the number of jobs completed per hour |
| **Turnaround Time** | Minimize time between job submission and completion |

> **Tradeoff:** Maximizing throughput and minimizing turnaround time can conflict — short jobs first improves TAT but may reduce overall throughput if scheduling overhead is high.

> [!question]
> 

---

## Performance Metrics

| Metric | Formula | Who Cares | Improved By |
|--------|---------|-----------|-------------|
| **Turnaround time (TAT)** | completion − arrival | Batch users — total time to get the job back | Running short jobs first |
| **Waiting time** | TAT − CPU burst | The scheduler | Less queueing behind long jobs |
| **Response time** | first CPU run − arrival | Interactive users — time until something happens | Short quantum, preemption |
| **Throughput** | jobs completed per unit time | System owners — work per unit of hardware | Fewer context switches |

```
TAT      = completion time − arrival time
         = waiting time + CPU burst

ATT      = (1/n) × Σ TAT      (average over all n processes)

Waiting  = TAT − CPU burst
Response = first_run_time − arrival_time
```

> **Key tension:** Response time and turnaround time often pull in opposite directions.
> - Round Robin with small quantum → response time ↓, turnaround time ↑
> - SJF → turnaround time ↓, response time ↑ for long jobs

> [!note]
> 

> [!question]
> 

---

## FIFO (First-In, First-Out)

**Type:** Non-preemptive
**Priority parameter:** Time of arrival in the Ready List
**Rule:** Jobs executed in order of arrival

```
Process  Arrival  CPU Burst
  p1       0         6
  p2       1         3
  p3       3         2

Timeline:  p1 [0──6]  p2 [6──9]  p3 [9──11]
```

**Advantages:**
- Fair — starvation is unlikely since all jobs eventually reach the front
- Simple to implement

**Disadvantages — Convoy Effect:**
- A long job can block many short jobs behind it
- Slow for short jobs: they wait behind long ones
- I/O-bound processes may suffer delays if CPU-bound jobs lead the queue
- No flexibility — jobs cannot be preempted once running

> [!note]
> 

> [!question]
> 

---

## SJF (Shortest Job First)

Also known as **SJN (Shortest Job Next)**.

**Type:** Non-preemptive
**Priority parameter:** Total CPU time (CPU burst time)
**Rule:** Selects the job with the shortest total CPU time from the Ready List

```
Process  Arrival  CPU Burst
  p1       0         6
  p2       1         3
  p3       3         2

At time 0: only p1 is ready → p1 runs [0–6]
At time 6: p2 (burst=3) and p3 (burst=2) both ready → p3 runs [6–8], then p2 [8–11]

ATT = (6 + (8-1) + (11-3)) / 3 = (6+7+8)/3 = 21/3 = 7
```

**Advantages:**
- Minimizes average turnaround time when job lengths are known

**Disadvantages:**
- Requires knowledge of job length (hard to know in advance)
- May starve long jobs if short jobs keep arriving

> [!note]
> 

> [!question]
> 

---

## SRT (Shortest Remaining Time)

**Type:** Preemptive (preemptive version of SJF)
**Priority parameter:** Remaining CPU time
**Arbitration rule (tie-break):** Arrival time
**Rule:** Interrupt a running job if a new, shorter job arrives

```
Process  Arrival  CPU Burst
  p1       0         6
  p2       1         3
  p3       3         2

Timeline:
  p1 [0–1]  ← p2 arrives with 3 remaining < p1's 5 remaining → preempt
  p2 [1–4]  ← p3 arrives at 3 with 2 remaining < p2's 1 remaining? No, p2 has 1 left
             Actually: at t=3, p2 has 1 left, p3 has 2 → p2 finishes first
  p2 [1–4]  p3 [4–6]  p1 [6–11]

  p1: arrival=0, first_run=0, completion=11, TAT=11, wait=5, response=0
  p2: arrival=1, first_run=1, completion=4,  TAT=3,  wait=0, response=0
  p3: arrival=3, first_run=4, completion=6,  TAT=3,  wait=1, response=1

ATT = (11 + 3 + 3) / 3 = 17/3 = 5.67
Avg waiting  = (5 + 0 + 1) / 3 = 2.00
Avg response = (0 + 0 + 1) / 3 = 0.33
```

**Advantages:**
- Minimizes average turnaround time dynamically
- Handles continuous job arrivals better than SJF

**Disadvantages:**
- Higher overhead due to frequent preemption (context switching)
- CPU time estimation is required (difficult in practice)
- Starvation for longer processes is still possible

> [!note]
> 

> [!question]
> 

---

## Comparing FIFO, SJF, and SRT

| Algorithm | Priority Parameter | Preemptive? | Starvation Risk | Turnaround Time |
|-----------|-------------------|-------------|----------------|----------------|
| **FIFO** | Arrival time | No | Low | Moderate |
| **SJF** | Shortest total CPU time | No | High | Optimal (static) |
| **SRT** | Shortest remaining CPU time | Yes | High | Optimal (dynamic) |

**ATT comparison** (same three processes: p1 arrives 0/burst 6, p2 arrives 1/burst 3, p3 arrives 3/burst 2):

| Algorithm | p1 TAT | p2 TAT | p3 TAT | ATT |
|-----------|--------|--------|--------|-----|
| FIFO | 6 | 8 | 8 | 22/3 = **7.33** |
| SJF | 6 | 10 | 5 | 21/3 = **7.00** |
| SRT | 11 | 3 | 3 | 17/3 = **5.67** |

> [!note]
> 

---

## Summary

```
Scheduling goal:   Maximize CPU utilization + throughput
                   Minimize waiting + turnaround + response time

Long-term:         Admission control — how many processes enter system
Short-term:        Picks next ready process every few ms

Non-preemptive:    Runs to completion or block; simpler; risk of convoy effect
Preemptive:        Can interrupt; better responsiveness; higher overhead

FIFO:   Non-preemptive | priority = arrival time | starvation unlikely | convoy effect
SJF:    Non-preemptive | priority = CPU burst | min TAT (static) | needs job length | starvation possible
SRT:    Preemptive     | priority = remaining time | min TAT (dynamic) | needs estimation | starvation possible

Priority:   Static (set at creation; starvation risk)
            Dynamic (recomputed; adapts; bookkeeping cost)

Metrics:    TAT = completion − arrival
            Waiting = TAT − burst
            Response = first_run − arrival
            Throughput = jobs / time
            ATT = (1/n) × Σ TAT

Categories: Batch (throughput/TAT) | Interactive (response time) | Real-Time (deadlines)
```
