---
tags: [CS470, concurrency-control, locking, 2PL, timestamps, MVCC, optimistic, granularity, MOC]
chapter: 21
type: moc
course: CS470
---

# Ch21 - Concurrency Control Techniques — Map of Contents

## Core Concepts
- [[Ch21 - Concurrency Control Techniques#21.2 Two-Phase Locking (2PL)|Two-Phase Locking & Variants]]
- [[Ch21 - Concurrency Control Techniques#21.3 Deadlock|Deadlock Prevention & Detection]]
- [[Ch21 - Concurrency Control Techniques#21.4 Timestamp Ordering|Timestamp Ordering (BTO, Strict TO, Thomas's Rule)]]
- [[Ch21 - Concurrency Control Techniques#21.5 Multiversion Concurrency Control (MVCC)|MVCC]]
- [[Ch21 - Concurrency Control Techniques#21.6 Optimistic Concurrency Control (Validation-Based)|Optimistic / Validation-Based CC]]
- [[Ch21 - Concurrency Control Techniques#21.7 Granularity of Locks|Lock Granularity & Intention Locks]]

---

## Lock Compatibility Matrix

| Held \ Requested | S (Read) | X (Write) |
|-----------------|---------|----------|
| **S** | ✓ | ✗ |
| **X** | ✗ | ✗ |

---

## 2PL Variants Quick Reference

| Variant | Locks All Upfront? | Releases At Commit Only? | Deadlock? | Cascading Abort? |
|---------|-------------------|--------------------------|-----------|-----------------|
| **Basic 2PL** | No | No | Yes | Yes |
| **Conservative 2PL** | **Yes** | No | **No** | Yes |
| **Strict 2PL** | No | **Yes** | Yes | **No** |
| **Rigorous 2PL** | No | **Yes (all)** | Yes | **No** |
| **Conservative Strict** | **Yes** | **Yes** | **No** | **No** |

---

## Deadlock Prevention Methods

| Method | Mechanism | Deadlock? | Aborts? |
|--------|-----------|-----------|---------|
| **Conservative 2PL** | Pre-lock all items | No | Only if item unavailable |
| **Lock Ordering** | Acquire in fixed order | No | Rarely |
| **Wait-Die** | Older waits; younger dies | No | Younger transactions |
| **Wound-Wait** | Older wounds younger; younger waits | No | Younger transactions |
| **No Wait** | Abort immediately if can't lock | No | Many |
| **Cautious Wait** | Wait only if holder not waiting | No | Some |
| **Timeouts** | Abort after time limit | Rarely | If timeout too short |

### Wait-Die vs. Wound-Wait

```
Wait-Die:
  TS(Ti) < TS(Tj) [Ti older]  → Ti WAITS
  TS(Ti) > TS(Tj) [Ti younger] → Ti DIES (aborts)

Wound-Wait:
  TS(Ti) < TS(Tj) [Ti older]  → Ti WOUNDS Tj (Tj aborts)
  TS(Ti) > TS(Tj) [Ti younger] → Ti WAITS
```

Both use original timestamps on restart to prevent starvation.

---

## Wait-For Graph

```
• Node per transaction
• Edge Ti → Tj if Ti is waiting for a lock held by Tj
• Cycle in graph → DEADLOCK detected
• Choose victim: kill transaction blocking the most others
```

---

## Timestamp Ordering Rules

Each data item X stores: `read_TS(X)`, `write_TS(X)`

### Basic TO

| Operation | Condition | Action |
|-----------|-----------|--------|
| **Write X** | `read_TS(X) > TS(T)` OR `write_TS(X) > TS(T)` | Abort T |
| **Write X** | Else | Execute; set `write_TS(X) = TS(T)` |
| **Read X** | `write_TS(X) > TS(T)` | Abort T |
| **Read X** | Else | Execute; set `read_TS(X) = max(TS(T), read_TS(X))` |

### Thomas's Write Rule (modification to write)

```
1. read_TS(X) > TS(T) → Abort T
2. write_TS(X) > TS(T) → IGNORE write, continue (younger already wrote)
3. Else → Execute write; set write_TS(X) = TS(T)
```

---

## MVCC Summary

```
• Each data item X has versions X₁, X₂, …, Xₙ
• Each version has its own read_TS and write_TS
• Read always finds the correct version → never blocked
• Write creates new version Xₙ₊₁
• Abort T if writing a version already read by younger transaction
• Garbage collect old versions no longer needed
```

| Aspect | Detail |
|--------|--------|
| Read blocked? | **Never** |
| Write blocked? | May abort on conflict |
| Storage cost | Higher (multiple versions) |
| Overhead | Garbage collection needed |

---

## Optimistic CC (Validation) Phases

```
Read Phase → Validation Phase → Write Phase
  (local copies)   (check serial.)    (apply to DB)
```

**Validation passes if at least one holds for every concurrent Tⱼ:**

| Condition | Meaning |
|-----------|---------|
| 1 | Tⱼ's write phase ended before Tᵢ's read phase started |
| 2 | Tᵢ's write starts after Tⱼ's write ends AND RS(Tᵢ) ∩ WS(Tⱼ) = ∅ |
| 3 | RS(Tᵢ) ∩ WS(Tⱼ) = ∅ AND WS(Tᵢ) ∩ WS(Tⱼ) = ∅ and Tⱼ finished read |

---

## Lock Granularity Hierarchy

```
Database (coarsest)
  └── Table
        └── Disk Block / Page
              └── Record (row)
                    └── Field value (finest)
```

More fine-grained → more concurrency, more overhead.

## Intention Lock Types

| Mode | Meaning |
|------|---------|
| **IS** | Shared lock will be requested on a descendant |
| **IX** | Exclusive lock will be requested on a descendant |
| **SIX** | Current node is shared; exclusive will be requested on a descendant |

## Intention Lock Compatibility Matrix

| Held↓ \ Req→ | IS | IX | S | SIX | X |
|-------------|----|----|---|-----|---|
| **IS** | ✓ | ✓ | ✓ | ✓ | ✗ |
| **IX** | ✓ | ✓ | ✗ | ✗ | ✗ |
| **S**  | ✓ | ✗ | ✓ | ✗ | ✗ |
| **SIX**| ✓ | ✗ | ✗ | ✗ | ✗ |
| **X**  | ✗ | ✗ | ✗ | ✗ | ✗ |

## Granularity Locking Rules

```
1. Follow compatibility matrix
2. Lock root first (any mode)
3. To lock S or IS → parent must be IS or IX
4. To lock X, IX, or SIX → parent must be IX or SIX
5. 2PL: no new lock after first unlock
6. Unlock only if no children are locked by this transaction
```

---

## Protocol Comparison

| Method | Locks | Deadlock | ACA | Best For |
|--------|-------|----------|-----|---------|
| Strict 2PL | S/X | Possible | ✓ | Most DBMSs |
| Conservative 2PL | S/X | **No** | ✗ | Known items |
| Conservative Strict | S/X | **No** | ✓ | Max safety |
| Basic TO | None | **No** | ✗ | Timestamp ordering |
| Strict TO | None | **No** | ✓ | Safe timestamp ordering |
| Thomas's Rule | None | **No** | ✗ | More concurrency |
| MVCC | None | **No** | ✓ | Read-heavy |
| Optimistic | None | **No** | ✓ | Low-conflict |

---

## Related Chapters

| Chapter | Topic | Link |
|---------|-------|------|
| Ch20 | Transaction Processing | [[Ch20 - Introduction to Transaction Processing]] |
| Ch22 | Database Recovery | [[Ch22 - Database Recovery]] |
