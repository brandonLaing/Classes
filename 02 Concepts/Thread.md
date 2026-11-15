---
type: concept
courses: [CS431]
aliases: ["Threads", "User-Level Threads", "Kernel-Level Threads", "Multithreading"]
tags: [operating-systems, processes]
---
# Thread

**In one sentence:** A unit of execution within a [[Process]] — threads share the process's memory and resources but each has its own stack, registers and program counter.

## Threads vs. processes
| | Process | Thread |
|---|---|---|
| Address space | Own | Shared with siblings |
| Creation / switch cost | High | Low |
| Communication | IPC | Shared memory (needs synchronization → [[Race Condition]]) |

## Types
| Type | Managed by | Pros | Cons |
|---|---|---|---|
| **User-level** | Library in user space | Fast, portable | One blocks → all block; no multicore |
| **Kernel-level** | OS kernel | True parallelism; independent blocking | Slower (mode switches) |

## Cross-class
PyTorch data loaders and GPU training in CS490 lean on many threads and parallel cores → [[Parallel Processing]].

## Related
- [[Processes, Threads & Resources#Threads|Threads]] · [[Processes, Threads & Resources#Types of Threads|types]]
