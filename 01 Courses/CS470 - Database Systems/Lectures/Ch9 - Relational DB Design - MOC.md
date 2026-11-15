---
tags: [CS470, relational-design, ER-mapping, MOC]
chapter: 9
type: moc
course: CS470
---

# Ch9 - Relational DB Design — Map of Contents

## Core Concepts
- [[Ch9 - Relational DB Design#9.3 Step 1 — Regular Entity Types|Step 1: Regular Entity Types]]
- [[Ch9 - Relational DB Design#9.4 Step 2 — Weak Entity Types|Step 2: Weak Entity Types]]
- [[Ch9 - Relational DB Design#9.5 Step 3 — Binary 1:1 Relationships|Step 3: Binary 1:1 Relationships]]
- [[Ch9 - Relational DB Design#9.6 Step 4 — Binary 1:N Relationships|Step 4: Binary 1:N Relationships]]
- [[Ch9 - Relational DB Design#9.7 Step 5 — Binary M:N Relationships|Step 5: Binary M:N Relationships]]
- [[Ch9 - Relational DB Design#9.8 Step 6 — Multivalued Attributes|Step 6: Multivalued Attributes]]
- [[Ch9 - Relational DB Design#9.9 Step 7 — N-ary Relationships|Step 7: N-ary Relationships]]
- [[Ch9 - Relational DB Design#9.11 Step 8 — EER Mapping: Specialization / Generalization|Step 8: Specialization (8A–8D)]]
- [[Ch9 - Relational DB Design#9.12 Step 9 — EER Mapping: Union Types (Categories)|Step 9: Union Types / Categories]]

---

## Algorithm Steps Quick Reference

| Step | Construct | Key Action | PK of Result |
|------|-----------|-----------|--------------|
| 1 | Regular entity | One relation per entity, simple attrs only | Entity key attr |
| 2 | Weak entity | Add owner PK as FK (CASCADE) | (Partial key, Owner FK) |
| 3a | 1:1 Relationship | FK in total-participation entity, add rel attrs | Unchanged |
| 3b | 1:1 Relationship | Merge both into one relation (only if both total) | Unchanged |
| 3c | 1:1 Relationship | New relation with 2 FKs; one FK = PK, other UNIQUE | One FK |
| 4a | 1:N Relationship | FK on N-side, add rel attrs | Unchanged |
| 4b | 1:N Relationship | New relation; N-side FK = PK | N-side FK |
| 5 | M:N Relationship | New relation; both FKs = composite PK; add rel attrs | (FK1, FK2) |
| 6 | Multivalued attr | New relation (attr + owner FK); composite PK | (Attr, Owner FK) |
| 7 | N-ary Relationship | New relation; all n FKs = composite PK; add rel attrs | All n FKs |

---

## Step 3 Decision Tree — 1:1 Relationships

```
Both sides total participation?
├── YES → Option 3B (merge) OR 3A (superclass + subclass)
└── NO  → Option 3A (FK approach)
              └── Put FK in the TOTAL participation side
                  (avoids NULLs on partial side)
```

---

## Step 8 Decision Table — Specialization/Generalization

| Option | Condition | Structure | NULL Problem? |
|--------|-----------|-----------|---------------|
| **8A** | Any spec | Superclass + per-subclass relations (PK = superclass PK as FK) | No |
| **8B** | Total + Disjoint only | Per-subclass only (include all superclass attrs) | No (no superclass relation) |
| **8C** | Disjoint | Single relation + one type discriminator attr | Yes (unrelated subclass attrs) |
| **8D** | Overlapping | Single relation + one boolean flag per subclass | Yes (similar) |

---

## Step 9 — Union Type (Category) Pattern

```
Problem: OWNER = PERSON ∪ BANK ∪ COMPANY
         Each superclass has a DIFFERENT key (Ssn, Bank_name, Company_id)

Solution: Surrogate Key
  OWNER(Owner_id)  ← surrogate key, PK
  PERSON(Ssn, Owner_id, ...)  FK: Owner_id → OWNER
  BANK(Bank_name, Owner_id, ...) FK: Owner_id → OWNER
  COMPANY(Company_id, Owner_id, ...) FK: Owner_id → OWNER
```

---

## ER / Relational Correspondence

| ER Construct | Relational Construct |
|-------------|---------------------|
| Entity type | Relation (table) |
| Simple attribute | Column |
| Composite attribute | Set of component columns |
| Multivalued attribute | New relation + FK (composite PK) |
| Key attribute | Primary key (or unique key) |
| Derived attribute | Not stored (or computed column) |
| Weak entity type | Relation; composite PK = partial key + owner FK |
| Binary 1:1 relationship | FK in one relation (or separate relation) |
| Binary 1:N relationship | FK on N-side (or separate relation) |
| Binary M:N relationship | New relation; composite PK = both FKs |
| N-ary relationship | New relation; composite PK = all participant FKs |
| Relationship attribute | Column in relationship relation (or FK-side relation) |
| Specialization (any) | Option 8A: superclass + per-subclass relations |
| Specialization (total+disjoint) | Option 8B: per-subclass only |
| Specialization (disjoint) | Option 8C: single relation + type attr |
| Specialization (overlapping) | Option 8D: single relation + boolean flags |
| Union type / Category | Surrogate key in category + each superclass |

---

## COMPANY Schema — Final Mapped Relations

| Relation | PK | FK(s) | Source |
|---------|-----|-------|--------|
| EMPLOYEE | Ssn | Dno → DEPARTMENT, Super_ssn → EMPLOYEE | Step 1 + Steps 3, 4 |
| DEPARTMENT | Dnumber | Mgr_ssn → EMPLOYEE | Step 1 + Step 3 |
| DEPT_LOCATIONS | (Dnumber, Dlocation) | Dnumber → DEPARTMENT | Step 6 |
| PROJECT | Pnumber | Dnum → DEPARTMENT | Step 1 + Step 4 |
| WORKS_ON | (Essn, Pno) | Essn → EMPLOYEE, Pno → PROJECT | Step 5 |
| DEPENDENT | (Essn, Dependent_name) | Essn → EMPLOYEE (CASCADE) | Step 2 |

---

## Related Chapters

| Chapter | Topic | Link |
|---------|-------|------|
| Ch5 | Relational Model | [[Ch5 - Relational Model]] |
| Ch6 | Basic SQL | [[Ch6 - SQL]] |
| Ch8 | Relational Algebra | [[Ch8 - Relational Algebra]] |
| Ch14 | Normalization | [[Ch14 - Normalization]] |
