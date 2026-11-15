---
tags: [CS470, concurrency-control, locking, 2PL, timestamps, MVCC, optimistic, granularity, database]
chapter: 21
type: lecture
course: CS470
---

# Ch21 - Concurrency Control Techniques

## 21.1 Introduction

Concurrency control ensures that interleaved transaction execution produces a **serializable** and **recoverable** schedule. The three main families of technique are locking, timestamp ordering, and optimistic (validation-based) concurrency control.

---

## 21.2 Two-Phase Locking (2PL)

### Lock Types

**Simple (Binary) Lock:** A data item is either locked or unlocked. Any transaction that needs it must wait if another holds the lock.

**Shared / Exclusive Locks (Read / Write Locks):**
- **Shared lock (S / read lock):** Multiple transactions may hold a shared lock on the same item simultaneously.
- **Exclusive lock (X / write lock):** Only one transaction may hold an exclusive lock; no other shared or exclusive lock may coexist.

**Lock conversion:**
- *Escalation:* upgrade S → X (during growing phase only)
- *De-escalation:* downgrade X → S (during shrinking phase only)

### Lock Compatibility Matrix

| Held \ Requested | S (Read) | X (Write) |
|-----------------|---------|----------|
| **S (Read)**    | ✓ Compatible | ✗ Conflict |
| **X (Write)**   | ✗ Conflict | ✗ Conflict |

### Lock Table Structure

The lock manager maintains an in-memory hash table. Each entry is a linked list of lock records:

```
(Lock_flag, Trans_ID, Data_item, Lock_mode, Prev_ptr, Next_ptr)
```

A new request is granted if compatible with all current holders; otherwise, the requesting transaction is added to the waiting queue.

### Why Locking Alone Is Not Enough

Even with shared/exclusive locks, interleaved execution can be non-serializable. Example:

```
T₁: lock_S(Y) r(Y) unlock(Y) lock_S(X) r(X) unlock(X)
T₂: lock_S(X) r(X) unlock(X) lock_S(Y) r(Y) unlock(Y)
```

Each transaction releases a lock before acquiring the next, allowing a non-serializable interleaving. **Two-Phase Locking** fixes this.

### The 2PL Protocol

A transaction follows two phases:

```
Growing Phase → [Lock Point] → Shrinking Phase
  Acquire locks only          Release locks only
```

- During the **growing phase**, a transaction may acquire locks but not release any.
- During the **shrinking phase**, a transaction may release locks but not acquire any.
- The **lock point** is the moment the last lock is acquired.

**Guarantee:** Any schedule produced by 2PL transactions is conflict-serializable. Transactions can be ordered by their lock points to find the equivalent serial schedule.

### 2PL Variants

| Variant | Growing | Shrinking | Deadlock | Cascading Aborts |
|---------|---------|-----------|----------|-----------------|
| **Basic 2PL** | Normal | Normal | Possible | Possible |
| **Conservative (Static) 2PL** | Lock ALL items atomically before start | Normal | **No** | Possible |
| **Strict 2PL** | Normal | Release ALL at commit/abort | Possible | **No** |
| **Rigorous 2PL** | Normal | Release ALL at commit/abort (X and S) | Possible | **No** |
| **Conservative Strict 2PL** | Lock ALL atomically before start | Release ALL at commit/abort | **No** | **No** |

> [!note] Practical Choice
> 

> [!warning] Conservative 2PL Requirement
> Conservative 2PL requires the transaction to pre-declare all data items it will access before it begins. This is often impractical because the exact set of items may not be known in advance.

---

## 21.3 Deadlock

### Definition

A **deadlock** occurs when a set of transactions is mutually waiting — each holds a lock that another needs, forming a circular wait. No transaction can proceed.

```
T₁ holds lock on X, waits for Y
T₂ holds lock on Y, waits for X
→ Circular wait → Deadlock
```

### Deadlock Prevention Protocols

Instead of detecting deadlocks after they occur, prevention protocols guarantee deadlocks never form.

#### 1. Conservative 2PL
Pre-lock all items atomically. If any item is unavailable, wait before acquiring any. No cycle can form.

#### 2. Lock Ordering
Impose a total order on all data items. Transactions must acquire locks in that order. A cycle cannot form in an ordered acquisition.

#### 3. Wait-Die (Non-Preemptive)

Uses timestamps assigned at transaction start. Lower TS = older transaction.

```
Ti wants a lock held by Tj:
  If TS(Ti) < TS(Tj)  [Ti is older]  → Ti WAITS
  Else                [Ti is younger] → Ti DIES (aborts & restarts)
```

- Older transactions wait for younger ones.
- Younger transactions abort rather than wait for older ones.
- A transaction that restarts retains its **original** timestamp (avoids starvation).

#### 4. Wound-Wait (Preemptive)

```
Ti wants a lock held by Tj:
  If TS(Ti) < TS(Tj)  [Ti is older]  → Ti WOUNDS Tj (forces Tj to abort)
  Else                [Ti is younger] → Ti WAITS
```

- Older transactions preempt younger ones.
- Younger transactions wait for older ones.
- Also uses original timestamps on restart.

> [!tip] Wait-Die vs. Wound-Wait
> Both avoid deadlock. Wait-Die: older waits, younger dies. Wound-Wait: older wounds younger, younger waits. In Wait-Die, more aborts of young transactions. In Wound-Wait, fewer aborts but may abort partially completed transactions.

#### 5. No Wait

If a transaction cannot acquire a lock immediately, it **aborts and retries** without waiting at all. Guaranteed deadlock-free but causes frequent aborts.

#### 6. Cautious Wait

A transaction may wait only if **the holder is not currently waiting**. If the holder is already waiting (for some other lock), the requesting transaction aborts instead.

```
T₁ wants lock held by T₂:
  If T₂ is not waiting → T₁ waits
  If T₂ is waiting → T₁ aborts
```

Prevents chains of waits that could form cycles without requiring global timestamp knowledge.

### Deadlock Detection: Wait-For Graph

When deadlock prevention is not used, the DBMS periodically builds a **wait-for graph**:

- One node per active transaction.
- Edge **Tᵢ → Tⱼ** if Tᵢ is waiting for a lock held by Tⱼ.
- A **cycle** in the graph indicates deadlock.

```
T₁ → T₂ → T₃ → T₁   ← deadlock cycle
T₄ → T₂              ← T₄ waits but not in cycle
```

**Victim selection** when a cycle is found:
- Prefer to abort the transaction that is holding up the most others.
- Preserve long-running transactions with many locks already acquired.
- Kill the youngest or least-work-done transaction to minimize wasted effort.

### Timeouts

Each transaction is given a maximum execution time. If it exceeds that limit, it is **rolled back regardless** of whether it is in a deadlock.

- **Advantages:** Very low overhead; only need to track elapsed time; widely used in production systems.
- **Disadvantages:** May kill transactions that would have completed; poor timeout values reduce throughput.

### Starvation

**Starvation** occurs when the same transaction is repeatedly chosen as the victim (aborted) and never gets to complete.

**Solutions:**
- **First-Come-First-Served (FCFS):** Grant locks in request order, preventing indefinite postponement.
- **Age-based priority:** Increase a waiting transaction's priority the longer it has waited; eventually it becomes unkillable.

---

## 21.4 Timestamp Ordering

### Concept

Each transaction receives a unique **timestamp** TS(T) when it starts, determined by system clock or counter. Lower timestamp = older transaction. TS(T₁) < TS(T₂) means T₁ is older.

**No locks are needed.** Conflicting operations are ordered by timestamp — the schedule must respect timestamp order for all conflicting pairs.

Each data item X maintains:
- `read_TS(X)` — the highest timestamp of any transaction that has read X.
- `write_TS(X)` — the highest timestamp of any transaction that has written X.

### Basic Timestamp Ordering (BTO)

**Transaction T wants to write X:**
1. If `read_TS(X) > TS(T)` OR `write_TS(X) > TS(T)`: a younger transaction has already read/written X → **abort T** and restart with a new timestamp.
2. Else: execute `write(X)` and set `write_TS(X) = TS(T)`.

**Transaction T wants to read X:**
1. If `write_TS(X) > TS(T)`: a younger transaction has already written X → **abort T**.
2. Else: execute `read(X)` and set `read_TS(X) = max(TS(T), read_TS(X))`.

> [!warning] BTO Limitation
> Basic Timestamp Ordering does **not** guarantee Avoids Cascading Aborts (ACA). A transaction may read uncommitted data written by another active transaction.

### Strict Timestamp Ordering (Strict TO)

Adds a delay rule to avoid cascading aborts:

**Transaction T wants to write X:**
- If `TS(T) > write_TS(X)`: delay T until the transaction T' that wrote X has **terminated** (committed or aborted).

**Transaction T wants to read X:**
- If `TS(T) > write_TS(X)`: delay T until the transaction T' that wrote X has **terminated**.

This ensures T reads/writes only committed data, providing ACA behavior, at the cost of increased waiting.

### Thomas's Write Rule

A modification to BTO that allows some "obsolete" writes to be safely **ignored** rather than causing an abort:

**For `write_item(X)` by T:**
1. If `read_TS(X) > TS(T)`: a younger transaction has read X — **abort T** (the write is needed).
2. If `write_TS(X) > TS(T)`: a younger transaction has **already written** a newer value of X — **ignore this write** and continue. (The older write is superseded by the younger one, which will be the final value anyway.)
3. Otherwise: execute `write_item(X)` and set `write_TS(X) = TS(T)`.

> [!tip] Thomas's Write Rule
> By ignoring obsolete writes instead of aborting, Thomas's Write Rule permits some view-serializable schedules that are not conflict-serializable. It allows more concurrency with fewer aborts.

---

## 21.5 Multiversion Concurrency Control (MVCC)

### Concept

Instead of locking or aborting, MVCC maintains **multiple versions** of each data item. When a transaction writes X, it creates a new version rather than overwriting. Read operations are directed to the **correct version** for their timestamp — reads are **never blocked** or rejected.

Each data item X has versions X₁, X₂, …, Xₙ. Each version Xᵢ has:
- `read_TS(Xᵢ)` — the read timestamp for version i.
- `write_TS(Xᵢ)` — the write timestamp for version i (the TS of the transaction that created it).

A new version Xₙ₊₁ is created by each `write_item(X)` operation.

**Read rule:** Return the version of X whose `write_TS` is the largest timestamp ≤ TS(T) — the most recent version that was committed before T started.

**Write rule:** If T tries to write X and the most recent version was already read by a younger transaction, **abort T** (the write cannot be retroactively inserted without invalidating that read).

### Advantages and Disadvantages

| | Detail |
|--|-------|
| **Advantage** | Reads are never rejected — no read-write blocking |
| **Advantage** | High read concurrency, important for read-heavy workloads |
| **Disadvantage** | Requires more storage (multiple versions on disk and in memory) |
| **Disadvantage** | Needs garbage collection when old versions are no longer needed by any active transaction |

---

## 21.6 Optimistic Concurrency Control (Validation-Based)

### Concept

Optimistic CC assumes that **conflicts are rare**. Transactions execute freely with no locking, then validate at commit time. If validation fails, the transaction aborts and restarts.

**Best for:** Read-heavy or low-conflict workloads.

### Three Phases

```
[Read Phase] → [Validation Phase] → [Write Phase]
```

**1. Read Phase:**
- Transaction reads values from the database.
- All updates are made to **local copies** only (not yet written to the real database).
- The transaction's read set (RS) and write set (WS) are tracked.

**2. Validation Phase:**
- At commit time, the DBMS checks whether this transaction's execution is serializable with all other concurrent transactions.
- If validation passes → proceed to Write Phase.
- If validation fails → **abort** and restart.

**3. Write Phase:**
- The local updates are applied to the actual database.

### Validation Conditions

When Tᵢ reaches the validation phase, it checks each concurrent transaction Tⱼ that has already committed or is also in validation. Tᵢ passes if **at least one** of the following holds for every such Tⱼ:

1. **Tⱼ completed its write phase before Tᵢ started its read phase.** (No overlap at all — trivially serializable.)
2. **Tᵢ started its write phase after Tⱼ completed its write phase**, AND the **read set of Tᵢ has no items in common with the write set of Tⱼ**. (Tᵢ didn't read any of Tⱼ's writes → no dependency in that direction.)
3. **Both the read set and write set of Tᵢ have no items in common with the write set of Tⱼ**, and Tⱼ has completed its read phase. (No read or write dependency in either direction.)

> [!tip] Optimistic Trade-off
> In low-conflict environments, optimistic CC outperforms locking because there is no lock overhead. In high-conflict environments, the wasted work from frequent aborts (especially for long transactions) makes it costly.

---

## 21.7 Granularity of Locks

### Concept

**Granularity** is the size of the data item being locked. It ranges from coarse (entire database) to fine (a single field value).

```
Coarse-grained  ←→  Fine-grained
DB → Table → Disk Block → Record → Field value
```

**Trade-off:**
- Fine granularity → more concurrency, more lock table entries, more overhead.
- Coarse granularity → less concurrency, fewer entries, lower overhead.

**Granularity levels (from finest to coarsest):**
1. Column value within a row
2. Single record (row) in a table
3. Disk block (page)
4. Entire table
5. Entire database

**Motivation:** If a transaction updates 1 million rows in a table, managing 1 million individual record locks is impractical. A single table-level lock is far cheaper — but blocks all other access to that table.

### Intention Locks

To support mixed granularity, locking at a coarse level must signal intent about finer-level operations. **Intention locks** are placed on ancestor nodes before locking a descendant:

| Lock Mode | Meaning |
|-----------|---------|
| **IS** (Intention-Shared) | A shared (read) lock will be requested on some descendant |
| **IX** (Intention-Exclusive) | An exclusive (write) lock will be requested on some descendant |
| **SIX** (Shared + Intention-Exclusive) | Current node is locked shared; exclusive lock will be requested on some descendant |

### Intention Lock Compatibility Matrix

| Held \ Requested | IS | IX | S | SIX | X |
|-----------------|----|----|---|-----|---|
| **IS** | ✓ | ✓ | ✓ | ✓ | ✗ |
| **IX** | ✓ | ✓ | ✗ | ✗ | ✗ |
| **S**  | ✓ | ✗ | ✓ | ✗ | ✗ |
| **SIX**| ✓ | ✗ | ✗ | ✗ | ✗ |
| **X**  | ✗ | ✗ | ✗ | ✗ | ✗ |

### Granularity Locking Rules

1. Follow the lock compatibility matrix.
2. **Lock the root of the granularity hierarchy first**, in any mode.
3. To lock node N in **S or IS** mode, the parent of N must already be locked in **IS or IX** mode by this transaction.
4. To lock node N in **X, IX, or SIX** mode, the parent of N must already be locked in **IX or SIX** mode by this transaction.
5. A transaction can lock a node only if it has **not yet unlocked any node** (2PL phase rule).
6. A transaction can unlock node N only if **none of N's children are currently locked** by this transaction (unlock bottom-up).

> [!example] Granularity Locking in Practice
> To update one record in a table:
> 1. Lock DB root in IX mode.
> 2. Lock the table in IX mode.
> 3. Lock the disk block (page) containing the record in IX mode.
> 4. Lock the record in X mode.
> This signals intent at each level without blocking readers of other records.

---

## 21.8 Comparison of Concurrency Control Methods

| Method | Locks | Deadlock | Cascading Aborts | Best For |
|--------|-------|----------|-----------------|---------|
| **Basic 2PL** | S/X | Possible | Possible | General use |
| **Strict 2PL** | S/X | Possible | **No** | Most DBMSs |
| **Conservative 2PL** | S/X | **No** | Possible | Known item sets |
| **Conservative Strict** | S/X | **No** | **No** | Highest safety |
| **Wait-Die** | S/X | **No** | Possible | Prevention |
| **Wound-Wait** | S/X | **No** | Possible | Prevention |
| **Basic Timestamp Ordering** | None | **No** | Possible | Read-heavy |
| **Strict Timestamp Ordering** | None | **No** | **No** | Read-heavy, safe |
| **Thomas's Write Rule** | None | **No** | Possible | More concurrency |
| **MVCC** | None | **No** | **No** | High read concurrency |
| **Optimistic (Validation)** | None | **No** | **No** | Low-conflict |

---

## Related Chapters

| Chapter | Topic | Link |
|---------|-------|------|
| Ch20 | Transaction Processing Intro | [[Ch20 - Introduction to Transaction Processing]] |
| Ch22 | Database Recovery | [[Ch22 - Database Recovery]] |