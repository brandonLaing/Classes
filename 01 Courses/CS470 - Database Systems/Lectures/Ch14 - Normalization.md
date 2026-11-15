---
tags: [CS470, normalization, functional-dependencies, database]
chapter: 14
type: lecture
course: CS470
---

# Ch14 - Normalization

## 14.1 Overview

> [!note] Class Notes
> 

Topics covered:
- 4 Informal Design Guidelines
- Functional Dependencies (FD) — definition and properties
- Keys: superkey, key, candidate key, prime/nonprime attributes
- Normal Forms: 1NF, 2NF, 3NF, BCNF, 4NF, 5NF

> [!question] Questions to Revisit
> 

---

## 14.2 Informal Design Guidelines

> [!note] Class Notes
> 

### Guideline 1 — Clear Attribute Semantics

> Each attribute in a relation should represent facts about **one and only one entity or relationship type**. The "easy to explain" test: if you cannot describe what every attribute means in one sentence, the relation probably mixes multiple entities.

**Bad design (mixing EMPLOYEE and DEPARTMENT):**
```
EMP_DEPT(Ename, Ssn, Bdate, Address, Dname, Dmgr_ssn)
```
- Mixes employee facts (Bdate, Address) with department facts (Dname, Dmgr_ssn)
- What is the tuple's "meaning"? An employee-about-their-department? Ambiguous.

**Better design:**
```
EMPLOYEE(Ename, Ssn, Bdate, Address, Dno)
DEPARTMENT(Dname, Dnumber, Dmgr_ssn)
```

> [!tip] Rule of Thumb
> Design relations so that each relation's tuples can be given a clear, single-entity interpretation.

---

### Guideline 2 — No Update Anomalies

> Relations that mix multiple entities suffer from **update anomalies**:

**Three types:**

| Anomaly | Description | Example (EMP_DEPT) |
|---------|-------------|-------------------|
| **Insertion** | Cannot insert one without the other | Can't add a new department unless at least one employee exists |
| **Deletion** | Deleting one loses the other | Deleting the last employee in a dept also removes the dept info |
| **Modification** | Updating one requires touching many rows | Changing a dept name means updating EVERY employee in that dept |

> [!warning] Note
> If anomalies exist in a design, document them clearly. Base relations should not have update anomalies.

---

### Guideline 3 — Minimize NULL Values

> Attributes that are frequently NULL waste storage and complicate queries. If an attribute is NULL for many tuples, it belongs in a separate relation with only the tuples where it applies.

**Problems with NULLs:**
- Waste storage
- Difficult to join (NULL ≠ NULL)
- Ambiguous meaning: unknown value? Not applicable? Value exists but not recorded?
- COUNT(*) vs COUNT(attr) give different results

> [!tip] Fix
> Move attributes prone to being NULL into a separate relation.

---

### Guideline 4 — No Spurious Tuples

> Decompositions must allow **lossless** (nonadditive) joins. If joining decomposed relations produces extra tuples (spurious tuples) that weren't in the original, the design is broken.

**Example of a bad decomposition:**
```
EMP_PROJ1(Ename, Pname, Hours)   -- bad: join on non-key attrs
EMP_PROJ2(Ssn, Pname, Plocation)
```
Joining EMP_PROJ1 ⋈ EMP_PROJ2 on `Pname` can produce spurious tuples because `Pname` is not a PK or FK.

> [!warning] Critical Rule
> Always join on **primary key / foreign key** pairs. Never join on non-key attributes — this produces spurious tuples.

**Two desired properties of any decomposition:**
1. **Nonadditive (lossless) join** — CRITICAL; must never be sacrificed
2. **Dependency preservation** — Desirable; can sometimes be sacrificed for BCNF

---

## 14.3 Functional Dependencies

> [!note] Class Notes
> 

### Definition

> **X → Y** (X functionally determines Y): For any two tuples t₁ and t₂ in R, if `t₁[X] = t₂[X]`, then `t₁[Y] = t₂[Y]`.

In plain English: knowing the value of X uniquely determines the value of Y.

### Properties

- FDs are a **semantic** property — they come from the **meaning** of the data, not from any particular instance
- You can **disprove** an FD by finding two tuples with the same X but different Y
- You **cannot prove** an FD by looking at data alone (a coincidence in one instance isn't a constraint)
- FDs hold for **all valid instances** of the relation

### Examples from COMPANY Schema

```
Ssn → {Ename, Bdate, Address, Sex, Salary, Dno}
Pnumber → {Pname, Plocation}
{Ssn, Pnumber} → Hours
Zip_Code → Area_Code
```

> [!tip] Notation
> X → Y where X is the **determinant** and Y is the **dependent**. Can be read as "X determines Y" or "Y is functionally dependent on X."

### Trivial vs Non-Trivial FDs

| Type | Condition | Example |
|------|-----------|---------|
| **Trivial** | Y ⊆ X | {Ssn, Pno} → Ssn |
| **Non-trivial** | Y ⊄ X | Ssn → Ename |

We care about **non-trivial** FDs when normalizing.

---

## 14.4 Key Definitions

> [!note] Class Notes
> 

| Term | Definition |
|------|-----------|
| **Superkey** | A set of attributes that uniquely identifies every tuple; X → (all attributes of R) |
| **Key** | A minimal superkey — no proper subset is also a superkey |
| **Candidate key** | Any key of the relation; there may be more than one |
| **Primary key** | The candidate key chosen by the DBA for identification |
| **Secondary key** | Candidate keys not chosen as PK |
| **Prime attribute** | An attribute that is part of **any** candidate key |
| **Nonprime attribute** | An attribute that is not part of **any** candidate key |

> [!tip] Key vs Superkey
> Every key is a superkey, but not every superkey is a key. A key is the **minimal** superkey.

**Example — EMP_PROJ(Ssn, Pnumber, Hours, Ename, Pname, Plocation):**
- Candidate key: `{Ssn, Pnumber}`
- Prime attributes: `Ssn`, `Pnumber`
- Nonprime attributes: `Hours`, `Ename`, `Pname`, `Plocation`

---

## 14.5 Normal Forms Overview

> [!note] Class Notes
> 

```
1NF → 2NF → 3NF → BCNF → 4NF → 5NF
(weakest)                         (strongest)
```

Each higher NF is a **subset** of the lower NF (stricter constraints).

**Two desired properties of decomposition (non-negotiable #1):**
- **Nonadditive join (lossless join):** The natural join of the decomposed relations exactly reconstructs the original
- **Dependency preservation:** Every FD in the original can be checked in exactly one decomposed relation

> [!warning] Trade-off
> BCNF always guarantees the nonadditive join property but may **not** preserve all FDs. 3NF can always be achieved with both properties.

---

## 14.6 First Normal Form (1NF)

> [!note] Class Notes
> 

**Violations of 1NF:**
- Multivalued attributes: `{Phone1, Phone2, Phone3}` in one cell
- Nested relations (relation within a relation)
- Composite attributes stored as one value

**Three techniques to fix 1NF violations:**

### Technique 1 — Separate Relation
Move the multivalued attribute into a new relation with the PK of the original.
```
EMPLOYEE(Ssn, Ename, ...)
EMP_PHONE(Ssn, Phone)    -- new relation; PK = (Ssn, Phone)
```

### Technique 2 — Expand the Key (Repeat Rows)
Add the multivalued attribute to the PK; one row per value.
```
-- Before: EMP(Ssn=123, Phones={555-1234, 555-5678})
-- After:  EMP(Ssn=123, Phone=555-1234)
--         EMP(Ssn=123, Phone=555-5678)
-- PK becomes (Ssn, Phone)
```

### Technique 3 — Multiple Atomic Attributes
Replace the multivalued attribute with fixed individual attributes.
```
EMPLOYEE(Ssn, Phone1, Phone2, Phone3)
```
> [!warning] Problem with Technique 3
> Prone to NULLs and can't handle variable numbers of values. Rarely recommended.

> [!tip] Best Practice
> Technique 1 (separate relation) is preferred — cleanest, avoids NULLs, scales to any number of values.

---

## 14.7 Second Normal Form (2NF)

> [!note] Class Notes
> 

### Full vs Partial Functional Dependency

| Term | Definition |
|------|-----------|
| **Full FD** | X → Y where removing **any** attribute from X breaks the dependency |
| **Partial FD** | X → Y where **some** attribute of X can be removed and Y still depends on the remainder |

**Example:**
```
{Ssn, Pnumber} → Hours        -- FULL: both needed for Hours
{Ssn, Pnumber} → Ename        -- PARTIAL: Ssn alone → Ename (Pnumber not needed)
{Ssn, Pnumber} → Pname        -- PARTIAL: Pnumber alone → Pname (Ssn not needed)
```

### 2NF Definition

> A relation R is in **2NF** if every **nonprime** attribute A in R is **fully functionally dependent** on every candidate key of R (no partial dependencies on any candidate key).

> [!warning] Only Matters for Composite Keys
> Partial dependencies can only occur when a candidate key has **more than one attribute**. If every candidate key is a single attribute, the relation is automatically in 2NF.

### Normalization to 2NF — Example

**EMP_PROJ(Ssn, Pnumber, Hours, Ename, Pname, Plocation)** — violates 2NF

FDs:
- `{Ssn, Pnumber} → Hours` — full dependency
- `Ssn → Ename` — partial dependency (only Ssn needed)
- `Pnumber → {Pname, Plocation}` — partial dependency (only Pnumber needed)

**Decomposition into 2NF:**
```
EP1(Ssn, Pnumber, Hours)        PK: (Ssn, Pnumber)  -- full dep on composite key
EP2(Ssn, Ename)                 PK: Ssn             -- employee info
EP3(Pnumber, Pname, Plocation)  PK: Pnumber         -- project info
```

> [!tip] How to Fix 2NF Violations
> For each partial dependency X → {A, B, ...} where X is a proper subset of the candidate key:
> Create a new relation with X as the PK and the partially-dependent attributes as non-key attributes.

---

## 14.8 Third Normal Form (3NF)

> [!note] Class Notes
> 

### Transitive Dependency

> **Transitive dependency:** X → Z where Z is neither a key nor a subset of any key, and Z → Y.
> Then X → Y is a **transitive** dependency (X indirectly determines Y through Z).

**Example:**
```
Ssn → Dno → Dmgr_ssn
```
- `Ssn → Dno` (direct, Dno is a FK)
- `Dno → Dmgr_ssn` (Dno determines the manager)
- Therefore `Ssn → Dmgr_ssn` is a **transitive** dependency

### 3NF Definitions

**Codd's definition (simpler):**
> A relation R is in **3NF** if it satisfies 2NF AND no nonprime attribute of R is transitively dependent on the primary key.

**General definition:**
> A relation R is in **3NF** if for every nontrivial FD X → A in R, either:
> - (a) X is a superkey of R, OR
> - (b) A is a prime attribute (member of some candidate key)

Condition (b) is the "escape hatch" that makes 3NF weaker than BCNF.

### Normalization to 3NF — Example

**EMP_DEPT(Ssn, Ename, Bdate, Address, Dno, Dname, Dmgr_ssn)** — violates 3NF

FDs:
- `Ssn → {Ename, Bdate, Address, Dno}` — direct
- `Dno → {Dname, Dmgr_ssn}` — transitive through Dno

**Decomposition into 3NF:**
```
ED1(Ssn, Ename, Bdate, Address, Dno)    PK: Ssn;    FK: Dno → DEPARTMENT
ED2(Dno, Dname, Dmgr_ssn)              PK: Dno
```

> [!tip] How to Fix 3NF Violations
> For each transitive dependency Z → {A, B, ...} (where Z is not a key):
> Create a new relation with Z as PK and the transitively-dependent attributes.
> Keep Z as a FK in the original relation.

---

## 14.9 LOTS Normalization Example

> [!note] Class Notes
> 

**Original: LOTS(Property_id#, County_name, Lot#, Area, Price, Tax_rate)**

FDs:
- `Property_id# → {County_name, Lot#, Area, Price, Tax_rate}` — full
- `{County_name, Lot#} → {Property_id#, Area, Price, Tax_rate}` — full (alt candidate key)
- `County_name → Tax_rate` — partial dep on `{County_name, Lot#}` candidate key
- `Area → Price` — Price depends on Area (transitive through Area)

**Step 1 → Already 1NF** (all attributes atomic)

**Step 2 → 2NF:**
```
LOTS1(Property_id#, County_name, Lot#, Area, Price)
  Candidate keys: {Property_id#}, {County_name, Lot#}

LOTS2(County_name, Tax_rate)
  PK: County_name
```

**Step 3 → 3NF (fix transitive dep Area → Price in LOTS1):**
```
LOTS1A(Property_id#, County_name, Lot#, Area)
  Candidate keys: {Property_id#}, {County_name, Lot#}

LOTS1B(Area, Price)
  PK: Area

LOTS2(County_name, Tax_rate)
  PK: County_name
```

Final schema: **LOTS1A + LOTS1B + LOTS2** — all in 3NF.

---

## 14.10 Boyce-Codd Normal Form (BCNF)

> [!note] Class Notes
> 

### BCNF Definition

> A relation R is in **BCNF** if for every nontrivial FD X → A in R, X is a **superkey** of R.

Compare to 3NF: BCNF has NO exception for prime attributes. Every determinant must be a superkey.

### BCNF vs 3NF

| Property | 3NF | BCNF |
|---------|-----|------|
| X is superkey | ✓ | ✓ |
| A is prime attr | ✓ (exception) | ✗ (no exception) |
| Lossless join? | Yes (achievable) | Yes (always) |
| Dependency preservation? | Yes (always achievable) | Not always |

> [!warning] BCNF Trade-off
> BCNF may **not** preserve all functional dependencies. When dependency preservation is important, 3NF is preferred over BCNF.

### Example — When BCNF Conflicts with Dependency Preservation

```
TEACH(Student, Course, Instructor)
FDs:
  {Student, Course} → Instructor    -- Instructor for this student+course
  Instructor → Course               -- Each instructor teaches one course

Candidate keys: {Student, Course}, {Student, Instructor}

-- Instructor → Course violates BCNF: Instructor is not a superkey,
-- but Course is a prime attribute (3NF allows this, BCNF does not)
```

Decomposing to BCNF loses the FD `{Student, Course} → Instructor`.

---

## 14.11 Fourth Normal Form (4NF) — Multivalued Dependencies

> [!note] Class Notes
> 

### Multivalued Dependency (MVD) Definition

> **X ↠ Y** (X multi-determines Y): For any two tuples t₁ and t₂ in R with t₁[X] = t₂[X], there also exist tuples t₃ and t₄ in R such that:
> - t₃[X] = t₄[X] = t₁[X] = t₂[X]
> - t₃[Y] = t₁[Y] and t₄[Y] = t₂[Y]
> - t₃[Z] = t₂[Z] and t₄[Z] = t₁[Z]  (Z = R − X − Y)

In plain English: X ↠ Y means the set of Y-values associated with an X-value is **independent** of the Z-values.

### MVD Properties

- MVDs always come in pairs: X ↠ Y implies X ↠ Z (where Z = R − X − Y)
- Every FD is a (trivial) MVD: X → Y implies X ↠ Y
- **Trivial MVD**: X ↠ Y is trivial if Y ⊆ X or X ∪ Y = R

### Example — EMP with Two MVDs

```
EMP(Ename, Pname, Dname)

MVDs:
  Ename ↠ Pname    -- an employee's projects are independent of their dependents
  Ename ↠ Dname    -- symmetric complement
```

If John works on projects {P1, P2} and has dependents {D1, D2}, all 4 combinations must appear:
```
(John, P1, D1)
(John, P1, D2)
(John, P2, D1)
(John, P2, D2)
```
This is redundancy — not a FD violation, but still wastes space.

### 4NF Definition

> A relation R is in **4NF** with respect to a set of FDs and MVDs if, for every nontrivial MVD X ↠ Y in R, X is a **superkey** of R.

### Fix — Decompose on Each MVD

```
EMP_PROJ(Ename, Pname)    PK: (Ename, Pname)
EMP_DEP(Ename, Dname)     PK: (Ename, Dname)
```

---

## 14.12 Fifth Normal Form (5NF) — Join Dependencies

> [!note] Class Notes
> 

### Join Dependency (JD)

> **JD(R₁, R₂, ..., Rₙ)**: A relation r satisfies this JD if `r = *(π_{R₁}(r), π_{R₂}(r), ..., π_{Rₙ}(r))` — the relation can be perfectly reconstructed by joining the projections.

Every binary lossless decomposition corresponds to an MVD; JDs generalize this to n-way decompositions.

### 5NF Definition

> A relation R is in **5NF** if for every nontrivial JD JD(R₁, ..., Rₙ) implied by R, each Rᵢ is a superkey of R.

> [!note] Practical Note
> 

---

## 14.13 Normal Form Summary Table

> [!note] Class Notes
> 

| Normal Form | Violation | Fix |
|------------|-----------|-----|
| **1NF** | Multivalued or non-atomic attributes | Create new relation per multivalued attr (or expand key) |
| **2NF** | Partial dependency of nonprime attr on candidate key | Decompose on the partial key |
| **3NF** | Transitive dependency of nonprime attr on PK | Decompose on the transitive determinant |
| **BCNF** | Any non-superkey determinant in a nontrivial FD | Decompose on the violating FD (may lose dependency preservation) |
| **4NF** | Nontrivial MVD where determinant is not superkey | Decompose on each MVD |
| **5NF** | Nontrivial JD where no Rᵢ is superkey | Decompose on the JD (rarely done) |

---

## 14.14 Denormalization

> [!note] Class Notes
> 

**When to denormalize:**
- Frequent queries need JOIN across multiple tables (denormalize to avoid)
- Read-heavy workloads where update anomalies are acceptable
- Performance benchmarks show JOIN cost is too high

> [!warning] Trade-off
> Denormalization introduces update anomalies — must be managed in application logic or triggers.

---

## Chapter Summary

| Concept | Key Idea |
|---------|---------|
| G1 — Semantics | Each tuple = one entity/relationship; avoid mixing |
| G2 — Anomalies | No insert/delete/modification anomalies in base relations |
| G3 — NULLs | Minimize NULL-prone attributes; move to separate relation |
| G4 — Spurious tuples | Join only on PK/FK pairs; lossless decomposition only |
| FD X → Y | X determines Y semantically; can disprove but not prove from data |
| 1NF | All attribute values atomic; no multivalued or nested |
| 2NF | No partial FD of nonprime attr on any candidate key |
| 3NF | No transitive FD of nonprime attr on PK; OR: X superkey OR A prime |
| BCNF | Every determinant in every nontrivial FD is a superkey |
| 4NF | Every determinant in every nontrivial MVD is a superkey |
| 5NF | Every projection in every nontrivial JD is a superkey |
| Decomposition properties | Lossless join (critical) + Dependency preservation (desirable) |

**Related Chapters:** [[Ch9 - Relational DB Design]] | [[Ch5 - Relational Model]] | [[Ch6 - SQL]]