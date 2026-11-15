---
type: study-guide
course: CS431
exam: Midterm
tags: [cs431, midterm, exam-prep, operating-systems]
---

# CS431 Midterm Prep
*[[CS431 - Operating Systems]] · Midterm · covers [[Processes, Threads & Resources - MOC|Processes, Threads & Resources]] and [[CPU Scheduling - MOC|CPU Scheduling]]*

**Concept notes:** [[Process]] · [[Process Control Block]] · [[Context Switch]] · [[Interrupt]] · [[System Call]] · [[Kernel Mode and User Mode]] · [[CPU Scheduling Algorithms]] · [[Thread]]

> [!info] Exam at a glance
> - **40 minutes**, 3 questions × 10 points (scenario + parts A/B/C)
> - Closed book, closed notes, no AI
> - **~13 minutes per question**
> - Typed answers, complete sentences, **use every listed term**
> - Gantt charts typed as intervals: `P1 0–2, P2 2–5, P1 5–9`
> - **Show every subtraction** (`9 − 2 = 7`) — a bare number earns partial credit at most

**How to use this note:** Read the cheat-sheet sections, then work the practice questions at the bottom *before* opening the folded answers. Time yourself at 13 minutes each.

---

## 1. Processes, States, and Sharing the CPU

### Core definitions

| Term                            | What to say on the exam                                                                                                                                                                  |
| ------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Process**                     | A program in execution: its code plus its current state (registers, program counter, memory, open resources).                                                                            |
| **PCB** (Process Control Block) | The kernel's record for one process. Holds: process ID, **state**, saved registers + program counter, memory info, open files/resources, scheduling info (priority), parent/child links. |
| **Running**                     | The process is currently executing on the CPU.                                                                                                                                           |
| **Ready**                       | The process could run but is waiting in the **ready list** for the scheduler to pick it.                                                                                                 |
| **Blocked (Waiting)**           | The process cannot continue until something happens (I/O completes, a resource is released). It sits on that resource's **waiting list**.                                                |
| **Context switch**              | Saving the running process's CPU state into its PCB, then loading another process's state from its PCB so it can run. Pure overhead — no useful work happens during it.                  |
| **Interrupt**                   | An *asynchronous* signal from hardware (timer, disk finished, keyboard) that makes the CPU stop and jump to the kernel.                                                                  |
| **Trap**                        | A *synchronous* event caused by the running instruction itself — a system call, or an error like divide-by-zero. Also transfers control to the kernel.                                   |
| **Interrupt handler**           | The kernel routine that runs in response to a specific interrupt/trap, then returns control (possibly to a different process).                                                           |
| **Multiprogramming**            | Keeping several processes in memory so that when one blocks for I/O, the CPU switches to another. Goal: **keep the CPU busy**.                                                           |
| **Time-sharing**                | Multiprogramming plus a **timer interrupt** that gives each process a short time slice, so many interactive users all get quick responses. Goal: **fast response**.                      |

> [!tip] Interrupt vs. Trap — the one-liner
> An **interrupt** comes from *outside* the running program (a device); a **trap** is caused *by* the running program (a system call or error).

### State transitions (memorize all four)

```
            dispatch (scheduler picks it)
   Ready  ───────────────────────────────▶  Running
     ▲   ◀───────────────────────────────    │
     │      preempted / time slice ends      │
     │                                        │ requests I/O or a busy resource
     │      I/O done / resource granted       ▼
     └────────────────────────────────────  Blocked
```

- **Ready → Running:** scheduler dispatches it (context switch loads its PCB).
- **Running → Ready:** preempted — timer interrupt ends its slice, or a higher-priority/shorter job arrives.
- **Running → Blocked:** it asks for I/O or a resource that isn't available; it goes on that resource's **waiting list** (recorded in the resource control block).
- **Blocked → Ready:** the I/O finishes (device interrupt) or the resource is released and granted to it.

> [!warning] Common trap
> **Blocked never goes straight to Running.** When the resource is released, the process goes to **Ready** and waits for the scheduler.

### What actually happens: a disk read, step by step
1. Process is **Running** and calls `read()` → a **trap** into the kernel.
2. Kernel starts the disk I/O; process moves **Running → Blocked** and goes on the disk's waiting list.
3. **Context switch:** kernel saves its state in its PCB, picks a Ready process, loads that one's PCB.
4. Later the disk finishes and raises an **interrupt**; the **interrupt handler** moves the waiting process **Blocked → Ready**.
5. Eventually the scheduler dispatches it: **Ready → Running**.

### Context switch steps
1. Save CPU registers + program counter of the current process into **its PCB**.
2. Update its state in the PCB (to Ready or Blocked) and put it on the correct list.
3. Scheduler picks the next process from the ready list.
4. Load that process's registers + program counter from **its PCB**; set it to Running.

---

## 2. CPU Scheduling

### Formulas (write them out with numbers every time)

| Metric | Formula |
|---|---|
| **Turnaround time** | completion time − arrival time |
| **Waiting time** | turnaround time − CPU burst *(no I/O case)* = total time spent in the Ready list |
| **Response time** | time first gets the CPU − arrival time |
| **Average turnaround** | (sum of turnaround times) / number of processes |

### The algorithms

| Algorithm | Preemptive? | Rule | Strength | Weakness |
|---|---|---|---|---|
| **FIFO / FCFS** | No | Run in arrival order, each to completion | Simple, fair in order | **Convoy effect**: short jobs stuck behind a long one |
| **SJF** | No | When CPU frees up, pick the shortest burst among arrived jobs | Minimizes avg turnaround (non-preemptive) | Must know burst lengths; long jobs can **starve** |
| **SRT** (Shortest Remaining Time) | Yes | Whenever a job arrives, run whichever has the least *remaining* time | Best avg turnaround; great response for short jobs | Must know bursts; more context switches; long jobs can **starve** |
| **Round Robin (RR)** | Yes | Each job runs for at most one **time quantum**, then goes to the back of the ready queue | Good response time, no starvation | Higher avg turnaround; quantum too small → context-switch overhead; too large → acts like FIFO |

- **Preemptive** = the OS can take the CPU away from a running process (timer or arrival of a better job).
- **Non-preemptive** = once a process gets the CPU, it keeps it until it finishes or blocks.

> [!tip] Round Robin tie-breaking rule
> If a new process arrives at the *same moment* a quantum ends, put the **new arrival in the queue first**, then the preempted process. State this assumption in your answer if it matters.

### Worked example — all four algorithms on one workload

| Process | Arrival | Burst |
|---|---|---|
| P1 | 0 | 6 |
| P2 | 1 | 3 |
| P3 | 2 | 1 |
| P4 | 4 | 2 |

**FIFO:** `P1 0–6, P2 6–9, P3 9–10, P4 10–12`
- Turnaround: P1 = 6 − 0 = 6, P2 = 9 − 1 = 8, P3 = 10 − 2 = 8, P4 = 12 − 4 = 8 → avg = 30 / 4 = **7.5**
- Response: P1 = 0 − 0 = 0, P2 = 6 − 1 = 5, P3 = 9 − 2 = 7, P4 = 10 − 4 = 6
- Waiting: 0, 5, 7, 6 → avg = 18 / 4 = 4.5

**SJF (non-preemptive):** only P1 is present at 0, so it runs to 6. At 6, pick shortest: P3 (1), then P4 (2), then P2 (3).
`P1 0–6, P3 6–7, P4 7–9, P2 9–12`
- Turnaround: P1 = 6 − 0 = 6, P2 = 12 − 1 = 11, P3 = 7 − 2 = 5, P4 = 9 − 4 = 5 → avg = 27 / 4 = **6.75**
- Response: P1 = 0, P2 = 9 − 1 = 8, P3 = 6 − 2 = 4, P4 = 7 − 4 = 3

**SRT (preemptive):**
- t=1: P2 (3) < P1's remaining 5 → P2 preempts.
- t=2: P3 (1) < P2's remaining 2 → P3 preempts.
- t=3: P2 (2 left) beats P1 (5 left). t=4: P4 arrives (2), P2 has 1 left → P2 continues.
- t=5: P4 (2) beats P1 (5).

`P1 0–1, P2 1–2, P3 2–3, P2 3–5, P4 5–7, P1 7–12`
- Turnaround: P1 = 12 − 0 = 12, P2 = 5 − 1 = 4, P3 = 3 − 2 = 1, P4 = 7 − 4 = 3 → avg = 20 / 4 = **5**
- Response: P1 = 0, P2 = 1 − 1 = 0, P3 = 2 − 2 = 0, P4 = 5 − 4 = 1

**Round Robin, quantum = 2:**
- 0–2 P1 (4 left). At t=2 queue: P2, P3, then P1.
- 2–4 P2 (1 left). P4 arrives at 4 → queue: P3, P1, P4, P2.
- 4–5 P3 done. 5–7 P1 (2 left). 7–9 P4 done. 9–10 P2 done. 10–12 P1 done.

`P1 0–2, P2 2–4, P3 4–5, P1 5–7, P4 7–9, P2 9–10, P1 10–12`
- Turnaround: P1 = 12 − 0 = 12, P2 = 10 − 1 = 9, P3 = 5 − 2 = 3, P4 = 9 − 4 = 5 → avg = 29 / 4 = **7.25**
- Response: P1 = 0, P2 = 2 − 1 = 1, P3 = 4 − 2 = 2, P4 = 7 − 4 = 3

> [!summary] What the comparison shows
> SRT has the best average turnaround (5). FIFO is worst (7.5) because of the **convoy effect** behind P1. RR has decent **response times** (all ≤ 3) but higher turnaround than SRT, because it keeps switching instead of finishing short jobs first. P1 does worst under SRT — long jobs get pushed back, which can become **starvation**.

---

## 3. Threads

### Core definitions

| Term | What to say on the exam |
|---|---|
| **Thread** | A single flow of execution *inside* a process. Threads of the same process share its code, data (global memory), and open files, but each has its own registers, program counter, and stack. |
| **TCB** (Thread Control Block) | The record for one thread: thread ID, state, saved registers, program counter, stack pointer. Much smaller than a PCB because the shared stuff lives in the process's PCB. |
| **User-level threads** | Managed by a thread library in user space; the kernel sees only one process. Fast to create and switch (no kernel call). But if one thread makes a **blocking** system call, the **whole process blocks**, and they can't run on multiple cores at once. |
| **Kernel-level threads** | Known to and scheduled by the kernel. If one blocks, others keep running; they can run **in parallel on different cores**. Slower to create/switch (requires the kernel). |

### Threads vs. processes

| | Processes | Threads (same process) |
|---|---|---|
| Memory | Separate address spaces | Shared address space |
| Communication | Needs OS help (pipes, messages, shared memory) | Just read/write shared variables |
| Create / switch cost | Expensive (new PCB, new address space) | Cheap (just a TCB and a stack) |
| Isolation | A crash usually affects only that process | A bug in one thread can corrupt the others |

### Mapping user threads to kernel threads / cores

| Model | Description | Blocking? | Uses multiple cores? |
|---|---|---|---|
| **Many-to-one** | Many user threads → 1 kernel thread | One blocking call blocks all | No |
| **One-to-one** | Each user thread → its own kernel thread | Others keep running | Yes |
| **Many-to-many** | Many user threads multiplexed over several kernel threads | Others keep running | Yes |

> [!tip] Core vs. thread
> Only **kernel-level** threads can be placed on different cores, because the kernel is what assigns work to cores. On a 4-core machine, up to 4 kernel threads run truly *in parallel*.

---

## 4. Full-Points Checklist (from the study guide)
- [ ] Answered **every** sub-question in the part (chart, response time, average = 3 separate scores)
- [ ] Used **every listed term**, correctly
- [ ] Showed the subtraction for **every** time
- [ ] Tied the answer to the scenario's process names and times
- [ ] Kept it short: 2–3 clear sentences per question

---

## 5. Practice Exam (30 points, 40 minutes)

> [!note] Do these under exam conditions. Unfold the answers only after you've typed your own.

### Practice Question 1 — Processes and the CPU (10 pts)

**Background:** A laptop with one CPU uses time-sharing with a timer that fires every 10 ms. A music player (P1) is Running when it needs to read the next song from disk. Meanwhile, a text editor (P2) is in the Ready list.

**A. (4 pts)** Describe what happens from the moment P1 asks to read the disk until P2 starts running. *Use: trap, Running, Blocked, context switch, PCB.*

> [!example]- Model answer A
> P1 makes a read system call, which causes a **trap** into the kernel. The kernel starts the disk operation, and because P1 cannot continue until the data arrives, it moves from **Running** to **Blocked** and is put on the disk's waiting list. The kernel then performs a **context switch**: it saves P1's registers and program counter into P1's **PCB**, picks P2 from the ready list, and loads P2's saved state from P2's PCB so P2 becomes Running.
>
> *Points: trap from system call (1), Running → Blocked (1), state saved to PCB (1), next process loaded and run (1).*

**B. (3 pts)** The disk finishes loading the song. How does the OS find out, and what state does P1 go to? *Use: interrupt, interrupt handler, Ready.*

> [!example]- Model answer B
> The disk controller raises an **interrupt** when the read completes. The CPU stops what it is doing and runs the disk's **interrupt handler**, which finds P1 on the disk's waiting list and moves it from Blocked to **Ready**. P1 does not run immediately; it waits in the ready list until the scheduler picks it.
>
> *Points: device interrupt (1), handler runs (1), Blocked → Ready, not straight to Running (1).*

**C. (3 pts)** P2 never does I/O and could run forever. How does the OS make sure P1 still gets the CPU back? Why is this a time-sharing system and not just multiprogramming? *Use: time-sharing, multiprogramming, interrupt.*

> [!example]- Model answer C
> The timer raises an **interrupt** every 10 ms. When it fires, the kernel takes the CPU away from P2, moves P2 back to Ready, and can dispatch P1. Plain **multiprogramming** only switches when a process blocks, so a CPU-bound P2 could keep the CPU indefinitely. **Time-sharing** adds the timer so every process gets regular short turns, which keeps the music player responsive.
>
> *Points: timer interrupt preempts P2 (1), multiprogramming switches only on blocking (1), time-sharing gives regular slices for responsiveness (1).*

---

### Practice Question 2 — CPU Scheduling (10 pts)

**Background:** One CPU, no I/O. Times in ms.

| Process | Arrival | Burst |
|---|---|---|
| P1 | 0 | 5 |
| P2 | 1 | 3 |
| P3 | 2 | 1 |

**A. (4 pts)** Draw the Gantt chart for Round Robin with quantum = 2 (new arrivals enter the queue before a preempted process). What is P3's response time, and what is the average turnaround time?

> [!example]- Model answer A
> P1 runs 0–2 and has 3 left. By time 2, P2 (arrived at 1) and P3 (arrived at 2) are in the queue, and P1 goes behind them. P2 runs 2–4 (1 left), P3 runs 4–5 and finishes, P1 runs 5–7 (1 left), P2 runs 7–8 and finishes, and P1 runs 8–9 and finishes.
>
> **Gantt chart:** P1 0–2, P2 2–4, P3 4–5, P1 5–7, P2 7–8, P1 8–9
>
> P3's response time is 4 − 2 = 2 ms.
> Turnaround: P1 = 9 − 0 = 9, P2 = 8 − 1 = 7, P3 = 5 − 2 = 3. Average = (9 + 7 + 3) / 3 = 19 / 3 ≈ 6.33 ms.
>
> *Points: Gantt chart (2), P3 response with working (1), average turnaround with working (1).*

**B. (3 pts)** What is P1's waiting time under Round Robin? What happens at each time-quantum boundary, and what goes wrong if the quantum is made very small? *Use: time quantum, context switch, preemptive.*

> [!example]- Model answer B
> P1's waiting time is its turnaround minus its burst: 9 − 5 = 4 ms. Round Robin is **preemptive**: when a process uses up its **time quantum**, the timer interrupts it and the OS performs a **context switch** to the next process in the ready queue. If the quantum is very small, the CPU spends a large share of its time on context switches instead of real work, which raises overhead.
>
> *Points: waiting time with working (1), preemption at quantum end via context switch (1), small quantum → overhead (1).*

**C. (3 pts)** Redo the schedule with SRT. How does the average turnaround compare, and what is the risk to long processes? *Use: SRT, starvation.*

> [!example]- Model answer C
> Under **SRT**, P2 (3) preempts P1 (4 left) at time 1, and P3 (1) preempts P2 (2 left) at time 2. At time 3, P2 (2 left) runs before P1 (4 left).
>
> **Gantt chart:** P1 0–1, P2 1–2, P3 2–3, P2 3–5, P1 5–9
>
> Turnaround: P1 = 9 − 0 = 9, P2 = 5 − 1 = 4, P3 = 3 − 2 = 1. Average = (9 + 4 + 1) / 3 = 14 / 3 ≈ 4.67 ms, lower than Round Robin's 6.33 ms. The risk is **starvation**: if short processes keep arriving, a long process like P1 could be pushed back again and again and never finish.
>
> *Points: correct SRT chart (1), average with comparison (1), explains starvation (1).*

---

### Practice Question 3 — Threads (10 pts)

**Background:** A web server on a 4-core machine must handle hundreds of client requests at once. Each request reads a file from disk and sends it back.

**A. (3 pts)** Why should the server use threads instead of creating a new process per request? *Use: threads, PCB, TCB, address space.*

> [!example]- Model answer A
> **Threads** of one process share the same **address space**, so all request handlers can share the server's code, cache, and open files without OS help. Creating a thread only requires a small **TCB** (registers, program counter, stack pointer) and a stack, while a new process requires a full **PCB** and its own address space, so threads are much cheaper to create and switch between.
>
> *Points: shared address space (1), TCB vs PCB size/cost (1), applies to the server (1).*

**B. (4 pts)** The server uses **user-level threads**. One thread reads a file from disk. What happens to the other request threads? How would kernel-level threads change this? *Use: user-level threads, kernel-level threads, Blocked.*

> [!example]- Model answer B
> With **user-level threads**, the kernel only knows about the one process. When one thread makes a blocking disk read, the kernel moves the entire process to **Blocked**, so every other request thread stops too, even though they could have run. With **kernel-level threads**, the kernel schedules each thread separately, so only the thread doing the disk read becomes Blocked and the other threads keep serving clients.
>
> *Points: kernel unaware of user threads (1), whole process Blocked (1), kernel threads block individually (1), others keep running (1).*

**C. (3 pts)** Which mapping model lets the server use all 4 cores, and why can't many-to-one do it? *Use: many-to-one, one-to-one, cores.*

> [!example]- Model answer C
> **Many-to-one** maps all user threads onto a single kernel thread, and the kernel can only put that one thread on one core at a time, so the server uses just 1 of the 4 **cores**. **One-to-one** gives each user thread its own kernel thread, so the kernel can run up to four of them truly in parallel, one per core. (Many-to-many would also work.)
>
> *Points: many-to-one limited to one core (1), one-to-one → kernel threads on separate cores (1), up to 4 in parallel (1).*

---

## 6. Last-minute recall list
- 4 transitions: Ready→Running, Running→Ready, Running→Blocked, Blocked→Ready
- Interrupt = device, async · Trap = program, sync
- Multiprogramming = CPU busy · Time-sharing = timer + fast response
- Turnaround = done − arrive · Response = first run − arrive · Waiting = turnaround − burst
- FIFO convoy · SJF non-preemptive · SRT preemptive + starvation · RR quantum
- TCB ⊂ PCB idea: threads share address space, own registers + stack
- User threads: one blocks → all block, 1 core · Kernel threads: independent, parallel
