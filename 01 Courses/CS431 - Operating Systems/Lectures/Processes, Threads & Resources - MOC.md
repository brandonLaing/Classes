---
tags: [CS431, operating-systems, processes, threads, PCB, TCB, RCB, context-switch, scheduling, MOC]
topic: Processes, Threads & Resources
type: moc
course: CS431
---

# Processes, Threads & Resources — Map of Contents

## Core Concepts
- [[Processes, Threads & Resources#What is a Process?|What is a Process? (PCB, Program vs Process)]]
- [[Processes, Threads & Resources#Process States and Transitions|Process States & State Diagram]]
- [[Processes, Threads & Resources#Context Switch|Context Switch]]
- [[Processes, Threads & Resources#Process Control Block (PCB)|PCB — Fields & Structure]]
- [[Processes, Threads & Resources#Managing PCBs — Ready List and Waiting List|Ready List & Waiting List]]
- [[Processes, Threads & Resources#Operations on Processes|Creating & Destroying Processes]]
- [[Processes, Threads & Resources#Resources|Resources — Hardware & Software]]
- [[Processes, Threads & Resources#Resource Control Block (RCB)|RCB — Resource Tracking]]
- [[Processes, Threads & Resources#Requesting a Resource|Request & Release Resource]]
- [[Processes, Threads & Resources#The Scheduler|The Scheduler]]
- [[Processes, Threads & Resources#Threads|Threads & TCB]]
- [[Processes, Threads & Resources#Types of Threads|User-Level vs Kernel-Level Threads]]
- [[Processes, Threads & Resources#Mapping Threads to CPU Cores|Thread-to-Core Mapping Models]]

---

## Process States at a Glance

```
New ──activate──► Ready ◄──OS scheduling── Running ──end──► Terminated
                    ▲                          │
               release resource          request resource
                    │                          ▼
                 Blocked ◄──────────────────────
                    │
                 Suspend ──► Suspended ──Reactivate──► Ready/Blocked
```

| State | Description |
|-------|-------------|
| **New** | Before competing for CPU |
| **Ready** | Has resources; waiting for CPU |
| **Running** | On CPU now |
| **Blocked** | Waiting for a resource |
| **Suspended** | Swapped out to secondary storage |
| **Terminated** | Done; PCB not yet freed |

---

## PCB Fields

| Field | Type | Purpose |
|-------|------|---------|
| `CPU_state` | Registers | Saved on context switch |
| `process_state` | int/char | Current state |
| `memory` | Pointers | Memory regions |
| `scheduling_information` | ints | Priority, time used |
| `accounting_information` | ints | CPU consumed, memory |
| `open_files` | Linked list | File descriptors |
| `other_resources` | Linked list | Acquired resources |
| `parent` | Pointer | Parent PCB |
| `children` | Linked list | Child PCBs |

---

## Process Operations

### create()
Allocate PCB → fill values → set state=Ready → link to parent → add to RL → `scheduler()`
Unix: `fork()` | Windows: `CreateProcess()`

### destroy()
Recursively destroy children → remove from RL/waiting → detach from parent → release resources + files → free memory → free PCB → `scheduler()`

---

## RCB Fields

| Field | Contents |
|-------|----------|
| **Description** | Type, capabilities |
| **State** | Free or allocated |
| **Unit count** | Number of instances |
| **Waiting list** | Blocked processes queued for it |

### request(r)
If `r.state == free` → allocate. Else → block self, move to `r.waiting_list`, `scheduler()`.

### release(r)
If `r.waiting_list == empty` → `r.state = free`. Else → grant to head of waiting list, move to RL, `scheduler()`.

---

## Scheduler

```
scheduler() {
    q = highest priority process on RL
    if (p.priority < q.priority) OR (p.state == blocked)
        context switch p → q
}
```

| Type | When |
|------|------|
| **Short-term** | Every few ms — picks next process from RL |
| **Long-term** | Infrequently — controls admission of new processes |

---

## Thread vs Process

| Feature | Process | Thread |
|---------|---------|--------|
| Control block | PCB | TCB |
| Memory space | Isolated | Shared with siblings |
| Creation cost | Higher | Lower |
| Switching cost | Higher | Lower |
| Failure impact | Isolated | Affects siblings |

**Thread private:** stack, registers, PC, TCB
**Thread shared:** code, data, files (everything else in the process)

---

## Thread Types

| Type | Kernel Aware? | True Parallelism | One Block Causes | Examples |
|------|--------------|-----------------|-----------------|---------|
| **User-level** | No | No | Whole process blocks | asyncio, GNU Pth |
| **Kernel-level** | Yes | Yes | Only that thread blocks | Linux pthreads, Windows |

---

## Thread-to-Core Mapping Models

| Model | Mapping | Parallelism | Block Effect | Used In |
|-------|---------|-------------|-------------|---------|
| **Many-to-one** | Many user → 1 kernel | None | Entire process | Java green threads |
| **One-to-one** | 1 user → 1 kernel | Full | One thread | Linux, Windows, Java ≥ 1.3 |
| **Many-to-many** | m user → n kernel (n≤m) | Up to n | That kernel thread | Go goroutines |

---

## Related Topics

| Topic | Link |
|-------|------|
| Introduction to OS | [[Introduction]] |
| x86-64 Assembly | [[x86-64 Assembly]] |
| CPU Scheduling | [[CPU Scheduling]] |
| Concurrency | [[Concurrency]] |
| Deadlocks | [[Deadlocks]] |
