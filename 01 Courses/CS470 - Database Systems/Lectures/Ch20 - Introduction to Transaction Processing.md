---
aliases: [Ch20 - Transaction Processing]
tags: [CS470, transactions, ACID, concurrency, serializability, database]
chapter: 20
type: lecture
course: CS470
---

# Ch20 - Introduction to Transaction Processing

## 20.1 Introduction

A **database system** must handle multiple users and processes accessing and modifying data concurrently while maintaining correctness and consistency.

**Single-User Systems:** Only one user can access the DBMS at a time (small PCs, mobile devices).

**Multi-User Systems:** Many users access the DBMS concurrently (banks, airlines, large enterprise DBs).

**Concurrency Models:**
- **Interleaved:** Single CPU uses time-slicing; each transaction runs for short periods in alternation.
- **Parallel:** Multiple CPUs allow transactions to truly run simultaneously.

---

## 20.2 What is a Transaction?

A **transaction** is a logical unit of database processing that includes one or more access operations (read, insert, delete, update). It forms an atomic "all or nothing" unit of work.

```
Expressed as:
  High-level SQL statements, or
  Low-level embedded operations in an application language

Bounded by:
  BEGIN_TRANSACTION ... END_TRANSACTION
```

**Transaction Types:**
- **Read-Only:** Only reads data; no modifications.
- **Read-Write:** Reads and writes data.

**Data Items:** A collection of named items (X, Y, Z, …). The **granularity** of an item can be a field, record, block, table, or entire file. Smaller granularity → more concurrency but more overhead.

**Primitive Operations:**
```
Read_item(X)   — copies DB item X into a program variable X
Write_item(X)  — copies variable X's value to DB item X

Notation shorthand:
  r₁(X) — Transaction 1 reads X
  w₂(X) — Transaction 2 writes X
  c₁    — Transaction 1 commits
  a₁    — Transaction 1 aborts
```

---

## 20.3 Transaction Example

```sql
BEGIN_TRANSACTION (BT);
  Get message (* from terminal *);
  Extract Account_no, Teller, Branch, Amount from message;
  Find Account(Account_no) in database;
  IF not found OR Account_bal < Amount OR Amount <= 0
    THEN send negative message
  ELSE BEGIN
    Account_bal := Account_bal - Amount;
    Post history record on Account(Amount);
    Cash_drawer(Teller) := Amount;
    Branch_bal(Branch) := Branch_bal(Branch) - Amount;
    Put message ('New balance = ' + Branch_bal);
  END;
END_TRANSACTION (ET);
COMMIT;
```

---

## 20.4 Why Concurrency Control is Needed

When transactions run concurrently without control, several **anomalies** can occur:

### Lost Update
One transaction **overwrites** another's write, causing a modification to be permanently lost.

```
T₁: r(X)  X:=X-N  w(X)  r(Y)  Y:=Y+N  w(Y)
T₂:        r(X)    X:=X+M              w(X)
```
T₂ reads X before T₁ writes it; T₁'s write of X is then overwritten by T₂ → T₁'s decrement to X is lost.

### Dirty Read (Temporary Update)
T₂ reads a value written by T₁ that was **never committed** — T₁ later aborts, so T₂ used a value that never permanently existed.

```
T₁: r(X)  X:=X-N  w(X)  r(Y)  [Abort T₁]
T₂:                    r(X)  X:=X+M  w(X)
```
T₂ reads T₁'s uncommitted write of X; T₁ aborts and rolls back, but T₂ already acted on a "dirty" X.

### Incorrect Summary (Unrepeatable Read variant)
One transaction reads values while another modifies them, yielding a **logically inconsistent aggregate**.

```
T₁: r(X)  w(X)  r(Y)  w(Y)
T₃: r(A)...r(X)...r(Y)...Sum  ← reads X between T₁'s write and Y's write
```
T₃ reads X after T₁ reduced it, but reads Y before T₁ increased it → incorrect total.

### Unrepeatable Read
A transaction reads the same data item twice and gets **different values** because another transaction modified it in between.

---

## 20.5 Recovery Concepts

If a DBMS or transaction fails, the database must be restored to a **valid consistent state**.

```
UNDO — If a transaction has written changes and then fails,
        those changes must be reversed.

REDO — If a transaction committed but its writes were not
        yet flushed to disk, the writes must be replayed.
```

### Types of Failures

| Failure Type | Examples |
|-------------|---------|
| **Computer failure** | Hardware crash, software error, memory errors |
| **Transaction / system error** | Division by zero, invalid operations |
| **Local errors / exceptions** | Insufficient funds, pre-requisites not met; transaction cancels itself |
| **Concurrency enforcement** | Deadlock detected; serializability violated → transaction aborted |
| **Disk failure** | Hard drive crash |
| **Physical catastrophes** | Fire, theft, sabotage |

---

## 20.6 Transaction States

```
          Read/Write ops
              ↕
  [Begin] → Active ──[End transaction]──→ Partially Committed ──[Commit]──→ Committed → [Terminated]
               │                                    │
               └────────[Abort]─────────────────────┘
                                    ↓
                                  Failed → [Terminated]
```

| State | Meaning |
|-------|---------|
| **Active** | Transaction executing read/write operations |
| **Partially Committed** | Final operation executed; not yet confirmed durable |
| **Committed** | Changes permanently recorded; cannot be rolled back |
| **Failed** | Normal execution can no longer proceed |
| **Terminated** | Transaction ended (committed or aborted and cleaned up) |

**Key operations:**
- `BEGIN_TRANSACTION` — marks start
- `READ` / `WRITE` — operations
- `END_TRANSACTION` — all operations done; system may still be verifying
- `COMMIT_TRANSACTION` — changes permanent; will not be rolled back
- `ROLLBACK` / `ABORT` — transaction failed; restore DB items to pre-transaction values

---

## 20.7 The System Transaction Log

The log is the backbone of recovery. It records every significant transaction event.

```
Log entries:
  [start_trans, T]         — transaction T started
  [write, T, X, old, new] — T wrote X (old value stored for UNDO)
  [read, T, X]            — T read X (optional, for auditing)
  [commit, T]             — T committed successfully
  [abort, T]              — T aborted; all changes reverted
```

**Log management rules:**
- Log kept on a **separate disk** from the database to survive disk failures.
- Log is **periodically backed up**.
- **Force-writing:** When T reaches commit point, its log buffer must be flushed to disk *before* the commit is considered complete. (Log portions may otherwise stay in memory buffer to reduce I/O.)

---

## 20.8 ACID Properties

Every transaction must satisfy the four **ACID** properties:

| Property | Definition |
|----------|-----------|
| **Atomicity** | Transaction is all-or-nothing. Either all operations complete, or none do. Enforced by recovery system. |
| **Consistency** | Transaction takes DB from one valid consistent state to another. Application logic responsibility. |
| **Isolation** | Intermediate results of a transaction are not visible to other transactions. Enforced by concurrency control. |
| **Durability** | Once committed, changes survive failures. Enforced by recovery system (logging + checkpoints). |

> [!note] Who Enforces What
> 

---

## 20.9 Transaction Schedules

A **schedule** (or history) S of n transactions T₁…Tₙ is an ordering of all operations from those transactions such that operations within each Tᵢ appear in their original order.

**Notation:** `r₁(X) w₂(X) r₁(Y) w₂(Y)` — subscript is transaction, letter is operation, variable in parentheses.

**Serial schedule:** All operations of T₁ complete before T₂ starts (no interleaving).  
Example: `T₁ → T₂` (A) or `T₂ → T₁` (B).

**Non-serial (concurrent) schedule:** Operations of T₁ and T₂ interleave.  
Example C: `r₁(X) r₂(X) w₁(X) r₁(Y) w₂(X) w₁(Y)`

### Conflict Between Operations

Two operations **conflict** if all three conditions hold:
1. They belong to **different** transactions
2. They access the **same data item**
3. **At least one** of the operations is a **write**

| Conflict Type | Example | Why it matters |
|--------------|---------|----------------|
| **Read-Write** | `r₁(X) w₂(X)` or `w₂(X) r₁(X)` | Read result depends on write order |
| **Write-Write** | `w₁(X) w₂(X)` | Final value of X depends on order |

Read-Read: **no conflict** — reading doesn't affect other reads.

---

## 20.10 Recoverability of Schedules

**"Reads From" relation:** Transaction Tⱼ *reads from* Tᵢ if:
1. Tᵢ writes X before Tⱼ reads X
2. Tᵢ does not abort before Tⱼ reads X
3. No other transaction writes X between Tᵢ's write and Tⱼ's read

### Four Recoverability Categories

These form a strict hierarchy (most restrictive first):

```
Serial ⊂ Strict ⊂ ACA ⊂ Recoverable ⊂ All histories
```

**Not Recoverable:** A committed transaction read from a not-yet-committed transaction that later aborted.  
`w₁(x) r₂(x) w₂(y) c₂ … a₁` → T₂ committed but used T₁'s uncommitted value; T₂ can't be rolled back.

**Recoverable:** For every Tⱼ that reads from Tᵢ, Tᵢ must commit *before* Tⱼ commits.  
(Any transaction that commits will never need to be rolled back.)

**Avoids Cascading Aborts (ACA):** Each transaction reads only from *already-committed* transactions.  
If T₁ aborts, no other transaction was using T₁'s writes → no cascade needed.

**Strict:** No transaction may read **or write** a data item written by an uncommitted transaction.  
Simplest to implement UNDO: just restore the old value; no UNDO chain needed.

> [!tip] DBMS Goal
> Most real systems implement **strict** schedules (via strict 2PL locks) because they are easiest to recover. Strict ⊂ ACA ⊂ Recoverable.

---

## 20.11 Serializability

**Serial schedule:** Transactions execute one at a time, completely non-overlapping. Correct by definition but poor throughput.

**Serializable schedule:** Interleaved operations, but the *result is identical* to some serial execution. This is the correctness criterion for concurrent schedules.

### Result Equivalence
Two schedules produce the same final DB state. Too weak — coincidental equality doesn't guarantee correctness.

### Conflict Equivalence
S and S' are **conflict equivalent** if the relative order of every pair of conflicting operations is the same in both.

### Conflict Serializable
A schedule S is **conflict serializable** if it is conflict equivalent to some serial schedule.

### View Equivalence
S and S' are **view equivalent** if:
1. Same set of transactions and operations
2. For each `rᵢ(X)` in S, the value read (initial value or the last `wⱼ(X)` before it) is the same as in S'
3. The last write to each item is the same transaction in both S and S'

**View Serializable:** View equivalent to some serial schedule. Strictly more permissive than conflict serializable (allows some "blind writes" the precedence graph would reject).

---

## 20.12 Serialization (Precedence) Graphs

The **serialization graph** (or precedence graph) tests conflict serializability.

**Construction:**
1. Create one node per transaction Tᵢ in S.
2. Draw a directed edge **Tᵢ → Tⱼ** for every pair of conflicting operations where Tᵢ's operation comes first.

**Interpretation:**
```
No cycle in graph → Schedule is Conflict Serializable
Cycle in graph    → NOT Conflict Serializable
```

**Examples:**
```
S = r₁(X) w₁(X) r₁(Y) w₁(Y) r₂(X) w₂(X)
    → w₁(X) before r₂(X): edge T₁ → T₂ (no cycle) → Serializable (= T₁ before T₂)

S = r₁(X) r₂(X) w₁(X) r₁(Y) w₂(X) w₁(Y)
    → r₁(X) before w₂(X): edge T₁ → T₂
    → w₂(X) before w₁(Y)... wait, same item?
    → Only same-item conflicts count. w₂(X) conflicts with w₁(X): T₂ → T₁
    → Cycle T₁ → T₂ → T₁ → NOT Serializable
```

---

## 20.13 How Serializability is Enforced

Pure serializability checking (building precedence graphs at runtime) is impractical because operations arrive dynamically. Instead, DBMSs use **protocols** that guarantee serializable schedules:

| Protocol | Chapter |
|---------|---------|
| **Two-Phase Locking (2PL)** | Ch21 |
| **Timestamp Ordering** | Ch21 |
| **Optimistic / Validation** | Ch21 |

> [!note] Key Point
> 

---

## 20.14 SQL Isolation Levels

SQL allows applications to trade isolation for concurrency by setting an **isolation level**:

| Isolation Level | Dirty Read | Unrepeatable Read | Phantom Read | Concurrency |
|----------------|-----------|------------------|-------------|-------------|
| **READ UNCOMMITTED** | Yes | Yes | Yes | Highest |
| **READ COMMITTED** | No | Yes | Yes | High |
| **REPEATABLE READ** | No | No | Yes | Medium |
| **SERIALIZABLE** | No | No | No | Lowest |

**Phenomena:**
- **Dirty Read:** Reading uncommitted data from another transaction
- **Unrepeatable Read:** Re-reading the same row gets different values (another tx updated it)
- **Phantom Read:** Re-running a query returns new rows (another tx inserted matching rows)

**Default levels:** READ COMMITTED = SQL Server, Oracle; REPEATABLE READ = MySQL.

### SQL Syntax

```sql
BEGIN TRANSACTION;
  -- ... SQL operations ...
COMMIT;          -- make changes permanent

-- OR

ROLLBACK;        -- undo all changes since BEGIN TRANSACTION

-- Set isolation level:
SET TRANSACTION ISOLATION LEVEL SERIALIZABLE;
```

---

## Related Chapters

| Chapter | Topic | Link |
|---------|-------|------|
| Ch16 | Disk Storage & Buffers | [[Ch16 - Disk Storage, Basic File Structures, and Hashing]] |
| Ch21 | Concurrency Control (2PL, Timestamps) | [[Ch21 - Concurrency Control Techniques]] |
| Ch22 | Database Recovery | [[Ch22 - Database Recovery]] |