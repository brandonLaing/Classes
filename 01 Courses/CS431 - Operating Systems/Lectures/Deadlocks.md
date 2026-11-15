---
tags: [CS431, operating-systems, deadlock, resource-allocation-graph, wait-for-graph, bankers-algorithm, deadlock-prevention, deadlock-avoidance, deadlock-recovery, safe-state]
topic: Deadlocks
type: lecture
course: CS431
---

# Deadlocks

## What is a Deadlock?

A **deadlock** is a situation where a group of processes are permanently stuck — each process is waiting for a resource held by another process in the group, so none can ever proceed.

Key properties:
- Hard to detect, reproduce, and fix.
- Requires **all four necessary conditions** to hold simultaneously.
- The classic analogy: a traffic gridlock where cars (processes) occupy road sections (resources) and each waits for a section occupied by another — someone must back up.

> [!note]
> 

Most general-purpose operating systems **do not prevent deadlocks** — they either ignore them or let the user/operator handle them.

---

## The Four Necessary Conditions

Deadlock is **only possible** when all four conditions hold at once. Breaking any one makes deadlock impossible.

| Condition | Description |
|-----------|-------------|
| **Mutual Exclusion** | At least one resource can only be used by one process at a time |
| **Hold and Wait** | Processes hold resources while waiting to acquire more |
| **No Preemption** | Resources cannot be forcibly taken from a process — only released voluntarily |
| **Circular Wait** | A cycle exists: P1 waits on P2, P2 waits on P3, …, Pn waits on P1 |

> [!note]
> 

> [!question]
> 

---

## Resource Allocation Graphs

A **resource allocation graph** is the standard tool for visualizing deadlock state.

**Notation:**
- **Circles** = processes
- **Rectangles** = resource types
- **Small dots inside a rectangle** = individual units (instances) of that resource
- **Edge process → resource** = the process is requesting that resource
- **Edge resource (dot) → process** = that unit is allocated to the process

A process is **blocked** if it has request edges pointing to a resource with insufficient free units.

**Classic deadlock example:**
- P1 holds R1 and requests R2
- P2 holds R2 and requests R1
- Neither can proceed → deadlock

> [!note]
> 

---

## Deadlock Detection

### Single-Unit Resources — Wait-For Graph

Derive a **wait-for graph** by removing resource nodes and keeping only process nodes:
- Draw an edge P1 → P2 if P1 is waiting for a resource currently held by P2.

**Rule:** A cycle in the wait-for graph **guarantees** a deadlock (when each resource has exactly one unit).

### Multiple-Unit Resources

With multi-unit resources:
- A cycle is **necessary but not sufficient** for deadlock.
- Must run a detection algorithm to be certain.

**Quick facts:**

| Situation | Conclusion |
|-----------|------------|
| No cycle in graph | No deadlock — guaranteed safe |
| Cycle + every resource has 1 unit | Deadlock — guaranteed |
| Cycle + some resource has multiple units | Deadlock **possible** — run algorithm |

> [!note]
> 

> [!question]
> 

---

## The Three Handling Strategies

| Strategy | How | Cost |
|----------|-----|------|
| **Prevent** | Static rules that break one condition before execution | Cheap at runtime, wastes resources |
| **Avoid** | Check every request dynamically; requires max claims declared upfront | O(m·n²) per request |
| **Detect and Recover** | Let deadlock happen, notice it, then break it | Pays all at once when deadlock occurs |

Most general-purpose OSes choose a fourth option: **ignore it** (let the operator or user reboot).

---

## Static Deadlock Prevention

Impose fixed rules before execution that structurally break one of the four conditions.

### Preventing Hold-and-Wait

Three approaches, each with a different tradeoff:

**Approach 1 — Request everything upfront:**
- A process must request all resources it will ever need before it starts.
- Simple, but reduces utilization (resources sit idle for the whole job).

**Approach 2 — Release before requesting new:**
- A process must release all currently held resources before requesting any new ones.
- Prevents deadlock but can cause delays and unnecessary restarts.

**Approach 3 — Test availability before acquiring:**
- Before requesting new resources, test whether they are available.
- If unavailable: release all held resources and retry later.
- If available: acquire (keeping or releasing previously held resources as needed).

> [!note]
> 

### Preventing Circular Wait — Ordered Resource Policy

Assign each resource type a **unique number**. Require all processes to request resources in **strictly increasing order** of this number.

- A process holding resource with number 5 can only request resources numbered > 5.
- This makes a cycle structurally impossible — you cannot "loop back" to a lower-numbered resource.

**Example:** P1 may request R1 (seq 1) then R2 (seq 3). Not allowed: request R3 (seq 5) then go back and request R2 (seq 3).

> [!note]
> 

> [!question]
> 

### Pros and Cons of Static Prevention

| | Detail |
|---|---|
| **Pros** | Simple, no runtime checks, guaranteed deadlock-free |
| **Cons** | Inefficient resource use; can cause unnecessary waiting or starvation |

---

## Dynamic Deadlock Avoidance

Instead of fixed static rules, **avoidance** checks every resource request at runtime against a model of future state. It grants the request only if the resulting state is **safe**.

Requires processes to declare their **maximum resource claims** in advance.

### Safe State vs. Unsafe State vs. Deadlocked

- **Safe state:** At least one ordering (a *safe sequence*) exists in which every process can eventually obtain its maximum claim, run to completion, and release — feeding resources to the next process in the sequence.
- **Unsafe state:** No such ordering exists. Deadlock has become *possible* if every process demands its full claim, but the system may still get lucky.
- **Deadlocked state:** Some set of processes is actually stuck.

**Critical distinction:** Unsafe ≠ deadlocked. Avoidance keeps the system in safe states only, so deadlock never becomes reachable.

> [!note]
> 

---

## Resource Claim Graphs (for Avoidance)

An enhanced resource allocation graph that adds **dashed edges** representing a process's maximum potential future requests:

- **Dashed edge** P → R = P *may* request R in the future (maximum claim)
- **Solid request edge** P → R = P is *currently* requesting R (dashed becomes solid)
- **Allocation edge** R → P = P currently holds a unit of R

State transitions:
- **Request (req r, m):** creates m new solid edges from P to R
- **Acquisition (acq r, m):** reverses m request edges → now m allocation edges from R units to P
- **Release (rel r, m):** deletes m allocation edges between P and R

The avoidance algorithm simulates granting a request in this graph and tests whether the resulting state is safe before actually granting it.

> [!note]
> 

---

## The Banker's Algorithm

The classic dynamic avoidance algorithm — inspired by loan policies: *don't lend if it'll cause bankruptcy*.

**Steps for each request:**
1. Simulate granting the request (tentatively update state)
2. Run the safety test on the resulting state
3. If safe → grant the request
4. If unsafe → deny the request; roll back to previous state; process waits

Works by using vectors and matrices of resource counts.

### Data Structures

Let n = number of processes, m = number of resource types.

| Structure | Type | Meaning |
|-----------|------|---------|
| `Available` | vector, length m | How many units of each resource type are currently free |
| `Max` | n × m matrix | Maximum demand: Max[i][j] = max units of resource j that process i may ever request |
| `Allocation` | n × m matrix | Current allocation: Allocation[i][j] = units of resource j currently held by process i |
| `Need` | n × m matrix | Remaining need: Need[i][j] = Max[i][j] − Allocation[i][j] |

> [!note]
> 

### Safety Test Algorithm

```
Initialize:
  Work = Available          // simulated available resources
  Finish[i] = false         // has process i been "finished"?

Repeat:
  Find i such that:
    Finish[i] == false  AND  Need[i] <= Work
  If found:
    Work += Allocation[i]   // process i runs and releases its resources
    Finish[i] = true
    (repeat)
  Else:
    If all Finish[i] == true  →  SAFE STATE
    Else                      →  UNSAFE STATE
```

> [!note]
> 

### Worked Example 1

5 processes P0–P4, 3 resource types: A (10 total), B (5 total), C (7 total).

| Process | Allocation A B C | Max A B C | Available A B C | Need A B C |
|---------|-----------------|-----------|-----------------|------------|
| P0 | 0 1 0 | 7 5 3 | 3 3 2 | 7 4 3 |
| P1 | 2 0 0 | 3 2 2 | | 1 2 2 |
| P2 | 3 0 2 | 9 0 2 | | 6 0 0 |
| P3 | 2 1 1 | 2 2 2 | | 0 1 1 |
| P4 | 0 0 2 | 4 3 3 | | 4 3 1 |

Running the safety test with Work = (3,3,2):
- P0 need (7,4,3) > Work → skip
- P1 need (1,2,2) ≤ Work → proceed; Work = (5,3,2); Finish[P1] = T
- P2 need (6,0,0) > Work (not enough A) → skip
- P3 need (0,1,1) ≤ Work → proceed; Work = (7,4,3); Finish[P3] = T
- P4 need (4,3,1) ≤ Work → proceed; Work = (7,4,5); Finish[P4] = T
- P2 need (6,0,0) ≤ Work → proceed; Work = (10,4,7); Finish[P2] = T
- P0 need (7,4,3) ≤ Work → proceed; Work = (10,5,7); Finish[P0] = T

**Safe sequence: ⟨P1, P3, P4, P2, P0⟩**

### Worked Example 2

State S1 (after P1's earlier request for (1,0,2) was granted — P1 now holds (3,0,2), needs (0,2,0); Available = (2,3,0)).

**Can P4 request (3,3,0)?**
- Step 1: Request (3,3,0) ≤ Need P4 (4,3,1)? Yes.
- Step 2: Request (3,3,0) ≤ Available (2,3,0)? No — only 2 units of A are free.
- P4 waits. Safety test never reached.

**Can P0 request (0,2,0)?**
- Step 1: (0,2,0) ≤ Need P0 (7,4,3)? Yes.
- Step 2: (0,2,0) ≤ Available (2,3,0)? Yes.
- Both cheap checks pass → run safety test. Tentative state: Available = (2,1,0).
- Safety test: no process i with Need[i] ≤ (2,1,0) exists (P0 needs 7,2,3; P1 needs 0,2,0 but needs 2B, only 1 free; etc.) — no process can proceed.
- **State is unsafe → request denied.** Available, Allocation, Need rolled back; P0 blocks.

> [!question]
> 

---

## Deadlock Recovery

When detection reports a cycle of stuck processes, something must give up a resource. Every option costs work already done.

| Option | What it does | What it costs |
|--------|-------------|---------------|
| **Kill processes** | Abort one or more deadlocked processes; return their resources | Lost computation; possible partial file/database updates |
| **Preempt resources** | Take a resource from a process, give to another; roll back victim | Victim must be rolled back to a checkpoint; requires checkpoints saved in advance |
| **Do nothing** | Let operator notice and reboot, or user kill the hung app | What almost every general-purpose OS actually does |

**Key insight:** Recovery breaks the "no preemption" condition *after the fact*. Mutual exclusion is the one condition none of the three strategies attacks — a printer shared simultaneously is not a printer.

> [!note]
> 

### Recovery by Terminating Processes

Two strategies at opposite ends of a tradeoff:

| | Abort all deadlocked processes | Abort one at a time (re-run detection after each) |
|---|---|---|
| **Result** | Guarantees breaking deadlock immediately | Breaks it eventually, killing as few processes as possible |
| **Cost** | Discards work from processes that were not the problem | Detection algorithm runs again after every kill |
| **Used when** | Recovery must be fast; processes are cheap to restart | Processes are expensive — long-running jobs, open transactions |

**Choosing the victim** — minimize cost, not just count:
- How long the process has already run vs. how much longer it needs
- How many resources it holds vs. still needs to acquire
- How many other processes must be terminated to break the deadlock
- Whether it is interactive (bad to kill) or a resubmittable batch job

Termination is only safe when the process can be restarted cleanly.

### Recovery by Preempting Resources

Take a resource away from one process and give it to another. Three questions:

| Question | The answer, and why it is hard |
|----------|-------------------------------|
| **Which victim?** | Same cost calculation as termination — the cheapest victim to preempt is rarely the one causing the deadlock |
| **How far to roll back?** | Far enough that the victim no longer holds the resource. Total rollback (restart from scratch) always works but is most expensive. Partial rollback needs checkpoints recorded in advance |
| **How to avoid starvation?** | If cost alone selects the victim, the same cheap process is always chosen and never completes. Fix: include number of previous rollbacks in the cost, so a repeatedly-chosen process becomes "expensive" |

> [!note]
> 

> [!question]
> 

---

## Summary

- **Deadlock needs all four conditions at once.** Break any one and deadlock is impossible.
- **Detection depends on resource units:** one unit per type → cycle in wait-for graph is proof; multiple units → cycle is a hint, need the algorithm.
- **Prevention is static, avoidance is dynamic.** Prevention fixes rules in advance and wastes resources. Avoidance checks every request against maximum claims and keeps the system in safe states — at O(m·n²) per request.
- **Safe, unsafe, and deadlocked are three different things.** Safe: a finishing order exists. Unsafe: deadlock has become possible. Deadlocked: it has happened.
- **Recovery costs work that is already done.** Terminate processes, or preempt and roll back. Both need a victim, and victim selection needs a starvation guard.

---

## Related Topics

| Topic | Link |
|-------|------|
| Concurrency & Critical Sections | [[Concurrency]] |
| Processes & Threads | [[Processes, Threads & Resources]] |
| CPU Scheduling | [[CPU Scheduling]] |
