---
tags: [CS431, operating-systems, scheduling, FIFO, SJF, SRT, priority, MOC]
topic: CPU Scheduling
type: moc
course: CS431
---

# CPU Scheduling — Map of Contents

## Core Concepts
- [[CPU Scheduling#What is CPU Scheduling?|What is CPU Scheduling?]]
- [[CPU Scheduling#Long-Term vs Short-Term Scheduling|Long-Term vs Short-Term Scheduling]]
- [[CPU Scheduling#Non-Preemptive Scheduling|Non-Preemptive Scheduling]]
- [[CPU Scheduling#Preemptive Scheduling|Preemptive Scheduling]]
- [[CPU Scheduling#Priority|Priority — Static vs Dynamic]]
- [[CPU Scheduling#Scheduling Categories|Batch / Interactive / Real-Time Categories]]
- [[CPU Scheduling#Performance Metrics|Performance Metrics (TAT, Waiting, Response, Throughput)]]
- [[CPU Scheduling#FIFO (First-In, First-Out)|FIFO Algorithm]]
- [[CPU Scheduling#SJF (Shortest Job First)|SJF Algorithm]]
- [[CPU Scheduling#SRT (Shortest Remaining Time)|SRT Algorithm]]
- [[CPU Scheduling#Comparing FIFO, SJF, and SRT|Comparing FIFO / SJF / SRT]]

---

## Scheduler Types at a Glance

| Type | Scope | Frequency | Goal |
|------|-------|-----------|------|
| **Long-term** | Admits processes to RL | Infrequent | Control system load |
| **Short-term** | Picks next process from RL | Every few ms | CPU responsiveness |

---

## Preemptive vs Non-Preemptive

| Feature | Non-Preemptive | Preemptive |
|---------|---------------|------------|
| Can interrupt running process? | No | Yes |
| Preemption triggers | — | New high-priority process; time slice expires |
| Overhead | Lower | Higher (context switches) |
| Responsiveness | Lower | Higher |
| Best for | Batch | Interactive / Real-Time |
| Starvation risk | Low | Possible (aging fixes it) |

---

## Priority Parameters

| Parameter | Higher Priority When | Algorithm |
|-----------|---------------------|-----------|
| Arrival time | Arrived earlier | FIFO |
| CPU burst | Shorter burst | SJF |
| Remaining CPU time | Less remaining | SRT |
| Waiting time | Waited longer (aging) | Dynamic |
| Deadline | Earlier deadline | EDF |
| Period | Shorter period | Rate Monotonic |

---

## Scheduling Categories

| Category | Goal | Metric | Example Algorithms |
|----------|------|--------|--------------------|
| **Batch** | Throughput; min turnaround | TAT, throughput | FIFO, SJF |
| **Interactive** | Low response time; fairness | Response time, waiting | RR, SRT |
| **Real-Time** | Meet deadlines; predictable | Deadline miss rate | EDF, Rate Monotonic |

---

## Performance Metrics

| Metric | Formula | Stakeholder |
|--------|---------|-------------|
| **Turnaround time (TAT)** | completion − arrival | Batch users |
| **Waiting time** | TAT − CPU burst | Scheduler |
| **Response time** | first_run − arrival | Interactive users |
| **Throughput** | jobs / unit time | System owners |
| **ATT** | (1/n) × Σ TAT | Comparison metric |

> Response time ↑ ↓ Turnaround: RR with small quantum → better response, worse TAT.

---

## Algorithm Comparison

| Algorithm | Type | Priority | Starvation | TAT |
|-----------|------|----------|-----------|-----|
| **FIFO** | Non-preemptive | Arrival time | Low | Moderate |
| **SJF** | Non-preemptive | Total CPU burst | High | Optimal (static) |
| **SRT** | Preemptive | Remaining CPU time | High | Optimal (dynamic) |

**ATT example** (p1:0/6, p2:1/3, p3:3/2):

| | FIFO | SJF | SRT |
|---|---|---|---|
| ATT | 7.33 | 7.00 | 5.67 |

---

## Static vs Dynamic Priority

| | Static | Dynamic |
|---|---|---|
| Set | At creation | Recomputed at runtime |
| Based on | Class, user, service level | Burst length, wait time, I/O ratio |
| Strength | Simple | Adaptive |
| Weakness | Starvation | Bookkeeping overhead |

---

## Related Topics

| Topic | Link |
|-------|------|
| Processes & Threads | [[Processes, Threads & Resources]] |
| Introduction to OS | [[Introduction]] |
| Concurrency | [[Concurrency]] |
| Deadlocks | [[Deadlocks]] |
