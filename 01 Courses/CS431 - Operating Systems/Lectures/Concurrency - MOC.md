---
tags: [CS431, operating-systems, concurrency, race-condition, critical-section, semaphore, monitor, peterson, test-and-set, readers-writers, dining-philosophers, MOC]
topic: Concurrency
type: moc
course: CS431
---

# Concurrency — Map of Contents

## Core Concepts
- [[Concurrency#What is Concurrency?|What is Concurrency? (Parallelism vs Time-sharing)]]
- [[Concurrency#Race Condition|Race Condition]]
- [[Concurrency#Critical Section|Critical Section & 4 Correctness Properties]]
- [[Concurrency#Process Cooperation — Bounded-Buffer Problem|Bounded-Buffer Problem]]
- [[Concurrency#Peterson's Algorithm|Peterson's Algorithm (2-process software)]]
- [[Concurrency#Hardware Solutions|Hardware Solutions (Test-and-Set)]]
- [[Concurrency#Semaphores|Semaphores — P() and V()]]
- [[Concurrency#Binary Semaphore (Mutex)|Binary Semaphore]]
- [[Concurrency#Counting Semaphore|Counting Semaphore]]
- [[Concurrency#Solving Bounded-Buffer with Semaphores|Bounded-Buffer with Semaphores]]
- [[Concurrency#Monitors|Monitors]]
- [[Concurrency#Condition Variables|Condition Variables]]
- [[Concurrency#Monitor Solution to Bounded-Buffer|Monitor: Bounded-Buffer]]
- [[Concurrency#The Readers-Writers Problem|Readers-Writers Problem]]
- [[Concurrency#Monitor Solution to Readers-Writers|Monitor: Readers-Writers]]
- [[Concurrency#The Dining-Philosophers Problem|Dining-Philosophers Problem]]
- [[Concurrency#Which Tool to Use When?|Tool Selection Guide]]

---

## 4 Correctness Properties

| Property | Definition | Strength |
|----------|-----------|---------|
| **Mutual exclusion** | At most one process in CS at a time | Required |
| **No lockout** | Every request eventually granted | Required |
| **No starvation** | Long-waiting processes eventually enter | Stronger than no lockout |
| **No deadlock** | System-wide progress guaranteed | Required |

---

## Algorithm Comparison

| Algorithm | Type | Processes | Busy-Wait | Starvation | Cooperation |
|-----------|------|-----------|-----------|-----------|-------------|
| **Peterson's** | Software | 2 only | Yes | No | No |
| **Test-and-Set** | Hardware | N | Yes | Possible | No |
| **Binary Semaphore** | OS primitive | N | No (sleeps) | Depends | No |
| **Counting Semaphore** | OS primitive | N | No (sleeps) | Depends | Yes |
| **Monitor** | Language construct | N | No (sleeps) | Depends | Yes |

---

## Semaphore Operations

| Op | Action if resource available | Action if not available |
|----|------------------------------|------------------------|
| **P(s)** / wait | Decrement s, proceed | Block (sleep) on s's queue |
| **V(s)** / signal | Increment s | Wake one waiter (do NOT increment) |

**Critical rule:** V() does NOT increment if there is a waiter — it hands the resource directly.

---

## signal() vs V() — Key Difference

| | `V()` (semaphore) | `signal()` (condition variable) |
|---|---|---|
| If no waiter | Increments — **remembered** | Does nothing — **forgotten** |
| Future call sees it? | Yes (P() will not block) | No (wait() will still block) |

---

## Bounded-Buffer with Semaphores

| Semaphore | Init | Tracks |
|-----------|------|--------|
| `mutex` | 1 | Buffer mutual exclusion |
| `empty` | N | Empty slots available |
| `full` | 0 | Full slots available |

```
Producer: P(empty) → P(mutex) → insert → V(mutex) → V(full)
Consumer: P(full)  → P(mutex) → remove → V(mutex) → V(empty)
```

---

## Monitor Structure

```
monitor Name {
    shared data (private)
    condition variables
    init() { ... }
    procedure foo() { ... }   ← automatic mutex on entry/exit
}
```

Condition variable ops:
- `wait(c)` — release lock, sleep on c; re-acquire on wakeup
- `signal(c)` — wake one waiter or do nothing (signal is lost)
- `count(c)` — number of threads blocked on c

---

## Readers-Writers Rules

| Rule | Prevents |
|------|---------|
| **Rule 1:** New readers enter only if no writer is waiting | Writer starvation |
| **Rule 2:** All waiting readers enter before the next writer | Reader starvation |

---

## Dining Philosophers — Approaches

| Approach | How | Deadlock | Concurrency |
|----------|-----|----------|------------|
| **Naive** | Pick left fork, then right | ✗ Deadlock possible | — |
| **Approach 1** | Atomic pickup inside global mutex | ✓ | ✗ Poor |
| **Approach 2** | One philosopher reverses order | ✓ Breaks circular wait | ✓ Better |

---

## Tool Selection Guide

| Scenario | Tool |
|----------|------|
| Basic mutual exclusion | Binary semaphore |
| Track N units of a resource | Counting semaphore |
| Producer-consumer coordination | Binary + counting semaphores |
| Complex shared state + coordination | Monitor |
| Fast low-level lock (no fairness needed) | Test-and-Set / Compare-and-Swap |

---

## Related Topics

| Topic | Link |
|-------|------|
| Processes & Threads | [[Processes, Threads & Resources]] |
| Deadlocks | [[Deadlocks]] |
| CPU Scheduling | [[CPU Scheduling]] |
