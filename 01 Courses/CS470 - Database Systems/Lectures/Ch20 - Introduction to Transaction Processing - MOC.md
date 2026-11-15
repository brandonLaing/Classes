---
tags: [CS470, transactions, ACID, serializability, MOC]
chapter: 20
type: moc
course: CS470
---

# Ch20 - Introduction to Transaction Processing — Map of Contents

## Core Concepts
- [[Ch20 - Introduction to Transaction Processing#20.2 What is a Transaction?|Transaction Definition & Operations]]
- [[Ch20 - Introduction to Transaction Processing#20.4 Why Concurrency Control is Needed|Concurrency Problems]]
- [[Ch20 - Introduction to Transaction Processing#20.5 Recovery Concepts|Recovery: UNDO & REDO]]
- [[Ch20 - Introduction to Transaction Processing#20.6 Transaction States|Transaction State Diagram]]
- [[Ch20 - Introduction to Transaction Processing#20.7 The System Transaction Log|Transaction Log]]
- [[Ch20 - Introduction to Transaction Processing#20.8 ACID Properties|ACID Properties]]
- [[Ch20 - Introduction to Transaction Processing#20.9 Transaction Schedules|Schedules & Conflicts]]
- [[Ch20 - Introduction to Transaction Processing#20.10 Recoverability of Schedules|Recoverability Types]]
- [[Ch20 - Introduction to Transaction Processing#20.11 Serializability|Serializability]]
- [[Ch20 - Introduction to Transaction Processing#20.12 Serialization Graphs|Precedence Graphs]]
- [[Ch20 - Introduction to Transaction Processing#20.14 SQL Isolation Levels|SQL Isolation Levels]]

---

## ACID Properties Quick Reference

| Property | Guarantee | Enforced By |
|----------|-----------|------------|
| **Atomicity** | All-or-nothing execution | Recovery Manager |
| **Consistency** | DB stays valid | App code + constraints |
| **Isolation** | Intermediate results hidden | Concurrency Control |
| **Durability** | Committed = permanent | Recovery (log + checkpoint) |

---

## Concurrency Problems

| Problem | Description | Example |
|---------|-------------|---------|
| **Lost Update** | T₂ overwrites T₁'s uncommitted write | Both read X, both write X, one update lost |
| **Dirty Read** | T₂ reads T₁'s uncommitted data; T₁ aborts | T₂ uses value that never existed permanently |
| **Incorrect Summary** | Aggregate computed while concurrent update changes values mid-scan | Sum reads partial-updated state |
| **Unrepeatable Read** | Same read returns different values within one transaction | Another tx updated between two reads |

---

## Transaction State Diagram

```
[Begin] → Active → [End] → Partially Committed → [Commit] → Committed → Terminated
              │                      │
              └──────[Abort]─────────┘
                           ↓
                         Failed → Terminated
```

---

## Transaction Log Entries

| Entry | Format | Purpose |
|-------|--------|---------|
| Start | `[start_trans, T]` | Mark beginning |
| Write | `[write, T, X, old, new]` | Enable UNDO (old) and REDO (new) |
| Read | `[read, T, X]` | Auditing (optional) |
| Commit | `[commit, T]` | Permanent changes |
| Abort | `[abort, T]` | All changes reverted |

> Force-write rule: log buffer must be flushed to disk at commit point.

---

## Conflict Rule

Two operations conflict if ALL THREE hold:
1. Different transactions
2. Same data item
3. At least one is a WRITE

| Pair | Conflict? |
|------|----------|
| r₁(X), r₂(X) | **No** |
| r₁(X), w₂(X) | **Yes** (Read-Write) |
| w₁(X), r₂(X) | **Yes** (Write-Read) |
| w₁(X), w₂(X) | **Yes** (Write-Write) |

---

## Recoverability Hierarchy

```
Strict ⊂ ACA ⊂ Recoverable ⊂ All histories
(Serializable overlaps but is a separate dimension)
```

| Type | Rule | Cascade Risk |
|------|------|-------------|
| **Not Recoverable** | Committed Tⱼ read from not-yet-committed Tᵢ that aborts | Cannot roll back Tⱼ |
| **Recoverable** | Tᵢ commits before Tⱼ commits (if Tⱼ reads from Tᵢ) | Cascade possible |
| **ACA** | Read only from already-committed transactions | No cascade |
| **Strict** | No read OR write to item written by uncommitted transaction | Easiest UNDO |

---

## Schedule Equivalence Types

| Type | Definition | Strength |
|------|-----------|---------|
| **Result Equivalent** | Same final DB state | Weakest (coincidental) |
| **Conflict Equivalent** | Same order of all conflicting op pairs | Strong |
| **View Equivalent** | Same reads-from + same final writes | Less restrictive than conflict |

---

## Serialization (Precedence) Graph Test

```
1. Node per transaction
2. Edge Tᵢ → Tⱼ if Tᵢ's op conflicts with and precedes Tⱼ's op
3. No cycle → Conflict Serializable ✓
   Cycle    → NOT serializable ✗
```

**Example (no cycle → serializable):**
```
S = r₁(X) w₁(X) r₁(Y) w₁(Y) r₂(X) w₂(X)
    w₁(X) before r₂(X): T₁ → T₂
    w₁(X) before w₂(X): T₁ → T₂
    No reverse edge → acyclic → Equivalent to serial T₁, T₂
```

---

## SQL Isolation Levels

| Level | Dirty Read | Unrepeatable Read | Phantom | Default? |
|-------|-----------|------------------|---------|----------|
| READ UNCOMMITTED | YES | YES | YES | — |
| READ COMMITTED | NO | YES | YES | SQL Server, Oracle |
| REPEATABLE READ | NO | NO | YES | MySQL |
| SERIALIZABLE | NO | NO | NO | Strictest |

Higher isolation → fewer anomalies → lower concurrency.

---

## Serializability Protocols (→ Ch21)

| Protocol | Mechanism | Key Property |
|---------|-----------|-------------|
| Two-Phase Locking | Acquire locks before use; release only after all acquired | Guarantees conflict serializability |
| Timestamp Ordering | Order ops by transaction timestamp | No locks; deadlock-free |
| Optimistic/Validation | Execute freely; validate before commit | Good for low-conflict workloads |

---

## Related Chapters

| Chapter | Topic | Link |
|---------|-------|------|
| Ch16 | Disk Storage & Buffers | [[Ch16 - Disk Storage, Basic File Structures, and Hashing]] |
| Ch21 | Concurrency Control Techniques | [[Ch21 - Concurrency Control Techniques]] |
