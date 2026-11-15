---
type: concept
courses: [CS431]
aliases: ["Context Switching"]
tags: [operating-systems, processes]
---
# Context Switch

**In one sentence:** Saving the running process's CPU state into its [[Process Control Block]] and loading another's, so the CPU can switch between processes.

## When
Timer interrupt (preemption), a blocking [[System Call]], process termination, a higher-priority process becoming ready.

## Cost
Pure overhead — no useful work is done during the switch, and caches/TLB entries go cold. Too-short time quanta mean too many switches (lower throughput).

Thread switches within one process are cheaper (same address space).

## Related
- [[Processes, Threads & Resources#Context Switch|Processes]] · [[CPU Scheduling Algorithms]] · [[Thread]]
