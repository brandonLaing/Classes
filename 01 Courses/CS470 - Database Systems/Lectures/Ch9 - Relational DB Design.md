---
tags: [CS470, relational-design, ER-mapping, EER-mapping, database]
chapter: 9
type: lecture
course: CS470
---

# Ch9 - Relational DB Design

## 9.1 Overview

> [!note] Class Notes
> 

Topics covered:
- ER-to-Relational mapping algorithm (Steps 1–7)
- EER-to-Relational mapping (Steps 8–9)
- Naming conventions and design decisions
- ER/Relational correspondence table

> [!question] Questions to Revisit
> 

---

## 9.2 ER-to-Relational Mapping Algorithm

> [!note] Class Notes
> 

### Overview of Steps

| Step | Construct | Action |
|------|-----------|--------|
| 1 | Regular entity types | Create one relation per entity |
| 2 | Weak entity types | Include owner PK as FK |
| 3 | Binary 1:1 relationships | FK approach, merged, or cross-reference |
| 4 | Binary 1:N relationships | FK on N-side or cross-reference |
| 5 | Binary M:N relationships | New relationship relation |
| 6 | Multivalued attributes | New relation per multivalued attr |
| 7 | N-ary relationships | New relation for each n-ary relationship |
| 8 | Specialization / Generalization (EER) | Four options (8A–8D) |
| 9 | Union types / Categories (EER) | Surrogate key approach |

---

## 9.3 Step 1 — Regular Entity Types

> [!note] Class Notes
> 

### Example: COMPANY Schema

```
EMPLOYEE (Fname, Minit, Lname, Ssn, Bdate, Address, Sex, Salary)
  PK: Ssn

DEPARTMENT (Dname, Dnumber, Mgr_start_date)
  PK: Dnumber

PROJECT (Pname, Pnumber, Plocation)
  PK: Pnumber
```

> [!tip] Composite Attributes
> A composite attribute `Name` with components `{Fname, Minit, Lname}` → include `Fname`, `Minit`, `Lname` directly in the relation. Do NOT include `Name` itself.

> [!question] Questions to Revisit
> 

---

## 9.4 Step 2 — Weak Entity Types

> [!note] Class Notes
> 

### Example

```
DEPENDENT (Essn, Dependent_name, Sex, Bdate, Relationship)
  PK: (Essn, Dependent_name)
  FK: Essn → EMPLOYEE(Ssn)  [ON DELETE CASCADE]
```

> [!tip] Key Point
> The partial key alone is not sufficient for uniqueness — it only uniquely identifies dependents *within* one employee. The composite of `(partial key, owner PK)` forms the full PK.

---

## 9.5 Step 3 — Binary 1:1 Relationships

> [!note] Class Notes
> 

### 3A — Foreign Key Approach (Preferred)

Choose one of the two participating entity relations (preferably the one with **total participation**) and add:
- A **foreign key** referencing the other relation's PK
- Any **relationship attributes**

```
DEPARTMENT (Dname, Dnumber, Mgr_ssn, Mgr_start_date)
  PK: Dnumber
  FK: Mgr_ssn → EMPLOYEE(Ssn)
  -- MANAGES relationship (1:1) mapped here; DEPARTMENT has total participation
```

> [!tip] Choosing the FK Side
> Put the FK in the relation whose entity has **total participation** in the relationship. This minimizes NULLs: if participation is partial, some tuples would have NULL in the FK column.

### 3B — Merged Relation Approach

Merge both entity types and the relationship into a **single relation**. Only appropriate when **both** entity types have **total participation**.

```
-- EMPLOYEE and DEPARTMENT both total: merge into one EMPLOYEE_DEPT relation
-- (Rarely done; loses clear entity distinction)
```

### 3C — Cross-Reference / Relationship Relation

Create a **new relation** S that holds FKs referencing both entity types. One FK becomes the PK of S; the other must be UNIQUE.

```
EMP_DEPT (Essn, Dnumber)
  PK: Essn              -- or Dnumber; one side of 1:1 determines the other
  FK: Essn → EMPLOYEE(Ssn)
  FK: Dnumber → DEPARTMENT(Dnumber) [UNIQUE]
```

> [!question] Questions to Revisit
> 

---

## 9.6 Step 4 — Binary 1:N Relationships

> [!note] Class Notes
> 

### 4A — Foreign Key Approach (Preferred)

Identify the relation on the **N-side** (the "many" side). Add to it:
- A **foreign key** referencing the PK of the 1-side relation
- Any **relationship attributes**

```
EMPLOYEE (Fname, Minit, Lname, Ssn, Bdate, Address, Sex, Salary, Dno, Super_ssn)
  FK: Dno → DEPARTMENT(Dnumber)      -- WORKS_FOR relationship
  FK: Super_ssn → EMPLOYEE(Ssn)      -- SUPERVISION self-referencing

DEPT_LOCATIONS (Dnumber, Dlocation)
  PK: (Dnumber, Dlocation)
  FK: Dnumber → DEPARTMENT(Dnumber)  -- HAS_LOCATIONS (1:N with multivalued attr)
```

> [!tip] N-Side Rule
> In a 1:N relationship, the N-side relation holds the FK. Think: each employee belongs to **one** department (FK in EMPLOYEE), but a department has **many** employees.

### 4B — Cross-Reference Approach

Create a new relation S with FKs from both sides. The FK referencing the N-side entity becomes the PK.

```
WORKS_FOR (Essn, Dnumber)
  PK: Essn              -- N-side: each employee in at most one dept
  FK: Essn → EMPLOYEE(Ssn)
  FK: Dnumber → DEPARTMENT(Dnumber)
```

> [!note] When to Use 4B
> 

---

## 9.7 Step 5 — Binary M:N Relationships

> [!note] Class Notes
> 

### Example

```
WORKS_ON (Essn, Pno, Hours)
  PK: (Essn, Pno)
  FK: Essn → EMPLOYEE(Ssn)    [ON DELETE CASCADE]
  FK: Pno  → PROJECT(Pnumber) [ON DELETE CASCADE]
  Relationship attribute: Hours
```

> [!tip] Why We Need a New Relation for M:N
> You cannot put a FK for the M-side into the N-side relation (or vice versa) without repeating data or allowing multiple values in one cell. A new relation with a composite PK solves this cleanly.

---

## 9.8 Step 6 — Multivalued Attributes

> [!note] Class Notes
> 

### Example

```
DEPT_LOCATIONS (Dnumber, Dlocation)
  PK: (Dnumber, Dlocation)
  FK: Dnumber → DEPARTMENT(Dnumber)  [ON DELETE CASCADE]
```

> [!tip] One Relation per Multivalued Attribute
> If an entity has two multivalued attributes, create two separate new relations — one for each.

---

## 9.9 Step 7 — N-ary Relationships

> [!note] Class Notes
> 

### Example — Ternary SUPPLY Relationship

```
SUPPLY (Sname, Part_no, Proj_no, Quantity)
  PK: (Sname, Part_no, Proj_no)
  FK: Sname   → SUPPLIER(Sname)
  FK: Part_no → PART(Part_no)
  FK: Proj_no → PROJECT(Proj_no)
  Relationship attribute: Quantity
```

> [!question] Questions to Revisit
> 

---

## 9.10 ER/Relational Correspondence (Table 9.1)

> [!note] Class Notes
> 

| ER Construct | Relational Construct |
|-------------|---------------------|
| Entity type | Relation (table) |
| Single-valued attribute | Attribute (column) |
| Composite attribute | Set of simple component attributes |
| Multivalued attribute | New relation + FK |
| Value set (domain) | Domain |
| Key attribute | Primary (or secondary) key |
| Weak entity type | Relation with FK to owner + composite PK |
| Binary 1:1 relationship | FK in one relation (or new relation) |
| Binary 1:N relationship | FK in N-side relation (or new relation) |
| Binary M:N relationship | New relation with two FKs |
| N-ary relationship | New relation with n FKs |
| Relationship attribute | Attribute in relationship relation or FK-side relation |

---

## 9.11 Step 8 — EER Mapping: Specialization / Generalization

> [!note] Class Notes
> 

### Option 8A — Multiple Relations (Superclass + Subclasses)

- Create relation L for superclass C (all attributes + PK)
- Create relation Lᵢ for each subclass Sᵢ with: subclass-specific attributes + PK of C as FK (and PK of Lᵢ)
- Works for **any** specialization (total or partial, disjoint or overlapping)

```
EMPLOYEE (Ssn, Fname, Lname, Bdate, Address, JobType)
  PK: Ssn

SECRETARY (Ssn, TypingSpeed)
  PK: Ssn, FK → EMPLOYEE(Ssn)

TECHNICIAN (Ssn, TechSkill)
  PK: Ssn, FK → EMPLOYEE(Ssn)

ENGINEER (Ssn, EngType)
  PK: Ssn, FK → EMPLOYEE(Ssn)
```

> [!tip] When to Use 8A
> Use 8A when the specialization is **partial** (some superclass instances may not be in any subclass) or **overlapping** (an instance can belong to multiple subclasses).

### Option 8B — Subclass Relations Only

- Create relation Lᵢ for each subclass with **all** attributes of C plus subclass-specific attributes
- No superclass relation
- Only works for **total AND disjoint** specialization

```
SECRETARY (Ssn, Fname, Lname, Bdate, Address, TypingSpeed)
TECHNICIAN (Ssn, Fname, Lname, Bdate, Address, TechSkill)
ENGINEER   (Ssn, Fname, Lname, Bdate, Address, EngType)
```

> [!tip] Limitation of 8B
> If every employee must belong to exactly one subclass (total + disjoint), this works well. But if an employee belongs to no subclass or multiple subclasses, 8B fails — tuples either get duplicated or lost.

### Option 8C — Single Relation + Type Attribute

- Create ONE relation L with all attributes of C and all subclasses
- Add a **type (discriminator) attribute** t to indicate which subclass each tuple belongs to
- Best for **disjoint** specializations

```
EMPLOYEE (Ssn, Fname, Lname, Bdate, Address, JobType,
          TypingSpeed, TechSkill, EngType)
  PK: Ssn
  JobType ∈ {Secretary, Technician, Engineer, NULL}
```

> [!warning] NULL Problem
> For a Secretary tuple, `TechSkill` and `EngType` are NULL. For a Technician, `TypingSpeed` and `EngType` are NULL. This wastes space and loses NOT NULL constraints on subclass attributes.

### Option 8D — Single Relation + Multiple Boolean Attributes

- Create ONE relation L with all attributes
- Add **one boolean flag attribute** per subclass: Sᵢ ∈ {TRUE, FALSE}
- Best for **overlapping** specializations (an employee can be both Secretary and Technician)

```
EMPLOYEE (Ssn, Fname, Lname, Bdate, Address,
          Is_secretary, Is_technician, Is_engineer,
          TypingSpeed, TechSkill, EngType)
  PK: Ssn
```

> [!tip] 8C vs 8D
> - **8C**: One type attribute → entity belongs to exactly one subclass (disjoint)
> - **8D**: Multiple boolean attributes → entity can belong to multiple subclasses (overlapping)

---

## 9.12 Step 9 — EER Mapping: Union Types (Categories)

> [!note] Class Notes
> 

The problem: different superclasses often have **different key attributes** (a Person has Ssn, a Company has Company_id). You cannot use any one superclass's PK as a foreign key for the category.

### Solution: Surrogate Key

1. Create a new relation for the category T
2. Add a **surrogate key** (artificial unique identifier) to T and to **each** superclass relation
3. The surrogate key in each superclass FK-references the category relation

```
OWNER (Owner_id, ...)          -- category relation; Owner_id is surrogate key
  PK: Owner_id

PERSON (Ssn, Owner_id, ...)
  FK: Owner_id → OWNER(Owner_id)

BANK (Bank_name, Owner_id, ...)
  FK: Owner_id → OWNER(Owner_id)

COMPANY (Company_id, Owner_id, ...)
  FK: Owner_id → OWNER(Owner_id)

VEHICLE (Vehicle_id, License_plate_no, Owner_id, ...)
  FK: Owner_id → OWNER(Owner_id)
```

> [!question] Questions to Revisit
> 

---

## Chapter Summary

| Step | Construct | Result |
|------|-----------|--------|
| 1 | Regular entity type E | Relation with all simple attrs + PK |
| 2 | Weak entity type W | Relation + owner FK (ON DELETE CASCADE) + composite PK |
| 3 | 1:1 relationship | FK approach (prefer total-participation side), merge, or cross-reference |
| 4 | 1:N relationship | FK on N-side (preferred) or cross-reference |
| 5 | M:N relationship | New relation with composite PK = both FKs |
| 6 | Multivalued attribute | New relation (attr + owner FK) with composite PK |
| 7 | N-ary relationship | New relation with n FKs as composite PK |
| 8A | Specialization (any) | Superclass relation + per-subclass relation |
| 8B | Spec (total+disjoint) | Per-subclass relations only, include all superclass attrs |
| 8C | Spec (disjoint) | Single relation + type discriminator attribute |
| 8D | Spec (overlapping) | Single relation + boolean flag per subclass |
| 9 | Union type / Category | New relation + surrogate key in each superclass |

**Related Chapters:** [[Ch5 - Relational Model]] | [[Ch6 - SQL]] | [[Ch8 - Relational Algebra]] | [[Ch14 - Normalization]]