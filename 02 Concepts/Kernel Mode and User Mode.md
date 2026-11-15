---
type: concept
courses: [CS431]
aliases: ["Kernel Mode", "User Mode", "Privileged Instructions", "Dual-Mode Operation"]
tags: [operating-systems, fundamentals]
---
# Kernel Mode and User Mode

**In one sentence:** The CPU runs in two privilege levels — **kernel mode** can execute privileged instructions and touch all hardware; **user mode** cannot — so user programs must ask the OS for protected operations.

## How control crosses the line
| Mechanism | Triggered by | Example |
|---|---|---|
| [[System Call]] (supervisor call / trap) | The program, deliberately | `read()`, `fork()` |
| **Trap** (exception) | The program, by error | Divide by zero, page fault |
| [[Interrupt]] | Hardware, asynchronously | Disk finished, timer tick |

All three switch into kernel mode and jump to an OS handler; returning switches back.

## Why
Protection — a buggy or malicious program can't take over the machine. This is the hardware root of every security mechanism in [[Security and Protection]].

## Related
- [[Introduction#Kernel Mode and User Mode|Introduction]] · [[Introduction#Privileged and Non-Privileged Instructions|privileged instructions]]
