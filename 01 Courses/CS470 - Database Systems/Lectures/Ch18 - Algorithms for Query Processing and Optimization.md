---
aliases: [Ch18 - Query Processing]
tags: [CS470, query-processing, query-optimization, joins, hashing, database]
chapter: 18
type: lecture
course: CS470
---

# Ch18 - Algorithms for Query Processing and Optimization

## 18.1 Overview of Query Processing

Query processing transforms a high-level SQL query into an efficient execution plan over stored data. The DBMS must parse the query, translate it to an internal form (typically relational algebra), choose an execution strategy from many equivalent alternatives, and then execute it.

> [!note] Why Optimization Matters
> 

---

## 18.2 Query Processing Pipeline

```
SQL Query
   │
   ▼
[Scanner / Parser / Validator]
   │  — checks syntax, validates table/column names
   │  — builds parse tree
   ▼
[Intermediate (Internal) Form]
   │  — converts parse tree to relational algebra expression
   │  — query blocks for nested queries
   ▼
[Query Optimizer]
   │  — generates equivalent RA expressions
   │  — estimates costs using catalog statistics
   │  — selects lowest-cost execution plan
   ▼
[Query Code Generator]
   │  — compiles execution plan into executable code
   ▼
[Runtime Database Processor]
   │  — executes against actual data
   ▼
Result
```

**Query Blocks:** The basic unit of SQL-to-RA translation. Each SELECT-FROM-WHERE block maps to one RA expression. Nested (correlated) queries produce separate blocks translated independently, with the outer query block referencing inner block results.

---

## 18.3 Measures of Query Cost

The primary cost metric is **disk I/O** (number of block transfers), because disk access dominates memory access by several orders of magnitude.

**Catalog Statistics Used:**
- `r_R` — number of tuples (records) in relation R
- `b_R` — number of blocks occupied by R
- `b_{fr_R}` — blocking factor (records per block)
- `V(A, R)` — number of distinct values of attribute A in R (NDV)
- `min(A, R)`, `max(A, R)` — range for attribute A
- `x_B` — levels of B+-tree index on attribute A of R (height)
- Selection cardinality `s_A` = r_R / V(A, R)

**Selectivity:** `sl = s_A / r_R ∈ [0, 1]`; lower selectivity → fewer matching tuples → cheaper to evaluate first.

---

## 18.4 External Sorting

Many query operations (ORDER BY, GROUP BY, duplicate elimination, sort-merge join) require sorting files too large to fit in memory.

### External Sort-Merge Algorithm

**Phase 1 — Run Creation:**
Load `n_B` blocks at a time, sort in memory, write as a sorted "run" to disk.

```
n_R = ⌈b / n_B⌉    (number of initial sorted runs)
```

**Phase 2 — Merge Passes:**
Merge runs using `n_B - 1` input buffers + 1 output buffer.

```
d_M = min(n_B - 1, n_R)     (merge degree = runs merged per pass)
n_P = ⌈log_{d_M}(n_R)⌉     (number of merge passes)
```

**Total Cost (read + write):**
```
Cost = 2b + 2b × ⌈log_{d_M}(n_R)⌉    (block transfers)
```

Each pass reads and writes every block once (factor of 2). Minimum memory: **3 buffer pages** (n_B ≥ 3).

> [!tip] Key Formula Summary
> - `n_R = ⌈b / n_B⌉` — initial runs
> - `d_M = min(n_B - 1, n_R)` — merge degree
> - `n_P = ⌈log_{d_M}(n_R)⌉` — merge passes
> - `Cost_{rw} = 2b + 2b × n_P`

---

## 18.5 Algorithms for SELECT

### Methods Overview

| Method | Code | Condition | Structure Required |
|--------|------|-----------|-------------------|
| Linear search | S1 | Any | None (brute force) |
| Binary search | S2 | Equality on ordering attr | File ordered on attr |
| Primary index, equality | S3 | Equality on key | Primary index |
| Primary index, range | S4 | Range on ordering key | Primary index |
| Clustering index, non-key | S5 | Equality on non-key | Clustering index |
| Secondary (B+) index, equality | S6 | Equality on any attr | Secondary B+-tree |
| Bitmap index | S7a | Equality on attr | Bitmap index |
| Functional index | S7b | Equality on expression | Functional index |
| Conjunctive: single index | S8 | AND of conditions | Any index on one condition |
| Conjunctive: composite/intersection | S9 | AND of conditions | Index on all conditions or multiple indices |

---

### S1 — Linear Search (Brute Force)

Scan every block. No index required.

```
Cost = b_R      (retrieve all blocks)
```

Works for ANY condition. Average cost for equality on non-key: `b_R / 2`.

---

### S2 — Binary Search

File must be **physically ordered** on the search attribute.

```
Cost ≈ ⌈log₂(b_R)⌉ + ⌈(s_A / b_{fr_R})⌉ - 1
```

The second term accounts for retrieving all matching blocks when the attribute is not a key.

---

### S3 — Primary Index / Hash, Equality (Key)

Uses a primary (ordered) index or hash on the key field. Retrieves exactly 1 record.

```
Cost = x_B + 1      (B+-tree: traverse height + 1 data block)
Cost = 1            (hash: one bucket access, ideal)
```

---

### S4 — Primary Index, Range Query

Find first qualifying record via index, then scan sequentially from there.

```
Cost = x_B + b_{range}
```

where `b_{range}` is the number of blocks containing qualifying records.

---

### S5 — Clustering Index, Non-Key Equality

Multiple records may match (non-unique attribute). Use clustering index to find first block, then scan contiguous blocks.

```
Cost = x_B + ⌈s_A / b_{fr_R}⌉
```

---

### S6 — Secondary B+-Tree Index, Equality

The secondary index is non-clustering — matching records may be in different blocks. Worst case: one block access per matching record.

```
Cost_key    = x_B + 1           (equality on key: 1 record)
Cost_nonkey = x_B + s_A         (equality on non-key: up to s_A records, s_A block fetches)
```

> [!warning] Secondary Index on Non-Key Can Be Slow
> If s_A is large, S6 may be worse than linear search S1. The optimizer must compare costs.

---

### S7a — Bitmap Index

A bitmap index per distinct value stores one bit per tuple (1 = matches, 0 = doesn't). AND/OR bitmaps for conjunctive/disjunctive queries.

---

### S7b — Functional/Expression Index

Index built on an expression (e.g., `UPPER(last_name)`). Efficient when query matches the indexed expression.

---

### S8 — Conjunctive Selection: One Index

Use the most selective condition to retrieve candidate tuples via index, then check remaining conditions in memory.

```
Algorithm:
  1. Pick condition C_i with smallest selectivity sl_i
  2. Use index for C_i → candidate set
  3. Filter candidates by all other conditions in memory
```

---

### S9 — Conjunctive Selection: Composite or Pointer Intersection

**Option A — Composite index:** All conditions covered by one composite index → retrieve directly.

**Option B — Pointer intersection:** Use separate indices for each condition. Retrieve sets of record pointers. Take the **intersection** of pointer sets. Fetch only blocks for intersected pointers.

```
Cost ≈ (index traversals) + (intersection computation) + (block fetches for result)
```

---

### Disjunctive (OR) Selection

- If **any** condition lacks an access path → must use linear search S1.
- If **all** conditions have access paths → evaluate each independently, UNION the result sets, remove duplicates.

---

## 18.6 Algorithms for JOIN

JOIN is the most expensive and most optimized operation in relational databases.

### J1 — Nested-Loop Join (Brute Force)

For every tuple in R (outer), scan all of S (inner).

```
Cost = b_R + ⌈b_R / (n_B - 2)⌉ × b_S
```

The outer loop loads `n_B - 2` blocks of R at a time; inner loop scans all of S.

> [!tip] Join Order in J1
> Always put the **smaller relation** as the outer loop to minimize the number of inner scans.

Special case (both fit in memory): `Cost = b_R + b_S`.

---

### J2 — Single-Loop Join (Index Nested-Loop)

For every tuple in R, use an index on S's join attribute to find matching tuples.

```
Cost = b_R + r_R × (index cost for S)
```

- If index is primary/clustering: `index cost ≈ x_B + 1` or `x_B + ⌈s_A / b_{fr_S}⌉`
- If index is secondary: `index cost ≈ x_B + s_A` (worst case)

> [!note] J2 favors the indexed side as inner relation. Use the less selective index as inner, more selective as outer.
> 

---

### J3 — Sort-Merge Join

**Requirement:** Both relations sorted on the join attribute.

```
Cost (if already sorted) = b_R + b_S

Cost (if not sorted) = sort cost for R + sort cost for S + (b_R + b_S)
Sort cost for R = 2b_R × (1 + ⌈log_{dM}(n_R)⌉)
```

Algorithm: merge-scan both sorted files, output matching tuples. For non-key joins, handle "groups" of equal values by backtracking in S.

> [!tip] Best For: Large sorted files, or files that need to be sorted anyway for ORDER BY.

---

### J4 — Partitioned Hash-Join

**Phase 1 — Partition:** Hash both R and S on the join attribute using the same hash function h. Both relations split into k partitions: R₁…Rₖ, S₁…Sₖ. Tuples that can join are guaranteed in the same partition.

**Phase 2 — Build + Probe:** For each partition i:
- Load Rᵢ into memory (build hash table using h₂)
- Scan Sᵢ, probe hash table for matches

```
Cost = 3 × (b_R + b_S) + b_RES

Partition phase: read R+S, write R+S   → 2(b_R + b_S)
Build+probe:     read R+S              → (b_R + b_S)
```

**Requirement:** Each partition Rᵢ must fit in memory. k ≈ n_B, and smallest partition ≤ n_B blocks.

---

### J4 Variant — Hybrid Hash-Join

When memory is large enough to hold part of R in memory during partitioning:

- Keep partition R₁ in memory during partitioning (no write to disk)
- Probe R₁ immediately with each S₁ tuple as it is read
- Reduces disk I/O compared to standard J4

---

### JOIN Cost Comparison

| Algorithm | Cost | Best Condition |
|-----------|------|----------------|
| **J1** Nested-Loop | `b_R + ⌈b_R/(n_B-2)⌉ × b_S` | Small relations; both fit in memory |
| **J2** Index Nested-Loop | `b_R + r_R × index_cost` | Index on join attr of inner; high selectivity |
| **J3** Sort-Merge | `b_R + b_S` (if sorted) | Large sorted files; output needed sorted |
| **J4** Hash | `3(b_R + b_S) + b_RES` | Large unsorted files; equijoin only |

---

## 18.7 Algorithms for PROJECT

**Case 1: Projection includes a key** — no duplicates possible. Simply discard unwanted columns.

```
Cost = b_R    (single scan)
```

**Case 2: Projection does NOT include a key** — must remove duplicates.

**Method 1 — Sort-based:**
1. Scan R, project desired columns → intermediate relation T
2. Sort T on all projected columns
3. Scan sorted T, discard consecutive duplicates

**Method 2 — Hash-based:**
1. Scan R, project columns
2. Hash on all projected columns; equal hash = potential duplicate
3. Within each bucket, compare and remove duplicates

---

## 18.8 Algorithms for SET Operations

All set operations (UNION, INTERSECTION, DIFFERENCE) assume operands over the same schema. Implemented using sort-merge or hashing to detect matching tuples.

### Sort-Merge Approach

Sort both R and S on all attributes. Merge-scan:

**UNION R ∪ S:**
- Include all tuples from R and S; when both have same tuple, output once (eliminate duplicate).

**INTERSECTION R ∩ S:**
- Output a tuple only when it appears in BOTH R and S.

**DIFFERENCE R − S:**
- Output a tuple from R only if it does NOT appear in S.

### Cartesian Product R × S

```
Cost = b_R + ⌈b_R / (n_B - 1)⌉ × b_S + b_result
b_result = r_R × r_S / b_{fr}
```

> [!warning] Avoid Cartesian Products
> Cost is proportional to `r_R × r_S` — extremely expensive. The optimizer converts `× + σ` into `⋈` wherever possible.

---

## 18.9 Aggregate Operations

### Without GROUP BY

- `COUNT(*)`, `SUM`, `AVG`, `MAX`, `MIN` on entire relation → single table scan, accumulate running value.
- **MAX/MIN optimization:** If a B+-tree index exists on the target attribute:
  - `MAX`: traverse to rightmost leaf, take last entry (1 path traversal, no data scan)
  - `MIN`: traverse to leftmost leaf, take first entry

### With GROUP BY

1. **Sort approach:** Sort on grouping attributes → scan and aggregate within each group.
2. **Hash approach:** Hash on grouping attributes → compute aggregate per bucket.

```
Cost ≈ sort/partition cost + b_R
```

---

## 18.10 Outer Join

**Types:**
- **LEFT OUTER JOIN R ⋊ S:** All tuples from R, matched with S; unmatched R tuples padded with NULL for S attributes.
- **RIGHT OUTER JOIN:** All tuples from S; unmatched padded.
- **FULL OUTER JOIN:** All tuples from both; unmatched from either padded.

### Implementation

**Modify Nested-Loop (J1 → outer join):**
- Track unmatched R tuples with a flag.
- After inner loop finishes for a given R tuple, if no match found, output R tuple with NULLs.

**Modify Sort-Merge (J3 → outer join):**
- After merge step, any unmatched R (or S) tuples still in hand are output with NULLs.

---

## 18.11 Pipelining (Stream-Based Processing)

Rather than materializing intermediate results to disk, pass the output of one operator directly as input to the next.

```
Materialized:   Op1 → write temp file → Op2 → write temp file → Op3
Pipelined:      Op1 ─────────────────→ Op2 ─────────────────→ Op3
                     (tuple-at-a-time or block-at-a-time)
```

> [!note] Pipelining Benefits
> 

**Limitation:** Not all operators are pipeline-friendly. Sort and hash-join require full input before producing output (blocking operators).

---

## 18.12 Parallel Query Processing

### Shared-Memory Architecture
All processors share one memory and one disk set. Easy to program but limited scalability (memory bus bottleneck).

### Shared-Disk Architecture
Each processor has private memory; all share disk. Scales better; requires distributed locking.

### Shared-Nothing Architecture
Each node has private memory AND private disk. Data partitioned across nodes. Best scalability; requires data redistribution for joins.

### Performance Metrics

```
Linear Speedup:   T(1) / T(n) = n     (n processors → n× faster for same data)
Linear Scale-up:  T(1,m) / T(n,nm) = 1 (n× more processors for n× more data)
```

### Three Levels of Parallelism

| Level | Description |
|-------|-------------|
| **Operator-level** | Same operation on partitioned data (e.g., parallel scan) |
| **Intraquery** | Different operations of one query run simultaneously (pipelining across processors) |
| **Interquery** | Different queries run concurrently on different processors |

**Data Partitioning Strategies (for operator-level):**
- Round-robin: distribute tuples evenly, balance load
- Range partitioning: tuples go to node based on attribute value range (good for range queries)
- Hash partitioning: hash attribute to determine destination node

---

## 18.13 Heuristic Query Optimization

### Query Representation Forms

**Query Tree:** Internal representation of RA expression as a tree.
- Leaves = relations
- Internal nodes = operations
- Execution: leaves first, operations applied bottom-up

**Query Graph:** Alternative representation for optimizer.
- Relation nodes and condition nodes
- Edges between relations represent join conditions

### Canonical (Initial) Form

Direct translation from SQL produces an inefficient **canonical form:**
```
π_{attrs}(σ_{all-conditions}(R₁ × R₂ × ... × Rₙ))
```
All relations are Cartesian-producted, then one large σ filters.

This is the starting point; heuristics then optimize it.

---

### Heuristic Transformation Rules

The optimizer applies equivalence-preserving RA transformations:

**Rule 1 — Cascade of σ (split conjunctive σ):**
```
σ_{C1 AND C2}(R) ≡ σ_{C1}(σ_{C2}(R))
```

**Rule 2 — Commutativity of σ:**
```
σ_{C1}(σ_{C2}(R)) ≡ σ_{C2}(σ_{C1}(R))
```

**Rule 3 — Cascade of π (drop intermediate projections):**
```
π_{L1}(π_{L2}(...(R))) ≡ π_{L1}(R)    if L1 ⊆ L2 ⊆ ...
```

**Rule 4 — Commutativity of σ and π:**
```
π_{L}(σ_{C}(R)) ≡ σ_{C}(π_{L}(R))    if C only involves attrs in L
```

**Rule 5 — Commutativity of ⋈ and ×:**
```
R ⋈ S ≡ S ⋈ R
```

**Rule 6 — Associativity of ⋈ and ×:**
```
(R ⋈ S) ⋈ T ≡ R ⋈ (S ⋈ T)
```

**Rule 7 — Pushing σ through ⋈:**
```
σ_{C}(R ⋈ S) ≡ σ_{C1}(R) ⋈ σ_{C2}(S)
  where C = C1 AND C2, C1 only refs R, C2 only refs S
```

**Rule 8 — Pushing π through ⋈:**
Project down to only attributes needed by the join condition and downstream operations.

---

### Heuristic Optimization Algorithm (Main Steps)

```
1. Convert SQL → canonical RA (all Cartesian products + single σ)

2. Split σ into individual conditions (Rule 1)

3. Push each σ down as far as possible in the tree (Rule 7 + others)
   → Apply σ before joins (reduces tuple count)

4. Convert (× + σ_{join condition}) pairs → ⋈ nodes

5. Push π down as far as possible (discard unneeded columns early)
   → Only project attributes needed downstream

6. Identify subtrees that can pipeline vs. must materialize

7. Order remaining joins based on estimated result sizes
   (prefer smaller intermediate results early)
```

> [!note] Core Heuristic
> 

### Example Transformation

Initial canonical tree (example):
```
π_{Lname, Fname, Address}(
  σ_{Dname='Research' AND Dnumber=Dno AND Essn=Ssn AND Sex='F'}(
    EMPLOYEE × DEPARTMENT × DEPENDENT
  )
)
```

After heuristic optimization:
```
π_{Lname, Fname, Address}(
  (σ_{Sex='F'}(π_{Ssn,Fname,Lname,Address,Sex}(EMPLOYEE)))
    ⋈_{Ssn=Essn}
    (π_{Essn}(DEPENDENT))
    ⋈_{Dno=Dnumber}
    (π_{Dnumber}(σ_{Dname='Research'}(DEPARTMENT)))
)
```

The σ on DEPARTMENT fires first (only 'Research' dept), then joins proceed with minimal intermediate sizes.

---

## 18.14 Cost-Based Optimization

Beyond heuristics, the optimizer uses **catalog statistics** to estimate intermediate result sizes and pick the cheapest join order.

**Selectivity Factor for common conditions:**

| Condition | Selectivity |
|-----------|-------------|
| A = c | 1 / V(A,R) |
| A > c | (max(A) − c) / (max(A) − min(A)) |
| A < c | (c − min(A)) / (max(A) − min(A)) |
| A BETWEEN c1 AND c2 | (c2 − c1) / (max(A) − min(A)) |
| A IN {v₁, v₂, ...} | \|set\| / V(A,R) |
| R.A = S.B (join) | 1 / max(V(A,R), V(B,S)) |

**Estimated result size:**
```
r_result ≈ r_R × r_S × ∏(sl_i)    for conjunctive conditions
```

The optimizer uses dynamic programming or greedy algorithms to find the lowest estimated cost join order.

---

## 18.15 Summary: Algorithm Comparison

| Operation | Best Algorithm | Cost (approx.) |
|-----------|---------------|----------------|
| SELECT (key) | Primary index | O(log b) |
| SELECT (non-key, small sel.) | Clustering index | O(log b + s) |
| SELECT (no index) | Linear scan | O(b) |
| JOIN (small) | Nested-loop | O(b_R + b_S) |
| JOIN (index avail.) | Index nested-loop | O(b_R + r_R × cost_idx) |
| JOIN (sorted) | Sort-merge | O(b_R + b_S) |
| JOIN (large, unsorted) | Hash join | O(3(b_R + b_S)) |
| PROJECT (with key) | Scan + drop cols | O(b) |
| PROJECT (no key) | Sort/hash dedup | O(b log b) |
| AGGREGATE (no GROUP BY) | Scan (index opt.) | O(b) or O(log b) |
| AGGREGATE (GROUP BY) | Sort/hash | O(b log b) |

---

## Related Chapters

| Chapter | Topic | Link |
|---------|-------|------|
| Ch16 | Disk Storage & File Structures | [[Ch16 - Disk Storage, Basic File Structures, and Hashing]] |
| Ch17 | Indexing (B+-trees, hashing) | [[Ch17 - Indexing]] |
| Ch20 | Transaction Processing | [[Ch20 - Introduction to Transaction Processing\|Ch20 - Transaction Processing]] |