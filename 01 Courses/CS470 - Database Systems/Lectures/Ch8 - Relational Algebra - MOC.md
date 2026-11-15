---
tags: [CS470, relational-algebra, MOC]
chapter: 8
type: moc
course: CS470
---

# Ch8 - Relational Algebra — Map of Contents

## Core Concepts
- [[Ch8 - Relational Algebra#8.2 Unary Operations|SELECT σ, PROJECT Π, RENAME ρ]]
- [[Ch8 - Relational Algebra#8.3 Set Operations|UNION, INTERSECTION, DIFFERENCE]]
- [[Ch8 - Relational Algebra#8.4 Binary Relational Operations|CARTESIAN PRODUCT, JOIN, DIVISION]]
- [[Ch8 - Relational Algebra#8.5 Additional Relational Operations|Generalized Projection, Aggregates ℑ]]
- [[Ch8 - Relational Algebra#8.6 Outer Joins|LEFT / RIGHT / FULL Outer Joins]]
- [[Ch8 - Relational Algebra#8.7 Query Trees|Query Trees]]
- [[Ch8 - Relational Algebra#8.11 Tuple Relational Calculus (TRC)|Tuple Relational Calculus]]
- [[Ch8 - Relational Algebra#8.12 Domain Relational Calculus (DRC)|Domain Relational Calculus / QBE]]

---

## Unary Operations Quick Reference

| Operation | Symbol | Notation | Effect |
|-----------|--------|----------|--------|
| SELECT | σ | `σ_predicate(R)` | Filter rows; same schema as R |
| PROJECT | Π | `Π_A1,A2(R)` | Select columns; removes duplicates |
| RENAME | ρ | `ρ_S(A1,...)(R)` | Rename relation and/or attributes |

**SELECT properties:**
- Commutative: `σ_p1(σ_p2(R)) = σ_p2(σ_p1(R))`
- Cascadable: `σ_p1(σ_p2(R)) = σ_(p1 AND p2)(R)`

---

## Set Operations Quick Reference

| Operation | Symbol | Requires | Commutative? | Result |
|-----------|--------|----------|--------------|--------|
| UNION | ∪ | Union-compatible | Yes | All tuples from both |
| INTERSECTION | ∩ | Union-compatible | Yes | Common tuples only |
| DIFFERENCE | − | Union-compatible | **No** | In R but not S |

**Union-compatible** = same degree + same attribute domains

---

## Binary Operations Quick Reference

| Operation | Symbol | Type | Result Size | Notes |
|-----------|--------|------|-------------|-------|
| CARTESIAN PRODUCT | × | Any relations | |R|×|S| tuples | Rarely useful alone |
| THETA JOIN | ⋈_θ | Any condition | ≤ |R|×|S| | General join |
| EQUIJOIN | ⋈ | = conditions | ≤ |R|×|S| | Keeps duplicate join cols |
| NATURAL JOIN | * | Common attrs | ≤ |R|×|S| | Removes duplicate col |
| DIVISION | ÷ | R(Z) ÷ S(X), X⊆Z | ≤ |R| | "For all" queries |

---

## JOIN Types

```
-- Theta join (general condition)
EMPLOYEE ⋈_Dno=Dnumber DEPARTMENT

-- Natural join (implicit on common attribute names)
DEPARTMENT * DEPT_LOCATIONS

-- Outer joins
EMPLOYEE ⟕_Dno=Dnumber DEPARTMENT   -- LEFT: all employees
EMPLOYEE ⟖_Dno=Dnumber DEPARTMENT   -- RIGHT: all depts
```

---

## DIVISION Implementation

```
R(Z) ÷ S(X) where Y = Z − X:

T1 ← Π_Y(R)           -- all candidate Y tuples
T3 ← S × T1            -- all (y,x) pairs that should exist
T4 ← T3 − R            -- pairs that are MISSING from R
T2 ← Π_Y(T4)           -- Y values that have missing pairs
Result ← T1 − T2        -- Y values with no missing pairs
```

Use DIVISION when query says: "find all X that work with **every** Y..."

---

## Aggregate Function Notation

```
<grouping attrs> ℑ <function list>(R)

-- Count employees per dept
Dno ℑ COUNT(Ssn), AVERAGE(Salary)(EMPLOYEE)

-- Total salary across all
ℑ SUM(Salary)(EMPLOYEE)
```

| Function | Meaning |
|---------|---------|
| SUM(A) | Sum of attr A |
| AVERAGE(A) | Mean of attr A |
| MAXIMUM(A) | Max value of A |
| MINIMUM(A) | Min value of A |
| COUNT(A) | Count of A values |

---

## Operator Precedence (Highest → Lowest)

| Priority | Operator |
|---------|---------|
| 1 | PROJECT Π |
| 2 | SELECT σ |
| 3 | CARTESIAN PRODUCT × |
| 4 | JOIN ⋈, DIVISION ÷ |
| 5 | DIFFERENCE − |
| 6 | UNION ∪ |
| 7 | INTERSECTION ∩ |

---

## Query Tree Structure

```
          ROOT (final result)
               |
          Π (project)
               |
          σ (select)
               |
         ⋈ (join)
        /          \
   Table_A       Table_B
```

- Leaf nodes = base tables
- Internal nodes = RA operations  
- Evaluation: **bottom-up**
- Optimization: push σ as low as possible ("predicate pushdown")

---

## Tuple Relational Calculus (TRC)

**General form:** `{t₁.Aⱼ, ..., tₙ.Aₘ | COND(t₁, ..., tₙ, ...)}`

**Quantifiers:**
- `∃(t)(formula)` — "there exists a tuple t such that..."
- `∀(t)(formula)` — "for all tuples t, it holds that..."

**Atom types:**
- `R(tᵢ)` — tᵢ is in relation R
- `tᵢ.A op tⱼ.B` — compare two tuple attributes
- `tᵢ.A op c` — compare attribute with constant

**Example queries:**
```
-- Employees with salary > 50000
{t.Fname, t.Lname | EMPLOYEE(t) AND t.Salary > 50000}

-- Research dept employees (using existential quantifier)
{t.Fname, t.Lname | EMPLOYEE(t) AND
  (∃d)(DEPARTMENT(d) AND d.Dname='Research' AND d.Dnumber=t.Dno)}

-- Self-join: employee and supervisor
{e.Fname, e.Lname, s.Fname, s.Lname |
  EMPLOYEE(e) AND EMPLOYEE(s) AND e.Super_ssn = s.Ssn}
```

---

## RA vs SQL Mapping

| RA Operation | SQL Equivalent |
|-------------|----------------|
| σ_predicate(R) | WHERE predicate |
| Π_A,B(R) | SELECT A, B |
| R ∪ S | UNION |
| R ∩ S | INTERSECT |
| R − S | EXCEPT |
| R ⋈_cond S | JOIN ... ON cond |
| R * S | NATURAL JOIN |
| ℑ COUNT(A)(R) | COUNT(A) aggregate |
| Dno ℑ COUNT(A)(R) | GROUP BY Dno |

---

## Related Chapters

| Chapter | Topic | Link |
|---------|-------|------|
| Ch6 | Basic SQL | [[Ch6 - SQL]] |
| Ch7 | More SQL (subqueries, aggregation) | [[Ch7 - More SQL]] |
| Ch9 | Relational DB Design | [[Ch9 - Relational DB Design]] |
| Ch14 | Normalization | [[Ch14 - Normalization]] |
