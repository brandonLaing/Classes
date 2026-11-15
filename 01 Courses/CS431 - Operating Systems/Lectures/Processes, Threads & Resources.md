---
tags: [CS431, operating-systems, processes, threads, PCB, TCB, RCB, context-switch, scheduling]
topic: Processes, Threads & Resources
type: lecture
course: CS431
---

# Processes, Threads, and Resources

## What is a Process?

A **process** is an **instance of a program being executed** by an OS. The same program run twice creates two separate processes.

- The OS keeps track of each process using a **Process Control Block (PCB)**
- The PCB is a data structure that holds all critical information about a process
- Analogy: a process is like a student, and the PCB is their student ID card

```
Disk                     RAM
┌──────────┐             ┌─────────────────┐
│ Program  │  loaded  →  │ Data            │
│ (Data +  │  into       │ Instructions    │
│  Instrs) │  memory     │ Heap            │
└──────────┘             │ Stack           │
                         │ Instruction ptr │
                         └─────────────────┘
                              Process
```

**Why do we use processes?**

| Reason | Description |
|--------|-------------|
| **Modularity** | Break large programs into smaller independent parts |
| **Concurrency** | Run multiple programs simultaneously |
| **Resource efficiency** | Utilize CPUs better — overlap computation and I/O |
| **Isolation** | Failures in one process don't crash the system |

> [!note]
> 

---

## Process States and Transitions

The OS tracks which state each process is in so it can allocate the CPU correctly.

### Core States

| State | Description |
|-------|-------------|
| **Running** | Currently being executed by the CPU |
| **Blocked (Waiting)** | Waiting for a resource to become available |
| **Ready** | All resources available; waiting to be scheduled on the CPU |

```
              OS scheduling
Ready ◄──────────────────── Running
  │                            │
  │                            │ Request resource
  │   Release resource         ▼
  └──────────────────────► Blocked
```

### Extended States

| State | Description |
|-------|-------------|
| **New** | Before the process is allowed to compete for the CPU |
| **Terminated** | Execution can no longer continue; PCB not yet deleted |
| **Suspended** | Not running (moved to secondary storage) even if CPU and resources are available |

```
New ──activate──► Ready ◄──────────────────── Running ──end──► Terminated
                    ▲  ◄──OS scheduling──         │
                    │                              │ Request resource
               Reactivate                         ▼
                    └──────────────────── Blocked ──suspend──► Suspended
                         (release resource)
```

> [!note]
> 

> [!question]
> 

---

## Context Switch

A **context switch** is the transfer of CPU control from one process to another.

- **CPU state** = every intermediate value held in CPU registers and hardware flags at the moment of interruption
- **Program counter** = decides which instruction runs next when the process is restored

```
Process P1        CPU              Process P2
   │         ─────────────►
Executing    Interrupt/syscall
             Save state → PCB1
             Reload state ← PCB2
                                   Executing
             Interrupt/syscall
             Save state → PCB2
             Reload state ← PCB1
   │         ◄─────────────────
Executing
```

> [!note]
> 

---

## Process Control Block (PCB)

The PCB is the OS's complete record of a process — "every process's résumé."

| Field | Contents |
|-------|----------|
| `CPU_state` | All register values (set of integers) |
| `process_state` | Current state (integer or char) |
| `memory` | Pointers to memory regions |
| `scheduling_information` | Priority, time used |
| `accounting_information` | CPU time consumed, memory usage |
| `open_files` | Linked list of file descriptors |
| `other_resources` | Linked list of acquired resources (devices, locks) |
| `parent` | Pointer/index to parent PCB |
| `children` | Linked list of child PCBs |

The OS consults the PCB to manage scheduling, context switches, and resource allocation.

> [!note]
> 

---

## Managing PCBs — Ready List and Waiting List

The OS organizes all PCBs into queues:

| Queue | Purpose |
|-------|---------|
| **Waiting list** | Tracks processes blocked on unavailable resources |
| **Ready list (RL)** | Holds processes ready to run on the CPU |

- Multiple ready lists may exist (one per scheduling class, priority level, or CPU core)
- RL sorts processes by **priority** (an integer value)
- When scheduling, the OS selects the **highest-priority process** from the RL and performs a context switch

> [!note]
> 

---

## Operations on Processes

### Creating a Process

```
create(state0, mem0, sched0, acc0) {
    p = allocate new PCB
    p.cpu_state    = state0
    p.memory       = mem0
    p.scheduling   = sched0
    p.accounting   = acc0
    p.process_state = ready
    p.parent       = self
    insert p into self.children
    p.children     = NULL
    p.open_files   = NULL
    p.other_resources = NULL
    insert p into RL
    scheduler()
    return p
}
```

Steps: allocate PCB → fill initial values → set state to New → link to parent → update to Ready → add to RL → invoke scheduler.

Done via system calls: `fork()` on Unix, `CreateProcess()` on Windows. Process creation is costly (duplicating memory and kernel structures) — hence the motivation for threads.

> [!note]
> 

### Destroying a Process

```
destroy(p) {
    for all c in p.children: destroy(c)   // recursive orphan cleanup
    remove p from RL or waiting list
    remove p from parent's list of children
    release p.memory
    release p.other_resources
    close all p.open_files
    deallocate PCB
}
scheduler()
```

Steps: recursively destroy children → remove from queues → detach from parent → release resources → free memory → free PCB → invoke scheduler. Safe cleanup prevents memory leaks and resource starvation.

> [!note]
> 

> [!question]
> 

---

## Resources

A **resource** is any physical or virtual component a process needs to execute.

| Category | Examples |
|----------|---------|
| **Hardware resources** | CPU, memory, disk drives, printers, input devices |
| **Software resources** | Files, locks, buffers, message queues |

The OS must **allocate**, **track**, and **release** resources carefully to ensure fairness and prevent **deadlocks**.

> [!note]
> 

---

## Resource Control Block (RCB)

Like a PCB tracks a process, an **RCB** is a conceptual data structure that tracks how a resource is managed.

| Field | Description |
|-------|-------------|
| **Description** | Type and capabilities of the resource |
| **State** | Free or in use |
| **Unit count** | How many instances exist (for multi-unit resources) |
| **Waiting list** | Blocked processes waiting for this resource |

Think of an RCB as the "manager" of the resource — keeping track of who's using it and who's next in line.

---

## Requesting a Resource

```
request(r) {
    if (r.state == free) {
        r.state = allocated
        insert r into self.other_resources
    } else {
        self.state = blocked
        move self from RL to r.waiting_list
        scheduler()
    }
}
```

- If free → allocate immediately
- If not → block the process, add to the resource's waiting list
- Once released → process is moved back to the Ready List

> [!note]
> 

---

## Releasing a Resource

```
release(r) {
    remove r from self.other_resources
    if (r.waiting_list == empty) {
        r.state = free
    } else {
        q = remove process from head of r.waiting_list
        insert r into q.other_resources
        q.process_state = ready
        move q from r.waiting_list to RL
        scheduler()
    }
}
```

- If no one waiting → mark resource free
- If processes are waiting → grant to the first in line, move that process to Ready List

This is critical for avoiding starvation and maintaining fairness.

> [!question]
> 

---

## The Scheduler

The **scheduler** is the OS component that decides which process runs on the CPU next.

**Goal:** Maximize efficiency, fairness, and responsiveness.

**Responsibilities:**
- Pick the next process from the Ready List
- Perform a context switch if necessary
- Use criteria like **priority**, **fairness**, or **round-robin**
- Some schedulers **preempt low-priority** processes if a higher-priority one becomes ready

```
scheduler() {
    Find highest priority process q on RL
    if (p.priority < q.priority) OR (p.process_state == blocked)
        perform context switch from p to q
}
```

### Long-Term vs Short-Term Scheduling

| Type | Scope | Frequency |
|------|-------|-----------|
| **Long-term** | Controls which new processes are admitted to the RL | Infrequent |
| **Short-term** | Picks which ready process runs next on the CPU | Very frequent (every few ms) |

> [!note]
> 

> [!question]
> 

---

## Threads

A **thread** is a single path of execution that runs **inside a process**.

- Shares code, data, and files with sibling threads in the same process
- Has its own **execution stack** and **Thread Control Block (TCB)**
- Creating/terminating a thread is faster than creating/terminating a process
- Context switching between threads is faster than between processes

```
Process
┌────────────────────────────┐
│  Code  │  Data  │  Files   │  ← shared by all threads
│─────────────────────────────│
│ Thread 1    │ Thread 2     │
│  Registers  │  Registers  │
│  Stack      │  Stack      │  ← private per thread
│  Counter    │  Counter    │
│  TCB        │  TCB        │
└────────────────────────────┘
```

**Examples:** Chrome runs a game while waiting for a network response; a word processor spell-checks while you type.

> [!note]
> 

---

## Threads vs Processes

| Feature | Process | Thread |
|---------|---------|--------|
| **Control block** | PCB | TCB |
| **Memory space** | Isolated | Shared with siblings |
| **Creation cost** | Higher | Lower |
| **Switching cost** | Higher | Lower |
| **Failure impact** | Isolated crash | May affect other threads in process |

Use threads when **performance** and **shared memory** are priorities.

> [!note]
> 

---

## Types of Threads

### User-Level Threads

Created and scheduled entirely by a library in user space. **The kernel does not know they exist.**

**Advantages:**
- Fast to create and switch — no mode switch, no kernel involvement
- Portable — behavior comes from the library, not the OS

**Disadvantages:**
- When one thread blocks, **the entire process blocks** (kernel sees one thread)
- Cannot exploit **multiple CPUs** — kernel perceives the process as single-threaded

Examples: Java green threads (removed in 1.3), GNU Portable Threads, Python's asyncio coroutines.

> [!note]
> 

### Kernel-Level Threads

Created and managed by the OS kernel directly.

**Advantages:**
- Can run truly in parallel on **multi-core systems**
- Support for **blocking operations** — only the blocked thread stops
- Direct access to hardware scheduling

**Disadvantages:**
- Slower to create and manage than user-level threads
- Context switching is slower (requires mode switch)
- Less portable — thread APIs differ across OSes

Examples: Linux pthreads (NPTL), Windows threads, Java threads since 1.3.

> [!note]
> 

> [!question]
> 

---

## Mapping Threads to CPU Cores

Only the kernel can place a thread on a core. The mapping model determines how user threads connect to kernel threads.

| Model | Mapping | True Parallelism? | One thread blocks… | Used in |
|-------|---------|-------------------|-------------------|---------|
| **Many-to-one** | Many user threads → 1 kernel thread | No | Entire process blocks | Java green threads, GNU Pth |
| **One-to-one** | Each user thread → own kernel thread | Yes | Only that thread | Linux (NPTL), Windows, Java ≥ 1.3 |
| **Many-to-many** | m user threads → n kernel threads (n ≤ m) | Yes, up to n | That kernel thread; rest continue | Go goroutines, Solaris < 9 |

> [!note]
> 

> [!question]
> 

---

## Summary

```
Process:    Instance of a program in execution; PCB is its concrete representation
States:     New → Ready ↔ Running ↔ Blocked → Terminated (+Suspended)
Context switch: save CPU state into PCB; load next process's state from PCB

PCB fields: PID, state, PC, registers, memory, scheduling, accounting,
            open_files, other_resources, parent, children
PCB lists:  Ready List (sorted by priority) | Waiting List (blocked on resource)

Operations: create() → PCB alloc + RL insert
            destroy() → recursive child cleanup + resource release
            request(r) → allocate or block on waiting list
            release(r) → free or hand to next waiter

Resources:  Hardware (CPU, RAM, disk) | Software (files, locks, buffers)
RCB:        description + state (free/allocated) + unit_count + waiting_list

Scheduler:  picks highest-priority process from RL; context-switches if needed
            short-term (every few ms) | long-term (admission control)

Thread:     execution path inside process; own stack + TCB; shared code/data/files
Advantage:  lower creation/switch cost than processes
User-level: kernel-invisible; fast but blocks entire process; no true parallelism
Kernel-level: OS-managed; true parallelism; higher overhead
Mapping:    Many-to-one | One-to-one | Many-to-many
```
