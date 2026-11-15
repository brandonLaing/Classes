---
type: concept
courses: [CS431]
aliases: ["Interrupts", "Trap", "Interrupt Handler"]
tags: [operating-systems, fundamentals]
---
# Interrupt

**In one sentence:** A hardware signal that makes the CPU pause what it's doing, save its state, and run an **interrupt handler** — the way devices get the OS's attention.

| | Interrupt | Trap |
|---|---|---|
| Source | Hardware (external) | Software (the running instruction) |
| Timing | Asynchronous | Synchronous |
| Example | Disk I/O done, timer tick, keyboard | System call, divide by zero, page fault |

## Handler steps
Save state → identify cause → service it → possibly run the scheduler → restore state (maybe of a different process → [[Context Switch]]).

## Why it matters
Timer interrupts make **preemptive** scheduling possible → [[CPU Scheduling Algorithms]].

## Related
- [[Introduction#Interrupts: When Hardware Needs Attention|Introduction]] · [[Introduction#Traps: When Software Needs Attention|Traps]] · [[Kernel Mode and User Mode]]
