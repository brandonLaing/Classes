---
course: CS470
exam: Exam 1
date: 2026-10-13
chapters: [1, 2, 3, 5, 8]
tags: [cs470, exam-prep, databases]
---

# CS470 Exam 1 Prep

**Exam:** Tuesday, October 13, 2026
**Covers:** Chapters 1, 2, 3, 5, and 8 (everything through Relational Algebra & Calculus)
**Source:** CS470_Exam_Recap_and_Practice (instructor's guide), expanded with extra practice

> [!tip] How to use this note
> Every answer is hidden in a collapsed callout. Answer out loud or on paper **before** you expand it. Mark anything you missed with `#review` so you can search for it Monday night.

---

## Study Plan

| Day | Focus | Done |
|---|---|---|
| Fri Oct 9 | Skim this whole note once. Do the Chapter 8 table drills (the biggest section). | [ ] |
| Sat Oct 10 | Chapters 1 & 2: definitions and key distinctions, then their practice questions. | [ ] |
| Sun Oct 11 | Chapters 3 & 5: draw both ER diagrams from memory; do constraint questions. | [ ] |
| Mon Oct 12 | Redo every Chapter 8 drill without looking. Redo anything tagged `#review`. Do the self-test. | [ ] |
| Tue Oct 13 | 15 min: read the **Exam Traps** section only. | [ ] |

---

## Chapter 1: Introduction to Database Systems

### Core ideas

| Topic | What to know |
|---|---|
| Flat-file drawbacks | Redundancy & inconsistency, difficult access, integrity rules buried in code, atomicity problems, concurrent-access collisions, security rules buried in code |
| Database | Collection of related data: recorded facts with implicit meaning, representing a miniworld (UoD), logically coherent, built for a purpose |
| DBMS | Software for **defining, constructing, manipulating, transacting on, and sharing** a database |
| Metadata | The database definition, stored in the **catalog / data dictionary** |
| Database approach | Self-describing; program-data insulation; multiple views; data sharing & multiuser transactions |
| View | Subset of the database; may contain virtual/derived data; tailored to a user or role |
| Transaction | Program/process with one or more database accesses |
| DBA | Authorizes access, coordinates/monitors use, acquires resources, responsible for security and response time |
| When **not** to use a DBMS | Simple unchanging apps; strict real-time requirements; limited embedded storage; single-user only |

### ACID

| Property | Meaning | Example to recognize it |
|---|---|---|
| **A**tomicity | All or nothing | Crash halfway through a transfer → nothing applied |
| **C**onsistency | Rules/constraints upheld | Balance never violates a constraint after a transaction |
| **I**solation | Concurrent transactions behave as if alone | Two people booking the last seat don't both get it |
| **D**urability | Committed changes persist | Power fails after commit → data still there |

> [!important] Know the distinction
> **System protection** = protection against hardware/software faults.
> **Security protection** = protection against unauthorized users/access.

### Practice

**1.1** A student's address is stored in registration, billing, and advising files. After a move, only two files are updated. Name the problem.
> [!check]- Answer
> **Data redundancy leading to inconsistency.** A DBMS stores the address once and controls redundancy, so every user sees the same value.

**1.2** A transfer removes $500 from Account A, then the system crashes before adding $500 to B. Which ACID property prevents this?
> [!check]- Answer
> **Atomicity**: the transaction completes entirely or not at all.

**1.3** Two clerks edit the same customer record at the same moment and one change is lost. Which flat-file problem is this, and which ACID property addresses it?
> [!check]- Answer
> **Concurrent-access anomaly**; addressed by **Isolation**.

**1.4** A DBMS stores the definition of every table in a catalog that the DBMS itself can read. Which characteristic of the database approach is this?
> [!check]- Answer
> **Self-describing nature** of a database system (metadata in the catalog).

**1.5** A sensor on a pacemaker must log readings with microsecond deadlines and a few KB of storage. DBMS or not?
> [!check]- Answer
> **Not.** Stringent real-time requirements and limited embedded storage are both listed reasons to avoid a DBMS.

---

## Chapter 2: Database Concepts and Architecture

### Core ideas

| Topic | What to know |
|---|---|
| Data abstraction | Hide storage details, highlight essential features |
| Data model | Concepts for structure **plus** operations/behavior |
| Model categories | Conceptual (high-level), representational, physical (low-level) |
| Schema vs. state | Schema = description (changes rarely). State/snapshot = data at a moment (changes constantly) |
| Initial / valid state | Initial = after first population. Valid = satisfies structure and constraints |
| Three-schema architecture | **Internal** = physical storage · **Conceptual** = whole DB structure · **External** = user views |
| Logical data independence | Change **conceptual** without changing **external** |
| Physical data independence | Change **internal** without changing **conceptual** |
| Languages | DDL (definition), SDL (storage), VDL (views), DML (manipulation), DCL (GRANT/REVOKE) |
| High-level DML | Nonprocedural/declarative, **set-at-a-time** (e.g., SQL) |
| Low-level DML | Procedural, **record-at-a-time**, embedded in a host language |
| DBMS modules | Buffer manager, stored data manager, DDL compiler, query compiler/optimizer, runtime processor, catalog, concurrency control, backup/recovery |
| 2-tier | Server = query/transaction processing; client = interface (often business logic) |
| Classifications | Data model, number of users, number of sites, cost/licensing, platform/use |

> [!important] Independence memory trick
> The independence is named after the level **being changed**: changing the *physical* (internal) level → *physical* independence. Changing the *logical* (conceptual) level → *logical* independence.

### Practice

**2.1** STUDENT(Name, SSN, GPA) has 500 tuples Monday and 505 Tuesday. What is the schema, and what changed?
> [!check]- Answer
> Schema: STUDENT(Name, SSN, GPA), unchanged. The **state** changed (500 → 505 tuples).

**2.2** The DBA adds an index and moves a table to faster disks. Applications and the conceptual schema need no changes. Which independence?
> [!check]- Answer
> **Physical data independence** (internal schema changed).

**2.3** A new attribute is added to EMPLOYEE, but the payroll department's view and its programs are untouched. Which independence?
> [!check]- Answer
> **Logical data independence** (conceptual schema changed, external unaffected).

**2.4** Classify each statement: `CREATE TABLE`, `GRANT SELECT`, `UPDATE`, `CREATE VIEW`.
> [!check]- Answer
> DDL · DCL · DML · VDL (in SQL, view definition is folded into DDL, but the concept is VDL).

**2.5** A student portal shows each student only their own grades. Which level of the three-schema architecture?
> [!check]- Answer
> **External** level (a user view).

**2.6** Is SQL high-level or low-level DML? Why?
> [!check]- Answer
> **High-level**: declarative and set-at-a-time. You say *what* you want, not how to loop over records.

---

## Chapter 3: Entity-Relationship Model

### Core ideas

| Concept | What to know | Notation |
|---|---|---|
| Entity | Thing with independent existence | Rectangle |
| Weak entity | Depends on an owner; no key of its own; identifying relationship; **total** participation | Double rectangle; identifying relationship = double diamond |
| Attribute types | Simple/composite, single/multivalued, stored/derived, NULL, complex | Oval; multivalued = double oval; derived = dashed oval; composite = oval with sub-ovals |
| Key attribute | Uniquely identifies an entity | Underlined |
| Partial key | Distinguishes weak entities under one owner | Dashed underline |
| Relationship | Association among entities (use instead of "reference" attributes) | Diamond |
| Degree | Number of participating entity types (binary, ternary…) | |
| Recursive relationship | Same entity type in two roles; **role names required** | |
| Cardinality ratio | Maximum: 1:1, 1:N, N:1, M:N | |
| Participation | Total (every entity must participate; existence dependency) vs. partial | Total = double line |
| Structural constraint | Cardinality ratio + participation | |
| Relationship attributes | 1:1 → may move to either entity; 1:N → may move only to the **N side**; M:N → must stay on the relationship | |
| (min, max) | min = 0 → partial; min ≥ 1 → total; max = most relationship instances | |
| Naming | Entity/relationship names UPPERCASE; attributes/roles Capitalized; singular nouns = entities, verbs = relationships | |

### Practice

**3.1 (Instructor Practice 4)** A COURSE has a unique CourseNumber and a CourseName. A SECTION belongs to one COURSE and has SectionNumber, Semester, and Year. Several sections of a course can exist in the same semester/year, distinguished by SectionNumber. Sketch the ER diagram.
> [!check]- Answer
> - **COURSE**: strong entity (single rectangle). Attributes: <u>CourseNumber</u> (key, underlined), CourseName.
> - **SECTION**: **weak entity** (double rectangle). It has no key on its own; a section number only means something within a course.
> - **Partial key**: {SectionNumber, Semester, Year} with a dashed underline, since SectionNumber only distinguishes sections within one semester/year of one course.
> - **Identifying relationship** (double diamond), e.g., HAS_SECTION, between COURSE and SECTION.
> - **Cardinality**: COURSE 1 : N SECTION.
> - **Participation**: SECTION is **total** (double line); COURSE is partial (a course might not be offered this term).
> - Full identifier of a SECTION = CourseNumber + SectionNumber + Semester + Year.

**3.2 (Instructor Practice 5)** CUSTOMER has CustomerID, Name (First, Last), Phone, Birthdate, and Age computed from Birthdate. Sketch the ER diagram.
> [!check]- Answer
> - **CUSTOMER** rectangle.
> - <u>CustomerID</u>: key attribute, underlined.
> - **Name**: composite attribute, an oval connected to sub-ovals **First** and **Last**.
> - **Phone**: simple oval (draw a double oval only if a customer can have several numbers).
> - **Birthdate**: stored attribute, plain oval.
> - **Age**: **derived** attribute, dashed oval (computed from Birthdate).

**3.3 (Instructor Practice 6)** Every EMPLOYEE works for exactly one DEPARTMENT, and a DEPARTMENT can have many employees. Give the cardinality ratio and EMPLOYEE's participation in WORKS_FOR.
> [!check]- Answer
> **1:N** (DEPARTMENT : EMPLOYEE). EMPLOYEE has **total** participation.

**3.4** Classify each: an employee's set of phone numbers; Address (Street, City, Zip); NumberOfEmployees on DEPARTMENT (computed by counting).
> [!check]- Answer
> Multivalued (double oval) · Composite · Derived (dashed oval).

**3.5** Employees supervise other employees. Model this.
> [!check]- Answer
> A **recursive** relationship SUPERVISION on EMPLOYEE with role names **supervisor** and **supervisee**; 1:N (one supervisor, many supervisees).

**3.6** WORKS_ON between EMPLOYEE and PROJECT is M:N and records Hours. Where does Hours go, and why?
> [!check]- Answer
> On the **relationship** WORKS_ON. Hours depends on the *combination* of employee and project, so it can't migrate to either entity.

**3.7** In (min, max) notation, EMPLOYEE participates in WORKS_FOR as (1,1) and DEPARTMENT as (0,N). Interpret.
> [!check]- Answer
> Each employee works for exactly one department (total, min 1). A department can have zero to many employees (partial, min 0).

**3.8** DEPENDENT records Dependent_name, Sex, Birthdate and only makes sense for a specific EMPLOYEE. What kind of entity, and what's the partial key?
> [!check]- Answer
> **Weak entity** owned by EMPLOYEE, with identifying relationship DEPENDENTS_OF and total participation. Partial key: **Dependent_name**.

---

## Chapter 5: Relational Data Model and Constraints

### Core ideas

| Concept | What to know |
|---|---|
| Relation | Table of values; represents facts about entities or relationships |
| Tuple / attribute / domain | Row / named column / set of atomic values (name, datatype, format) |
| Schema | R(A1, …, An). **Degree (arity)** = number of attributes |
| State | r(R) = current set of tuples. **Cardinality** = number of tuples |
| Characteristics | Tuples unordered; values atomic; no composite/multivalued attributes in the flat model |
| NULL | Unknown, exists-but-unavailable, or not applicable; makes comparisons ambiguous |
| Constraint categories | Inherent/model-based; schema-based/explicit; application-based/business rules |
| Superkey | Any attribute set that guarantees uniqueness (may have extras) |
| Key | **Minimal** superkey |
| Candidate / primary / unique key | Several candidate keys possible; one is primary; others can be declared unique |
| Entity integrity | Primary key can't be NULL |
| Referential integrity | FK must match an existing PK/CK value, or be NULL if allowed |
| Insert can violate | Domain, key, entity integrity, referential integrity |
| Delete can violate | Referential integrity only → **restrict, cascade, set null / set default** |
| Update | Changing a PK or FK behaves like delete + insert; non-key updates are usually safe |

### Practice

**5.1 (Instructor Practice 7)** STUDENT(StudentID, Email, Name, Major); StudentID and Email are each unique. Keys? Example superkey?
> [!check]- Answer
> Candidate keys: **{StudentID}** and **{Email}**. A non-minimal superkey: **{StudentID, Name}** (unique because of StudentID, but Name is redundant).

**5.2 (Instructor Practice 8)** EMPLOYEE has PK SSN and FK Dno → DEPARTMENT(Dnumber). Which constraint does each insert violate? (a) SSN = NULL, Dno = 4 (b) duplicate SSN, Dno = 4 (c) new SSN, Dno = 99 (no department 99)
> [!check]- Answer
> (a) **Entity integrity** · (b) **Key constraint** · (c) **Referential integrity**

**5.3** You delete department 5, but three EMPLOYEE tuples have Dno = 5. Which constraint is at risk, and what are the three standard responses?
> [!check]- Answer
> **Referential integrity.** Responses: **restrict/reject** the delete; **cascade** (delete the employees too); **set null** or **set default** on their Dno.

**5.4** A relation has 6 attributes and 40 tuples. Degree? Cardinality?
> [!check]- Answer
> Degree **6**, cardinality **40**.

**5.5** You insert an employee with Salary = 'abc'. Which constraint?
> [!check]- Answer
> **Domain constraint**.

**5.6** Is {SSN, Name} a key for EMPLOYEE if SSN is unique?
> [!check]- Answer
> It's a **superkey but not a key**: it isn't minimal, since SSN alone is unique.

**5.7** Why can't PHONE_NUMBERS be stored as a multivalued attribute in a relation?
> [!check]- Answer
> The flat relational model requires **atomic** values. A multivalued attribute becomes its own relation (e.g., EMP_PHONE(SSN, Phone)).

---

## Chapter 8: Relational Algebra & Relational Calculus

### Operator cheat sheet

| Operation | Symbol | Result degree | Result tuples / key rule |
|---|---|---|---|
| Select | σ<sub>cond</sub>(R) | same as R | ≤ \|R\|. σ<sub>c1</sub>(σ<sub>c2</sub>(R)) = σ<sub>c1 AND c2</sub>(R); commutative |
| Project | π<sub>attrs</sub>(R) | # listed attrs | **Removes duplicates** → ≤ \|R\| |
| Rename | ρ<sub>S(B1..Bn)</sub>(R) | same | Same tuples, new names. Needed for self-joins and to make names match |
| Union | R ∪ S | same | Union compatible; duplicates removed; commutative |
| Intersection | R ∩ S | same | Union compatible; commutative |
| Difference | R − S | same | Union compatible; **not** commutative |
| Cartesian product | R × S | deg R + deg S | \|R\| × \|S\| |
| Theta join | R ⋈<sub>cond</sub> S | deg R + deg S | = σ<sub>cond</sub>(R × S); any comparison (<, ≥, ≠ …) |
| Equijoin | R ⋈<sub>A=B</sub> S | deg R + deg S | Only `=`; **both** join columns kept |
| Natural join | R * S | deg R + deg S − shared | Joins on same-named attributes; keeps **one** copy |
| Left / right / full outer | ⟕ ⟖ ⟗ | deg R + deg S | Keeps unmatched tuples from left / right / both, padded with NULL |
| Division | R ÷ S | deg R − deg S | Values in R paired with **every** tuple of S ("for all") |
| Aggregate | <sub>G</sub>ℱ<sub>func A</sub>(R) | # group attrs + # funcs | One tuple per group; SUM, AVERAGE, MAXIMUM, MINIMUM, COUNT |
| Generalized projection | π<sub>F1..Fn</sub>(R) | n | Attributes can be expressions (Salary * 1.1) |

**Union compatibility:** same degree, and corresponding attributes have the same domains (names may differ).
**Precedence (per slides):** Project, Select, Cross Product, Join, Division, Difference, Union, Intersection. Use parentheses anyway.
**Query tree:** leaves = input relations; internal nodes = operations; root = final result.

### Practice tables (from the instructor's guide)

**EMPLOYEE**

| SSN | Name | Salary | Dno |
|---|---|---|---|
| 101 | Ana | 50000 | 5 |
| 102 | Ben | 65000 | 5 |
| 103 | Cara | 45000 | 4 |
| 104 | Dev | 70000 | 4 |
| 105 | Eli | 55000 | 1 |

**DEPARTMENT**

| Dnumber | Dname |
|---|---|
| 1 | Headquarters |
| 4 | Administration |
| 5 | Research |

**WORKS_ON**

| ESSN | Pno |
|---|---|
| 101 | 1 |
| 101 | 2 |
| 102 | 1 |
| 102 | 2 |
| 103 | 3 |
| 104 | 3 |
| 105 | 4 |

**PROJECT**

| Pnumber | Pname | Dnum |
|---|---|---|
| 1 | Alpha | 5 |
| 2 | Beta | 5 |
| 3 | Gamma | 4 |
| 4 | Delta | 1 |

> [!tip] For each drill: write the expression (if it isn't given), then draw the **full result table**, including column headers.

### Instructor's practice problems

**8.1 Selection.** Employees with Salary > 55000.
> [!check]- Answer
> σ<sub>Salary>55000</sub>(EMPLOYEE)
>
> | SSN | Name | Salary | Dno |
> |---|---|---|---|
> | 102 | Ben | 65000 | 5 |
> | 104 | Dev | 70000 | 4 |
>
> Eli (55000) is excluded: > is strict.

**8.2 Selection + projection.** Name and Salary of employees in department 5.
> [!check]- Answer
> π<sub>Name, Salary</sub>(σ<sub>Dno=5</sub>(EMPLOYEE))
>
> | Name | Salary |
> |---|---|
> | Ana | 50000 |
> | Ben | 65000 |

**8.3 Join.** Each employee's Name with their department's Dname.
> [!check]- Answer
> π<sub>Name, Dname</sub>(EMPLOYEE ⋈<sub>Dno=Dnumber</sub> DEPARTMENT)
>
> | Name | Dname |
> |---|---|
> | Ana | Research |
> | Ben | Research |
> | Cara | Administration |
> | Dev | Administration |
> | Eli | Headquarters |

**8.4 Difference.** SSNs of employees not in department 5.
> [!check]- Answer
> ALL ← π<sub>SSN</sub>(EMPLOYEE)
> D5 ← π<sub>SSN</sub>(σ<sub>Dno=5</sub>(EMPLOYEE))
> RESULT ← ALL − D5
>
> | SSN |
> |---|
> | 103 |
> | 104 |
> | 105 |

**8.5 Division.** SSNs of employees who work on ALL department 5 projects.
> [!check]- Answer
> π<sub>ESSN, Pno</sub>(WORKS_ON) ÷ ρ<sub>(Pno)</sub>(π<sub>Pnumber</sub>(σ<sub>Dnum=5</sub>(PROJECT)))
>
> Divisor = {1, 2}. 101 has 1 and 2; 102 has 1 and 2.
>
> | ESSN |
> |---|
> | 101 |
> | 102 |

**8.6 Aggregation.** Number of employees per department.
> [!check]- Answer
> <sub>Dno</sub>ℱ<sub>COUNT SSN</sub>(EMPLOYEE)
>
> | Dno | Count_SSN |
> |---|---|
> | 1 | 1 |
> | 4 | 2 |
> | 5 | 2 |

**8.7 Query tree.** π<sub>Fname, Lname, Pname</sub>((EMPLOYEE ⋈<sub>SSN=Essn</sub> WORKS_ON) ⋈<sub>Pno=Pnumber</sub> σ<sub>Plocation='Stafford'</sub>(PROJECT))
> [!check]- Answer
> ```mermaid
> graph TD
>   A["π Fname, Lname, Pname"] --> B["⋈ Pno = Pnumber"]
>   B --> C["⋈ SSN = Essn"]
>   B --> D["σ Plocation = 'Stafford'"]
>   C --> E[EMPLOYEE]
>   C --> F[WORKS_ON]
>   D --> G[PROJECT]
> ```
> Leaves are the three relations; evaluation goes bottom-up; the projection is the root.

### Extra table drills: one or more for every operation

**D1 · Select.** σ<sub>Salary ≥ 55000 AND Dno = 4</sub>(EMPLOYEE)
> [!check]- Answer
> | SSN | Name | Salary | Dno |
> |---|---|---|---|
> | 104 | Dev | 70000 | 4 |
>
> Cara is in dept 4 but earns 45000; Eli earns 55000 but is in dept 1.

**D2 · Project.** π<sub>Dno</sub>(EMPLOYEE). How many tuples?
> [!check]- Answer
> **3** tuples: 5, 4, 1. Duplicates are removed.

**D3 · Rename (self-join).** Find pairs of names of different employees in the same department, each pair listed once.
> [!check]- Answer
> π<sub>E1.Name, E2.Name</sub>(ρ<sub>E1</sub>(EMPLOYEE) ⋈<sub>E1.Dno=E2.Dno AND E1.SSN<E2.SSN</sub> ρ<sub>E2</sub>(EMPLOYEE))

> | E1.Name | E2.Name |
> |---|---|
> | Ana | Ben |
> | Cara | Dev |
>
> Without ρ you couldn't refer to "two copies" of EMPLOYEE. The `<` prevents (Ana, Ana) and duplicate (Ben, Ana).

**D4 · Union.** SSNs of employees in department 4 **or** who work on project 1.
> [!check]- Answer
> π<sub>SSN</sub>(σ<sub>Dno=4</sub>(EMPLOYEE)) ∪ π<sub>ESSN</sub>(σ<sub>Pno=1</sub>(WORKS_ON))
>
> {103, 104} ∪ {101, 102} = **101, 102, 103, 104**. (Union compatible: SSN and ESSN share a domain; result takes the left's name, SSN.)

**D5 · Intersection.** SSNs of employees in department 5 **and** earning more than 55000.
> [!check]- Answer
> π<sub>SSN</sub>(σ<sub>Dno=5</sub>(EMPLOYEE)) ∩ π<sub>SSN</sub>(σ<sub>Salary>55000</sub>(EMPLOYEE))
>
> {101, 102} ∩ {102, 104} = **102**

**D6 · Difference.** SSNs of employees who do **not** work on project 3.
> [!check]- Answer
> π<sub>SSN</sub>(EMPLOYEE) − π<sub>ESSN</sub>(σ<sub>Pno=3</sub>(WORKS_ON))
>
> {101,102,103,104,105} − {103,104} = **101, 102, 105**

**D7 · Cartesian product.** Degree and tuple count of EMPLOYEE × DEPARTMENT? How many survive σ<sub>Dno=Dnumber</sub> afterwards?
> [!check]- Answer
> Degree 4 + 2 = **6**; tuples 5 × 3 = **15**. After σ<sub>Dno=Dnumber</sub>: **5** (one per employee). That's exactly what an equijoin computes.

**D8 · Theta join.** How many tuples in EMPLOYEE ⋈<sub>Dno < Dnum</sub> PROJECT?
> [!check]- Answer
> Dnum values: 5, 5, 4, 1.
> - Ana, Ben (Dno 5): no Dnum > 5 → 0
> - Cara, Dev (Dno 4): Dnum 5, 5 → 2 each = 4
> - Eli (Dno 1): Dnum 5, 5, 4 → 3
>
> Total **7** tuples.

**D9 · Equijoin.** Degree and tuple count of EMPLOYEE ⋈<sub>SSN=ESSN</sub> WORKS_ON?
> [!check]- Answer
> Degree 4 + 2 = **6** (SSN and ESSN both kept). **7** tuples (one per WORKS_ON row).

**D10 · Natural join.** WORKS_ON and PROJECT share no attribute names. How do you natural-join them on project number, and what's the result degree?
> [!check]- Answer
> Rename first: WORKS_ON * ρ<sub>(Pno, Pname, Dnum)</sub>(PROJECT)
>
> Degree 2 + 3 − 1 = **4** (ESSN, Pno, Pname, Dnum), **7** tuples. Without the rename, * would have no common attribute and act like ×.

**D11 · Left outer join.** PROJECT ⟕<sub>Pnumber=Pno</sub> σ<sub>ESSN=101</sub>(WORKS_ON)
> [!check]- Answer
> | Pnumber | Pname | Dnum | ESSN | Pno |
> |---|---|---|---|---|
> | 1 | Alpha | 5 | 101 | 1 |
> | 2 | Beta | 5 | 101 | 2 |
> | 3 | Gamma | 4 | NULL | NULL |
> | 4 | Delta | 1 | NULL | NULL |
>
> Every project is kept; Ana only works on 1 and 2.

**D12 · Right outer join.** σ<sub>Salary>60000</sub>(EMPLOYEE) ⟖<sub>Dno=Dnumber</sub> DEPARTMENT
> [!check]- Answer
> | SSN | Name | Salary | Dno | Dnumber | Dname |
> |---|---|---|---|---|---|
> | 102 | Ben | 65000 | 5 | 5 | Research |
> | 104 | Dev | 70000 | 4 | 4 | Administration |
> | NULL | NULL | NULL | NULL | 1 | Headquarters |
>
> Every department is kept; no one in dept 1 earns over 60000.

**D13 · Full outer join.** π<sub>SSN, Name</sub>(σ<sub>Salary>60000</sub>(EMPLOYEE)) ⟗<sub>SSN=ESSN</sub> σ<sub>Pno=1</sub>(WORKS_ON)
> [!check]- Answer
> Left: {102 Ben, 104 Dev}. Right: {(101,1), (102,1)}.
>
> | SSN | Name | ESSN | Pno |
> |---|---|---|---|
> | 102 | Ben | 102 | 1 |
> | 104 | Dev | NULL | NULL |
> | NULL | NULL | 101 | 1 |
>
> **3** tuples: one match, one unmatched from each side.

**D14 · Division.** (a) SSNs of employees who work on all department 4 projects. (b) SSNs of employees who work on **every** project.
> [!check]- Answer
> (a) Divisor = {3} → **103, 104**.
> (b) Divisor = {1, 2, 3, 4} → **empty result**. Nobody works on all four. An empty result is a valid answer.

**D15 · Aggregate with grouping.** <sub>Dno</sub>ℱ<sub>SUM Salary, MAXIMUM Salary</sub>(EMPLOYEE)
> [!check]- Answer
> | Dno | Sum_Salary | Maximum_Salary |
> |---|---|---|
> | 1 | 55000 | 55000 |
> | 4 | 115000 | 70000 |
> | 5 | 115000 | 65000 |

**D16 · Aggregate without grouping.** ℱ<sub>AVERAGE Salary, COUNT SSN</sub>(EMPLOYEE)
> [!check]- Answer
> One tuple: **Average = 57000** (285000 / 5), **Count = 5**. No grouping attribute → one group for the whole relation.

**D17 · Generalized projection.** π<sub>Name, Salary * 1.10</sub>(σ<sub>Dno=4</sub>(EMPLOYEE))
> [!check]- Answer
> | Name | Salary*1.10 |
> |---|---|
> | Cara | 49500 |
> | Dev | 77000 |

**D18 · Multi-step.** Names of employees who work on at least one project controlled by the Research department. Write it as a sequence of assignments.
> [!check]- Answer
> RD ← σ<sub>Dname='Research'</sub>(DEPARTMENT) → Dnumber 5
> RP ← π<sub>Pnumber</sub>(RD ⋈<sub>Dnumber=Dnum</sub> PROJECT) → {1, 2}
> RE ← π<sub>ESSN</sub>(RP ⋈<sub>Pnumber=Pno</sub> WORKS_ON) → {101, 102}
> RESULT ← π<sub>Name</sub>(RE ⋈<sub>ESSN=SSN</sub> EMPLOYEE) → **Ana, Ben**
>
> "At least one" → joins. "All" → division. Know which the question is asking.

### Relational calculus

| | Relational algebra | Tuple relational calculus (TRC) | Domain relational calculus (DRC) |
|---|---|---|---|
| Style | Procedural: *how* (sequence of operations) | Declarative: *what* | Declarative: *what* |
| Variables | none | range over **tuples** | range over **attribute values** |
| Form | operator expressions | {t \| COND(t)} | {x1, …, xn \| COND(x1..xn)} |

- **Free vs. bound:** a variable is bound if a quantifier (∃, ∀) introduces it; otherwise it's free. Only free variables may appear left of the `|`.
- **Key identity:** (∀x)(P) ≡ NOT (∃x)(NOT P). Also: (∃x)(P) ≡ NOT (∀x)(NOT P).
- **Universal pattern:** (∀x)(NOT R(x) OR …). "For every x, either x isn't relevant, or the condition holds."
- **Safe expression:** guaranteed to return a finite result drawn from the domain of the expression. {t | NOT EMPLOYEE(t)} is **unsafe**.
- **Expressive power:** safe relational calculus = relational algebra (**relationally complete**).

**C1.** Write TRC for employees earning more than 55000 (all attributes).
> [!check]- Answer
> {t | EMPLOYEE(t) AND t.Salary > 55000} → Ben, Dev

**C2.** TRC: names of employees who work in the Research department.
> [!check]- Answer
> {e.Name | EMPLOYEE(e) AND (∃d)(DEPARTMENT(d) AND d.Dname = 'Research' AND d.Dnumber = e.Dno)} → Ana, Ben
>
> e is free; d is bound by ∃.

**C3.** TRC: names of employees who work on **every** project controlled by department 5.
> [!check]- Answer
> {e.Name | EMPLOYEE(e) AND (∀p)(NOT PROJECT(p) OR NOT (p.Dnum = 5) OR (∃w)(WORKS_ON(w) AND w.ESSN = e.SSN AND w.Pno = p.Pnumber))}
>
> Read it as: "for every tuple p, either it isn't a dept-5 project, or e works on it." → **Ana, Ben** (same as division 8.5).

**C4.** DRC: names of employees in department 4.
> [!check]- Answer
> {n | (∃s)(∃sal)(∃d)(EMPLOYEE(s, n, sal, d) AND d = 4)} → Cara, Dev

**C5 (Instructor Practice 16).** Explain the difference between relational calculus and relational algebra.
> [!check]- Answer
> Algebra is **procedural**: you give a sequence of operations describing *how* to compute the result. Calculus is **declarative/nonprocedural**: you state *what* the result must satisfy. Both have the same expressive power (for safe expressions). SQL is based mostly on TRC.

---

## Exam Traps

> [!warning] Mistakes that cost points
> - **π removes duplicates.** Count distinct values, not rows.
> - **Strict vs. non-strict:** `> 55000` excludes 55000.
> - **Equijoin keeps both join columns; natural join keeps one.** Natural join needs *matching names*; rename first if needed.
> - **R − S ≠ S − R.** Difference isn't commutative; union and intersection are.
> - **Inner joins drop unmatched tuples.** If the question says "including those with none," you need an outer join.
> - **"All / every" → division** (or ∀ in calculus). "At least one" → join.
> - **Aggregates only form groups from existing tuples.** A department with no employees won't show COUNT = 0.
> - **Union compatibility** = same degree + same domains. Names can differ.
> - **Superkey vs. key:** a key must be **minimal**.
> - **Entity integrity** (PK not NULL) vs. **referential integrity** (FK must match).
> - **Logical vs. physical independence** is named after the level that changed.
> - **Weak entity** = double rectangle, partial key dashed underline, identifying relationship double diamond, **total** participation.
> - **1:N relationship attributes** can migrate only to the **N side**; M:N attributes stay on the relationship.
> - **Derived** attribute = dashed oval; **multivalued** = double oval.

---

## Self-Test (Monday)

Cover everything above and answer from memory. Check yourself afterward.

1. Name all four ACID properties with a one-line example each.
2. Draw the three-schema architecture and label where each type of data independence applies.
3. What's the difference between DDL, DML, and DCL? Give a SQL command for each.
4. Draw an ER diagram with a weak entity, a composite attribute, a derived attribute, and an M:N relationship that has an attribute.
5. Define superkey, candidate key, and primary key, and give an example of a superkey that isn't a key.
6. List the four ways an insert can violate constraints, and the three responses to a delete that would violate referential integrity.
7. Using the practice tables, compute: π<sub>Name</sub>(σ<sub>Salary < 60000</sub>(EMPLOYEE)) − π<sub>Name</sub>(σ<sub>Dno=5</sub>(EMPLOYEE))
8. Using the practice tables, compute: <sub>Dnum</sub>ℱ<sub>COUNT Pnumber</sub>(PROJECT)
9. Write the TRC version of question 7.
10. Explain why {t | NOT EMPLOYEE(t)} is unsafe.

> [!check]- Answers to 7, 8, and 9
> **7.** Salary < 60000 → Ana, Cara, Eli. Minus dept 5 (Ana, Ben) → **Cara, Eli**.
> **8.** Dnum 1 → 1, Dnum 4 → 1, Dnum 5 → 2.
> **9.** {e.Name | EMPLOYEE(e) AND e.Salary < 60000 AND NOT (e.Dno = 5)} (works here because Name values are unique in this data).
