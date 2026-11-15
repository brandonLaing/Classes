---
tags: [CS470, database, relational-model, chapter5]
aliases: [Relational Model, Ch5]
type: lecture
course: CS470
---

# Ch5 - Relational Model

## Overview

The **relational model** was first proposed by E.F. Codd in 1970 and became the dominant data model for commercial databases starting in the 1980s. It represents the entire database as a collection of **relations** (tables), where each relation looks like a flat file or table of values.

> [!note] Class Notes
> 

> [!question] Questions to Revisit
> 

---

## 5.1 Relational Model Concepts

### Relations, Tuples, and Attributes

A **relation** is a table of values:
- Each row is a **tuple** — a single record/fact
- Each column is an **attribute** — a named property
- Each column has a **domain** — the set of valid atomic values for that attribute

**Formal definition:**
- A **domain** D is a set of atomic (indivisible) values. Each attribute A_i has a domain dom(A_i).
- A **relation schema** R(A1, A2, ..., An) is the relation name R plus a list of n attributes. n is called the **degree** (or arity) of the relation.
- A **relation state** r(R) is a set of n-tuples: r = {t1, t2, ..., tm} where each ti is an ordered list of values <v1, v2, ..., vn> and each vi ∈ dom(Ai) or is NULL.
- Formally: r(R) ⊆ dom(A1) × dom(A2) × ... × dom(An) (Cartesian product of all domains)

**Example schema:**
```
STUDENT(Name: string, Ssn: string, Home_Phone: string, Address: string,
        Office_phone: string, Age: integer, Gpa: real)
```
This has degree 7. A sample state has 5 tuples (rows).

**Notation conventions:**
- Q, R, S → relation schema names
- q, r, s → relation states
- t, u, v → individual tuples

> [!note] Class Notes
> 

> [!question] Questions to Revisit
> 

---

## 5.2 Relational Model Notation

### Accessing Tuple Values

For a tuple t in relation r(R):
- **t[Ai]** or **t.Ai** → the value vi in t for attribute Ai
- **t[Au, Aw, ..., Az]** or **t.(Au, Aw, ..., Az)** → the sub-tuple of values <vu, vw, ..., vz>

**Example** (STUDENT relation, tuple for Dick Davidson):
- t[Ssn] = '422-11-2320'
- t.Address = '3452 Elgin Road'
- t[Age, Gpa, Name] = <25, 3.53, 'Dick Davidson'>

### Characteristics of Relations

1. **No ordering of tuples** — a relation is a mathematical set; order doesn't matter (though SQL returns results in some physical order)
2. **No ordering of attributes** — theoretically; in practice schemas are defined in order
3. **Values are atomic (1NF)** — no composite or multivalued attributes directly; these require separate relations
4. **NULL values** — represent:
   - Value unknown (exists but not known)
   - Value exists but is not available/recorded
   - Attribute is not applicable to this tuple
   - → Best practice: minimize NULLs in design

5. **Interpretation** — each tuple is an assertion (a fact about the miniworld); the relation = a predicate that is true for those tuples

> [!note] Class Notes
> 

> [!question] Questions to Revisit
> 

---

## 5.3 Relational Model Constraints

### Three Types of Constraints

| Type | Description | Examples |
|------|-------------|---------|
| **Inherent / Implicit** | Built into the data model itself | No duplicate tuples in a set; atomic values |
| **Schema-based / Explicit** | Expressed directly in schema via DDL | Domain, key, null, entity integrity, referential integrity |
| **Application-based / Business rules** | Cannot be expressed in schema; enforced in application code | "Salary cannot decrease"; business workflow rules |

### Domain Constraints

Every attribute value must be atomic and from its specified domain. Typical domain types:
- Numeric: integers, reals
- Characters, Booleans
- Fixed-length strings (CHAR)
- Variable-length strings (VARCHAR)
- Date, Time, Timestamp
- Money (DECIMAL)
- Other special types

> [!note] Class Notes
> 

---

## 5.4 Key Constraints

### Superkey, Key, Candidate Key, Primary Key

**Formal key definition:** For any two distinct tuples t1 and t2 in r, t1[K] ≠ t2[K].

| Concept | Definition |
|---------|-----------|
| **Superkey (SK)** | A set of attributes where no two tuples can have the same combination of values. May have redundant attributes. |
| **Key** | A minimal superkey — removing any attribute from K leaves a set that is no longer a key. Has no redundant attributes. |
| **Candidate key** | Any key of the relation schema (there may be multiple) |
| **Primary key (PK)** | The designated candidate key chosen by the designer — shown with underline in schema notation |
| **Unique key** | Other candidate keys that weren't chosen as PK |

**Key properties:**
- Time invariant: must remain true as new data is added
- Cannot remove attributes and still maintain uniqueness

**Example (STUDENT relation):**
- {Ssn, Name, Age} is a superkey (can remove Name and still be a superkey)
- {Ssn} is the key — cannot remove Ssn and maintain uniqueness
- **CAR relation**: has two candidate keys → License_number AND Engine_serial_number

### Types of Primary Keys

| Type | Description | Example |
|------|-------------|---------|
| **Natural** | Real-world attribute of the entity | SSN for a person, ISBN for a book |
| **Synthetic / Surrogate** | Artificially generated — auto-incrementing integer or GUID | OrderID, EmployeeID |

**Single-attribute PK** — preferred: simpler, FK references need only one column.
**Multi-attribute PK** — required for relationship tables (e.g., WORKS_ON with Essn + Pno as composite PK).

> [!note] Class Notes
> 

> [!question] Questions to Revisit
> 

---

## 5.5 Relational Database Schema

### Formal Definition

A **relational database schema** S consists of:
- A set of relation schemas: S = {R1, R2, ..., Rm}
- A set of integrity constraints (IC)

A **relational database state** DB = {r1, r2, ..., rm} where each ri is a state of Ri that satisfies all constraints in IC.

- **Valid state**: satisfies all integrity constraints in IC
- **Invalid state**: violates one or more constraints

### COMPANY Relational Database Schema

```
EMPLOYEE(Fname, Minit, Lname, Ssn, Bdate, Address, Sex, Salary, Super_ssn, Dno)
                               ^^^                                             PK

DEPARTMENT(Dname, Dnumber, Mgr_ssn, Mgr_start_date)
                  ^^^^^^^                             PK

DEPT_LOCATIONS(Dnumber, Dlocation)
               ^^^^^^^^^^^^^^^     PK (composite)

PROJECT(Pname, Pnumber, Plocation, Dnum)
               ^^^^^^^             PK

WORKS_ON(Essn, Pno, Hours)
         ^^^^^^^^^^        PK (composite)

DEPENDENT(Essn, Dependent_name, Sex, Bdate, Relationship)
          ^^^^^^^^^^^^^^^^^^         PK (composite)
```

PKs are shown underlined in schema diagrams.

> [!note] Class Notes
> 

---

## 5.6 Entity Integrity and Referential Integrity

### Entity Integrity Constraint

**Rule:** No primary key value can be NULL.

Rationale: The PK is used to identify individual tuples. If PK were NULL, we couldn't identify the tuple uniquely — defeating the purpose of the key.

### Referential Integrity Constraint (Foreign Keys)

A **foreign key (FK)** maintains consistency between two relations. Formally, a set of attributes FK in relation R1 is a foreign key referencing R2 if:
1. dom(FK) = dom(PK) — same domain as the referenced PK
2. Every value of FK in R1 either occurs as a PK value in some tuple of R2, **or is NULL**

**Rule:** If a tuple t1 in R1 refers to a tuple in R2 via FK, that referenced tuple must exist in R2.

**COMPANY foreign key relationships:**
- EMPLOYEE.Super_ssn → EMPLOYEE.Ssn (self-referencing: supervisor is an employee)
- EMPLOYEE.Dno → DEPARTMENT.Dnumber
- DEPARTMENT.Mgr_ssn → EMPLOYEE.Ssn
- DEPT_LOCATIONS.Dnumber → DEPARTMENT.Dnumber
- PROJECT.Dnum → DEPARTMENT.Dnumber
- WORKS_ON.Essn → EMPLOYEE.Ssn
- WORKS_ON.Pno → PROJECT.Pnumber
- DEPENDENT.Essn → EMPLOYEE.Ssn

> [!note] Class Notes
> 

> [!question] Questions to Revisit
> 

---

## 5.7 Other Types of Constraints

### Semantic Integrity Constraints

Constraints that cannot be directly expressed in the schema DDL. Enforced via:
- **Triggers** and **assertions** (some DBMS support)
- **Application software** (most common in practice — business rules in the code layer)

Example: salary cannot decrease, a quote can only transition to workorder/invoice/void (not backward).

### Transition Constraints

Rules about how data values can change over time:
- Quote → Workorder, Invoice, or Void
- Workorder → Invoice or Void
- Invoice → Credit only
- Salary cannot decrease

> [!note] Class Notes
> 

---

## 5.8 Update Operations and Constraint Violations

### Overview

All relational model operations fall into **retrievals** and **updates**. The three basic update operations that change database state are:

| Operation | Description | Constraints It Can Violate |
|-----------|-------------|---------------------------|
| **INSERT** | Adds a new tuple to a relation | Domain, Key, Entity integrity, Referential integrity |
| **DELETE** | Removes tuple(s) from a relation | Referential integrity only (FK references to this tuple) |
| **UPDATE (MODIFY)** | Changes attribute values of existing tuple(s) | Similar to INSERT+DELETE depending on which attribute |

### The INSERT Operation

Provides attribute values for a new tuple t to insert into relation R.

**Can violate any of the 4 schema-based constraints:**
- **Domain**: value not in domain (e.g., inserting a name that's too long)
- **Key**: duplicate PK value already exists
- **Entity integrity**: PK attribute is NULL
- **Referential integrity**: FK value doesn't match any PK in referenced relation

**Default response:** Reject the insertion with an error message.

**Example (COMPANY - EMPLOYEE):**
```sql
INSERT INTO EMPLOYEE (Fname, Minit, Lname, SSN, Bdate, Address, Sex, Salary, Super_ssn, Dno)
VALUES ('Cecilia', 'F', 'Kolonsky', NULL, '1960-04-05', '6357 Windy Lane, Katy, TX', F, 28000, NULL, 4);
-- REJECTED: SSN (PK) is NULL → entity integrity violation

INSERT INTO EMPLOYEE (Fname, Minit, Lname, SSN, Bdate, Address, Sex, Salary, Super_ssn, Dno)
VALUES ('Cecilia', 'F', 'Kolonsky', '677678989', '1960-04-05', '6357 Windy Lane, Katy, TX', F, 28000, NULL, 7);
-- REJECTED: Dno=7 does not exist in DEPARTMENT → referential integrity violation

INSERT INTO EMPLOYEE (Fname, Minit, Lname, SSN, Bdate, Address, Sex, Salary, Super_ssn, Dno)
VALUES ('Cecilia', 'F', 'Kolonsky', '677678989', '1960-04-05', '6357 Windy Lane, Katy, TX', F, 28000, NULL, 4);
-- ACCEPTED: All constraints satisfied
```

### The DELETE Operation

Removes one or more tuples. Can **only violate referential integrity** — if another tuple's FK references the tuple being deleted.

**Three ways to handle DELETE constraint violations:**

| Strategy | What Happens |
|----------|-------------|
| **RESTRICT** | Reject the deletion; return error |
| **CASCADE** | Delete all tuples that reference the deleted tuple (propagates) |
| **SET NULL / SET DEFAULT** | Set the FK values in referencing tuples to NULL or a default value |

**Example:**
```sql
DELETE FROM WORKS_ON WHERE Essn = '999887777' AND Pno = 10;
-- OK: no other tuples reference this WORKS_ON tuple

DELETE FROM EMPLOYEE WHERE Ssn = '999887777';
-- Could violate RI if WORKS_ON or DEPENDENT tuples reference this SSN
-- → CASCADE would delete those dependent tuples too
-- → RESTRICT would reject the delete

DELETE FROM EMPLOYEE WHERE Ssn = '333445555';
-- More complex: 333445555 is also a supervisor (Super_ssn) for other employees
```

### The UPDATE (MODIFY) Operation

Changes attribute values in existing tuples. Must specify:
1. A condition to select the tuple(s) to modify
2. The new values for attributes

**If updating a non-key, non-FK attribute** → usually no constraint issues.
**If updating a PK or FK** → similar issues as INSERT + DELETE combined.

**Examples:**
```sql
UPDATE EMPLOYEE SET Salary = 28000 WHERE Ssn = '999887777';
-- OK: non-key attribute change

UPDATE EMPLOYEE SET Dno = 1 WHERE Ssn = '999887777';
-- OK if Dno=1 exists in DEPARTMENT

UPDATE EMPLOYEE SET Dno = 7 WHERE Ssn = '999887777';
-- REJECTED: Dno=7 doesn't exist in DEPARTMENT → referential integrity

UPDATE EMPLOYEE SET Ssn = '987654321' WHERE Ssn = '999887777';
-- Complex: changing PK → must check all FKs that reference old SSN value
```

> [!note] Class Notes
> 

> [!question] Questions to Revisit
> 

---

## 5.9 The Transaction Concept

A **transaction** is a set of database operations that must leave the database in a valid (consistent) state.

- **OLTP (Online Transaction Processing)**: executing transactions at rates of hundreds to thousands per second
- A transaction is either fully completed or fully rolled back (all-or-nothing)

**4 Properties of a Transaction (ACID):** → covered in detail in Ch20/Ch21
- **A**tomicity
- **C**onsistency
- **I**solation
- **D**urability

> [!note] Class Notes
> 

> [!question] Questions to Revisit
> 

---

## Summary

| Concept | Key Point |
|---------|-----------|
| Relation | Table; set of tuples over a Cartesian product of domains |
| Tuple | Row; ordered list of atomic values |
| Attribute | Column; has a domain |
| Degree | Number of attributes in a schema |
| Cardinality | Number of tuples in a relation state |
| Superkey | Set of attributes with unique values (may have redundant attrs) |
| Key | Minimal superkey |
| Primary key | Designated candidate key; underlined in schemas; cannot be NULL |
| Foreign key | References PK of another relation; enforces referential integrity |
| Entity integrity | No PK can be NULL |
| Referential integrity | FK values must exist as PK values (or be NULL) |
| INSERT | Can violate domain, key, entity, referential integrity |
| DELETE | Can violate referential integrity only |
| UPDATE | Similar issues to insert/delete depending on what's updated |

## Related Chapters

- [[Ch3 - ER Model]] — ER schemas map to relational schemas (Ch9)
- [[Ch6 - SQL]] — SQL implements the relational model
- [[Ch7 - More SQL]] — Advanced SQL features
- [[Ch8 - Relational Algebra]] — Formal query language for relational model
- [[Ch9 - Relational DB Design]] — Mapping ER diagrams to relational schemas
- [[Ch14 - Normalization]] — Designing good relation schemas
- [[Ch20 - Introduction to Transaction Processing|Ch20 - Transaction Processing]] — ACID properties in depth