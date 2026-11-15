---
tags: [CS431, operating-systems, introduction, kernel, system-calls, interrupts]
topic: Introduction
type: lecture
course: CS431
---

# Introduction to Operating Systems

## What is an Operating System?

An **operating system** is the software layer that sits between the hardware and user programs. It manages all hardware resources and provides a platform for higher-level programs to run.

> [!note] Definition (from class)
> 

The OS plays three distinct roles:
1. **Bridge** — closes the gap between hardware and users
2. **Extended Machine** — provides abstraction and virtualization
3. **Resource Manager** — optimizes and shares all system resources

---

## The Machine the OS Has to Manage

None of these components can share themselves — the CPU cannot decide whose turn it is, RAM cannot stop one program from reading another's data, a disk cannot decide which request is urgent. **That arbitration is the whole job of the OS.**

| Component | What It Provides | What the OS Has to Decide |
|-----------|-----------------|--------------------------|
| **CPU** | Executes instructions | Whose instructions run, and for how long |
| **RAM** | Fast storage for running programs; volatile | Which process gets which memory, and what happens when it runs out |
| **Storage (SSD/HDD)** | Data that survives power loss | How data is laid out, and in what order requests are served |
| **I/O devices** | Keyboard, display, printer | Who gets the device, and when |
| **Network interface** | Communication with other machines | Who may send, and who may listen |
| **System bus** | Carries data between all of the above | — |

> [!note] Class notes on hardware components
> 

---

## Role 1: OS as a Bridge (Hardware-User Gap)

There is a **mismatch** between what hardware provides and what users need. Nobody wants to write raw machine code — the OS (along with compilers and libraries) hides this complexity.

**One line of C shown at three levels:**

```
What you write:        write(1, "Hello\n", 6);

What the compiler      mov  $0x1, %edi       # fd = 1 (stdout)
emits (assembly):      lea  msg(%rip), %rsi  # buf
                       mov  $0x6, %edx       # count = 6
                       mov  $0x1, %eax       # syscall number 1 = write
                       syscall

What the CPU           bf 01 00 00 00
receives (binary):     48 8d 35 9b 2f 00 00
                       ba 06 00 00 00
                       b8 01 00 00 00
                       0f 05
```

The compiler, libraries, and OS exist so you never have to write the bottom row by hand.

```
Hardware layer     ←  "awful interface"   →  Raw devices
Operating system   ←  kernel services     →  Managed resources
Application layer  ←  "beautiful interface" →  User-facing apps
```

> [!question]
> 

---

## Role 2: OS as an Extended Machine

The OS extends the raw hardware into a far richer platform using two mechanisms:

**Abstraction** — hides the nitty-gritty of devices, memory layouts, and I/O scheduling behind a clean, uniform API.

```c
// You just call:
int fd = open("/home/alice/report.txt", O_RDONLY);
read(fd, buf, 1024);
close(fd);
// The OS handles disk geometry, DMA, block caching — all invisible to you.
```

**Virtualization** — creates the *illusion* of multiple independent instances of physical resources (virtual CPUs, virtual memory, virtual disks). Supports isolation and resource **multiplexing**.

By combining abstraction (simple uniform interface) + virtualization (multiplexing/slicing real hardware), the OS truly **extends the raw machine** into a platform for applications.

> [!note]
> 

---

## Role 3: OS as a Resource Manager

The OS must **optimize all resources** to ensure good overall performance.

**Resources managed:** CPU time, main memory, secondary storage, I/O devices, timers, files, network interfaces.

### The Problem: CPU is Underutilized

A program typically **alternates** between phases of input, computation, and output. The CPU is idle during I/O waits; I/O devices are idle during CPU computation. The OS solves this by **overlapping** operations from multiple processes.

### Solution 1: Multiprogramming

Keeps several processes **active in memory** and **switches execution** among them. When one process waits for I/O, the CPU runs another.

```
Sequential:      A runs → A waits I/O → A runs → B runs → B waits I/O → B runs
                 CPU idle during I/O!

Multiprogramming: A runs → [A waiting I/O, B runs] → A runs → ...
                  CPU stays busy!
```

### Solution 2: Time-Sharing (Multitasking)

The CPU is **switched periodically** among all active computations (via a timer interrupt) to guarantee **acceptable response times** to each user. Each process gets a small slice of CPU time in rotation.

```
Time-sharing:  A|B|A|B|A|B|A|B  (rapid alternation, no I/O gaps)
```

> [!note] Multiprogramming vs Time-Sharing
> 

> [!question]
> 

---

## OS Structure: Hierarchical Organization

The OS is organized in layers from hardware up to user applications.

```
User
  ↓
Applications and System Software       ← user mode
  ↓ (general library calls)
General Libraries                      ← user mode
  ↓ (system calls)
System Call Libraries                  ← user mode
  ↓ (supervisor calls)
OS Kernel                              ← kernel mode  ← mode bit = 0
  ↓ (privileged instructions)
Hardware / Devices
```

> [!note]
> 

### The Kernel

The **kernel** is the minimal set of functions necessary to manage system resources safely and efficiently. It is the heart of the OS — **always running**.

- Provides the most essential services: memory management, device management, process communication
- Is the only software running in **kernel mode**
- A crashing application cannot take the system down; a crashing kernel **can** — the boundary is enforced by the CPU

### System Software vs Application Software

| Layer | Examples | Privilege |
|-------|---------|-----------|
| **Kernel** | Process scheduler, VM manager, device drivers | Kernel mode |
| **System call libraries** | libc, glibc | User mode |
| **General libraries** | math, string, etc. | User mode |
| **System software** | Shells, compilers, editors | User mode |
| **Application software** | Browser, game, IDE | User mode |

> [!note]
> The Kernal is the closest to the hardware. Usually written in lower level languages.

---

## Privileged and Non-Privileged Instructions

The CPU's instruction set is split into two categories to enforce security:

| Type | Description | Who Can Execute |
|------|-------------|----------------|
| **Privileged** | Access I/O devices, CPU status registers, control registers | Kernel only |
| **Non-privileged** | Arithmetic, logic, memory reads in allowed range | Any user program |

This split means a user program **cannot directly touch hardware** — it must ask the OS.

---

## Kernel Mode and User Mode

The CPU operates in one of two modes, tracked by a hardware **mode bit**:

| Mode | Mode Bit | Allowed Instructions | Who Runs Here |
|------|----------|---------------------|---------------|
| **Kernel mode** | 0 | Privileged + non-privileged | OS kernel |
| **User mode** | 1 | Non-privileged only | All user programs |

**Protection rings** (x86): Ring 0 = kernel, Ring 1-2 = drivers (rarely used), Ring 3 = user programs. Most OSes use only Ring 0 and Ring 3.

> [!note] Why the mode bit matters
> 

> [!question]
> 

---

## Library Calls, System Calls, and Supervisor Calls

When a program needs an OS service, it goes through three layers:

| Call Type | What It Is | Example | Mode |
|-----------|-----------|---------|------|
| **Library call** | Function from a programming library; never touches the kernel | `strlen(s)`, `printf("hi")` | User mode |
| **System call** | Request to the OS for a privileged service | `write(fd, buf, n)` | User mode (but triggers syscall) |
| **Supervisor call** | Privileged instruction that switches CPU to kernel mode and jumps into the kernel | `syscall` (x86-64), `int 0x80` | Triggers mode switch |

**How `printf("hi")` reaches the kernel:**

```
printf("hi")          → library call  — user mode
  → write(1, ...)     → system call   — still user-mode code
    → syscall         → supervisor call — mode switch HERE (bit flips to 0)
      → kernel's write handler runs   — kernel mode
    → return          → mode bit flips back to 1
```

> [!note]
> 

> [!question]
> 

---

## Interrupts: When Hardware Needs Attention

An **interrupt** is a signal from hardware that tells the CPU to **pause its current execution** and handle an event via the OS kernel.

**Examples of interrupts:**
- Printer out of paper
- Disk read complete
- Timer expired (used for time-sharing!)

**Common uses:**
- Notify the OS when I/O has finished so the waiting process can resume
- Enable time-sharing by firing a **timer interrupt** periodically to force a context switch

> [!note]
> 

---

## Traps: When Software Needs Attention

A **trap** (also called a software interrupt or exception) is triggered by a currently executing instruction itself — not by external hardware.

**Examples of traps:**
- Dividing by zero
- Attempting a privileged operation from user mode
- A system call (`syscall` instruction is intentionally a trap)

Traps are the mechanism by which user-mode code **voluntarily** enters the kernel (system calls) or **involuntarily** triggers error handling (exceptions).

> [!note]
> 

---

## Interrupt Handlers

An **interrupt handler** (also called an interrupt service routine, ISR) is a kernel function invoked whenever an interrupt or trap occurs.

**Process:**
1. Interrupt/trap fires
2. CPU saves current state (registers, program counter)
3. CPU switches to kernel mode (mode bit → 0)
4. Interrupt handler determines the cause
5. Handler invokes the appropriate kernel function
6. Handler restores state and returns to user mode

```
User mode:  [Process executing] ──trap/interrupt──▶ [Enter kernel]
                                                           ↓
Kernel mode:                              [Exception/interrupt handler]
                                                           ↓
User mode:  [Process resumes] ◀────────────────── [Leave kernel]
```

> [!note]
> 

---

## Interfaces: How Users Interact with the OS

There are two front-ends onto the same underlying system calls:

**GUI (Graphical User Interface)** — presents icons, windows, and menus. Clicking an icon triggers system calls behind the scenes.

**Shell (Command Line Interface)** — a command interpreter that accepts and interprets textual commands. Examples: Bash (Linux/macOS), PowerShell (Windows), cmd.exe. Every shell command ultimately makes system calls.

Both are ordinary user-mode programs — they have no special privilege over any other application.

---

## Summary

```
The Machine:  CPU, RAM, Storage, I/O, Network, Bus — all contested resources

OS Roles:
  1. Bridge          → closes hardware-user gap
  2. Extended machine → abstraction + virtualization
  3. Resource manager → multiprogramming + time-sharing

OS Structure:
  Kernel          → minimal, privileged, always running
  Mode bit        → hardware-enforced boundary (0=kernel, 1=user)
  Library call → system call → supervisor call → kernel handler
  Interrupts (hardware) + Traps (software) → let OS take CPU back
  GUI + Shell     → two front-ends onto the same system calls
```

---

> [!note] Class Notes (8/26)
> 

> [!question]
> 
