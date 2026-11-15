---
course: CS431
type: exam-prep
topic: Deadlocks
date: 2026-11-04
sources: ["[[Deadlocks]]", "[[Deadlocks - MOC]]", "Slides/Deadlocks.pdf"]
tags: [cs431, exam-prep, operating-systems, deadlock, bankers-algorithm]
---

# CS431 Deadlocks Review

A review of the Deadlocks topic, built from [[Deadlocks]], [[Deadlocks - MOC]] and the slides. Read the cheat sheet first, then work the practice questions at the bottom **before** you open the folded answers.

> [!summary] If you only have 10 minutes
> 1. Learn the **four conditions** and which strategy attacks which one (§1, §6).
> 2. Learn the **cycle rules** (§3). Most "is this a deadlock?" questions come down to that table.
> 3. Work **Practice Question 2** (Banker's) by hand. Write out every vector addition.

---

## 1. What a Deadlock Is

A **deadlock** is a set of processes where each one waits for a resource held by another process in the set, so none of them can ever continue.

- **Traffic analogy:** cars are processes, road sections are resources, and gridlock is the deadlock. Resolving it means someone has to back up.
- Deadlocks are **hard to detect, reproduce and fix**.
- **Most general-purpose operating systems don't prevent deadlocks.** They ignore them and leave it to the user to restart the hung program.

### The four necessary conditions (Coffman, 1971)

Deadlock is possible **only when all four hold at the same time**. Break any one and deadlock can't happen.

| Condition | Meaning | Can we break it? |
|---|---|---|
| **Mutual exclusion** | A resource can be used by only one process at a time | **No.** A printer two processes use at once isn't a printer. |
| **Hold and wait** | A process holds resources while waiting for more | Yes. Request everything up front, or release before requesting (§4). |
| **No preemption** | A resource can't be taken away, only released voluntarily | Yes, after the fact, by preempting and rolling back (§7). |
| **Circular wait** | P1 waits on P2, P2 waits on P3, …, Pn waits on P1 | Yes. Ordered resource numbering (§4). |

> [!tip] One-liner
> "**M**y **H**ouse **N**eeds **C**leaning": **M**utual exclusion, **H**old and wait, **N**o preemption, **C**ircular wait.

---

## 2. Resource Allocation Graphs

| Symbol | Meaning |
|---|---|
| **Circle** | A process |
| **Rectangle** | A resource type |
| **Dot inside a rectangle** | One unit (instance) of that resource |
| **Process → resource** | **Request edge**: the process is waiting for a unit |
| **Resource unit → process** | **Allocation edge**: the process holds that unit |
| **Dashed process → resource** | **Claim edge** (avoidance only): the process *may* request it later |

A process is **blocked** when it has a request edge to a resource that doesn't have enough free units.

**Classic deadlock:** P1 holds R1 and requests R2. P2 holds R2 and requests R1. Neither can ever continue.

### State transitions (resource claim graphs)

| Operation | Effect on the graph |
|---|---|
| **Request** (req r, m) | Adds m request edges from p to r (a dashed claim edge becomes solid) |
| **Acquire** (acq r, m) | Reverses those m edges, so they point from the units of r to p (now allocation edges) |
| **Release** (rel r, m) | Deletes m allocation edges between p and r |

---

## 3. Deadlock Detection

### The cycle rules (memorize this table)

| What you see | Conclusion |
|---|---|
| **No cycle** | **No deadlock.** This is always safe to conclude. |
| **Cycle**, and every resource has **1 unit** | **Deadlock is guaranteed.** The cycle is the proof. |
| **Cycle**, and some resource has **several units** | **Deadlock is possible.** A cycle is *necessary but not sufficient*, so you have to run the detection algorithm. |

> [!warning] Common trap
> "There's a cycle, so it's deadlocked" is only true for **single-unit** resources. With multi-unit resources, a process outside the cycle may finish, release a unit and break the cycle.

### Single-unit resources: the wait-for graph

Remove the resource nodes and keep only processes. Draw **P1 → P2** when P1 is waiting for a resource that P2 holds. **A cycle means deadlock.**

### Multi-unit resources: the detection algorithm

It works like the Banker's safety test (§5), with one change: compare each process's **current Request** instead of its future Need.

```
Work = Available
Finish[i] = false for every process (true if it holds nothing)

Repeat:
  Find i with Finish[i] == false AND Request[i] <= Work
  If found:  Work += Allocation[i];  Finish[i] = true
Until no such i

Any process with Finish[i] == false is DEADLOCKED.
```

> [!note] Why "optimistic"?
> The algorithm assumes a process that can get what it's asking for **right now** will finish and release everything. If that turns out wrong, the next run of detection catches it.

---

## 4. The Handling Strategies

| Strategy | When it acts | How | Cost |
|---|---|---|---|
| **Prevent** (static) | Before execution | Fixed rules that make one condition impossible | No runtime checks, but **wastes resources** |
| **Avoid** (dynamic) | On **every request** | Grant only if the resulting state is **safe**; needs **maximum claims declared in advance** | **O(m·n²)** per request |
| **Detect and recover** | After a deadlock forms | Let it happen, find it, then break it | Nothing until a deadlock, then **pays all at once** |
| **Ignore** | Never | Let the user restart the program | Free. This is what most general-purpose OSes do. |

> [!tip] Which strategy is cheapest?
> It depends entirely on **how often deadlocks actually happen**. If they're rare, restarting a hung program costs less than checking every single request.

### Static prevention

**Breaking hold and wait (three approaches):**
1. **Request everything up front.** The process asks for every resource it will ever need before it starts. This is simple, but resources sit idle for the whole job (low utilization).
2. **Release before requesting.** The process must give up everything it holds before asking for anything new. This prevents deadlock, but it can cause delays and restarts.
3. **Test, then acquire.** Check whether the new resources are free. If they aren't, release everything you hold and try again later. If they are, acquire them, keeping or releasing what you already hold.

**Breaking circular wait (ordered resource policy):**
- Give every resource type a **unique number**.
- Processes must request resources in **strictly increasing order**.
- A cycle would need someone to "loop back" to a lower number, which is now forbidden.
- **Example:** you can request R1 (seq 1) and then R2 (seq 3). You can't request R3 (seq 5) and then R2 (seq 3).

| Prevention pros | Prevention cons |
|---|---|
| Simple; no runtime checks; guaranteed deadlock-free | Inefficient use of resources; can cause unnecessary waiting or **starvation** |

---

## 5. Avoidance and the Banker's Algorithm

### Safe vs. unsafe vs. deadlocked

```
+--------------------------------+
|            UNSAFE              |
|     +--------------------+     |
|     |     DEADLOCKED     |     |
|     +--------------------+     |
+--------------------------------+
|             SAFE               |
+--------------------------------+
```

| State | Meaning |
|---|---|
| **Safe** | At least one **safe sequence** exists: an order in which every process can get its maximum claim, run, and release |
| **Unsafe** | No safe sequence exists. Deadlock is now **possible** (if everyone demands their full claim), but the system might still get lucky. |
| **Deadlocked** | Some set of processes is **actually stuck**. No sequence of transitions can ever unblock them. |

> [!warning] The most tested distinction
> **Unsafe ≠ deadlocked.** Every deadlocked state is unsafe, but an unsafe state isn't necessarily deadlocked. Avoidance refuses to gamble and stays in **safe** states only.

### Data structures

n = number of processes, m = number of resource types.

| Name | Shape | Meaning |
|---|---|---|
| **Available** | vector [m] | Free units of each resource type |
| **Max** | matrix [n × m] | The most of each resource that each process may ever request |
| **Allocation** | matrix [n × m] | What each process holds right now |
| **Need** | matrix [n × m] | **Need = Max − Allocation** |

### The request algorithm (three steps, in this order)

```
1. Request <= Need[i]?       No  → ERROR (the process went over its declared max)
2. Request <= Available?     No  → the process WAITS (not enough free). Safety test never runs.
3. Pretend to grant it:
       Available  -= Request
       Allocation[i] += Request
       Need[i]    -= Request
   Run the SAFETY TEST.
       Safe   → grant it for real
       Unsafe → deny it, ROLL BACK all three, and the process waits
```

### The safety test

```
Work = Available;  Finish[i] = false for all i
Repeat:
  Find i with Finish[i] == false AND Need[i] <= Work
  If found:  Work += Allocation[i];  Finish[i] = true
Until no such i
All Finish true → SAFE (the order you finished them in is the safe sequence)
Otherwise       → UNSAFE
```

> [!tip] Arithmetic check
> When the state is safe, the final **Work equals the total units of each resource**. If it doesn't, you've made an addition error.

> [!warning] Don't mix these up
> - The safety test **adds Allocation**, not Need or Max. A finished process gives back what it *holds*.
> - The comparison uses **Need**, not Max.
> - "≤" for vectors means **every** component is ≤.

### Lecture example (from the slides)

There are 5 processes and three resource types: A = 10, B = 5, C = 7. Available = (3,3,2).

| Process | Allocation | Max | Need |
|---|---|---|---|
| P0 | 0 1 0 | 7 5 3 | 7 4 3 |
| P1 | 2 0 0 | 3 2 2 | 1 2 2 |
| P2 | 3 0 2 | 9 0 2 | 6 0 0 |
| P3 | 2 1 1 | 2 2 2 | 0 1 1 |
| P4 | 0 0 2 | 4 3 3 | 4 3 1 |

Safe sequence: **⟨P1, P3, P4, P2, P0⟩**, and Work ends at (10,5,7).

**Example 2** (after P1 was granted (1,0,2), Available = (2,3,0)):
- **P4 requests (3,3,0).** That's ≤ Need, but it's more than Available (only 2 units of A are free), so P4 **waits**. The safety test never runs.
- **P0 requests (0,2,0).** It passes both cheap checks, but after the tentative grant Available = (2,1,0) and **no process can finish**. The state is **unsafe**, so the request is **denied** even though the units were genuinely free.

---

## 6. Recovery

Recovery starts after detection reports a deadlock. Something has to give up a resource, and **every option throws away work already done**.

| Option | What it does | What it costs |
|---|---|---|
| **Kill processes** | Abort one or more deadlocked processes and return their resources | Their computation is lost; files or databases may be left partly updated |
| **Preempt resources** | Take a resource from a victim, give it to another process, and roll the victim back | Needs **checkpoints** saved in advance |
| **Do nothing** | The operator reboots, or the user kills the hung app | What almost every general-purpose OS actually does |

### Termination: all at once vs. one at a time

| | Abort **all** deadlocked processes | Abort **one at a time**, re-running detection after each |
|---|---|---|
| Result | Breaks the deadlock **immediately** | Breaks it **eventually**, killing as few processes as possible |
| Cost | Throws away work from processes that weren't the problem | Detection runs again after every kill |
| Use when | Recovery must be fast and processes are cheap to restart | Processes are expensive (long jobs, open transactions) |

**Choosing a victim (minimize the cost, not the count):**
- How long it has run, and how long it still needs
- How many resources it holds, and how many it still needs
- How many processes must be killed in total
- Whether it's **interactive** (bad to kill) or a **batch** job that can be resubmitted

Termination is only safe when the process can be **restarted cleanly**.

### Preemption: three questions

1. **Which victim?** Use the same cost calculation as for termination. The cheapest victim is rarely the one causing the deadlock.
2. **How far back?** Far enough that the victim no longer holds the resource. A **total rollback** (restart from scratch) always works but costs the most. A **partial rollback** needs checkpoints, and those cost something even if no deadlock ever happens.
3. **How to avoid starvation?** If the victim is chosen by cost alone, the same cheap process gets picked every time and never finishes. **Fix:** include the **number of previous rollbacks** in the cost.

### Which condition each strategy attacks

| Strategy | Condition attacked |
|---|---|
| Prevention | **Hold and wait** or **circular wait**, before anything runs |
| Avoidance | **None.** All four stay possible, but it refuses the requests that would combine them. |
| Recovery | **No preemption**, after the fact, by throwing away work |
| Nothing | **Mutual exclusion** is never attacked |

> [!note] A conflict in your notes
> [[Deadlocks - MOC]] says killing processes breaks *hold and wait*. The **slides** say recovery breaks **no preemption** after the fact, so go with the slides on the exam.

---

## 7. CS470 Connection

The same idea shows up with database transactions (see [[Deadlock]] and [[Concurrency & Transactions]]):

| CS431 | CS470 |
|---|---|
| Process | Transaction |
| Resource | Lock on a data item |
| Ordered resources | Lock ordering |
| Request everything up front | Conservative 2PL |
| Kill a process | Abort / roll back a transaction |

---

## 8. Practice Exam

> [!note] Do these under exam conditions
> - About 13 minutes per question.
> - Use **every listed term**, and **show every vector addition**.

### Practice Question 1: Detection (10 pts)

**Background:** A system has resource **A with 2 units** and resource **B with 1 unit**. Nothing is free.
- P1 holds one unit of A and is requesting B.
- P2 holds B and is requesting one unit of A.
- P3 holds the other unit of A and isn't requesting anything.

**A. (3 pts)** Is there a cycle in the resource allocation graph? Does that prove a deadlock? *Use: cycle, multiple units, necessary, sufficient.*

> [!example]- Model answer A
> Yes, there's a **cycle**: P1 → B → P2 → A → P1. But A has **multiple units**, so a cycle is **necessary but not sufficient** for deadlock. It only proves deadlock when every resource in it has a single unit. We have to run the detection algorithm to decide.
>
> *Points: identifies the cycle (1), multi-unit means it isn't proof (1), necessary but not sufficient (1).*

**B. (4 pts)** Run the detection algorithm. Is the system deadlocked? *Use: Work, Request, Allocation, Finish.*

> [!example]- Model answer B
> Available = (A,B) = (0,0), so **Work** = (0,0).
> - P3's **Request** (0,0) ≤ (0,0), so P3 can finish. Work = (0,0) + **Allocation** (1,0) = (1,0). **Finish**[P3] = true.
> - P2's Request (1,0) ≤ (1,0). Work = (1,0) + (0,1) = (1,1). Finish[P2] = true.
> - P1's Request (0,1) ≤ (1,1). Work = (1,1) + (1,0) = (2,1). Finish[P1] = true.
>
> Every Finish is true, so the system is **not deadlocked**, even though the graph has a cycle. Work ends at (2,1), which matches the total units.
>
> *Points: correct starting Work (1), each step's comparison and addition shown (2), correct conclusion (1).*

**C. (3 pts)** Now suppose P3 is *also* requesting B. What changes, and which processes are deadlocked? *Use: Finish, deadlocked.*

> [!example]- Model answer C
> Work = (0,0), and now every process requests a unit that isn't free: P1 and P3 want B, and P2 wants A. No process passes the check, so the algorithm stops with **Finish** false for P1, P2 and P3. All three are **deadlocked**. P3 holds the second unit of A that P2 needed, and P3 itself is waiting on B, which P2 holds.
>
> *Points: no process can proceed (1), all three Finish false (1), names P1, P2 and P3 as deadlocked (1).*

---

### Practice Question 2: Banker's Algorithm (10 pts)

**Background:** There are 4 processes and three resource types: **A = 7, B = 5, C = 6**.

| Process | Allocation (A B C) | Max (A B C) |
|---|---|---|
| P0 | 1 0 1 | 4 2 3 |
| P1 | 2 1 0 | 3 2 1 |
| P2 | 1 1 2 | 2 4 3 |
| P3 | 1 0 1 | 5 1 3 |

**A. (3 pts)** Compute the Need matrix and Available. *Use: Need, Max, Allocation, Available.*

> [!example]- Model answer A
> **Need** = **Max** − **Allocation**:
> - P0: (4,2,3) − (1,0,1) = **(3,2,2)**
> - P1: (3,2,1) − (2,1,0) = **(1,1,1)**
> - P2: (2,4,3) − (1,1,2) = **(1,3,1)**
> - P3: (5,1,3) − (1,0,1) = **(4,1,2)**
>
> Total allocated = (1+2+1+1, 0+1+1+0, 1+0+2+1) = (5,2,4).
> **Available** = (7,5,6) − (5,2,4) = **(2,3,2)**.
>
> *Points: Need correct (2), Available correct with subtraction shown (1).*

**B. (4 pts)** Is the current state safe? Give a safe sequence if one exists. *Use: Work, Finish, safe sequence.*

> [!example]- Model answer B
> **Work** = (2,3,2).
> - P0: Need (3,2,2) ≤ (2,3,2)? **No**, not enough A. Skip it.
> - P1: (1,1,1) ≤ (2,3,2)? Yes. Work = (2,3,2) + (2,1,0) = **(4,4,2)**. **Finish**[P1] = true.
> - P2: (1,3,1) ≤ (4,4,2)? Yes. Work = (4,4,2) + (1,1,2) = **(5,5,4)**. Finish[P2] = true.
> - P3: (4,1,2) ≤ (5,5,4)? Yes. Work = (5,5,4) + (1,0,1) = **(6,5,5)**. Finish[P3] = true.
> - P0: (3,2,2) ≤ (6,5,5)? Yes. Work = (6,5,5) + (1,0,1) = **(7,5,6)**. Finish[P0] = true.
>
> All Finish values are true, so the state is **safe**. The **safe sequence** is **⟨P1, P2, P3, P0⟩**. Work ends at (7,5,6), the totals, so the arithmetic checks out.
>
> *Points: correct comparisons (1), additions shown (1), safe sequence (1), conclusion (1).*

**C. (3 pts)** From the original state, **P3 requests (2,1,0)**. Should the Banker's algorithm grant it? *Use: Need, Available, safety test, unsafe, roll back.*

> [!example]- Model answer C
> - **Step 1:** (2,1,0) ≤ P3's **Need** (4,1,2)? Yes.
> - **Step 2:** (2,1,0) ≤ **Available** (2,3,2)? Yes.
> - **Step 3:** grant it tentatively. Available = (2,3,2) − (2,1,0) = (0,2,2). P3's Need = (4,1,2) − (2,1,0) = (2,0,2). P3's Allocation = (3,1,1).
>
> Run the **safety test** with Work = (0,2,2). Every process needs at least one unit of A (P0 3, P1 1, P2 1, P3 2), and none is free. No process can finish, so the state is **unsafe**.
>
> The request is **denied**. Available, Allocation and Need **roll back** to their earlier values, and P3 waits, even though the units it asked for were free.
>
> *Points: both cheap checks shown (1), tentative state computed (1), unsafe so deny and roll back (1).*

> [!question]- Bonus: P1 requests (1,0,0) instead. Granted?
> Yes. It's ≤ Need (1,1,1) and ≤ Available (2,3,2). After the tentative grant, Available = (1,3,2) and P1's Need = (0,1,1).
>
> The safety test gives P1 → (4,4,2), then P2 → (5,5,4), then P3 → (6,5,5), then P0 → (7,5,6). That's **safe, so the request is granted**.

---

### Practice Question 3: Prevention and Recovery (10 pts)

**Background:** A print server uses three resources. The scanner is numbered **1**, the printer **2**, and the disk spool **3**.
- Job J1 holds the disk spool and requests the printer.
- Job J2 holds the printer and requests the disk spool.

**A. (3 pts)** Which of the four conditions hold here? *Use: mutual exclusion, hold and wait, no preemption, circular wait.*

> [!example]- Model answer A
> All four hold:
> - **Mutual exclusion:** the printer and spool can each be used by one job at a time.
> - **Hold and wait:** each job holds one resource while waiting for another.
> - **No preemption:** the OS can't take the printer away from J2.
> - **Circular wait:** J1 waits on J2, and J2 waits on J1.
>
> Since all four hold at once, this is a deadlock.
>
> *Points: names all four (2), ties each one to the scenario (1).*

**B. (3 pts)** Explain how the ordered resource policy would have prevented this. Which job broke the rule? *Use: ordered resource policy, increasing order, circular wait.*

> [!example]- Model answer B
> The **ordered resource policy** requires requests in **strictly increasing order** of resource number. **J1 broke the rule**: it holds the spool (3) and is asking for the printer (2), which is a lower number. Under the policy, J1 would have had to get the printer before the spool. Then both jobs would ask for the printer first, one would wait without holding anything, and a **circular wait** couldn't form.
>
> *Points: states the rule (1), identifies J1 (1), explains why the cycle is impossible (1).*

**C. (4 pts)** The deadlock has already happened. The OS can terminate a job or preempt a resource. J1 is a 3-hour batch job with checkpoints; J2 is an interactive job started 10 seconds ago. Which would you choose, and what's the starvation risk? *Use: victim, rollback, checkpoint, starvation.*

> [!example]- Model answer C
> **Termination** picks a **victim** by cost, not count. Killing the interactive J2 hurts the user, but killing J1 wastes 3 hours of work. Since J1 saves **checkpoints**, **preempting** the spool from J1 and doing a partial **rollback** to its last checkpoint is likely the cheapest option. J2 finishes printing, then J1 resumes. (Killing J2 is also defensible, since it has barely run and the user can resubmit it. Either answer earns credit if the cost reasoning is clear.)
>
> **Starvation:** if victims are chosen by cost alone, the same cheap job could be picked every time and never finish. The fix is to add the **number of previous rollbacks** to the victim's cost.
>
> *Points: a victim choice justified by cost (1), rollback using a checkpoint (1), starvation risk explained (1), the rollback-count fix (1).*

---

## 9. One-Page Summary

| Topic | Remember |
|---|---|
| Deadlock | Everyone in a set waits on another member; nobody can ever continue |
| Four conditions | Mutual exclusion · hold and wait · no preemption · circular wait; **all** four are needed |
| RAG | Circle = process, rectangle = resource, dot = unit; P→R request; R→P allocation; dashed = claim |
| No cycle | No deadlock, guaranteed |
| Cycle, single-unit | Deadlock, guaranteed |
| Cycle, multi-unit | Possible; run the detection algorithm |
| Wait-for graph | Drop the resources; P1 → P2 means P1 waits on something P2 holds |
| Detection algorithm | Like the safety test, but with **Request** instead of Need; any Finish still false is deadlocked |
| Prevention | Static; breaks hold and wait (up front / release / test) or circular wait (ordered numbering); wasteful |
| Avoidance | Dynamic; needs max claims; stays safe; O(m·n²) per request |
| Need | Max − Allocation |
| Request steps | ≤ Need (else error) → ≤ Available (else wait) → tentative grant + safety test (unsafe → deny and roll back) |
| Safety test | Work = Available; find Need ≤ Work; Work += **Allocation**; all done = safe |
| Safe / unsafe / deadlocked | A finishing order exists / deadlock is possible / deadlock has happened |
| Recovery | Kill (all at once or one at a time) or preempt and roll back; choose victims by cost; count rollbacks to prevent starvation |
| Never broken | Mutual exclusion |
| Most real OSes | Ignore deadlock |
