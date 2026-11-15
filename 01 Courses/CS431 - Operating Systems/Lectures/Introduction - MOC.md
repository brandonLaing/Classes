---
tags: [CS431, operating-systems, introduction, MOC]
topic: Introduction
type: moc
course: CS431
---

# Introduction to Operating Systems — Map of Contents

## Core Concepts
- [[Introduction#The Machine the OS Has to Manage|Hardware the OS Manages]]
- [[Introduction#Role 1 OS as a Bridge (Hardware-User Gap)|Role 1: Bridge]]
- [[Introduction#Role 2 OS as an Extended Machine|Role 2: Extended Machine (Abstraction + Virtualization)]]
- [[Introduction#Role 3 OS as a Resource Manager|Role 3: Resource Manager (Multiprogramming + Time-Sharing)]]
- [[Introduction#OS Structure Hierarchical Organization|OS Structure & The Kernel]]
- [[Introduction#Privileged and Non-Privileged Instructions|Privileged vs Non-Privileged Instructions]]
- [[Introduction#Kernel Mode and User Mode|Kernel Mode vs User Mode]]
- [[Introduction#Library Calls System Calls and Supervisor Calls|Library → System → Supervisor Calls]]
- [[Introduction#Interrupts When Hardware Needs Attention|Interrupts (Hardware)]]
- [[Introduction#Traps When Software Needs Attention|Traps (Software)]]
- [[Introduction#Interrupt Handlers|Interrupt Handlers]]

---

## The Machine the OS Manages

| Component | What It Does | OS Decision |
|-----------|-------------|-------------|
| **CPU** | Executes instructions | Whose instructions, for how long |
| **RAM** | Fast volatile storage | Which process gets memory |
| **Storage** | Persistent data | Data layout, request order |
| **I/O devices** | Keyboard, display, printer | Who gets device and when |
| **Network** | Communication | Who sends/listens |
| **System bus** | Connects everything | — |

---

## Three Roles of the OS

| Role | Mechanism | Key Concept |
|------|-----------|-------------|
| **Bridge** | Hides hardware complexity | Compilers + libraries + OS → no raw machine code |
| **Extended Machine** | Abstraction + Virtualization | Clean API; one resource looks like many |
| **Resource Manager** | Multiprogramming + Time-sharing | Overlap I/O and CPU; rapid switching |

---

## Concurrency Mechanisms

| Mechanism | How It Works | Goal |
|-----------|-------------|------|
| **Multiprogramming** | Several processes in memory; switch on I/O wait | Keep CPU busy |
| **Time-sharing** | Timer interrupt forces periodic CPU switch | Acceptable response time for each user |

```
Sequential:        [A CPU][A I/O wait][A CPU][B CPU][B I/O wait][B CPU]
Multiprogramming:  [A CPU][B CPU while A waits][A CPU resumes]
Time-sharing:      A|B|A|B|A|B|A|B  (rapid rotation)
```

---

## OS Layered Structure

```
Applications & System Software   ← user mode
General Libraries
System Call Libraries
OS Kernel                        ← kernel mode (mode bit = 0)
Hardware / Devices
```

| Layer | Mode | Examples |
|-------|------|---------|
| Kernel | Kernel | Scheduler, VM, device drivers |
| System call libraries | User | libc, glibc |
| System software | User | Shell, compiler, editor |
| Application software | User | Browser, game |

---

## CPU Modes

| Mode | Mode Bit | Allowed | Who |
|------|----------|---------|-----|
| **Kernel mode** | 0 | All instructions | OS kernel |
| **User mode** | 1 | Non-privileged only | All user programs |

**x86 rings:** Ring 0 (kernel) and Ring 3 (user) are the only two used in practice.

---

## Call Hierarchy

| Call | What | Mode | Example |
|------|------|------|---------|
| **Library call** | Function in library; no kernel touch | User | `strlen()`, `printf()` |
| **System call** | Request OS service | User (issues trap) | `write()`, `read()` |
| **Supervisor call** | Privileged instruction — switches mode | Kernel | `syscall` (x86-64) |

```
printf("hi")  →  write(1,…)  →  syscall  →  kernel write handler
 library call     system call   supervisor    kernel mode
                                call (mode
                                bit flips)
```

---

## Interrupts vs Traps

| Type | Trigger | Examples | Purpose |
|------|---------|---------|---------|
| **Interrupt** | External hardware signal | Disk done, timer, keyboard | Notify OS of hardware event |
| **Trap** | Current instruction (software) | Divide by zero, syscall, illegal op | System calls + error handling |

Both cause: save state → switch to kernel mode → run interrupt handler → restore state → return.

---

## Related Topics

| Topic | Link |
|-------|------|
| Processes & Threads | [[Processes, Threads & Resources]] |
| CPU Scheduling | [[CPU Scheduling]] |
| Memory Management | [[Memory Management]] |
