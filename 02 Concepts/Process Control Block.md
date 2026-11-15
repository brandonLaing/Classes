---
type: concept
courses: [CS431]
aliases: ["PCB", "Resource Control Block", "RCB", "Ready List"]
tags: [operating-systems, processes]
---
# Process Control Block

**In one sentence:** The OS data structure that represents one [[Process]] — everything needed to stop it and resume it later.

## Contents
- Process ID, state, priority
- Saved CPU state (program counter, registers)
- Memory info (page table pointer)
- Open files and other resources
- Parent/child links
- Scheduling and accounting info

PCBs live on the **ready list** or a resource's **waiting list**; the scheduler moves them between lists.

## Resource Control Block
The matching structure for a resource: its state and its **waiting list** of blocked processes.

## Cross-class
Like a row in a DB table with a [[Keys (Relational Model)|primary key]] (PID) — and like the [[Database Catalog]], it's meta-data the system keeps about the things it manages.

## Related
- [[Processes, Threads & Resources#Process Control Block (PCB)|PCB]] · [[Processes, Threads & Resources#Resource Control Block (RCB)|RCB]] · [[Context Switch]]
