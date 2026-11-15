---
tags: [CS470, query-processing, query-optimization, MOC]
chapter: 18
type: moc
course: CS470
---

# Ch18 - Algorithms for Query Processing and Optimization — Map of Contents

## Core Concepts
- [[Ch18 - Algorithms for Query Processing and Optimization#18.2 Query Processing Pipeline|Query Processing Pipeline]]
- [[Ch18 - Algorithms for Query Processing and Optimization#18.3 Measures of Query Cost|Cost Metrics & Catalog Statistics]]
- [[Ch18 - Algorithms for Query Processing and Optimization#18.4 External Sorting|External Sort-Merge]]
- [[Ch18 - Algorithms for Query Processing and Optimization#18.5 Algorithms for SELECT|SELECT Algorithms S1–S9]]
- [[Ch18 - Algorithms for Query Processing and Optimization#18.6 Algorithms for JOIN|JOIN Algorithms J1–J4]]
- [[Ch18 - Algorithms for Query Processing and Optimization#18.7 Algorithms for PROJECT|PROJECT]]
- [[Ch18 - Algorithms for Query Processing and Optimization#18.8 Algorithms for SET Operations|SET Operations]]
- [[Ch18 - Algorithms for Query Processing and Optimization#18.9 Aggregate Operations|Aggregates & GROUP BY]]
- [[Ch18 - Algorithms for Query Processing and Optimization#18.10 Outer Join|Outer Joins]]
- [[Ch18 - Algorithms for Query Processing and Optimization#18.11 Pipelining|Pipelining]]
- [[Ch18 - Algorithms for Query Processing and Optimization#18.12 Parallel Query Processing|Parallel Query Processing]]
- [[Ch18 - Algorithms for Query Processing and Optimization#18.13 Heuristic Query Optimization|Heuristic Optimization]]

---

## Query Processing Pipeline

```
SQL → [Scanner/Parser/Validator] → Intermediate Form (RA)
    → [Query Optimizer] → Execution Plan
    → [Code Generator] → [Runtime Processor] → Result
```

---

## External Sort-Merge Formulas

```
n_R = ⌈b / n_B⌉           initial runs
d_M = min(n_B - 1, n_R)   merge degree
n_P = ⌈log_{dM}(n_R)⌉    merge passes
Cost = 2b + 2b × n_P      (read+write each pass)

Minimum memory: n_B ≥ 3 buffer pages
```

---

## SELECT Algorithm Reference

| Method | Condition | Index Needed | Cost |
|--------|-----------|-------------|------|
| **S1** Linear | Any | None | b |
| **S2** Binary | Equality/range, ordered file | None | ⌈log₂ b⌉ + pages |
| **S3** Primary index, key | Key equality | Primary/hash | x_B + 1 |
| **S4** Primary index, range | Key range | Primary | x_B + pages |
| **S5** Clustering, non-key | Non-key equality | Clustering | x_B + ⌈s_A/bfr⌉ |
| **S6** Secondary B+ | Any equality | Secondary | x_B + s_A (worst) |
| **S7a** Bitmap | Equality | Bitmap | — |
| **S8** Conjunctive, 1 index | AND conditions | 1 index | index cost + filter |
| **S9** Conjunctive, pointer ∩ | AND conditions | Multiple indices | intersect pointers |

> Disjunctive (OR): if any condition lacks a path → linear search S1; if all have paths → UNION results.

---

## JOIN Algorithm Reference

| Algorithm | Cost Formula | Best When |
|-----------|-------------|-----------|
| **J1** Nested-Loop | `b_R + ⌈b_R/(n_B-2)⌉ × b_S` | Small tables; both fit in memory |
| **J2** Index NL | `b_R + r_R × index_cost` | Index on join attr; high selectivity |
| **J3** Sort-Merge | `b_R + b_S` (if sorted) | Large already-sorted files |
| **J4** Hash-Join | `3(b_R + b_S) + b_RES` | Large unsorted equijoins |

**J1 tip:** Put smaller relation as outer loop.

**J3 cost if unsorted:**
```
Sort R: 2b_R(1 + ⌈log_{dM}(n_R)⌉)   +   same for S   +   b_R + b_S
```

---

## Catalog Statistics

| Statistic | Meaning |
|-----------|---------|
| `r_R` | Number of tuples in R |
| `b_R` | Number of blocks for R |
| `V(A,R)` | Distinct values of A in R (NDV) |
| `min(A,R)`, `max(A,R)` | Attribute range |
| `x_B` | B+-tree height |
| `s_A = r_R / V(A,R)` | Selection cardinality |
| `sl = s_A / r_R` | Selectivity ∈ [0,1] |

---

## Selectivity Factors

| Condition | Formula |
|-----------|---------|
| A = c | 1 / V(A,R) |
| A > c | (max − c) / (max − min) |
| A < c | (c − min) / (max − min) |
| A BETWEEN c1 AND c2 | (c2 − c1) / (max − min) |
| R.A = S.B (join) | 1 / max(V(A,R), V(B,S)) |

---

## Heuristic Optimization Steps

```
1. Parse SQL → canonical form: π(σ_all(R1 × R2 × ... × Rn))
2. Split σ into individual conditions
3. Push each σ down the tree as far as possible (before joins)
4. Convert (× + σ_join) pairs → ⋈ nodes
5. Push π down (drop columns early)
6. Identify pipelined vs. materialized subtrees
7. Order joins by estimated intermediate result size
```

**Key rule:** Apply σ and Π BEFORE joins.

---

## Key RA Equivalence Rules

| Rule | Equivalence |
|------|-------------|
| Cascade σ | `σ_{C1 AND C2}(R) ≡ σ_{C1}(σ_{C2}(R))` |
| Commute σ | `σ_{C1}(σ_{C2}(R)) ≡ σ_{C2}(σ_{C1}(R))` |
| Cascade π | `π_{L1}(π_{L2}(R)) ≡ π_{L1}(R)` if L1⊆L2 |
| σ through ⋈ | `σ_{C}(R⋈S) ≡ σ_{C1}(R) ⋈ σ_{C2}(S)` |
| Commutativity ⋈ | `R ⋈ S ≡ S ⋈ R` |
| Associativity ⋈ | `(R⋈S)⋈T ≡ R⋈(S⋈T)` |

---

## Parallel Query Processing

| Architecture | Memory | Disk | Bottleneck |
|-------------|--------|------|-----------|
| Shared-Memory | Shared | Shared | Memory bus |
| Shared-Disk | Private | Shared | Locking |
| Shared-Nothing | Private | Private | Network |

**Metrics:** Linear speedup: `T(1)/T(n)=n`; Linear scale-up: `T(1,m)/T(n,nm)=1`

**Parallelism levels:** Operator-level → Intraquery → Interquery

---

## Pipelining vs. Materialization

| | Pipelining | Materialization |
|--|-----------|----------------|
| Intermediate results | Passed directly | Written to temp file |
| Disk I/O | Eliminated | Extra read+write |
| Memory | Shared across ops | One op at a time |
| Works with | Non-blocking ops | Any op (incl. sort) |

---

## Aggregate Optimization

| Operation | Without Index | With B+-tree Index |
|-----------|--------------|-------------------|
| MIN | Full scan | Leftmost leaf |
| MAX | Full scan | Rightmost leaf |
| COUNT/SUM/AVG | Full scan | Scan or index |
| GROUP BY | Sort + scan | Sort/hash on group attrs |

---

## Related Chapters

| Chapter | Topic | Link |
|---------|-------|------|
| Ch16 | Disk Storage & File Structures | [[Ch16 - Disk Storage, Basic File Structures, and Hashing]] |
| Ch17 | Indexing Structures | [[Ch17 - Indexing]] |
| Ch20 | Transaction Processing | [[Ch20 - Introduction to Transaction Processing\|Ch20 - Transaction Processing]] |
