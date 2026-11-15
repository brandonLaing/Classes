---
type: concept
courses: [CS431]
aliases: ["Processes", "Process States"]
tags: [operating-systems, processes]
---
# Process

**In one sentence:** A program in execution — code plus its current state (registers, memory, open resources), tracked by the OS in a [[Process Control Block]].

## States
| State | Meaning |
|---|---|
| **Running** | On the CPU now |
| **Ready** | Has everything but the CPU |
| **Blocked** (waiting) | Waiting for a resource |
| New / Terminated / Suspended | Extended states |

```
Ready ⇄ Running → (request resource) → Blocked → (resource released) → Ready
```

## Operations
Create (parent/child tree), destroy, suspend, activate, change priority.

## Process vs. program vs. thread
A program is passive code; a process is an active instance; a [[Thread]] is a unit of execution *inside* a process.

## Cross-class
A DB [[Transaction]] plays the role of a process in CS470's concurrency control → [[Concurrency & Transactions]].

## Related
- [[Processes, Threads & Resources#Process States and Transitions|states]] · [[Context Switch]]
