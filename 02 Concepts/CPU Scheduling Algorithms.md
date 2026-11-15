---
type: concept
courses: [CS431]
aliases: ["Scheduling Algorithms", "FIFO", "SJF", "SRT", "Round Robin", "Turnaround Time"]
tags: [operating-systems, scheduling]
---
# CPU Scheduling Algorithms

**In one sentence:** The policies that decide which ready [[Process]] gets the CPU next, traded off on turnaround time, waiting time, response time and throughput.

## Metrics
```
Turnaround (TAT) = completion − arrival
Waiting          = TAT − CPU burst
Response         = first run − arrival
Throughput       = jobs finished per unit time
```

## Algorithms (batch)
| Algorithm | Preemptive? | Idea | Weakness |
|---|---|---|---|
| **FIFO / FCFS** | No | Arrival order | Convoy effect — short jobs stuck behind long |
| **SJF** | No | Shortest job first | Needs burst estimates; starvation |
| **SRT** | Yes | Shortest *remaining* time | Minimizes avg TAT; starvation |
| Round robin | Yes | Time quantum | Quantum too small → context-switch overhead |

## Cross-class
- Disk scheduling (FCFS, SSTF, SCAN) is the same problem for disk requests → [[Disk Scheduling]].
- Time-sharing was a historical milestone → [[Ch1 - Catalysts for Change#1.2 Milestones in Computing|CS304 Ch1]].

## Related
- [[CPU Scheduling]] · [[CPU Scheduling#Comparing FIFO, SJF, and SRT|comparison]]
