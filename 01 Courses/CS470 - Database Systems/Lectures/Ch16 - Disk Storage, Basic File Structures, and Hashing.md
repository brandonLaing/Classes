---
tags: [CS470, disk-storage, file-structures, hashing, database]
chapter: 16
type: lecture
course: CS470
---

# Ch16 - Disk Storage, Basic File Structures, and Hashing

## 16.1 Overview

> [!note] Class Notes
> 

Topics covered:
- Storage hierarchy and disk device anatomy
- Buffer management and replacement strategies
- Record formats and blocking factor calculation
- File organizations: Heap, Sequential, Hashed
- Dynamic, Extendible, and Linear Hashing
- RAID technology and Storage Area Networks

> [!question] Questions to Revisit
> 

---

## 16.2 Memory Hierarchy

> [!note] Class Notes
> 

```
Fastest / Most Expensive / Smallest
┌──────────────────────────────┐
│  Cache (L1/L2/L3)            │  ← nanoseconds
│  Primary Memory (RAM)        │  ← nanoseconds to microseconds
├──────────────────────────────┤
│  Secondary Storage           │
│    SSD (Flash)               │  ← microseconds
│    HDD (Magnetic Disk)       │  ← milliseconds
├──────────────────────────────┤
│  Tertiary Storage            │
│    Optical Disks             │  ← seconds
│    Magnetic Tape             │  ← seconds to minutes
└──────────────────────────────┘
Slowest / Cheapest / Largest
```

| Level | Type | Access Time | Volatile? |
|-------|------|-------------|-----------|
| Primary | RAM, Cache | ns–μs | Yes |
| Secondary | HDD, SSD | ms | No |
| Tertiary | Tape, Optical | s–min | No |

> [!tip] Why This Matters for DB
> Databases must minimize disk I/O because a single disk access can be 10,000× slower than a RAM access. Every algorithm in database internals is evaluated by the number of block reads/writes it requires.

---

## 16.3 Magnetic Disk Devices

> [!note] Class Notes
> 

### Physical Structure

```
Disk Pack
├── Multiple platters (surfaces)
│   ├── Top surface
│   ├── Bottom surface (each platter has 2)
│   └── ...
├── Each surface has concentric tracks
├── Each track is divided into sectors/blocks
└── Read/Write heads (one per surface, move together)
```

**Cylinder:** The set of tracks at the same radius across all surfaces. All tracks in a cylinder can be read without moving the read/write heads.

```
Cylinder = { track i on surface 1, track i on surface 2, ..., track i on surface n }
```

### Block Address

**Physical Block Address:** `(cylinder #, track/surface #, block #)`

**Logical Block Address (LBA):** Single sequential number mapping to a physical location. The disk controller handles the translation from LBA to physical address. Modern databases use LBA.

### Disk Access Time

```
Total Access Time = Seek Time + Rotational Delay + Block Transfer Time
```

| Component | Description | Typical Value |
|-----------|-------------|---------------|
| **Seek time** | Move heads to correct cylinder | 3–15 ms (dominant) |
| **Rotational delay** | Wait for block to rotate under head | 0–6 ms (avg = half rotation) |
| **Transfer time** | Time to read/write the block | 0.1–1 ms |

> [!tip] Key Insight
> Seek time dominates. Accessing data stored in the same cylinder or on adjacent cylinders is much faster than random seeks. This motivates sequential file organization and clustering.

### Double Buffering

> [!note] Class Notes
> 

```
┌───────────┐         ┌───────────┐
│  Buffer A │  Process │  Buffer B │
│  (Block 1)│    ←→   │  (Block 2)│
└───────────┘         └───────────┘
  While CPU processes A, disk loads B into Buffer B
  → Throughput ≈ max(processing time, I/O time)
```

Only effective for **sequential** (contiguous) block access.

---

## 16.4 Buffer Management

> [!note] Class Notes
> 

### Buffer Pool Metadata

Each buffer frame has two control fields:

| Field | Meaning |
|-------|---------|
| **Pin-count** | Number of current requesters. Block cannot be evicted while pin-count > 0 |
| **Dirty bit** | 1 if block has been modified since read; must write to disk before eviction |

### Replacement Strategies

When the buffer is full and a new block must be loaded, the DBMS must evict an existing frame:

| Strategy | Description | Best For |
|----------|-------------|----------|
| **LRU** (Least Recently Used) | Evict the block not used for the longest time | General workloads with locality |
| **Clock** | Approximation of LRU using a circular pointer and reference bit | Production systems (lower overhead than LRU) |
| **FIFO** | Evict the block that has been in the buffer the longest | Simple; poor for frequently-accessed blocks |

> [!warning] Thrashing
> Thrashing occurs when the buffer pool is too small relative to the working set. Pages are evicted and immediately re-requested, causing excessive I/O. The fix is a larger buffer or query restructuring.

> [!tip] Difference from OS Buffer Management
> Database systems use their own buffer manager (not the OS page cache) because they have semantic knowledge about access patterns (e.g., sequential scans should use MRU, not LRU).

---

## 16.5 Record Formats

> [!note] Class Notes
> 

### Fixed-Length Records

- All fields have a known, constant size
- Field i starts at a fixed byte offset from the record start
- Access any field in O(1)

```
| Ssn(9) | Fname(15) | Lname(15) | Salary(4) |
  0        9           24          39         43
```

### Variable-Length Records

Used when fields have varying sizes (e.g., VARCHAR, TEXT). Two approaches:

**Option 1 — Separator characters:** Fields end with a delimiter (e.g., `#`). Must scan to find any field.

**Option 2 — Fixed header with offsets:**
```
| n | offset_1 | offset_2 | ... | offset_n | field_1 | field_2 | ... |
```
Each offset points to the start of the corresponding field. Any field accessible in O(1).

> [!tip] Mixed Records
> A file with variable-length records can still include fixed-length header portions for fast field access.

---

## 16.6 Blocking and Blocking Factor

> [!note] Class Notes
> 

### Formulas

```
B  = block size in bytes
R  = record size in bytes
r  = total number of records in file

bfr = ⌊B / R⌋          (blocking factor — records per block)
b   = ⌈r / bfr⌉         (number of blocks needed for file)
```

**Example:**
```
B = 512 bytes,  R = 100 bytes
bfr = ⌊512 / 100⌋ = 5 records per block
For r = 1000 records: b = ⌈1000 / 5⌉ = 200 blocks
```

### Spanned vs. Unspanned Blocking

| Type | Description | Record Spans Blocks? | Used For |
|------|-------------|---------------------|----------|
| **Unspanned** | Record fits entirely within one block; unused space at end of block is wasted | No | Fixed-length records (typical) |
| **Spanned** | Record can begin in one block and end in another; pointer P links to continuation block | Yes | Variable-length or large records |

```
Unspanned:                    Spanned:
┌────────────────┐            ┌────────────────┐
│ R1 | R2 | R3   │            │ R1 | R2 | P →─┐│
│ [  waste    ]  │            └────────────────┘│
└────────────────┘            ┌──────────────── ┘
                              │ R2-cont | R3 |  │
                              └─────────────────┘
```

> [!tip] When to Use Spanned
> Use spanned when record size > block size (records MUST span), or when space efficiency is critical and records are variable length. Spanned adds complexity (pointer management) but eliminates wasted space.

---

## 16.7 File Operations

> [!note] Class Notes
> 

| Operation | Description |
|-----------|-------------|
| `OPEN` | Prepare file for reading/writing; allocate buffer |
| `FIND` | Search for first record satisfying condition; loads its block into buffer |
| `FINDNEXT` | Move to next record satisfying condition |
| `READ` | Copy current record from buffer to program variable |
| `INSERT` | Add a new record (locate space, write to disk) |
| `DELETE` | Remove a record (mark deleted or physically remove) |
| `MODIFY` | Change fields of current record |
| `CLOSE` | Flush buffers, release resources |
| `REORGANIZE` | Rebuild file to reclaim deleted space (offline operation) |
| `READ_ORDERED` | Read all records in order of a specified field |

---

## 16.8 Heap (Unordered) Files

> [!note] Class Notes
> 

### Characteristics

| Operation | Cost | Notes |
|-----------|------|-------|
| **Insert** | O(1) — append to last block | Very efficient |
| **Search (linear)** | O(b/2) avg, O(b) worst | Must scan entire file |
| **Delete** | O(b/2) to find + 1 write | Leaves "deleted" markers; wastes space |

### Deletion Approaches

1. **Mark deleted:** Set a deletion flag; reclaim space during REORGANIZE
2. **Move last record:** Copy last record into deleted slot; shrink file by one record

> [!tip] When to Use Heap Files
> Use when insertions are frequent and searches are rare, or when a full-file scan is the expected access pattern (e.g., loading a staging table). Also useful as a base for index structures built on top.

---

## 16.9 Sequential (Ordered) Files

> [!note] Class Notes
> 

### Binary Search on Disk

```
b = total blocks
Binary search requires ≈ log₂(b) block accesses

Example: b = 1024 blocks → log₂(1024) = 10 block accesses
vs. linear search: 512 block accesses on average
```

### Operation Costs

| Operation | Cost | Notes |
|-----------|------|-------|
| **Search (binary)** | O(log₂ b) | Only on ordering field |
| **Range query** | O(log₂ b + range blocks) | Excellent — contiguous on disk |
| **Insert** | O(log₂ b + b/2) | Must find position, shift records |
| **Delete** | O(log₂ b) find + restructure | Similar to insert |

### Overflow File

Insertions into a sequential file require shifting all subsequent records — very expensive. The common solution:

```
Main sorted file:  [A] [B] [D] [E] [G]
                                ↑
New record C: → goes to overflow area
Overflow:  [C] → linked from B's block

Periodic REORGANIZE: merge overflow into main, re-sort
```

> [!tip] Ordered Files Excel At
> Range queries on the ordering field, and queries that need records in sorted order (saves an ORDER BY sort step). Poor for random insertions.

---

## 16.10 External Hashing

> [!note] Class Notes
> 

### Structure

```
Hash function h maps key K → bucket i (0 to M-1)
Each bucket = one or more disk blocks

M = number of buckets
h(K) = K mod M   (simplest; often more complex)
```

### Process

1. To **INSERT** record with key K: compute h(K) = i, go to bucket i, write record there
2. To **SEARCH** for key K: compute h(K) = i, read bucket i, scan for K
3. To **DELETE**: find record as in search, mark or remove

```
                h(K)
Key K → ──────────→ Bucket 0  [block]
                    Bucket 1  [block]
                    Bucket 2  [block]  ← K lands here
                    ...
                    Bucket M-1 [block]
```

### Load Factor

Keep buckets **70–80% full** to balance between space efficiency and collision avoidance.

### Collision Handling

| Method | Description |
|--------|-------------|
| **Open addressing** | If bucket i full, probe i+1, i+2, ... |
| **Chaining (overflow)** | Link overflow blocks to each bucket |
| **Multiple hashing** | Apply second hash function when first bucket full |

> [!warning] Static Hashing Limitation
> M is fixed at file creation. If the file grows, buckets overflow; if it shrinks, space is wasted. Static hashing cannot adapt to file size changes, and ordered (range) access requires sorting all buckets.

---

## 16.11 Dynamic Hashing

> [!note] Class Notes
> 

The hash function produces a **long binary string** (e.g., 32 bits). The directory uses the first `d` bits to index into buckets. When a bucket overflows, it splits and `d` may increase.

**Two main forms:**
- **Extendible Hashing** — array directory of size 2^d
- **Linear Hashing** — no directory; splits in linear order

---

## 16.12 Extendible Hashing

> [!note] Class Notes
> 

### Structure

```
Global depth d = 2

Directory (size 2^d = 4):          Buckets:
┌───┬───────────┐
│ 00│ → ────────┼──→ Bucket A  (local depth d'=2)
│ 01│ → ────────┼──→ Bucket B  (local depth d'=2)
│ 10│ → ─┐     │
│ 11│ → ─┴─────┼──→ Bucket C  (local depth d'=1)
└───┴───────────┘
```

| Term | Meaning |
|------|---------|
| **Global depth d** | Number of bits used by directory; directory has 2^d entries |
| **Local depth d'** | Number of bits defining the bucket's content; always d' ≤ d |

### Insertion Algorithm

```
1. Compute h(K); take first d bits → index i into directory
2. Follow pointer to bucket B
3. If B is not full → insert record into B
4. If B is FULL:
   a. Split B into B' and B''
   b. Redistribute records by their (d'+1)-th bit
   c. If d' < d: just update directory pointers (no doubling)
   d. If d' = d: DOUBLE the directory (d ← d+1), then update pointers
```

> [!tip] Directory Doubling
> Directory doubling is cheap (just copy pointers). Actual data movement only happens within the split bucket. Most insertions only need a local split, not a full doubling.

### Example

```
Before: d=1, Bucket A holds {00..., 01..., 10...}

Insert a record that hashes to 11... → Bucket A overflows
Split: Bucket A → A' (0...) and A'' (1...)
d' was 1 = d → must double directory

New d=2, directory size = 4:
00 → A'
01 → A'
10 → A''
11 → A''
```

---

## 16.13 Linear Hashing

> [!note] Class Notes
> 

### Structure

```
n = current number of primary buckets
Level j: use hash function hⱼ that splits records among 2^j buckets
Split pointer s: points to next bucket to be split (starts at 0)

When ANY bucket overflows:
  → Split bucket at position s (not necessarily the full one)
  → s++
  → When s = 2^j (all buckets split once), j++ and s = 0
```

### Hash Functions

```
h₀(K) = K mod n           (initial buckets: 0..n-1)
h₁(K) = K mod 2n          (after first full cycle of splits)

When hashing key K:
  i = h₀(K)
  If i < s:  use h₁(K)    (bucket i already split)
  Else:      use h₀(K)    (bucket i not yet split)
```

### Overflow Handling

Linear hashing uses a **separate overflow area** (linked overflow blocks) per bucket. The split mechanism eventually eliminates overflow over time.

### Comparison: Extendible vs. Linear Hashing

| Feature | Extendible Hashing | Linear Hashing |
|---------|-------------------|----------------|
| Directory | Array, size 2^d | None |
| Split trigger | Bucket overflow | Any overflow |
| Split location | Overflowing bucket | Fixed by pointer s |
| Directory doubling | Possible | N/A |
| Overflow handling | Splits immediately | Overflow area until split |
| Implementation | More complex | Simpler |

---

## 16.14 RAID Technology

> [!note] Class Notes
> 

### Key Concepts

**Data Striping:** Distribute data across multiple disks so parallel reads/writes are possible.
- **Bit-level striping:** Distribute individual bits across drives (historical)
- **Block-level striping:** Distribute blocks across drives (modern)

**Redundancy:** Store extra information (mirrors or parity) to recover from drive failures.

### RAID Levels

| Level | Name | Minimum Drives | Redundancy | Read Perf | Write Perf | Survives |
|-------|------|----------------|------------|-----------|------------|---------|
| **0** | Striping | 2 | None | Excellent | Excellent | 0 failures |
| **1** | Mirroring | 2 | Mirror | Good | Same as 1 disk | 1 failure |
| **5** | Distributed Parity | 3 | Distributed parity | Good | Moderate | 1 failure |
| **6** | Dual Parity (P+Q) | 4 | Two parity blocks | Good | Lower | 2 failures |
| **10** | Mirror + Stripe | 4 | Mirroring | Excellent | Good | 1 per mirror pair |

### RAID 0 — Striping Only

```
Data:  [ A1 A2 A3 A4 A5 A6 ]
Disk 1: [ A1 A3 A5 ]
Disk 2: [ A2 A4 A6 ]   ← blocks interleaved
```
Best write performance; zero fault tolerance. Used for scratch/temp data.

### RAID 1 — Mirroring

```
Disk 1: [ A1 A2 A3 ]
Disk 2: [ A1 A2 A3 ]   ← exact copy
```
Every write goes to both disks. Reads can come from either disk. Highest storage overhead (2×).

### RAID 5 — Distributed Parity

```
Disk 1: [ A1 B1 C1  P ]
Disk 2: [ A2 B2  P C2 ]
Disk 3: [ A3  P B3 C3 ]   ← parity rotated across disks
```
Parity allows reconstruction of any single failed disk. Reads spread across all disks. Writes require parity recalculation (read-modify-write penalty).

### RAID 6 — Dual Parity

Two independent parity calculations (P and Q) stored on separate disks. Can survive any **two** simultaneous disk failures. Minimum 4 drives.

### RAID 10 (1+0) — Mirror then Stripe

```
Mirror pair 1: [Disk 1, Disk 2]
Mirror pair 2: [Disk 3, Disk 4]
Stripe across pairs
```
Combines RAID 1 redundancy with RAID 0 performance. Expensive but very robust.

> [!tip] Choosing RAID
> - **Performance only:** RAID 0
> - **Reliability + read speed:** RAID 5 (most common for databases)
> - **Maximum reliability:** RAID 6 or RAID 10
> - **Small, critical:** RAID 1

---

## 16.15 Storage Area Networks (SANs)

> [!note] Class Notes
> 

### Architecture

```
Traditional:                      SAN:
Server ←→ [its disk]              Server 1 ──┐
Server ←→ [its disk]              Server 2 ──┼──→ [SAN Fabric] ──→ Storage Pool
Server ←→ [its disk]              Server 3 ──┘    (Fiber Channel)
```

### Characteristics

| Feature | Description |
|---------|-------------|
| **Connectivity** | Many-to-many: any server to any storage device |
| **Technology** | Fiber Channel (or iSCSI over Ethernet) |
| **Benefit** | Storage can be reassigned dynamically; centralized management |
| **Scalability** | Add storage without adding servers; add servers without adding storage |

> [!tip] SAN vs. NAS
> SAN presents block-level storage (appears as raw disk to server). NAS (Network-Attached Storage) presents file-level storage (appears as a shared file system). Databases typically prefer SANs for lower latency.

---

## Chapter Summary

| Topic | Key Formula / Rule |
|-------|-------------------|
| **Access Time** | Seek + Rotational Delay + Transfer Time |
| **Blocking Factor** | bfr = ⌊B/R⌋ |
| **Total Blocks** | b = ⌈r/bfr⌉ |
| **Heap search** | O(b/2) avg, O(1) insert |
| **Sequential search** | O(log₂ b) binary search |
| **Hash search** | O(1) — single bucket access (ideal) |
| **Static hash size** | M buckets; keep 70-80% full |
| **Extendible hash** | Directory size 2^d; split overflowing bucket |
| **Linear hash** | No directory; split at pointer s; use h₀ or h₁ based on s |
| **RAID 5** | 1 parity block/stripe; survives 1 failure; needs ≥3 disks |
| **RAID 6** | 2 parity blocks; survives 2 failures; needs ≥4 disks |

**Related Chapters:** [[Ch14 - Normalization]] | [[Ch17 - Indexing]] | [[Ch18 - Algorithms for Query Processing and Optimization|Ch18 - Query Processing]]