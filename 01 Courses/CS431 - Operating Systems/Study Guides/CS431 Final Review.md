---
course: CS431
type: final-review
topic: Final Exam (Memory Management, Virtual Memory, Deadlocks, Own Question)
date: 2026-12-13
sources: ["CS431 Final Exam Study Guide", "CS431 Final Exam Sample Questions (PDF)", "Vault: Virtual Memory - MOC, Deadlocks, CS431 Deadlocks Review, CS431 Memory Management Quiz Prep", "Standard OS textbook material for gaps"]
tags: [cs431, final-review, operating-systems, memory-management, paging, virtual-memory, page-replacement, thrashing, deadlock, bankers-algorithm]
---

# CS431 Final Review

> [!info] Exam format
> - **75 minutes**, **4 questions**, **35 points** total. Each question = a short scenario + three parts.
> - Topics: **Memory Management**, **Virtual Memory**, **Deadlocks**, and **your own question**.
> - Closed book, closed notes, calculator allowed.
> - **Typed answers in complete sentences.** Each part lists terms you *must* use, so use them by name.
> - **Show every step** of a calculation (e.g. "9 − 2 = 7"). A right answer with no work earns partial credit at most.

> [!summary] If you only have 15 minutes
> 1. Address translation: **page = address ÷ page size (whole part), offset = remainder, physical = frame × page size + offset** (§1.3).
> 2. First-fit = first hole big enough. Best-fit = smallest hole big enough. Paging → **internal** fragmentation; contiguous/segmentation → **external** (§1.2).
> 3. Trace **FIFO** (evict oldest arrival) and **LRU** (evict least recently *used*) in a table with a Hit/Fault column (§2.4).
> 4. Thrashing = CPU utilization drops while the disk is pegged; cause = working sets don't fit; fix = **suspend a process** (§2.6).
> 5. Banker's: **Need = Max − Allocation**, Work = Available, find a process with Need ≤ Work, then Work += its Allocation, repeat (§3.5).
> 6. Prevention: ordered resource policy breaks **circular wait**; "request all at once" breaks **hold and wait** (§3.4).

**Related notes:** [[Paging]] · [[Fragmentation]] · [[Translation Lookaside Buffer]] · [[Page Replacement]] · [[Virtual Memory - MOC]] · [[Deadlock]] · [[Deadlocks]] · [[CS431 Deadlocks Review]] · [[CS431 Midterm Prep]]

---

# Part 1: Refresher

## 1. Memory Management

### 1.1 Requirements and basic terms

The OS must give each process memory while meeting five requirements: **relocation** (a program can be loaded anywhere and moved), **protection** (a process can't touch another's memory), **sharing** (processes can share code such as libraries when allowed), **logical organization** (programs are written as modules), and **physical organization** (moving data between RAM and disk).

| Term | Meaning |
|---|---|
| **Logical address** | The address the program/CPU generates. Also called a virtual address. |
| **Physical address** | The real location in RAM that the memory hardware uses. |
| **MMU** | Memory Management Unit. Hardware that translates logical → physical on every access. |
| **Base / limit registers** | Contiguous allocation: physical = base + logical, and if logical ≥ limit the hardware **traps** (protection). |
| **Page** | A fixed-size block of a process's *logical* memory. |
| **Frame** | A fixed-size block of *physical* memory, the same size as a page. |
| **Page table** | One per process. Maps each **page number** to the **frame** that holds it. |
| **Page number** | The high part of a logical address: which page. |
| **Offset** | The low part of a logical address: how far into the page. Copied unchanged into the physical address. |

### 1.2 Contiguous allocation, placement, and fragmentation

Without paging, each program gets **one contiguous block**. As programs come and go, memory turns into a mix of used blocks and free **holes**.

**Placement algorithms** (which hole gets a new request):

| Algorithm | Rule | Notes |
|---|---|---|
| **First-fit** | Scan from the start; take the **first** hole that's big enough | Fast; usually performs well |
| **Next-fit** | Like first-fit, but start scanning **where the last search stopped** | Tends to chop up the big hole at the end of memory |
| **Best-fit** | Take the **smallest** hole that's big enough | Must search the whole list; leaves tiny useless slivers |
| **Worst-fit** | Take the **largest** hole | Leaves big leftovers; usually worst in practice |

> [!tip] Exam method for "which hole?"
> Write each hole's size next to the request. Cross off every hole that's too small. **First-fit** = leftmost survivor. **Best-fit** = smallest survivor. **Worst-fit** = largest survivor. **Next-fit** = first survivor at or after the last-used position (wrap around if needed).

**Fragmentation:**

| | Internal fragmentation | External fragmentation |
|---|---|---|
| What | Wasted space **inside** an allocated block | Enough free memory **in total**, but split into holes too small to use |
| Caused by | Fixed-size units bigger than needed: **paging** (last page), fixed partitions, buddy system | Variable-size allocations: **contiguous/dynamic partitioning**, **segmentation** |
| Fix | Smaller pages/units (but bigger page tables) | **Compaction** (slide processes together to merge holes; slow, needs run-time relocation) or use paging |

> [!important] Which one does paging produce?
> **Paging produces internal fragmentation only**, in the last page of a process (on average half a page). It has **no external fragmentation**, because any free frame can hold any page.

**Internal fragmentation calculation:** pages needed = ⌈size ÷ page size⌉; waste = pages × page size − size.
Example: 1,900 bytes, 512-byte pages → 3 × 512 = 1,536 (too small) → 4 pages = 2,048 bytes → waste = 2,048 − 1,900 = **148 bytes**.

### 1.3 Paging and address translation

Logical memory is split into **pages**, physical memory into **frames** of the same size. Pages can go in *any* free frame, so a process doesn't need to be contiguous.

```
page number = logical address ÷ page size   (whole-number part)
offset      = logical address mod page size (the remainder)
frame       = page_table[page number]
physical    = frame × page size + offset
```

> [!example] Worked translation (from the sample exam)
> Page size 512. Page table: 0→3, 1→6, 2→1, 3→4. Logical address **1,300**.
> 1. 1,300 ÷ 512 = 2 remainder 276 (because 2 × 512 = 1,024 and 1,300 − 1,024 = 276).
> 2. Page number = **2**, offset = **276**.
> 3. Page table: page 2 → **frame 1**.
> 4. Physical = 1 × 512 + 276 = 512 + 276 = **788**.

**Things that come up around paging:**
- **Bits view:** if the page size is 2ⁿ, the low **n bits** are the offset and the remaining high bits are the page number. 512 = 2⁹, so a 512-byte page has a 9-bit offset.
- **Invalid page:** if the page number is beyond the page table (or marked invalid), the MMU traps to the OS (a protection error, or a page fault under virtual memory).
- **TLB:** every lookup would cost an extra memory access to read the page table, so a small hardware cache, the [[Translation Lookaside Buffer|TLB]], holds recent page → frame entries. EAT = h × (TLB + mem) + (1 − h) × (TLB + 2 × mem).
- **Page table size:** 32-bit addresses with 4 KB pages → 2³² ÷ 2¹² = 2²⁰ ≈ 1 million entries per process. Fixes: **multilevel** (hierarchical) page tables, hashed, or inverted page tables.

### 1.4 Segmentation

Memory is split into **variable-size segments** that match the programmer's view: code, data, stack, heap.
- Logical address = **(segment number, offset)**.
- Segment table entry = **base** + **limit**.
- If offset < limit → physical = base + offset; otherwise **trap**.
- Produces **external fragmentation** (segments are different sizes). Good for **sharing and protection** because each segment is a meaningful unit.

| | Paging | Segmentation |
|---|---|---|
| Unit size | Fixed (page) | Variable (segment) |
| Visible to programmer? | No | Yes |
| Fragmentation | Internal | External |
| Table entry | Frame number | Base + limit |

Many systems (classic x86) combine them: segments that are themselves paged.

---

## 2. Virtual Memory

### 2.1 The idea

**Virtual memory** lets a process run even when only *part* of it is in RAM. The rest stays on disk (swap space). Each process sees a large, private **virtual address space**; the OS and MMU map it onto however many frames are free.

Why it works: **locality of reference**. A program uses a small set of pages at any moment, so keeping just those in RAM is enough.

Benefits: programs can be bigger than RAM, more processes fit in memory at once (higher multiprogramming), and less I/O to load programs.

### 2.2 Demand paging and page faults

**Demand paging:** a page is loaded into a frame **only when it is first referenced**, not in advance.

Each page table entry has a **present (valid) bit**: 1 = in a frame, 0 = on disk. It also has a **modified (dirty) bit**: 1 = page was written, so it must be written back to disk before its frame is reused. A clean page can just be dropped.

A **page fault** happens when a process references a page whose present bit is 0. Steps:
1. The MMU **traps to the OS** (kernel); the process state is saved.
2. The OS checks the reference is legal and finds which page was needed.
3. The OS locates the page on disk.
4. The OS finds a free frame. If there is none, it runs **page replacement** to pick a victim (writing it to disk first if it's dirty).
5. The OS reads the page into the frame and **updates the page table** (frame number, present bit = 1).
6. The faulting **instruction is restarted** and the process continues.

A page fault is expensive (milliseconds of disk I/O versus nanoseconds for RAM), so the fault rate must be kept very low.

### 2.3 Reference strings, hits, and misses

- A **reference string** is the sequence of page numbers a process touches, e.g. `5, 4, 2, 1, 4, 3, 2, 5, 3, 1`.
- **Hit:** the page is already in a frame. No fault.
- **Miss** = **page fault:** the page isn't in a frame and must be loaded. Loading into an *empty* frame still counts as a fault.
- Goal of every replacement algorithm: **fewest faults**.

### 2.4 Page replacement algorithms

| Algorithm | Evicts | Practical? | Belady's anomaly? |
|---|---|---|---|
| **OPT** (optimal) | The page that **won't be used for the longest time in the future** | No (needs the future) → **benchmark** | No |
| **FIFO** | The page that has been in memory the **longest** (oldest *arrival*) | Yes, simple queue | **Yes** |
| **LRU** (least recently used) | The page whose **last use** was longest ago | Exact LRU is too costly | No |
| **Second-chance / clock** | Scan pages in a circle; reference bit 1 → clear it and skip; 0 → evict | Yes (LRU approximation) | — |
| **Aging** | Shift each page's reference bit into a counter each tick; evict the smallest | Yes (LRU approximation) | — |

> [!tip] FIFO vs. LRU in one sentence
> **FIFO only cares when a page arrived; a hit does nothing.** **LRU cares when a page was last used; every hit makes that page "newest" again.**

> [!example] How to trace on the exam
> Make a table: **Ref # | Page | Frame 1 | Frame 2 | Frame 3 | Hit/Fault | (evicted)**.
> - Keep each page in the **same frame column** once loaded; a new page replaces the victim in that victim's column.
> - **FIFO:** keep a side list of arrival order. Victim = front of that list. Hits do **not** change the list.
> - **LRU:** keep a side list of *last use*. On every reference (hit or fault), move that page to the back. Victim = front.
> - **OPT:** look *ahead* in the string. Victim = page used farthest in the future, or never again.
> - Count the faults at the end and say the number in a sentence.

**Why exact LRU isn't built:** it would need a timestamp or list update on *every single memory access*. Real systems approximate it with **reference bits** (second-chance/clock, aging).

**Belady's anomaly:** with FIFO, giving a process *more* frames can cause *more* faults. String `1 2 3 4 1 2 5 1 2 3 4 5`: FIFO has 9 faults with 3 frames but 10 with 4. OPT and LRU are **stack algorithms** and can never do this.

**Explaining why one algorithm beats another:** look at the moment they diverge. Name the page each one evicted and when that page was needed next. LRU wins when the past predicts the future (a page used recently gets used again soon, i.e. good locality). FIFO can win when a page that was just *used* won't be needed again soon, because LRU wrongly protects it while FIFO throws out pages by age.

### 2.5 Frame allocation

- **Equal** (frames ÷ processes), **proportional** (by process size), or **priority** based.
- **Local replacement:** a process only replaces its own pages. **Global replacement:** a fault can take a frame from any process.
- Each process needs a minimum number of frames, set by the hardware (enough for one instruction's pages).

### 2.6 Thrashing and the working set

**Thrashing:** the system spends more time paging than doing useful work.

| | |
|---|---|
| **Symptoms** | **CPU utilization drops sharply** while **disk/paging activity is near 100%**. Page fault rate is very high. Programs crawl; the system feels frozen. |
| **Cause** | Too many processes for the RAM. Each process has fewer frames than its **working set**, so each fault evicts a page another process (or the same one) needs right away, which causes another fault. |
| **Trap** | The scheduler sees low CPU utilization and admits **more** processes, which makes it worse. |
| **Fix** | **Reduce the degree of multiprogramming: suspend (swap out) one or more processes** so the rest get enough frames. Longer term: add RAM. A better replacement algorithm alone does **not** fix thrashing. |

**Working set:** the set of pages a process has referenced in the most recent Δ references (the "window"). It approximates the process's current locality.
- **Working-set model:** the OS tracks each process's working-set size WSSᵢ. Let D = ΣWSSᵢ. If D > total frames, thrashing will happen, so the OS **suspends a process**. If there are spare frames, it can admit another.
- **Page-fault frequency (PFF):** if a process's fault rate is too high, give it more frames; if too low, take some away; if no frames are free, suspend a process.
- **L = S model (from lecture):** L = mean time between faults, S = time to service a fault. L > S → room for more processes. L = S → best throughput. L < S → faults pile up → suspend a process.

### 2.7 Page size trade-offs

| | Small pages | Large pages |
|---|---|---|
| Internal fragmentation | Less | More |
| Page table size | Bigger | Smaller |
| Page faults / TLB reach | More faults, less TLB reach | Fewer faults, more TLB reach |

Typical page size: 4 KB, with "huge pages" (2 MB, 1 GB) for large workloads.

---

## 3. Deadlocks

### 3.1 Definition

A **deadlock** is when a set of processes are all blocked forever, each waiting for a resource held by another process in the set. None can continue, release, or wake the others.

### 3.2 The four necessary conditions

Deadlock can only happen if **all four** hold at the same time. Break **any one** and deadlock is impossible.

| Condition | Meaning | How to show it in a scenario |
|---|---|---|
| **Mutual exclusion** | A resource can be used by only one process at a time | "Only one process can hold the printer/lock/file at once." |
| **Hold and wait** | A process holds at least one resource while waiting for another | "P1 is holding R1 *and* waiting for R2." |
| **No preemption** | A resource can't be taken away; it's only released voluntarily | "The OS can't take R1 from P1; P1 must release it." |
| **Circular wait** | A cycle: P1 waits for P2, P2 waits for P3, …, Pn waits for P1 | "P1 → R2 (held by P2), P2 → R1 (held by P1). That's a cycle." |

### 3.3 Resource allocation graphs

- Circles = processes. Rectangles = resource types. Dots in a rectangle = units.
- **Request edge** P → R: process is waiting for R. **Assignment edge** R → P: a unit of R is held by P.

| Graph situation | Conclusion |
|---|---|
| No cycle | **No deadlock** |
| Cycle, and every resource in it has **one unit** | **Deadlock** (guaranteed) |
| Cycle, but some resource has **multiple units** | Deadlock **possible**, run the detection algorithm |

For single-unit resources, drop the resource nodes to get a **wait-for graph** (P1 → P2 means P1 waits for something P2 holds). A cycle there = deadlock.

### 3.4 Static prevention

Set rules **before** running so one condition can never hold.

| Rule | Breaks | Cost |
|---|---|---|
| Request **all** resources at start (all-or-nothing) | **Hold and wait** | Resources sit idle; may starve |
| **Release everything** before requesting anything new | **Hold and wait** | Lost work, repeated requests |
| Test availability; if not all available, release and retry | **Hold and wait** | Retries, possible starvation |
| Let the OS take resources away (e.g. save/restore state) | **No preemption** | Only works for resources whose state can be saved (CPU, memory) |
| **Ordered resource policy**: number every resource type; processes must request in **strictly increasing** order | **Circular wait** | Must know the order; may request early |
| (Make resources shareable) | Mutual exclusion | Usually impossible: a printer can't print two jobs at once |

> [!important] Why the ordered resource policy works
> If every process requests in increasing number order, then a process holding resource *i* can only wait for some *j > i*. Following the waits, the numbers always go **up**, so you can never get back to where you started. **No cycle → no circular wait → no deadlock.**

### 3.5 Avoidance: the Banker's algorithm

Processes declare their **maximum claim** up front. Before granting any request, the OS checks that the result would still be a **safe state**.

| Term | Meaning |
|---|---|
| **Available** | Free units of each resource type right now |
| **Max** | Most units each process may ever request |
| **Allocation** | Units each process currently holds |
| **Need** | Units each process may still request: **Need = Max − Allocation** |
| **Work** | A running copy of Available used during the safety test |
| **Safe state** | There's at least one order (a **safe sequence**) in which every process can get its full Need, finish, and release everything |
| **Unsafe state** | No safe sequence exists. Deadlock is *possible* (not certain). |
| **Safe sequence** | The finishing order found by the safety test, e.g. ⟨P1, P3, P4, P2, P0⟩ |

**Available** (if not given) = Total − (sum of each column of Allocation).

**Safety test:**
```
Work = Available; Finish[i] = false for all i
repeat:
  find i with Finish[i] = false AND Need[i] ≤ Work   (every component)
  if found: Work = Work + Allocation[i]; Finish[i] = true
until no such i
all Finish true → SAFE (the order you picked is the safe sequence)
otherwise       → UNSAFE
```

**Handling a request** from Pᵢ:
1. Request ≤ Need[i]? If not, error (asked for more than its max).
2. Request ≤ Available? If not, Pᵢ **waits**.
3. Pretend to grant: Available −= Request, Allocation[i] += Request, Need[i] −= Request. Run the safety test. **Safe → grant. Unsafe → roll back, Pᵢ waits.**

> [!tip] Show-your-work format for the safety test
> One line per step: "**P1:** Need (1,2,2) ≤ Work (3,3,2)? Yes. P1 finishes. Work = (3,3,2) + (2,0,0) = (5,3,2)."
> For a skip: "**P0:** Need (7,4,3) ≤ Work (3,3,2)? No, 7 > 3. Skip for now."

**Lecture example:** Total A=10, B=5, C=7.

| | Allocation | Max | Need |
|---|---|---|---|
| P0 | 0 1 0 | 7 5 3 | 7 4 3 |
| P1 | 2 0 0 | 3 2 2 | 1 2 2 |
| P2 | 3 0 2 | 9 0 2 | 6 0 0 |
| P3 | 2 1 1 | 2 2 2 | 0 1 1 |
| P4 | 0 0 2 | 4 3 3 | 4 3 1 |

Available = (3,3,2). P1 → Work (5,3,2); P3 → (7,4,3); P4 → (7,4,5); P2 → (10,4,7); P0 → (10,5,7). **Safe sequence ⟨P1, P3, P4, P2, P0⟩.**

### 3.6 Detection and recovery (quick)

- **Detection** uses the same loop as the safety test but with current **Request** instead of Need. Any process left unfinished is deadlocked.
- **Recovery:** kill processes (all at once, or one at a time re-checking each time), or **preempt** resources and roll a victim back to a checkpoint. Choose victims by cost and count past rollbacks so the same process doesn't starve.
- Most general-purpose OSes just **ignore** deadlock and let the user kill the hung program.

---

## 4. Your Own Question: How the CPU understands instructions, and 32-bit vs. 64-bit

> [!note] What the exam wants
> A complete question **and** answer in complete sentences, using **at least three course terms**. The exam-ready version is in the practice section (Q4). This refresher gives you the background so you can rewrite it in your own words.

### 4.1 From program to machine instructions

- You write code in a language like C. A **compiler** turns it into **machine code**: a sequence of binary **instructions**.
- Every CPU family has an **instruction set architecture (ISA)**: the list of instructions it understands, how they are encoded in bits, what **registers** exist, and how memory is addressed. Examples: x86 (32-bit), x86-64 (64-bit), ARM64 (phones, Apple M-series).
- Each instruction is just bits. Part of it is the **opcode** (which operation: add, load, jump, …) and the rest names the **operands** (which registers, an immediate number, or a memory address).
- A program compiled for one ISA is meaningless to a different ISA, the same way the same bytes mean different things in two languages.

### 4.2 The fetch–decode–execute cycle

The CPU repeats this cycle billions of times per second:
1. **Fetch:** read the instruction at the address in the **program counter (PC)** from memory into the **instruction register**. The PC is a *logical/virtual address*, so the **MMU** translates it through the **page table** (with the **TLB** caching translations). If the page isn't in RAM, a **page fault** happens first.
2. **Decode:** the **control unit** looks at the opcode bits and works out what the instruction is and which registers/memory it uses. It's literally wired logic (or microcode) that turns bit patterns into control signals.
3. **Execute:** the **ALU** does the math/logic, or the CPU loads/stores memory (another address translation), or changes the PC for a jump.
4. **Write back** the result to a register and advance the PC to the next instruction.

**Where the OS fits:**
- The CPU has **user mode** and **kernel mode** ([[Kernel Mode and User Mode]]). **Privileged instructions** (changing the page table base register, talking to devices, disabling interrupts) only run in kernel mode. If a user program tries one, the CPU **traps** to the OS.
- A program asks the OS for help with a **system call** ([[System Call]]), a special instruction that switches to kernel mode at a fixed OS entry point.
- **Interrupts** ([[Interrupt]]) let hardware (timer, disk) stop the cycle and jump into the OS, which is how the scheduler gets control for a **context switch** ([[Context Switch]]).

### 4.3 What "32-bit" and "64-bit" mean

"32-bit" vs. "64-bit" mainly means **the width of the general-purpose registers and of memory addresses (pointers)**.

| | 32-bit (x86) | 64-bit (x86-64) |
|---|---|---|
| Register width | 32 bits | 64 bits |
| General-purpose registers | 8 (EAX, EBX, …) | 16 (RAX…, plus R8–R15) |
| Pointer size | 4 bytes | 8 bytes |
| Virtual address space per process | 2³² = **4 GB** (Windows gives a program 2 GB by default; Linux usually 3 GB) | Hardware uses 48-bit addresses: 2⁴⁸ = **256 TB** (half for user space) |
| Page table structure (4 KB pages) | 2-level: **10 + 10 + 12** bits, 4-byte entries | 4-level: **9 + 9 + 9 + 9 + 12** bits, 8-byte entries |
| Physical RAM a regular OS can use | ~4 GB (PAE can map more physically, but each process still has only 4 GB) | Far more than any machine has today |

**Why the 4 GB limit:** a 32-bit pointer can only take 2³² different values. With byte addressing, that's 4,294,967,296 addresses = 4 GB of **logical address space**. Part of that is reserved for the kernel and for device memory, which is why 32-bit Windows PCs with 4 GB RAM showed only ~3.2 GB usable.

### 4.4 Effects of moving from a 32-bit to a 64-bit OS

1. **Bigger address space:** each process's **virtual memory** can be far larger than 4 GB, so big apps (games, browsers, databases, video editors) can use more RAM without running out of addresses.
2. **More/larger registers:** more data stays in the CPU instead of memory, and 64-bit math is one instruction instead of several. Programs often run faster.
3. **Different instruction encoding:** x86-64 adds new encodings (e.g. a REX prefix byte) for 64-bit operands and the extra registers. A 32-bit CPU/OS can't decode 64-bit code, so **a 64-bit program can't run on a 32-bit OS**.
4. **Compatibility mode:** a 64-bit CPU can switch into 32-bit mode for a process, so a 64-bit OS can still run old 32-bit apps (Windows calls this layer WoW64; that's why there's a "Program Files (x86)" folder). Each 32-bit app is still limited to 4 GB.
5. **Drivers and the kernel must be 64-bit:** the kernel runs in kernel mode and shares its address space with drivers, so a 32-bit driver can't load into a 64-bit kernel.
6. **Page tables get deeper and bigger:** the MMU walks 4 levels instead of 2, and each entry is 8 bytes. A TLB miss costs more memory accesses, so the TLB matters even more. Unused parts of the huge address space just don't have page tables allocated.
7. **Pointers double in size:** data structures full of pointers use more memory and cache, which is a small cost.

---

# Part 2: Practice Questions

> [!warning] How to use this section
> Answer each part yourself (typed, full sentences, show work), **then** open the folded answer. Questions 1 and 2 are the official sample questions from the professor, with the model answers. The rest are written in the same style.

## Topic 1: Memory Management

### Sample Question 1: Smart thermostat (10 pts, official sample)

**Background.** A smart thermostat OS uses paging with a **page size of 512 bytes**. One app has this page table:

| Page number | Frame number |
|---|---|
| 0 | 3 |
| 1 | 6 |
| 2 | 1 |
| 3 | 4 |

An older model didn't use paging; it placed each program in one contiguous block. Its memory, from start to end:

| In use | Hole 1 | In use | Hole 2 | In use | Hole 3 | In use | Hole 4 |
|---|---|---|---|---|---|---|---|
| — | 8 KB free | — | 14 KB free | — | 5 KB free | — | 11 KB free |

Logical address = (page number, offset): page number = address ÷ page size (whole part), offset = remainder. Physical address = frame number × page size + offset.

**A. (4 pts)** The app reads from logical address **1,300**. What are the page number and offset? Which frame holds that page, and what is the physical address? *Use the terms page number, offset, and frame.*

> [!example]- Answer
> 1,300 ÷ 512 = 2 remainder 276 (2 × 512 = 1,024, and 1,300 − 1,024 = 276), so the **page number** is 2 and the **offset** is 276. The page table maps page 2 to **frame** 1. The physical address is (1 × 512) + 276 = 512 + 276 = **788**.

**B. (3 pts)** On the older thermostat, a program needs **10 KB**. Which hole does first-fit choose, and which does best-fit choose? Later, a **16 KB** program can't be placed even though more than 16 KB is free in total. What is this problem called? *Use the terms first-fit, best-fit, and external fragmentation.*

> [!example]- Answer
> **First-fit** chooses the first hole that is large enough, so it skips Hole 1 (8 KB < 10 KB) and chooses **Hole 2 (14 KB)**. **Best-fit** chooses the smallest hole that is large enough. The holes that fit are 14 KB and 11 KB, so it chooses **Hole 4 (11 KB)**. The 16 KB program can't be placed because the free memory (8 + 14 + 5 + 11 = 38 KB) is split into holes that are each smaller than 16 KB. This is **external fragmentation**.

**C. (3 pts)** On the paged thermostat, an app is **1,900 bytes** long. How many pages does it need, and how many bytes are wasted in its last page? What is this wasted space called? *Use the term internal fragmentation.*

> [!example]- Answer
> 3 pages hold only 3 × 512 = 1,536 bytes, which is not enough (1,536 < 1,900), so the app needs **4 pages** (4 × 512 = 2,048 bytes). The last page wastes 2,048 − 1,900 = **148 bytes**. This wasted space inside an allocated page is called **internal fragmentation**.

### Practice Question 1B: Fitness tracker (10 pts)

**Background.** A fitness tracker uses paging with a **page size of 1,024 bytes (1 KB)**. The step-counter app has this page table:

| Page | Frame |
|---|---|
| 0 | 5 |
| 1 | 2 |
| 2 | 7 |
| 3 | 0 |

An older tracker used contiguous allocation. Its free holes, in memory order, are: **Hole 1 = 6 KB, Hole 2 = 18 KB, Hole 3 = 9 KB, Hole 4 = 12 KB, Hole 5 = 20 KB.** The last program was placed in Hole 3.

**A. (4 pts)** The app reads logical address **2,600**. Give the page number, offset, frame, and physical address. Then say what happens if the app reads logical address **4,200**. *Use the terms logical address, page number, offset, frame, and physical address.*

> [!example]- Answer
> For **logical address** 2,600: 2,600 ÷ 1,024 = 2 remainder 552 (2 × 1,024 = 2,048, and 2,600 − 2,048 = 552). The **page number** is 2 and the **offset** is 552. The page table maps page 2 to **frame** 7, so the **physical address** is 7 × 1,024 + 552 = 7,168 + 552 = **7,720**.
>
> For logical address 4,200: 4,200 ÷ 1,024 = 4 remainder 104 (4 × 1,024 = 4,096). Page 4 isn't in the page table (the app only has pages 0–3), so the address is outside the process's memory. The MMU **traps** to the OS, which treats it as an illegal access (and usually ends the program).

**B. (3 pts)** A program needs **11 KB**. Which hole does first-fit, next-fit, best-fit, and worst-fit choose? *Use all four terms.*

> [!example]- Answer
> Holes big enough for 11 KB: Hole 2 (18), Hole 4 (12), Hole 5 (20). Holes 1 (6) and 3 (9) are too small.
> - **First-fit** scans from the start and takes **Hole 2 (18 KB)**, leaving 18 − 11 = 7 KB.
> - **Next-fit** starts after the last placement (Hole 3), so it checks Hole 4 first, which fits. It takes **Hole 4 (12 KB)**, leaving 1 KB.
> - **Best-fit** takes the smallest hole that fits, **Hole 4 (12 KB)**, leaving 12 − 11 = 1 KB.
> - **Worst-fit** takes the largest hole, **Hole 5 (20 KB)**, leaving 20 − 11 = 9 KB.

**C. (3 pts)** An app on the paged tracker is **3,000 bytes**. How many pages, and how much internal fragmentation? Would compaction help here? *Use the terms internal fragmentation, external fragmentation, and compaction.*

> [!example]- Answer
> 2 pages hold 2 × 1,024 = 2,048 bytes, which is too small, so the app needs **3 pages** (3 × 1,024 = 3,072 bytes). The waste is 3,072 − 3,000 = **72 bytes** of **internal fragmentation** in the last page. **Compaction** wouldn't help, because compaction merges scattered free holes to fix **external fragmentation**, and paging has no external fragmentation. The 72 bytes are inside an allocated page, so moving pages around doesn't recover them; only a smaller page size would reduce it.

### Concept checks (Memory Management)

> [!question] Quick questions
> 1. Logical address vs. physical address?
> 2. Page vs. frame?
> 3. Which fragmentation does segmentation produce, and why?
> 4. Why does best-fit sometimes do worse than first-fit?
> 5. 32-bit addresses with 4 KB pages: how many bits are the offset and how many the page number?

> [!example]- Answers
> 1. A **logical address** is what the program/CPU generates; the **physical address** is the actual RAM location after the MMU translates it.
> 2. A **page** is a fixed-size block of a process's logical memory; a **frame** is a same-size block of physical memory that a page is loaded into.
> 3. **External fragmentation**, because segments are different sizes, so freeing and allocating them leaves odd-sized holes.
> 4. Best-fit leaves tiny leftover holes that are too small for anything, and it must search the whole list.
> 5. 4 KB = 2¹², so the **offset is 12 bits** and the page number is 32 − 12 = **20 bits** (2²⁰ pages).

---

## Topic 2: Virtual Memory

### Sample Question 2: Smartwatch music app (10 pts, official sample)

**Background.** A music app on a smartwatch gets **3 page frames**, all empty at the start. Reference string: **5, 4, 2, 1, 4, 3, 2, 5, 3, 1**. Show the frames after each reference and mark hit or fault. Loading into an empty frame counts as a fault.

**A. (4 pts)** Using **OPT**, how many page faults occur? *Use the terms hit and page fault.*

> [!example]- Answer
> OPT evicts the page that will not be used for the longest time in the future.
>
> | Ref | Page | Frames after | Result |
> |---|---|---|---|
> | 1 | 5 | 5 | Fault |
> | 2 | 4 | 5, 4 | Fault |
> | 3 | 2 | 5, 4, 2 | Fault |
> | 4 | 1 | 1, 4, 2 | Fault (evict 5: next used at ref 8, the farthest) |
> | 5 | 4 | 1, 4, 2 | Hit |
> | 6 | 3 | 1, 3, 2 | Fault (evict 4: never used again) |
> | 7 | 2 | 1, 3, 2 | Hit |
> | 8 | 5 | 1, 3, 5 | Fault (evict 2: never used again) |
> | 9 | 3 | 1, 3, 5 | Hit |
> | 10 | 1 | 1, 3, 5 | Hit |
>
> There are **6 page faults** and **4 hits**.

**B. (3 pts)** At reference 4 (page 1), all 3 frames are full. What steps does the OS take to handle this page fault, from the reference until the app continues? *Use the terms page fault, page replacement, and page table.*

> [!example]- Answer
> The reference to page 1 causes a **page fault**, because page 1 is not in memory. The OS kernel takes over and finds page 1 on disk. Since there is no free frame, the OS runs **page replacement** to choose a page to evict, then loads page 1 from disk into that frame. It updates the **page table** to show where page 1 now is, and the app resumes (the instruction that faulted is restarted).

**C. (3 pts)** Why can't a real OS use OPT, and what is OPT used for? Why don't real systems build exact LRU, and what do they use instead? *Use the terms OPT, LRU, and second-chance.*

> [!example]- Answer
> **OPT** needs to know which pages will be used in the future, and a real OS can't know that. OPT is used as a benchmark: it gives the minimum possible number of faults, so other algorithms are compared against it. Exact **LRU** would need the OS to timestamp or reorder pages on every single memory access, which is too costly. Real systems use approximations such as **second-chance**, which checks one reference bit per page and gives a recently used page a second chance before evicting it.

### Practice Question 2B: Same string, FIFO vs. LRU (10 pts)

**Background.** Same smartwatch, same **3 frames**, same reference string: **5, 4, 2, 1, 4, 3, 2, 5, 3, 1**.

**A. (4 pts)** Trace **FIFO**. Show the frames after each reference, mark each hit or fault, and count the faults. *Use the terms reference string, hit, and page fault.*

> [!example]- Answer
> FIFO evicts the page that has been in memory the longest. Hits don't change the order.
>
> | Ref | Page | F1 | F2 | F3 | Result | Note |
> |---|---|---|---|---|---|---|
> | 1 | 5 | 5 | — | — | **Fault** | empty frame |
> | 2 | 4 | 5 | 4 | — | **Fault** | empty frame |
> | 3 | 2 | 5 | 4 | 2 | **Fault** | empty frame |
> | 4 | 1 | 1 | 4 | 2 | **Fault** | evict 5 (oldest) |
> | 5 | 4 | 1 | 4 | 2 | Hit | |
> | 6 | 3 | 1 | 3 | 2 | **Fault** | evict 4 (oldest) |
> | 7 | 2 | 1 | 3 | 2 | Hit | |
> | 8 | 5 | 1 | 3 | 5 | **Fault** | evict 2 (oldest) |
> | 9 | 3 | 1 | 3 | 5 | Hit | |
> | 10 | 1 | 1 | 3 | 5 | Hit | |
>
> On this **reference string**, FIFO has **6 page faults** and **4 hits** (same as OPT here).

**B. (4 pts)** Trace **LRU** and count the faults. *Use the terms least recently used, hit, and page fault.*

> [!example]- Answer
> LRU evicts the **least recently used** page. Every reference (including a hit) makes that page the most recent.
>
> | Ref | Page | F1 | F2 | F3 | Result | Note |
> |---|---|---|---|---|---|---|
> | 1 | 5 | 5 | — | — | **Fault** | empty frame |
> | 2 | 4 | 5 | 4 | — | **Fault** | empty frame |
> | 3 | 2 | 5 | 4 | 2 | **Fault** | empty frame |
> | 4 | 1 | 1 | 4 | 2 | **Fault** | evict 5 (last used ref 1) |
> | 5 | 4 | 1 | 4 | 2 | Hit | 4 is now most recent |
> | 6 | 3 | 1 | 4 | 3 | **Fault** | evict 2 (last used ref 3) |
> | 7 | 2 | 2 | 4 | 3 | **Fault** | evict 1 (last used ref 4) |
> | 8 | 5 | 2 | 5 | 3 | **Fault** | evict 4 (last used ref 5) |
> | 9 | 3 | 2 | 5 | 3 | Hit | |
> | 10 | 1 | 1 | 5 | 3 | **Fault** | evict 2 (last used ref 7) |
>
> LRU has **8 page faults** and **2 hits**.

**C. (2 pts)** Explain why FIFO beat LRU on this string. *Use the terms FIFO and LRU.*

> [!example]- Answer
> The two algorithms first differ at reference 6. **FIFO** evicted page 4 because it was the oldest arrival, and page 4 is never used again, so that was a perfect choice. **LRU** kept page 4 because the hit at reference 5 made it recently used, and evicted page 2 instead, but page 2 is needed again right away at reference 7. That caused a chain of extra faults (refs 7, 8, 10). LRU assumes a recently used page will be used again soon; on this string that assumption was wrong for page 4, so FIFO had 6 faults and LRU had 8.

### Practice Question 2C: Photo app (10 pts)

**Background.** A photo app gets **3 frames**, empty at the start. Reference string: **1, 2, 3, 1, 4, 1, 5, 2, 1, 3**.

**A. (4 pts)** Trace **FIFO** and **LRU** and count the faults for each. *Use the terms hit, miss, and page fault.*

> [!example]- Answer
> **FIFO:**
>
> | Ref | Page | F1 | F2 | F3 | Result | Note |
> |---|---|---|---|---|---|---|
> | 1 | 1 | 1 | — | — | **Fault** | empty frame |
> | 2 | 2 | 1 | 2 | — | **Fault** | empty frame |
> | 3 | 3 | 1 | 2 | 3 | **Fault** | empty frame |
> | 4 | 1 | 1 | 2 | 3 | Hit | |
> | 5 | 4 | 4 | 2 | 3 | **Fault** | evict 1 (oldest) |
> | 6 | 1 | 4 | 1 | 3 | **Fault** | evict 2 (oldest) |
> | 7 | 5 | 4 | 1 | 5 | **Fault** | evict 3 (oldest) |
> | 8 | 2 | 2 | 1 | 5 | **Fault** | evict 4 (oldest) |
> | 9 | 1 | 2 | 1 | 5 | Hit | |
> | 10 | 3 | 2 | 3 | 5 | **Fault** | evict 1 (oldest) |
>
> FIFO: **8 page faults** (misses), **2 hits**.
>
> **LRU:**
>
> | Ref | Page | F1 | F2 | F3 | Result | Note |
> |---|---|---|---|---|---|---|
> | 1 | 1 | 1 | — | — | **Fault** | empty frame |
> | 2 | 2 | 1 | 2 | — | **Fault** | empty frame |
> | 3 | 3 | 1 | 2 | 3 | **Fault** | empty frame |
> | 4 | 1 | 1 | 2 | 3 | Hit | 1 now most recent |
> | 5 | 4 | 1 | 4 | 3 | **Fault** | evict 2 (least recently used) |
> | 6 | 1 | 1 | 4 | 3 | Hit | |
> | 7 | 5 | 1 | 4 | 5 | **Fault** | evict 3 (least recently used) |
> | 8 | 2 | 1 | 2 | 5 | **Fault** | evict 4 (least recently used) |
> | 9 | 1 | 1 | 2 | 5 | Hit | |
> | 10 | 3 | 1 | 2 | 3 | **Fault** | evict 5 (least recently used) |
>
> LRU: **7 page faults** (misses), **3 hits**.

**B. (3 pts)** Why does LRU cause fewer faults here? *Use the terms FIFO, LRU, and locality.*

> [!example]- Answer
> Page 1 is used over and over (refs 1, 4, 6, 9). **FIFO** only looks at when a page *arrived*, so at reference 5 it evicted page 1 because it was the oldest, even though page 1 had just been used at reference 4. That caused an extra fault at reference 6. **LRU** sees that page 1 was used recently and keeps it, evicting page 2 instead. Because this string has good **locality** (the recently used page keeps being used), LRU's guess is right, so it has 7 faults instead of FIFO's 8. (For reference, OPT gets 6.)

**C. (3 pts)** Name and explain Belady's anomaly. Can it happen with LRU? *Use the terms FIFO, LRU, and page fault.*

> [!example]- Answer
> Belady's anomaly is when giving a process **more** frames causes **more page faults**. It can happen with **FIFO**: for the string 1, 2, 3, 4, 1, 2, 5, 1, 2, 3, 4, 5, FIFO has 9 faults with 3 frames but 10 faults with 4 frames. It can't happen with **LRU** (or OPT), because they are stack algorithms: the pages kept with n frames are always a subset of the pages kept with n + 1 frames, so more frames can never hurt.

### Practice Question 2D: Thrashing (10 pts)

**Background.** A university lab server runs many student programs. The admin notices: **CPU utilization has dropped from 85% to 12%**, the **paging disk is busy 100% of the time**, and every program is extremely slow. The OS's scheduler responded to the low CPU utilization by **admitting more programs**.

**A. (3 pts)** What is happening? *Use the terms thrashing and page fault.*

> [!example]- Answer
> The server is **thrashing**. Processes are spending almost all their time waiting for **page faults** to be serviced by the disk instead of running, which is why the disk is at 100% while CPU utilization is only 12%.

**B. (4 pts)** What causes it, and why did admitting more programs make it worse? *Use the terms working set, page fault, and virtual memory.*

> [!example]- Answer
> **Virtual memory** lets the OS run more programs than fit entirely in RAM. Each program needs its **working set** (the pages it's actively using right now) in memory to run well. When the sum of all working sets is bigger than the number of frames, each process keeps evicting pages that it or another process needs right away, so almost every reference becomes a **page fault**. The scheduler saw low CPU utilization and admitted more programs, which split the same frames among even more processes, so each got fewer frames, faulted even more, and CPU utilization dropped further.

**C. (3 pts)** What should the OS do? *Use the terms working set and thrashing.*

> [!example]- Answer
> The OS should reduce the number of programs in memory by **suspending (swapping out)** one or more processes so the remaining ones get enough frames to hold their **working set**. Using the working-set model, it should only admit a new process when the total of the working sets fits in physical memory (or, with page-fault frequency control, when fault rates are low). A better replacement algorithm won't stop **thrashing**, because the problem is too little memory for the load, not a bad choice of victim. Adding RAM is the long-term fix.

### Concept checks (Virtual Memory)

> [!question] Quick questions
> 1. What is demand paging?
> 2. What does the dirty (modified) bit do?
> 3. Hit vs. miss?
> 4. In LRU, does a hit change anything? In FIFO?
> 5. Why does OPT never show Belady's anomaly?

> [!example]- Answers
> 1. Pages are loaded into memory only when they're first referenced, not ahead of time.
> 2. It marks a page that has been written. A dirty page must be written back to disk before its frame is reused; a clean page can just be overwritten.
> 3. A hit means the page was already in a frame; a miss is a page fault and the page must be loaded.
> 4. In LRU a hit makes the page the most recently used, so it changes the eviction order. In FIFO a hit changes nothing.
> 5. It's a stack algorithm: with more frames, the set of pages in memory is always a superset of the set with fewer frames.

---

## Topic 3: Deadlocks

### Practice Question 3A: Video export (10 pts)

**Background.** On a laptop, a video editor (**P1**) holds the **GPU encoder** and is waiting for the **external drive lock** so it can write the file. A backup program (**P2**) holds the **external drive lock** and is waiting for the **GPU encoder** to compress a file. Each resource has **one unit**, and neither program gives up what it holds until it finishes.

**A. (4 pts)** Are P1 and P2 deadlocked? Show how each of the four conditions holds. *Use the terms deadlock, mutual exclusion, hold and wait, no preemption, and circular wait.*

> [!example]- Answer
> Yes, P1 and P2 are in a **deadlock**, because all four conditions hold at once:
> - **Mutual exclusion:** the GPU encoder and the drive lock can each be used by only one program at a time.
> - **Hold and wait:** P1 holds the encoder while waiting for the drive lock, and P2 holds the drive lock while waiting for the encoder.
> - **No preemption:** neither resource can be taken away; each program only releases what it holds when it finishes.
> - **Circular wait:** P1 waits for the drive lock held by P2, and P2 waits for the encoder held by P1, so P1 → P2 → P1 is a cycle.
>
> In the resource allocation graph, this cycle involves only single-unit resources, so the deadlock is certain.

**B. (3 pts)** Suppose the drive lock had **two** units and P2 held only one of them. Would a cycle in the graph still prove deadlock? *Use the terms deadlock and circular wait.*

> [!example]- Answer
> No. With multiple units, a cycle is necessary but not sufficient for **deadlock**. If one unit of the drive lock is free, P1 can take it, finish, and release the encoder, so P2 can then continue. There may look like a **circular wait** in the graph, but it isn't a real one because a free unit breaks it. You'd have to run the detection algorithm to be sure.

**C. (3 pts)** The OS adopts an ordered resource policy: **GPU encoder = 1, drive lock = 2**. Explain how this stops the deadlock and which condition it breaks. *Use the terms ordered resource policy and circular wait.*

> [!example]- Answer
> Under the **ordered resource policy**, every process must request resources in increasing number order. P2 would have to request the GPU encoder (1) **before** the drive lock (2). So whichever program gets the encoder first can then get the drive lock and finish, while the other one waits without holding anything. Since waits can only point from a lower-numbered resource to a higher one, a loop back is impossible. This breaks **circular wait**, so deadlock can't happen.

### Practice Question 3B: Banker's algorithm (10 pts)

**Background.** A system has 5 processes and 3 resource types. **Total: A = 9, B = 5, C = 7.**

| Process | Allocation (A B C) | Max (A B C) |
|---|---|---|
| P0 | 1 1 2 | 4 3 3 |
| P1 | 2 1 0 | 3 2 2 |
| P2 | 3 0 1 | 5 0 3 |
| P3 | 0 2 0 | 1 4 2 |
| P4 | 1 0 1 | 3 1 1 |

**A. (3 pts)** Compute Available and the Need matrix. *Use the terms Allocation, Max, Need, and Available.*

> [!example]- Answer
> **Available** = Total − sum of each **Allocation** column:
> - A: 1 + 2 + 3 + 0 + 1 = 7, so 9 − 7 = **2**
> - B: 1 + 1 + 0 + 2 + 0 = 4, so 5 − 4 = **1**
> - C: 2 + 0 + 1 + 0 + 1 = 4, so 7 − 4 = **3**
>
> Available = **(2, 1, 3)**.
>
> **Need** = **Max** − Allocation:
>
> | Process | Max − Allocation | Need |
> |---|---|---|
> | P0 | (4−1, 3−1, 3−2) | **3 2 1** |
> | P1 | (3−2, 2−1, 2−0) | **1 1 2** |
> | P2 | (5−3, 0−0, 3−1) | **2 0 2** |
> | P3 | (1−0, 4−2, 2−0) | **1 2 2** |
> | P4 | (3−1, 1−0, 1−1) | **2 1 0** |

**B. (4 pts)** Run the safety test step by step. Is the state safe? If so, give a safe sequence. *Use the terms Work, safe state, and safe sequence.*

> [!example]- Answer
> Start with **Work** = Available = (2, 1, 3).
> - **P0:** Need (3,2,1) ≤ (2,1,3)? No, 3 > 2. Skip.
> - **P1:** Need (1,1,2) ≤ (2,1,3)? Yes. P1 finishes. Work = (2,1,3) + (2,1,0) = **(4,2,3)**.
> - **P2:** Need (2,0,2) ≤ (4,2,3)? Yes. P2 finishes. Work = (4,2,3) + (3,0,1) = **(7,2,4)**.
> - **P3:** Need (1,2,2) ≤ (7,2,4)? Yes. P3 finishes. Work = (7,2,4) + (0,2,0) = **(7,4,4)**.
> - **P4:** Need (2,1,0) ≤ (7,4,4)? Yes. P4 finishes. Work = (7,4,4) + (1,0,1) = **(8,4,5)**.
> - **P0:** Need (3,2,1) ≤ (8,4,5)? Yes. P0 finishes. Work = (8,4,5) + (1,1,2) = **(9,5,7)**.
>
> Every process can finish, so the system is in a **safe state**. A **safe sequence** is **⟨P1, P2, P3, P4, P0⟩**. (Check: final Work (9,5,7) equals the Total.)

**C. (3 pts)** P0 now requests **(1, 1, 0)**. Should the Banker's algorithm grant it? Show your work. *Use the terms Need, Available, and unsafe state.*

> [!example]- Answer
> 1. Request (1,1,0) ≤ P0's **Need** (3,2,1)? Yes.
> 2. Request (1,1,0) ≤ **Available** (2,1,3)? Yes.
> 3. Pretend to grant it: Available = (2−1, 1−1, 3−0) = **(1,0,3)**; P0's Allocation = (2,2,2); P0's Need = (3−1, 2−1, 1−0) = **(2,1,1)**.
>
> Safety test with Work = (1,0,3):
> - P0 Need (2,1,1): 2 > 1. No.
> - P1 Need (1,1,2): 1 > 0 for B. No.
> - P2 Need (2,0,2): 2 > 1 for A. No.
> - P3 Need (1,2,2): 2 > 0 for B. No.
> - P4 Need (2,1,0): 2 > 1 for A. No.
>
> No process can finish, so the new state would be an **unsafe state**. The request is **denied**: the state is rolled back and P0 waits.

### Practice Question 3C: Prevention (10 pts)

**Background.** A print shop's OS manages a **scanner**, a **printer**, and a **laminator**. Jobs often grab one device and then wait for another, and the shop keeps getting stuck.

**A. (3 pts)** The OS requires every job to request **all** the devices it will need before it starts, and it gets all or none. Which condition does this break, and what's the downside? *Use the terms hold and wait and deadlock.*

> [!example]- Answer
> This breaks **hold and wait**, because a job never holds one device while waiting for another: it either has everything it needs or nothing. Without hold and wait, **deadlock** can't happen. The downside is poor utilization: a job holds devices for its whole run even when it's only using one, and a job that needs many devices may wait a long time (starvation).

**B. (4 pts)** Instead, the OS numbers the devices (scanner = 1, printer = 2, laminator = 3) and requires increasing-order requests. A job holds the printer and now wants the scanner. What must it do, and why does the rule prevent deadlock? *Use the terms ordered resource policy and circular wait.*

> [!example]- Answer
> Under the **ordered resource policy**, a job holding the printer (2) may only request devices numbered higher than 2, so it may not request the scanner (1). It must release the printer, then request the scanner (1) and then the printer (2) in order. Because every chain of waiting goes from lower to higher numbers, no chain can loop back to its start, so **circular wait** is impossible and deadlock can't happen.

**C. (3 pts)** Why can't the OS just break mutual exclusion or no preemption for these devices? *Use the terms mutual exclusion and no preemption.*

> [!example]- Answer
> Breaking **mutual exclusion** would mean two jobs using the printer at the same time, which would mix their pages, so these devices are inherently single-user. Breaking **no preemption** would mean taking a device away halfway through a job; you can't take a half-laminated sheet back out and resume later, because the device's state can't be saved and restored like a CPU's registers. That's why prevention for physical devices usually targets hold and wait or circular wait instead.

### Concept checks (Deadlocks)

> [!question] Quick questions
> 1. Safe vs. unsafe vs. deadlocked?
> 2. What does the Banker's algorithm require processes to declare?
> 3. Which condition does none of the handling strategies attack?
> 4. After the safety test finishes successfully, what should Work equal?
> 5. Prevention vs. avoidance?

> [!example]- Answers
> 1. **Safe:** a safe sequence exists. **Unsafe:** none exists, so deadlock is possible but hasn't happened. **Deadlocked:** processes are actually stuck.
> 2. Their **Max** claim for each resource type, in advance.
> 3. **Mutual exclusion**; most resources can't be shared.
> 4. The **Total** resources of the system (every process has released everything).
> 5. **Prevention** uses static rules that make one condition impossible. **Avoidance** checks each request at run time and only grants it if the state stays safe.

---

## Topic 4: Your Own Question (exam-ready)

> [!tip] Exam tips for Q4
> Write the question exactly, then the answer in full sentences. **Bold or clearly use at least three course terms** (this answer uses: instruction set architecture, registers, program counter, logical address, physical address, virtual memory, page table, MMU, TLB, kernel mode, system call, page fault). Don't copy word for word; practice writing your own version from the refresher in §4.

**Question:** How does my computer's processor actually understand the machine instructions in a program as commands, and why does that matter when moving from a 32-bit operating system to a 64-bit one (for example, why couldn't my old 32-bit Windows use all of my 8 GB of RAM, and why can't 64-bit programs run on it)?

> [!example]- Model answer
> A program is compiled into machine code, which is a sequence of binary instructions defined by the CPU's **instruction set architecture (ISA)**. Each instruction contains an opcode that says which operation to perform and operands that name **registers**, constants, or memory addresses. The CPU runs a fetch–decode–execute cycle: it uses the **program counter** to fetch the next instruction from memory, the control unit decodes the opcode bits into control signals, and the ALU or the memory unit executes it before the program counter moves on. Every address the program uses, including the program counter, is a **logical address**, so the **MMU** translates it into a **physical address** through the process's **page table**, using the **TLB** to cache recent translations. If the page isn't in RAM, a **page fault** traps to the operating system, which loads the page and restarts the instruction. Privileged instructions only run in **kernel mode**, so a program asks the OS for services with a **system call**.
>
> The terms "32-bit" and "64-bit" describe how wide the registers and memory addresses are in the ISA. A 32-bit address can only take 2³² values, so each process has at most 4 GB of **virtual memory**, and a standard 32-bit OS can only use about 4 GB of RAM in total, minus space reserved for the kernel and devices, which is why my old 32-bit system couldn't use all 8 GB. A 64-bit ISA has 64-bit registers and pointers, twice as many general-purpose registers, and new instruction encodings, so the address space grows to 2⁴⁸ bytes (256 TB) on today's CPUs. To map that space, the page table changes from two levels with 4-byte entries to four levels with 8-byte entries, which is why the TLB matters even more on 64-bit systems. Because a 32-bit CPU mode can't decode 64-bit instructions, a 64-bit program can't run on a 32-bit OS. A 64-bit CPU does have a compatibility mode, so a 64-bit OS can still run old 32-bit programs, but each of those programs is still limited to 4 GB, and all drivers must be 64-bit because they run inside the kernel's address space.

> [!example]- Shorter version (if you're short on time)
> **Question:** How does my CPU understand machine instructions, and why couldn't my 32-bit OS use more than 4 GB of RAM?
>
> **Answer:** The CPU follows an **instruction set architecture**, which defines the binary format of every instruction. It uses the **program counter** to fetch each instruction, decodes its opcode, and executes it using its **registers**. Every address a program uses is a **logical address** that the MMU translates to a **physical address** through the **page table**. On a 32-bit OS, registers and addresses are 32 bits wide, so there are only 2³² = 4,294,967,296 possible addresses, which is 4 GB of **virtual memory** per process. A 64-bit OS uses 64-bit registers and addresses, so processes can use far more memory, but its page tables need more levels, and 64-bit programs can't run on a 32-bit OS because the CPU in 32-bit mode can't decode their instructions.

---

# One-Page Summary

| Topic | Remember |
|---|---|
| Page/offset | page = addr ÷ size (whole), offset = remainder |
| Physical address | frame × page size + offset |
| First / next / best / worst fit | first big enough / first after last spot / smallest big enough / largest |
| Internal fragmentation | Waste inside a block; **paging** (last page): pages × size − size |
| External fragmentation | Free total is enough but not contiguous; contiguous allocation & segmentation; fix = compaction |
| Segmentation | (seg, offset); offset < limit → base + offset, else trap |
| Demand paging | Load a page only on first reference; present bit 0 → page fault |
| Page fault steps | Trap → find page on disk → free/evict frame → load → update page table → restart instruction |
| OPT | Evict page used farthest in future; benchmark only |
| FIFO | Evict oldest arrival; hits change nothing; Belady's anomaly |
| LRU | Evict least recently used; hits refresh; approximated by second-chance/aging |
| Thrashing | CPU ↓, disk ↑; working sets don't fit; **suspend a process** |
| Working set | Pages used in last Δ references; ΣWSS > frames → thrashing |
| 4 conditions | Mutual exclusion, hold and wait, no preemption, circular wait (all four needed) |
| RAG | No cycle → safe; cycle + single units → deadlock; cycle + multi units → maybe |
| Prevention | All-at-once → hold and wait; ordered resources → circular wait |
| Banker's | Need = Max − Allocation; Work = Available; Need ≤ Work → Work += Allocation |
| Request check | ≤ Need, ≤ Available, pretend grant, safety test → grant or roll back |
| 32 vs 64-bit | Register/pointer width; 2³² = 4 GB vs 2⁴⁸ = 256 TB; 2-level vs 4-level page tables |
