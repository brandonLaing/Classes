---
tags: [CS470, disk-storage, file-structures, hashing, MOC]
chapter: 16
type: moc
course: CS470
---

# Ch16 - Disk Storage, Basic File Structures, and Hashing — Map of Contents

## Core Concepts
- [[Ch16 - Disk Storage, Basic File Structures, and Hashing#16.2 Memory Hierarchy|Memory Hierarchy]]
- [[Ch16 - Disk Storage, Basic File Structures, and Hashing#16.3 Magnetic Disk Devices|Disk Anatomy & Access Time]]
- [[Ch16 - Disk Storage, Basic File Structures, and Hashing#16.4 Buffer Management|Buffer Management & Replacement]]
- [[Ch16 - Disk Storage, Basic File Structures, and Hashing#16.6 Blocking and Blocking Factor|Blocking Factor Formulas]]
- [[Ch16 - Disk Storage, Basic File Structures, and Hashing#16.8 Heap (Unordered) Files|Heap Files]]
- [[Ch16 - Disk Storage, Basic File Structures, and Hashing#16.9 Sequential (Ordered) Files|Sequential Files]]
- [[Ch16 - Disk Storage, Basic File Structures, and Hashing#16.10 External Hashing|External Hashing]]
- [[Ch16 - Disk Storage, Basic File Structures, and Hashing#16.12 Extendible Hashing|Extendible Hashing]]
- [[Ch16 - Disk Storage, Basic File Structures, and Hashing#16.13 Linear Hashing|Linear Hashing]]
- [[Ch16 - Disk Storage, Basic File Structures, and Hashing#16.14 RAID Technology|RAID Levels]]

---

## Storage Hierarchy

| Level | Examples | Access Time | Volatile? |
|-------|----------|-------------|-----------|
| Primary | RAM, Cache | ns–μs | Yes |
| Secondary | HDD, SSD | ms | No |
| Tertiary | Tape, Optical | s–min | No |

---

## Disk Access Time

```
Total Access Time = Seek Time + Rotational Delay + Transfer Time
                   ↑ dominant    ↑ avg = ½ rotation   ↑ fast
```

**Double buffering:** Overlap I/O and CPU — while CPU processes Buffer A, disk loads Block into Buffer B (sequential access only).

---

## Buffer Management Quick Reference

| Field | Purpose |
|-------|---------|
| Pin-count | # of requesters; block cannot be evicted while > 0 |
| Dirty bit | Block modified; must write to disk before eviction |

| Strategy | Description |
|----------|-------------|
| **LRU** | Evict least recently used; best general locality |
| **Clock** | LRU approximation with reference bit; lower overhead |
| **FIFO** | Evict oldest loaded frame; ignores access frequency |

---

## Blocking Formulas

```
bfr = ⌊B / R⌋        records per block
b   = ⌈r / bfr⌉      total blocks for file

B = block size (bytes)
R = record size (bytes)
r = number of records
```

| Blocking Type | Record spans blocks? | Space waste | Used when |
|---------------|---------------------|-------------|-----------|
| **Unspanned** | No | Yes (end of block) | Fixed-length records |
| **Spanned** | Yes (pointer P) | No | Variable-length or R > B |

---

## File Organization Comparison

| Organization | Search | Insert | Delete | Best For |
|-------------|--------|--------|--------|----------|
| **Heap** | O(b/2) | O(1) | O(b/2)+rewrite | Bulk inserts, full scans |
| **Sequential** | O(log₂ b) on order field | O(b/2) shift | O(b/2)+shift | Range queries, sorted reads |
| **Hashed** | O(1) ideal | O(1) | O(1) | Exact-match lookups |

---

## External Hashing

```
h(K) = K mod M  →  Bucket i  →  [block(s)]

M = number of buckets; keep 70–80% full
```

**Collision strategies:**

| Method | Description |
|--------|-------------|
| Open addressing | Probe i+1, i+2, ... |
| Chaining | Overflow block linked to bucket |
| Multiple hashing | Secondary hash function |

> **Static hashing limit:** M is fixed; cannot adapt to file growth. No efficient ordered access.

---

## Extendible Hashing

| Term | Meaning |
|------|---------|
| Global depth **d** | Directory uses d bits; size = 2^d |
| Local depth **d'** | Bits defining bucket content; d' ≤ d |

**Split rule:**
```
Bucket overflows →
  Split bucket → redistribute on bit (d'+1)
  If d' < d: update directory pointers only
  If d' = d: double directory (d ← d+1), then update
```

---

## Linear Hashing

```
No directory. Split pointer s starts at 0.

h₀(K) = K mod n          (n = initial buckets)
h₁(K) = K mod 2n

For key K:
  i = h₀(K)
  if i < s: use h₁(K)   (bucket already split)
  else:     use h₀(K)

Any overflow triggers split at s; s++ after split.
When s = n (full cycle): level j++, s = 0, n doubles.
```

---

## Extendible vs. Linear Hashing

| Feature | Extendible | Linear |
|---------|-----------|--------|
| Directory | Array (2^d) | None |
| Split trigger | Overflow in that bucket | Any overflow |
| Split location | Overflowing bucket | Pointer s |
| Overflow | Splits immediately | Overflow area |
| Complexity | Higher | Lower |

---

## RAID Quick Reference

| Level | Min Drives | Redundancy | Write Perf | Survives |
|-------|-----------|------------|------------|---------|
| **0** Stripe | 2 | None | Best | 0 |
| **1** Mirror | 2 | Mirror (2×) | Same as 1 | 1 drive |
| **5** Dist. Parity | 3 | 1 parity block | Moderate | 1 drive |
| **6** Dual Parity | 4 | 2 parity blocks | Lower | 2 drives |
| **10** Mirror+Stripe | 4 | Mirroring | Excellent | 1/mirror pair |

> RAID 5 parity recalculation = read-modify-write penalty on writes.

---

## File Operations Reference

| Operation | Description |
|-----------|-------------|
| OPEN | Prepare file, allocate buffer |
| FIND | Locate first matching record |
| FINDNEXT | Advance to next match |
| READ | Copy current record to program variable |
| INSERT | Add new record |
| DELETE | Remove record (mark or physical) |
| MODIFY | Update current record's fields |
| CLOSE | Flush buffers, release resources |
| REORGANIZE | Reclaim deleted space (offline) |
| READ_ORDERED | Read all records in field order |

---

## Related Chapters

| Chapter | Topic | Link |
|---------|-------|------|
| Ch14 | Normalization | [[Ch14 - Normalization]] |
| Ch17 | Indexing Structures | [[Ch17 - Indexing]] |
| Ch18 | Query Processing | [[Ch18 - Algorithms for Query Processing and Optimization\|Ch18 - Query Processing]] |
