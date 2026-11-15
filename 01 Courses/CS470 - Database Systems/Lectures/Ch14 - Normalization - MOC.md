---
tags: [CS470, normalization, functional-dependencies, MOC]
chapter: 14
type: moc
course: CS470
---

# Ch14 - Normalization — Map of Contents

## Core Concepts
- [[Ch14 - Normalization#14.2 Informal Design Guidelines|4 Informal Design Guidelines]]
- [[Ch14 - Normalization#14.3 Functional Dependencies|Functional Dependencies]]
- [[Ch14 - Normalization#14.4 Key Definitions|Key Definitions (superkey, key, prime/nonprime)]]
- [[Ch14 - Normalization#14.6 First Normal Form (1NF)|1NF — Atomic Values]]
- [[Ch14 - Normalization#14.7 Second Normal Form (2NF)|2NF — No Partial Dependencies]]
- [[Ch14 - Normalization#14.8 Third Normal Form (3NF)|3NF — No Transitive Dependencies]]
- [[Ch14 - Normalization#14.9 LOTS Normalization Example|LOTS Worked Example]]
- [[Ch14 - Normalization#14.10 Boyce-Codd Normal Form (BCNF)|BCNF — Strongest Practical NF]]
- [[Ch14 - Normalization#14.11 Fourth Normal Form (4NF) — Multivalued Dependencies|4NF — MVDs]]
- [[Ch14 - Normalization#14.12 Fifth Normal Form (5NF) — Join Dependencies|5NF — Join Dependencies]]

---

## Normal Forms Quick Reference

| NF | Condition Eliminated | Requirement |
|----|---------------------|-------------|
| **1NF** | Non-atomic / multivalued attrs | All attr values atomic and single-valued |
| **2NF** | Partial FD of nonprime on candidate key | Every nonprime fully FD on every candidate key |
| **3NF** | Transitive FD of nonprime on PK | For all nontrivial X→A: X is superkey OR A is prime |
| **BCNF** | Any non-superkey determinant | For all nontrivial X→A: X is superkey (no prime exception) |
| **4NF** | Nontrivial MVD (X↠Y) where X not superkey | For all nontrivial X↠Y: X is superkey |
| **5NF** | Nontrivial JD where no Rᵢ is superkey | For all nontrivial JD: every Rᵢ is superkey |

---

## 4 Informal Design Guidelines

| Guideline | Rule | Problem Avoided |
|-----------|------|----------------|
| **G1** | Each relation = one entity or one relationship type | Confusing semantics |
| **G2** | No update anomalies | Insertion / deletion / modification anomalies |
| **G3** | Minimize NULLs | Storage waste; query complications |
| **G4** | Join only on PK/FK pairs | Spurious tuples from lossless-join violation |

---

## Functional Dependency (FD) Summary

```
X → Y  means:  t1[X] = t2[X]  implies  t1[Y] = t2[Y]
              "X functionally determines Y"
```

| Property | Detail |
|---------|--------|
| Semantic constraint | Comes from data meaning, not from any single instance |
| Can disprove | Find two tuples with same X, different Y → FD violated |
| Cannot prove from data | Coincidence in one instance ≠ permanent constraint |
| Trivial FD | Y ⊆ X (e.g., {Ssn, Pno} → Ssn) |
| Non-trivial FD | Y ⊄ X — these drive normalization |

**Company FD examples:**
```
Ssn → {Ename, Bdate, Dno}
Pnumber → {Pname, Plocation}
{Ssn, Pnumber} → Hours
Dno → {Dname, Dmgr_ssn}
```

---

## Key Type Definitions

| Term | Definition |
|------|-----------|
| **Superkey** | Attribute set that uniquely identifies every tuple; X → all attrs |
| **Key** | Minimal superkey — no proper subset is also a superkey |
| **Candidate key** | Any key; there may be multiple |
| **Primary key** | Chosen candidate key |
| **Prime attribute** | Member of ANY candidate key |
| **Nonprime attribute** | Not in any candidate key |

---

## Full vs Partial FD

```
Full FD:    X → Y where removing ANY attr from X breaks it
Partial FD: X → Y where SOME attr of X can be removed and Y still holds

Example:
  {Ssn, Pnumber} → Hours     ← FULL (both needed)
  {Ssn, Pnumber} → Ename     ← PARTIAL (Ssn alone → Ename)
```

---

## 2NF Decomposition Pattern

```
Problem: EMP_PROJ(Ssn, Pnumber, Hours, Ename, Pname, Plocation)
  Partial: Ssn → Ename
  Partial: Pnumber → {Pname, Plocation}
  Full:    {Ssn, Pnumber} → Hours

Fix → decompose on each partial key:
  EP1(Ssn, Pnumber, Hours)        PK: (Ssn, Pnumber)
  EP2(Ssn, Ename)                 PK: Ssn
  EP3(Pnumber, Pname, Plocation)  PK: Pnumber
```

---

## 3NF Decomposition Pattern

```
Transitive dep: X → Z → Y (where Z is not a key)

Problem: EMP_DEPT(Ssn, Ename, Bdate, Address, Dno, Dname, Dmgr_ssn)
  Ssn → Dno (direct)
  Dno → {Dname, Dmgr_ssn} (transitive through Dno)

Fix → decompose on transitive determinant:
  ED1(Ssn, Ename, Bdate, Address, Dno)   FK: Dno → ED2
  ED2(Dno, Dname, Dmgr_ssn)             PK: Dno
```

---

## 3NF vs BCNF

| | 3NF | BCNF |
|--|-----|------|
| For every nontrivial X→A: | X superkey OR A prime | X must be superkey |
| Lossless join | Achievable | Always |
| Dependency preservation | Always achievable | Not always |
| Prefer when | Dependency preservation critical | No such constraint |

> 3NF has a "prime attribute exception" that BCNF removes.

---

## LOTS Normalization Worked Example

```
LOTS(Property_id#, County_name, Lot#, Area, Price, Tax_rate)
Candidate keys: {Property_id#}, {County_name, Lot#}

FD violations:
  County_name → Tax_rate   (partial dep on {County_name, Lot#})
  Area → Price             (transitive dep via Area)

1NF → 2NF:
  LOTS1(Property_id#, County_name, Lot#, Area, Price)
  LOTS2(County_name, Tax_rate)

2NF → 3NF (fix Area → Price in LOTS1):
  LOTS1A(Property_id#, County_name, Lot#, Area)
  LOTS1B(Area, Price)
  LOTS2(County_name, Tax_rate)   ← unchanged
```

---

## MVD and 4NF

```
X ↠ Y  (X multi-determines Y)
  → the set of Y values for a given X is INDEPENDENT of other attributes

Example: EMP(Ename, Pname, Dname)
  Ename ↠ Pname   and   Ename ↠ Dname
  → must store all (project × dependent) combinations → redundancy

4NF fix:
  EMP_PROJ(Ename, Pname)
  EMP_DEP(Ename, Dname)
```

Every FD X→Y is also an MVD X↠Y (MVDs generalize FDs).

---

## Decomposition Properties

| Property | Importance | Guarantee |
|---------|-----------|-----------|
| **Nonadditive (lossless) join** | **CRITICAL** — never sacrifice | 3NF & BCNF both achieve it |
| **Dependency preservation** | Desirable | 3NF achieves it; BCNF may not |

---

## Related Chapters

| Chapter | Topic | Link |
|---------|-------|------|
| Ch5 | Relational Model | [[Ch5 - Relational Model]] |
| Ch9 | Relational DB Design (ER mapping) | [[Ch9 - Relational DB Design]] |
| Ch6 | Basic SQL | [[Ch6 - SQL]] |
