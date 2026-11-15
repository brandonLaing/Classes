---
type: concept
courses: [CS431]
aliases: ["Monitors", "Condition Variable"]
tags: [operating-systems, concurrency]
---
# Monitor

**In one sentence:** A language-level synchronization construct: shared data plus the procedures that access it, where the compiler guarantees only one process is inside at a time.

## Condition variables
Inside a monitor, a process can `wait(c)` (release the monitor and sleep) or `signal(c)` (wake one waiter) on a **condition variable** to coordinate beyond simple exclusion.

## Why
Removes the error-prone manual P/V calls of a [[Semaphore]]. Java `synchronized` + `wait/notify` are monitors.

## Classic problems solved
Bounded buffer · readers-writers · dining philosophers.

## Related
- [[Concurrency#Monitors|Concurrency]] · [[Concurrency#Which Tool to Use When?|which tool when]]
