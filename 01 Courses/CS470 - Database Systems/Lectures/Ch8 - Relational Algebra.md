---
tags: [CS470, relational-algebra, relational-calculus, database]
chapter: 8
type: lecture
course: CS470
---

# Ch8 - Relational Algebra and Relational Calculus

## 8.1 Overview

> [!note] Class Notes
> 

Two families of formal query languages:
- **Relational Algebra** — procedural; set of operations on relations; each operation returns a relation (closed)
- **Relational Calculus** — declarative (nonprocedural); specify WHAT to retrieve, not HOW

> [!tip] Key Concept
> RA is **closed**: every operation takes one or more relations as input and produces a relation as output. This means you can nest/compose operations freely.

Operations fall into two groups:
- **Set operations** (inherited from set theory): UNION, INTERSECTION, DIFFERENCE, CARTESIAN PRODUCT
- **Relational operations** (specific to RA): SELECT, PROJECT, JOIN, DIVISION

---

## 8.2 Unary Operations

### SELECT (σ — sigma)

> [!note] Class Notes
> 

**Notation:** `σ_<predicate>(R)`

**Properties:**
- Result has the same attributes (schema) as R
- Result has ≤ |R| tuples
- Commutative: `σ_p1(σ_p2(R)) = σ_p2(σ_p1(R))`
- Cascadable: `σ_p1(σ_p2(R)) = σ_(p1 AND p2)(R)`

**Predicate operators:** `=`, `<`, `≤`, `>`, `≥`, `≠`, AND, OR, NOT

```
-- Select employees in dept 4
σ_Dno=4(EMPLOYEE)

-- Select employees in dept 5 with salary > 30000
σ_(Dno=5 AND Salary>30000)(EMPLOYEE)
```

---

### PROJECT (Π — pi)

> [!note] Class Notes
> 

**Notation:** `Π_<attribute list>(R)`

**Properties:**
- Result has only the listed attributes
- **Eliminates duplicate tuples** (result is a set)
- Number of tuples in result ≤ |R| (due to duplicate removal)
- NOT commutative in general (attribute lists differ)

```
-- Project only last name and salary
Π_Lname,Salary(EMPLOYEE)

-- Project SSN and department from all employees
Π_Ssn,Dno(EMPLOYEE)
```

> [!tip] Composition
> SELECT and PROJECT are frequently combined:
> `Π_Fname,Lname(σ_Dno=5(EMPLOYEE))` — names of dept 5 employees

---

### RENAME (ρ — rho)

> [!note] Class Notes
> 

**Three forms:**
```
ρ_S(A1,A2,...,An)(R)   -- rename relation to S, attributes to A1..An
ρ_S(R)                  -- rename relation only
ρ_(A1,A2,...,An)(R)    -- rename attributes only
```

```
-- Rename EMPLOYEE to E with same attributes
ρ_E(EMPLOYEE)

-- Self-join example using rename
SUPERVISOR ← ρ_S(Ssn,Fname,Lname)(EMPLOYEE)
```

---

### Assignment (←)

> [!note] Class Notes
> 

```
RESEARCH_EMPS ← σ_Dname='Research'(DEPARTMENT) ⋈_Dnumber=Dno EMPLOYEE
RESULT ← Π_Fname,Lname,Address(RESEARCH_EMPS)
```

---

## 8.3 Set Operations

> [!note] Class Notes
> 

### UNION (∪)

Returns all tuples in R or S (or both). Eliminates duplicates.

**Properties:**
- Commutative: R ∪ S = S ∪ R
- Associative: (R ∪ S) ∪ T = R ∪ (S ∪ T)
- Degree of result = degree of R (= degree of S)

```
-- All employees who work in dept 5 OR earn > 50000
σ_Dno=5(EMPLOYEE) ∪ σ_Salary>50000(EMPLOYEE)
```

---

### INTERSECTION (∩)

Returns only tuples in **both** R and S.

**Properties:**
- Commutative: R ∩ S = S ∩ R
- Associative: (R ∩ S) ∩ T = R ∩ (S ∩ T)
- Can be expressed as: R ∩ S = R − (R − S)

```
-- Employees who work in dept 5 AND earn > 30000
σ_Dno=5(EMPLOYEE) ∩ σ_Salary>30000(EMPLOYEE)
```

---

### DIFFERENCE (−)

Returns tuples in R but **not** in S.

**Properties:**
- **NOT commutative**: R − S ≠ S − R
- NOT associative in general
- Cardinality: |R| − |R ∩ S| ≤ |R − S| ≤ |R|

```
-- Employees who are NOT managers
Π_Ssn(EMPLOYEE) − Π_Mgr_ssn(DEPARTMENT)
```

---

## 8.4 Binary Relational Operations

### CARTESIAN PRODUCT (×)

> [!note] Class Notes
> 

**Properties:**
- Result degree = degree(R) + degree(S)
- Result cardinality = |R| × |S|
- Operands need NOT be union-compatible
- Commutative, associative

```
-- All combinations (usually meaningless alone)
EMPLOYEE × DEPARTMENT
```

---

### JOIN (⋈)

> [!note] Class Notes
> 

**Three types of JOIN:**

#### Theta Join (θ-join)
General condition join. The condition can use any comparison operator.
`R ⋈_<theta condition> S`

Result degree = degree(R) + degree(S)
Result cardinality ≤ |R| × |S|

```
-- Employee with their department (theta join)
EMPLOYEE ⋈_Dno=Dnumber DEPARTMENT
```

#### Equijoin
Special case of theta join where all conditions use `=`. Keeps **both** copies of join attributes.

```
-- Equijoin (notice duplicate column Dno/Dnumber appears)
EMPLOYEE ⋈_Dno=Dnumber DEPARTMENT
```

#### Natural Join (∗)
Equijoin on **all same-named attributes**, then removes the duplicate join columns. Result has degree(R) + degree(S) − (number of join attributes).

```
-- Natural join (implicit equijoin on common attribute names)
DEPT_LOCS ← DEPARTMENT * DEPT_LOCATIONS
```

> [!tip] Exam Tip
> Natural Join automatically finds common attribute names and joins on all of them — convenient but dangerous if tables share attribute names that shouldn't be joined on.

---

### DIVISION (÷)

> [!note] Class Notes
> 

**Notation:** `R(Z) ÷ S(X)` where X ⊆ Z, and Y = Z − X

Result T(Y) contains tuple t if t appears in R paired with **every** tuple in S.

**Implementation:**
```
T1 ← Π_Y(R)                 -- all candidate tuples
T3 ← S × T1                  -- all pairs that should exist
T4 ← T3 − R                  -- pairs in T3 not in R (violations)
T2 ← Π_Y(T4)                 -- candidates that had violations
Result ← T1 − T2             -- candidates with no violations
```

**Example — find employees who work on all projects in dept 5:**
```
DEPT5_PROJS(Pno) ← Π_Pnumber(σ_Dnum=5(PROJECT))
EMP_PROJ ← ρ_ssn,Pno(Π_Essn,Pno(WORKS_ON))
RESULT_EMP_SSNS ← EMP_PROJ ÷ DEPT5_PROJS
RESULT ← Π_Lname,Fname(RESULT_EMP_SSNS * EMPLOYEE)
```

---

## 8.5 Additional Relational Operations

### Generalized Projection

> [!note] Class Notes
> 

**Notation:** `Π_<F1,F2,...,Fn>(R)` where Fᵢ can be arithmetic expressions over attributes.

```
-- Show name and annual salary (monthly × 12)
Π_(Lname+","+Fname), Salary, Ssn(EMPLOYEE)

-- Give 10% raise in the output
Π_Fname,Lname,(Salary*1.1)(EMPLOYEE)
```

---

### Aggregate Functions (ℑ)

> [!note] Class Notes
> 

**Notation:** `<grouping attrs> ℑ <function list>(R)`

| Function | Description |
|---------|-------------|
| `SUM(attr)` | Sum of all values |
| `AVERAGE(attr)` | Mean value |
| `MAXIMUM(attr)` | Max value |
| `MINIMUM(attr)` | Min value |
| `COUNT(attr)` | Count of values |

```
-- Count and average salary per department
Dno ℑ COUNT(Ssn), AVERAGE(Salary)(EMPLOYEE)

-- Departments with count > 4 employees:
EMP_COUNT(Dno,Count) ← Dno ℑ COUNT(Ssn)(EMPLOYEE)
EMP_COUNT2 ← σ_Count>4(EMP_COUNT)
RESULT ← DEPARTMENT ⋈_Dnumber=Dno EMP_COUNT2
RESULT ← Π_DName,Dnumber(RESULT)
```

---

### Recursive Closure

> [!note] Class Notes
> 

**Limited recursion with fixed depth:**
```
-- Find supervisor (1 level up)
SUP1 ← Π_Super_ssn(σ_Ssn='12345'(EMPLOYEE))

-- Find supervisor's supervisor (2 levels)
SUP2 ← Π_Super_ssn(SUP1 ⋈_Ssn=Super_ssn EMPLOYEE)
```

---

## 8.6 Outer Joins

> [!note] Class Notes
> 

| Type | Returns | NULL padding |
|------|---------|--------------|
| **LEFT OUTER JOIN** (⟕) | All tuples from left + matches from right | Right attributes NULL if no match |
| **RIGHT OUTER JOIN** (⟖) | All tuples from right + matches from left | Left attributes NULL if no match |
| **FULL OUTER JOIN** (⟗) | All tuples from both sides | NULLs on whichever side has no match |

```
-- All employees, even those not assigned to a department
EMPLOYEE ⟕_Dno=Dnumber DEPARTMENT

-- All departments, even those with no employees
EMPLOYEE ⟖_Dno=Dnumber DEPARTMENT
```

> [!tip] When to Use Outer Joins
> Use LEFT OUTER JOIN when you want all rows from the left table regardless of matches — e.g., all employees including those without a department, all projects including those with no workers.

---

## 8.7 Query Trees

> [!note] Class Notes
> 

**Structure:**
- **Leaf nodes** = input relations (base tables)
- **Internal nodes** = relational algebra operations
- **Root** = final result
- **Evaluation order**: bottom-up (leaves first, root last)

**Example — Research dept employee names and addresses:**

Expression: `Π_Fname,Lname,Address(σ_Dname='Research'(DEPARTMENT ⋈_Dnumber=Dno EMPLOYEE))`

```
           Π Fname,Lname,Address
                   |
           σ Dname='Research'
                   |
           ⋈ Dnumber=Dno
          /              \
    DEPARTMENT          EMPLOYEE
```

> [!tip] Query Optimization
> Query optimizers rewrite the tree to push SELECT operations (σ) as low as possible (close to leaves) to reduce intermediate result sizes. This is called "predicate pushdown."

---

## 8.8 Operator Precedence

> [!note] Class Notes
> 

| Priority | Operator |
|---------|---------|
| 1 (highest) | PROJECT (Π) |
| 2 | SELECT (σ) |
| 3 | CARTESIAN PRODUCT (×) |
| 4 | JOIN (⋈), DIVISION (÷) |
| 5 | DIFFERENCE (−) |
| 6 | UNION (∪) |
| 7 (lowest) | INTERSECTION (∩) |

> [!question] Questions to Revisit
> 

---

## 8.9 Complete RA Operations Summary

| Operation | Symbol | Type | Input | Output | Notes |
|-----------|--------|------|-------|--------|-------|
| SELECT | σ | Unary | R | Subset of rows | Filter by predicate |
| PROJECT | Π | Unary | R | Subset of columns | Removes duplicates |
| RENAME | ρ | Unary | R | Renamed relation | Structural only |
| UNION | ∪ | Binary | R, S | All tuples from both | Union-compatible required |
| INTERSECTION | ∩ | Binary | R, S | Common tuples | Union-compatible required |
| DIFFERENCE | − | Binary | R, S | Tuples in R not S | Not commutative |
| CARTESIAN PRODUCT | × | Binary | R, S | All combinations | Rarely meaningful alone |
| JOIN | ⋈ | Binary | R, S | Matching pairs | = CROSS PRODUCT + SELECT |
| NATURAL JOIN | * | Binary | R, S | Join on common attrs | Removes duplicate col |
| DIVISION | ÷ | Binary | R, S | X's paired with all S | "For all" queries |

---

## 8.10 Class Exercise Examples

### Exercise 1 — Research dept employees
```
RESEARCH_DEPT ← σ_Dname='Research'(DEPARTMENT)
RESEARCH_EMPS ← RESEARCH_DEPT ⋈_Dnumber=Dno EMPLOYEE
RESULT ← Π_Fname,Lname,Address(RESEARCH_EMPS)
```

### Exercise 2 — Projects in Stafford with manager info
```
STAFFORD_PROJS ← σ_Plocation='Stafford'(PROJECT)
CONTR_DEPTS ← STAFFORD_PROJS ⋈_Dnum=Dnumber DEPARTMENT
PROJ_DEPT_MGRS ← CONTR_DEPTS ⋈_Mgr_ssn=Ssn EMPLOYEE
RESULT ← Π_Pnumber,Dnum,Lname,Address,Bdate(PROJ_DEPT_MGRS)
```

### Exercise 3 — Employees who do NOT manage a department
```
ALL_EMP_SSN ← Π_Ssn(EMPLOYEE)
SUPER_SSN ← ρ_Ssn(Π_Mgr_ssn(DEPARTMENT))
NON_MGRSSN ← ALL_EMP_SSN − SUPER_SSN
RESULT ← Π_Lname,Fname,Ssn(EMPLOYEE ⋈_Ssn=Ssn NON_MGRSSN)
```

*Alternative using outer join:*
```
ALL_EMP_SSN ← EMPLOYEE ⟕_Ssn=Mgr_ssn DEPARTMENT
NULL_MGRSSN ← σ_Dnumber is Null(ALL_EMP_SSN)
RESULT ← Π_Lname,Fname,Ssn(NULL_MGRSSN)
```

### Exercise 4 — Employees who work on all dept 5 projects (DIVISION)
```
DEPT5_PROJS(Pno) ← Π_Pnumber(σ_Dnum=5(PROJECT))
EMP_PROJ ← ρ_ssn,Pno(Π_Essn,Pno(WORKS_ON))
RESULT_EMP_SSNS ← EMP_PROJ ÷ DEPT5_PROJS
RESULT ← Π_Lname,Fname(RESULT_EMP_SSNS * EMPLOYEE)
```

### Exercise 5 — Departments with more than 4 employees
```
EMP_COUNT(Dno,Count) ← Dno ℑ COUNT(Ssn)(EMPLOYEE)
EMP_COUNT2 ← σ_Count>4(EMP_COUNT)
RESULT ← DEPARTMENT ⋈_Dnumber=Dno EMP_COUNT2
RESULT ← Π_DName,Dnumber(RESULT)
```

---

## 8.11 Tuple Relational Calculus (TRC)

> [!note] Class Notes
> 

### General Form

```
{t₁.Aⱼ, t₂.Aₖ, ..., tₙ.Aₘ | COND(t₁, t₂, ..., tₙ, tₙ₊₁, ..., tₙ₊ₘ)}
```

- **t** = tuple variable (ranges over a particular relation)
- **Aⱼ** = attribute of t
- **COND** = Boolean condition (formula)
- Read as: "the set of tuples such that COND is true"

**Simple form:** `{t | COND(t)}`

### Atoms (Building Blocks)

A formula is built from atoms:
1. **R(tᵢ)** — tᵢ is a tuple in relation R
2. **tᵢ.A op tⱼ.B** — comparison between attributes (op ∈ {=, <, ≤, >, ≥, ≠})
3. **tᵢ.A op c** — comparison with a constant

### Quantifiers

| Quantifier | Symbol | Meaning |
|-----------|--------|---------|
| Existential | ∃(t)(...) | "There exists a tuple t such that..." |
| Universal | ∀(t)(...) | "For all tuples t, it is true that..." |

### TRC Query Examples

**Query 1 — Employees with salary > 50,000:**
```
{t | EMPLOYEE(t) AND t.Salary > 50000}

-- Or to return only name:
{t.Fname, t.Lname | EMPLOYEE(t) AND t.Salary > 50000}
```

**Query 2 — Birthdate and address of John Smith:**
```
{t.Bdate, t.Address | EMPLOYEE(t)
  AND t.Fname = 'John' AND t.Lname = 'Smith'}
```

**Query 3 — Employees in Research dept (using ∃):**
```
{t.Fname, t.Lname, t.Address | EMPLOYEE(t) AND
  (∃d)(DEPARTMENT(d) AND d.Dname = 'Research'
       AND d.Dnumber = t.Dno)}
```

**Query 4 — Projects in Stafford with manager info (multiple ∃):**
```
{p.Pnumber, p.Dnum, m.Lname, m.Bdate, m.Address |
  PROJECT(p) AND EMPLOYEE(m) AND p.Plocation = 'Stafford'
  AND (∃d)(DEPARTMENT(d) AND p.Dnum = d.Dnumber
           AND d.Mgr_SSN = m.Ssn)}
```

**Query 5 — Employee and their manager names:**
```
{e.Fname, e.Lname, s.Fname, s.Lname |
  EMPLOYEE(e) AND EMPLOYEE(s) AND e.Super_ssn = s.Ssn}
```

> [!tip] TRC vs SQL
> SQL's SELECT-FROM-WHERE structure is closely modeled on TRC. The FROM clause declares tuple variables, the WHERE clause is the COND, and the SELECT clause specifies the requested attributes.

---

## 8.12 Domain Relational Calculus (DRC)

> [!note] Class Notes
> 

### General Form

Variables range over domains (individual attribute values):
```
{x₁, x₂, ..., xₙ | COND(x₁, x₂, ..., xₙ, xₙ₊₁, ..., xₙ₊ₘ)}
```

### QBE (Query By Example)

QBE is a graphical query language based on DRC. Users fill in example values in table skeletons:
- **P.** prefix = "Print this value" (= project/retrieve)
- **_variable** prefix = domain variable (example element)

**Q1 — Research dept employees (DRC):**
```
{q, s, v | (∃z)(∃l)(∃m)(EMPLOYEE(qrstuvwxyz) AND
  DEPARTMENT(lmno) AND l='Research' AND m=z)}
```

**Q2 — Stafford projects with manager info (DRC):**
```
{i, k, s, u, v | (∃j)(∃m)(∃n)(∃t)(PROJECT(hijk) AND
  EMPLOYEE(qrstuvwxyz) AND DEPARTMENT(lmno) AND k=m AND
  n=t AND j='Stafford')}
```

---

## Chapter Summary

| Topic | Key Concepts |
|-------|-------------|
| Relational Algebra | Procedural; closed (relation → relation) |
| SELECT σ | Filter rows; σ_predicate(R); cascadable; commutative |
| PROJECT Π | Select columns; Π_attr(R); removes duplicates |
| RENAME ρ | Rename relation/attrs; ρ_S(R); needed for self-joins |
| UNION ∪ | All from R or S; union-compatible; removes dups |
| INTERSECTION ∩ | Common to both; union-compatible |
| DIFFERENCE − | In R but not S; NOT commutative |
| CARTESIAN PRODUCT × | All pairs; rarely meaningful alone |
| JOIN ⋈ | Cross product + filter; theta/equi/natural |
| DIVISION ÷ | "For every"; T1-Π_Y(T3-R) implementation |
| Generalized Projection | Arithmetic in Π list |
| Aggregate ℑ | SUM/AVG/MAX/MIN/COUNT with optional grouping |
| Outer Joins | LEFT ⟕ / RIGHT ⟖ / FULL ⟗; preserves unmatched |
| Query Trees | Tree representation; leaves=tables; bottom-up eval |
| TRC | Declarative; {t \| COND(t)}; ∃ and ∀ quantifiers |
| DRC | Domain variables; basis of QBE |

**Related Chapters:** [[Ch6 - SQL]] | [[Ch7 - More SQL]] | [[Ch9 - Relational DB Design]]