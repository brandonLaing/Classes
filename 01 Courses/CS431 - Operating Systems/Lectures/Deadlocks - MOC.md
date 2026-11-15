---
tags: [CS431, operating-systems, deadlock, resource-allocation-graph, bankers-algorithm, safe-state, MOC]
topic: Deadlocks
type: moc
course: CS431
---

# Deadlocks — Map of Contents

## Core Concepts
- [[Deadlocks#What is a Deadlock?|Deadlock Definition & Traffic Analogy]]
- [[Deadlocks#The Four Necessary Conditions|4 Necessary Conditions]]
- [[Deadlocks#Resource Allocation Graphs|Resource Allocation Graphs]]
- [[Deadlocks#Deadlock Detection|Detection — Wait-For Graph & Algorithm]]
- [[Deadlocks#The Three Handling Strategies|3 Handling Strategies]]
- [[Deadlocks#Static Deadlock Prevention|Static Prevention]]
- [[Deadlocks#Dynamic Deadlock Avoidance|Dynamic Avoidance]]
- [[Deadlocks#The Banker's Algorithm|Banker's Algorithm]]
- [[Deadlocks#Deadlock Recovery|Recovery]]

---

## 4 Necessary Conditions

| Condition | Description | How to Break |
|-----------|-------------|-------------|
| **Mutual Exclusion** | Resource usable by only one process at a time | Cannot (some resources are inherently exclusive) |
| **Hold and Wait** | Hold resources while waiting for more | Request all upfront; release before requesting new |
| **No Preemption** | Resources not forcibly taken | Allow preemption (with rollback) |
| **Circular Wait** | Loop of waiting processes | Ordered resource numbering |

---

## Resource Allocation Graph Notation

| Symbol | Meaning |
|--------|---------|
| Circle | Process |
| Rectangle | Resource type |
| Dot inside rectangle | One unit of that resource |
| Edge Process → Resource | Request edge (process waiting) |
| Edge Resource unit → Process | Allocation edge (process holds unit) |
| Dashed edge Process → Resource | Claim edge (avoidance only: max future request) |

---

## Detection Rules

| Situation | Conclusion |
|-----------|------------|
| No cycle in graph | No deadlock — guaranteed safe |
| Cycle + all resources have 1 unit | Deadlock — guaranteed |
| Cycle + any resource has multiple units | Deadlock possible — run algorithm |

**Wait-for graph** (single-unit detection): remove resource nodes; P1 → P2 means P1 waits for a resource held by P2. Cycle = deadlock.

---

## Handling Strategy Comparison

| Strategy | When | Runtime Cost | Resource Efficiency |
|----------|------|-------------|---------------------|
| **Static Prevention** | Before execution | None | Poor (rules too conservative) |
| **Dynamic Avoidance** | Every request | O(m·n²) | Better |
| **Detect and Recover** | After deadlock | Paid all at once | Best (no overhead until deadlock) |
| **Ignore** | Never | None | Best — what most OSes do |

---

## Static Prevention Methods

| Condition Broken | Method |
|-----------------|--------|
| **Hold and Wait** | Approach 1: request all resources upfront before starting |
| **Hold and Wait** | Approach 2: release all held before requesting new |
| **Hold and Wait** | Approach 3: test availability; if unavailable release all and retry |
| **Circular Wait** | Ordered resource policy: request resources in strictly increasing number order |

---

## Safe / Unsafe / Deadlocked

```
    +------------------+
    |      unsafe      |
    |  +-----------+   |
    |  | deadlocked|   |
    |  +-----------+   |
    +------------------+
    |      safe        |
    +------------------+
```

- **Safe:** a safe sequence exists — every process can eventually get max claim, run, release.
- **Unsafe:** no safe sequence exists; deadlock is *possible* but not certain.
- **Deadlocked:** processes are actually stuck.

Avoidance refuses any request that would move into the unsafe region.

---

## Banker's Algorithm Data Structures

| Structure | Shape | Meaning |
|-----------|-------|---------|
| `Available` | vector [m] | Free units per resource type |
| `Max` | matrix [n×m] | Max units each process may ever request |
| `Allocation` | matrix [n×m] | Units currently held by each process |
| `Need` | matrix [n×m] | Need[i][j] = Max[i][j] − Allocation[i][j] |

---

## Banker's Safety Test (Pseudocode)

```
Work = Available
Finish[i] = false  (for all i)

Loop:
  Find i: Finish[i]==false AND Need[i] <= Work
  If found:
    Work += Allocation[i]
    Finish[i] = true
  Else:
    break

If all Finish[i] == true → SAFE
Else                     → UNSAFE
```

---

## Banker's Request Check (3 Steps)

```
1. Request <= Need[i]?         No → error (exceeded declared max)
2. Request <= Available?       No → process waits (not enough free)
3. Simulate grant → safety test:
     If safe  → grant request
     If unsafe → deny; roll back; process waits
```

---

## Recovery Options

| Option | What it does | Condition broken |
|--------|-------------|-----------------|
| **Kill processes** | Abort deadlocked processes; return resources | Hold and Wait |
| **Preempt resources** | Take resource from victim, roll back to checkpoint | No Preemption |
| **Do nothing** | Operator reboots or user kills app | — |

**Mutual exclusion cannot be broken** — a printer shared simultaneously is not a printer.

### Termination Strategies

| | Abort all at once | Abort one at a time |
|---|---|---|
| **Deadlock broken?** | Immediately | Eventually |
| **Cost** | Kills innocent processes | Re-runs detection each time |

### Victim Selection Criteria (minimize cost, not count)
- Time already run + time still needed
- Resources held vs. resources still needed
- Total processes that must be killed
- Interactive vs. resubmittable batch job

### Starvation Guard for Preemption
Include number of previous rollbacks in victim cost → same process is not chosen every time.

---

## Related Topics

| Topic | Link |
|-------|------|
| Concurrency | [[Concurrency]] |
| Processes & Threads | [[Processes, Threads & Resources]] |
| CPU Scheduling | [[CPU Scheduling]] |
