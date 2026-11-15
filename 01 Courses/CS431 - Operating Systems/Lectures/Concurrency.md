---
tags: [CS431, operating-systems, concurrency, race-condition, critical-section, semaphore, monitor, peterson, test-and-set, readers-writers, dining-philosophers]
topic: Concurrency
type: lecture
course: CS431
---

# Concurrency

## What is Concurrency?

**Concurrency** means multiple processes or threads executing simultaneously — either via true parallelism on multiple cores, or via time-sharing on a single core where the OS rapidly switches between processes.

**Why it causes problems:**
- Multiple processes can share access to the same data (memory, files, buffers)
- When two processes access shared data at the same time without coordination, the result is unpredictable

**Two types of process interactions:**
- **Competition** — processes compete for the same limited resources (CPU, memory, locks)
- **Cooperation** — processes coordinate to exchange information (producer-consumer)

> [!note]
> 

---

## Race Condition

A **race condition** occurs when two or more processes access shared data simultaneously and the final outcome depends on the order of execution.

```
Shared: counter = 5

Process A:  temp_A = counter   (reads 5)
Process B:  temp_B = counter   (reads 5)
Process A:  counter = temp_A + 1  (writes 6)
Process B:  counter = temp_B + 1  (writes 6)  ← lost update!

Expected: counter = 7  |  Got: counter = 6
```

**Root cause:** The increment (`counter++`) is not atomic — it compiles to at least three instructions (read, add, write), and a context switch can occur between any of them.

> [!note]
> 

> [!question]
> 

---

## Critical Section

A **critical section (CS)** is a segment of code in which a process accesses shared data. The goal is to ensure that only one process is in its critical section at a time.

### General Process Structure

```
entry section        ← request permission to enter CS
  critical section   ← access shared data here
exit section         ← signal that you are leaving CS
  remainder section  ← rest of process code
```

### 4 Correctness Properties

A correct solution to the critical section problem must satisfy all four:

| Property | Definition |
|----------|-----------|
| **Mutual exclusion** | At most one process is in its CS at any time |
| **No lockout** | A process that requests entry must eventually be allowed in |
| **No starvation** | A process that has been waiting a long time must eventually get in |
| **No deadlock** | Processes do not permanently block each other from entering |

> **Note:** No starvation is stronger than no lockout. No deadlock means the system as a whole can make progress even if some processes wait.

> [!note]
> 

> [!question]
> 

---

## Process Cooperation — Bounded-Buffer Problem

The **bounded-buffer (producer-consumer)** problem is the canonical cooperation problem:
- A **producer** generates items and places them into a shared buffer
- A **consumer** removes items from the buffer and processes them
- The buffer has a **fixed size N**

**Rules:**
- Producer must wait if buffer is **full**
- Consumer must wait if buffer is **empty**
- Only one process accesses the buffer at a time (**mutual exclusion**)

This problem requires **cooperation** (not just competition): processes must coordinate on when the buffer is ready, not just exclude each other.

> [!note]
> 

---

## Peterson's Algorithm

**Peterson's algorithm** is a software-only solution for **two processes** that satisfies mutual exclusion without hardware support.

**Shared variables:**
- `c1`, `c2` — intent flags (true = "I want to enter the CS")
- `willWait` — indicates which process defers when both want in

```
Process 1:
  c1 = true
  willWait = 1
  while (c2 && willWait == 1) { }  // busy-wait
  // --- critical section ---
  c1 = false

Process 2:
  c2 = true
  willWait = 2
  while (c1 && willWait == 2) { }  // busy-wait
  // --- critical section ---
  c2 = false
```

**How it works:** If both processes try to enter, the one that sets `willWait` last defers — the other proceeds.

### Evaluation

| Property | Satisfied? |
|----------|-----------|
| Mutual exclusion | ✓ |
| No lockout | ✓ |
| No starvation | ✓ |
| No deadlock | ✓ |
| Bounded-buffer (cooperation) | ✗ — handles competition only |

### Limitations

- Only handles **2 processes** — does not generalize
- **Busy-waiting** — spins in a loop, wasting CPU cycles
- Handles **competition** but not **cooperation** (cannot wait for a condition like "buffer not empty")
- Assumes **sequentially consistent memory** — may not hold on modern CPUs without memory barriers

> [!note]
> 

> [!question]
> 

---

## Hardware Solutions

Hardware provides **atomic** instructions that cannot be interrupted — these form the basis for locks.

### Test-and-Set

```
boolean TestAndSet(boolean *lock) {
    boolean old = *lock;
    *lock = true;       // atomically set to true
    return old;         // return what it was before
}
```

**Usage:**
```
boolean lock = false;

process i:
  while (TestAndSet(&lock)) { }  // spin until we get false (lock was free)
  // --- critical section ---
  lock = false;
```

- First process reads `false`, sets to `true`, enters CS
- All others read `true` and spin
- On exit, lock is reset to `false`

### Evaluation of Test-and-Set

| Property | Satisfied? |
|----------|-----------|
| Mutual exclusion | ✓ |
| No lockout | ✓ |
| No starvation | ✗ — no ordering guarantee; a process may spin forever |
| No deadlock | ✓ |
| Bounded-buffer | ✗ — cannot signal conditions |

### Peterson vs Test-and-Set

| | Peterson | Test-and-Set |
|---|---|---|
| Type | Software | Hardware (atomic) |
| Processes | 2 only | Scales to N |
| Starvation | No starvation ✓ | Starvation possible ✗ |
| Busy-waiting | Yes | Yes |
| Handles cooperation | No | No |

> [!note]
> 

> [!question]
> 

---

## Semaphores

A **semaphore** is a higher-level synchronization primitive — an integer variable with two atomic operations that eliminates busy-waiting by **blocking** the process instead.

### The Two Operations

```
P(s):   // also called wait() or down()
  if s > 0:
      s = s - 1   // proceed
  else:
      BLOCK self  // sleep — do not spin

V(s):   // also called signal() or up()
  if someone is waiting on s:
      wake one waiter   // do NOT increment s
  else:
      s = s + 1
```

**Key insight:** A blocked process **sleeps** (is removed from the CPU) rather than spinning. This is the fundamental difference from Test-and-Set.

> [!note]
> 

---

## Binary Semaphore (Mutex)

A **binary semaphore** has value 0 or 1 — it acts as a lock (mutex).

**Initialization:** `s = 1` (resource available)

### Implementation

```
P(s):
  if value == 1:
      value = 0   // acquire
  else:
      append self to waiting_queue
      sleep()

V(s):
  if waiting_queue is NOT empty:
      q = dequeue from waiting_queue
      wakeup(q)
      // do NOT set value = 1 — q now holds the lock
  else:
      value = 1   // release (no one waiting)
```

> **Critical rule:** In V(), if there is a waiter, do NOT set `value = 1`. The lock is handed directly to the waiter. Setting `value = 1` first would create a window where two processes hold the lock.

### Using a Binary Semaphore for Mutual Exclusion

```
semaphore mutex = 1

process i:
  P(mutex)           // acquire lock
  // --- critical section ---
  V(mutex)           // release lock
```

### Evaluation

| Property | Satisfied? |
|----------|-----------|
| Mutual exclusion | ✓ |
| No lockout | ✓ |
| No starvation | Depends on queue fairness (FIFO → yes) |
| No deadlock | ✓ |
| CS problem | ✓ |
| Bounded-buffer | ✗ — mutual exclusion only, no count tracking |
| No busy-waiting | ✓ |
| Scales to N processes | ✓ |

> [!note]
> 

> [!question]
> 

---

## Counting Semaphore

A **counting semaphore** can hold any non-negative integer — it tracks how many units of a resource are available.

**Used for:** multi-unit resources (buffer slots, connections, permits)

### Implementation

```
P(s):                        V(s):
  if s > 0:                    if no waiter:
      s = s - 1                    s = s + 1
  else:                        else:
      block self                   wake one waiter
                                   // do NOT increment s
```

> **Same rule as binary:** V() does not increment if waking a waiter — it transfers one unit directly.

### Two Equivalent Formulations

Both are correct — the test-then-act form is shown above; an act-then-test form decrements first and then checks if s went negative.

> [!note]
> 

---

## Solving Bounded-Buffer with Semaphores

Three semaphores are needed:

| Semaphore | Type | Initial Value | Tracks |
|-----------|------|---------------|--------|
| `mutex` | Binary | 1 | Mutual exclusion on buffer |
| `empty` | Counting | N | Available (empty) buffer slots |
| `full` | Counting | 0 | Occupied (full) buffer slots |

### Producer

```
while (true) {
    produce item
    P(empty)       // wait for an empty slot
    P(mutex)       // lock the buffer
    insert item into buffer
    V(mutex)       // unlock
    V(full)        // signal: one more full slot
}
```

### Consumer

```
while (true) {
    P(full)        // wait for a filled slot
    P(mutex)       // lock the buffer
    remove item from buffer
    V(mutex)       // unlock
    V(empty)       // signal: one more empty slot
    consume item
}
```

> **Order matters:** Always acquire the counting semaphore (`empty` or `full`) before the mutex. Reversing the order can cause deadlock.

### Evaluation

| Property | Satisfied? |
|----------|-----------|
| Mutual exclusion | ✓ |
| No lockout | ✓ |
| No starvation | Depends on queue fairness |
| No deadlock | ✓ |
| CS problem | ✓ |
| Bounded-buffer (cooperation) | ✓ |
| No busy-waiting | ✓ |
| Scales to N | ✓ |
| Tracks multi-unit resource | ✓ |

> [!note]
> 

> [!question]
> 

---

## The Problem with Semaphores

Semaphores are powerful but **error-prone**:
- Manual control — the programmer must call P() and V() in the right order
- Easy to forget a V() → deadlock
- Easy to misplace a P() → race condition
- Bugs are hard to find because errors are ordering-dependent

**Solution:** Use **monitors** — a higher-level abstraction that handles mutual exclusion automatically.

> [!note]
> 

---

## Monitors

A **monitor** is a programming language construct that bundles shared data with the procedures that operate on it, and **automatically enforces mutual exclusion** — only one thread can be executing inside the monitor at a time.

### Components

```
monitor MonitorName {
    // shared data (private)
    int x;
    condition c;

    // initialization code
    init() { x = 0; }

    // procedures — only one runs at a time
    procedure foo() { ... }
    procedure bar() { ... }
}
```

- **Shared data** — accessible only through monitor procedures
- **Monitor procedures** — the mutex is held automatically on entry, released on exit
- **Condition variables** — for waiting on specific conditions inside the monitor
- **Initialization code** — runs once at startup

Threads blocked on entry queue up and are admitted one at a time.

Supported in: Java (`synchronized`), Python (`threading.Lock`), Mesa-style monitors.

> [!note]
> 

---

## Condition Variables

A **condition variable** is a queue inside a monitor for processes waiting on a specific condition to become true.

### Operations

```
wait(c):    // call from inside monitor
  release monitor lock
  block self on c's queue
  // when woken: re-acquire monitor lock before returning

signal(c):  // call from inside monitor
  if someone is waiting on c:
      wake one waiter
  else:
      do nothing (signal is LOST)
```

### Critical Difference: signal() vs V()

| | `V()` (semaphore) | `signal()` (condition variable) |
|---|---|---|
| If no waiter | Increments counter — **remembered** | Does nothing — **forgotten** |
| Effect | Future P() sees the increment | Future wait() will still block |

**Implication:** A waiter must always **re-test** its condition after being woken — it cannot assume the condition is still true.

```
// Correct pattern:
while (condition not met) {
    wait(c);             // re-test after wakeup
}
// ... proceed
```

> [!note]
> 

> [!question]
> 

---

## Monitor Solution to Bounded-Buffer

```
monitor bounded_buffer {
    buffer[N]
    int full_slots = 0
    condition notempty, notfull

    deposit(data) {
        if (full_slots == N) notfull.wait     // buffer full — wait
        place data into buffer
        full_slots = full_slots + 1
        notempty.signal                        // wake a consumer
    }

    remove(data) {
        if (full_slots == 0) notempty.wait    // buffer empty — wait
        remove data from buffer
        full_slots = full_slots - 1
        notfull.signal                         // wake a producer
    }
}
```

- `full_slots` tracks occupied slots (producer increments, consumer decrements)
- Producers wait on `notfull` when the buffer is full
- Consumers wait on `notempty` when the buffer is empty
- Supports multiple producers and consumers

> [!note]
> 

---

## The Readers-Writers Problem

**Goal:** Maximize reader concurrency (multiple readers simultaneously) without starving readers or writers.

**Rules for fairness:**

- **Rule 1:** A new reader may enter only if **no writer is currently waiting** — this prevents writer starvation
- **Rule 2:** When a writer finishes, all **waiting readers** enter before the next writer — this prevents reader starvation

Together the two rules ensure both classes make progress.

**Example (Rule 1):**
```
t0: R1 starts reading
t1: R2 starts reading (no writer waiting)
t2: W1 arrives → waiting flag set
t3: R3 arrives → BLOCKED (writer is waiting)
t4: R1 exits
t5: R2 exits → W1 enters and writes
t7: W1 exits → R3 may now enter
```

**Example (Rule 2):**
```
t0: R1 reading
t1: W1 arrives (waits). R2, R3 arrive later → blocked readers queue forms
t2: R1 exits → W1 writes
t4: W2 arrives (waits). R4 arrives (waits).
t5: W1 exits → Admit entire batch (R2, R3, R4) to read together
     (No new readers admitted — W2 is waiting)
     R2, R3, R4 exit → W2 writes
```

> [!note]
> 

---

## Monitor Solution to Readers-Writers

```
monitor readers-writers {
    int reading = 0    // readers currently in CS
    int writing = 0    // 1 if a writer is in CS, else 0
    condition ok_to_read, ok_to_write

    start_read() {
        if (writing > 0 || count(ok_to_write) > 0)
            ok_to_read.wait     // writer present or waiting
        reading = reading + 1
        ok_to_read.signal       // cascade: let waiting readers in
    }

    end_read() {
        reading = reading - 1
        if (reading == 0) ok_to_write.signal    // last reader → signal writer
    }

    start_write() {
        if (reading > 0 || writing > 0)
            ok_to_write.wait    // readers or writer present
        writing = 1
    }

    end_write() {
        writing = 0
        if (count(ok_to_read) > 0)
            ok_to_read.signal   // prefer readers (Rule 2)
        else
            ok_to_write.signal  // no readers waiting — admit next writer
    }
}
```

**Shared variables:**
- `reading` — number of readers currently in CS
- `writing` — whether a writer is in CS (0 or 1)

**Condition variables:**
- `ok_to_read` — blocks readers when writing is in progress or a writer is waiting
- `ok_to_write` — blocks writers when reading or writing is in progress

**Utility:** `count(c)` returns the number of threads blocked on condition `c` — used to check if a writer is waiting before admitting new readers (enforces Rule 1).

> [!note]
> 

> [!question]
> 

---

## The Dining-Philosophers Problem

**Setup:** 5 philosophers sit at a round table. One fork lies between each adjacent pair (5 forks total). A philosopher alternates between thinking (no fork needed) and eating (requires both adjacent forks).

**Problem:** How to prevent **deadlock** (all waiting forever) and **starvation** (someone never eats)?

### Naive Approach — Causes Deadlock

```
p(i) {
    while (1) {
        think
        P(f[i])            // pick up left fork
        P(f[i+1 mod 5])    // pick up right fork
        eat
        V(f[i])
        V(f[i+1 mod 5])
    }
}
```

**Problem:** All five philosophers pick up their left fork simultaneously → each waits forever for the right fork → **deadlock**.

---

### Approach 1 — Atomic Fork Pickup (Global Mutex)

Request both forks inside a critical section:

```
p(i) {
    while (1) {
        think
        P(mutex)              // lock for fork pickup
        P(f[i])
        P(f[i+1 mod 5])
        V(mutex)              // unlock after acquiring both
        eat
        V(f[i])
        V(f[i+1 mod 5])
    }
}
```

**Avoids deadlock**, but **kills concurrency** — a philosopher can block inside the mutex while holding it, preventing all others from even attempting to pick up forks.

---

### Approach 2 — Break Circular Wait (Asymmetric Order)

One philosopher picks up forks in the **opposite order**:

```
p(i) {
    while (1) {
        think
        P(mutex)
        P(f[min(i, i+1 mod 5)])    // pick lower-numbered fork first
        P(f[max(i, i+1 mod 5)])    // then higher-numbered
        V(mutex)
        eat
        V(f[i])
        V(f[i+1 mod 5])
    }
}
```

**Goal:** Break the **circular wait** condition — one of the four necessary conditions for deadlock. If one philosopher picks up the higher-numbered fork first instead of the lower, the circular dependency is broken and deadlock cannot occur.

> [!note]
> 

> [!question]
> 

---

## Which Tool to Use When?

| Scenario | Recommended Tool | Busy-Waiting Solved? | Fairness |
|----------|-----------------|---------------------|----------|
| Mutual exclusion (basic access) | Binary Semaphore | ✓ | Usually fair |
| Multiple resource tracking | Counting Semaphore | ✓ | FIFO or configurable |
| Coordination (producer/consumer) | Semaphores (binary + counting) | ✓ | ✓ |
| Complex coordination + shared data | Monitor | ✓ | ✓ |
| Modular, fair queuing | Monitor | ✓ | ✓ |
| Fast, low-level mutual exclusion | Test-and-Set / Compare-and-Swap | ✗ (busy-waits) | Risk of starvation |

> [!note]
> 

---

## Summary

```
Concurrency: Multiple processes access shared data → race conditions possible

Race condition:  Result depends on execution order of interleaved instructions
Critical section: Code that accesses shared data; only one process at a time

4 Correctness Properties:
  1. Mutual exclusion — only one in CS at a time
  2. No lockout       — every request eventually granted
  3. No starvation    — long-waiting processes eventually enter
  4. No deadlock      — system-wide progress guaranteed

Peterson's:  Software, 2 processes, correct but busy-waits, no cooperation
Test-and-Set: Hardware atomic, N processes, busy-waits, starvation possible

Semaphores:
  P(s): if s>0 → decrement; else → SLEEP (not spin)
  V(s): if waiter → wake (no increment); else → increment

  Binary (mutex):   value 0/1; init=1; protects CS
  Counting:         any int; init=N; tracks resource units

  Bounded-buffer:   mutex(init=1) + empty(init=N) + full(init=0)
    Producer: P(empty)→P(mutex)→insert→V(mutex)→V(full)
    Consumer: P(full)→P(mutex)→remove→V(mutex)→V(empty)

Monitors:   Automatic mutex on entry/exit; condition variables for waiting
  wait(c):   release lock + sleep on c's queue; re-test on wakeup
  signal(c): wake one waiter or do nothing (signal is FORGOTTEN if no waiter)
  count(c):  number of threads blocked on c

Classic Problems:
  Bounded-buffer:      Coordination; semaphores or monitor
  Readers-Writers:     Fairness between two classes; Rule1+Rule2 prevent starvation
  Dining Philosophers: Circular wait → deadlock; fix: atomic pickup or asymmetric order
```
