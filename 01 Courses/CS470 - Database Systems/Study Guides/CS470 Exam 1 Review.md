---
course: CS470
exam: Exam 1
date: 2026-10-13
chapters: [1, 2, 3, 5, 8]
tags: [cs470, exam-prep, databases, review]
---

# CS470 Exam 1 Review

A read-through review of everything on Exam 1: Chapters 1, 2, 3, 5 and 8. No questions here, just the material explained. For practice, use [[CS470 Exam 1 Prep]].

> [!summary] If you only have 10 minutes
> Read **The Big Picture** below, then jump to **Chapter 8**. It's the chapter the class spent the most time on, and the exam practice section is mostly relational algebra on tables.

---

## The Big Picture

The five chapters tell one story:

1. **Ch1:** Storing data in separate flat files causes problems. A **DBMS** solves them by centralizing the data and enforcing rules.
2. **Ch2:** A DBMS hides storage details behind layers (the **three-schema architecture**), so you can change one layer without breaking the others.
3. **Ch3:** Before building a database, you design it on paper with an **ER diagram**: entities, attributes, relationships and constraints.
4. **Ch5:** That design becomes **relations** (tables) with **keys** and **integrity constraints**.
5. **Ch8:** You query those relations with **relational algebra** (step by step, *how*) or **relational calculus** (a description of *what* you want).

```
Requirements → ER design (Ch3) → Relational schema (Ch5) → Queries (Ch8)
                     all managed by a DBMS (Ch1) with layered architecture (Ch2)
```

---

## Chapter 1: Introduction to Database Systems

### Why not just use files?

Before databases, each application kept its own files. That caused six recurring problems:

| Flat-file problem | What goes wrong |
|---|---|
| **Redundancy and inconsistency** | The same fact is stored in several files. Update one copy and miss another, and they disagree. |
| **Difficulty accessing data** | Every new question needs a new program written. |
| **Integrity problems** | Rules (like "balance ≥ 0") are buried in program code, so they're hard to find and change. |
| **Atomicity of updates** | A crash halfway through leaves data half-updated. |
| **Concurrent access** | Two users editing at once overwrite each other. |
| **Security problems** | Access rules are buried in code and hard to enforce consistently. |

### Key definitions

- **Database:** a collection of related data. It records facts with implicit meaning, represents some piece of the real world (the *miniworld* or *universe of discourse*), is logically coherent, and is built for a specific purpose.
- **DBMS:** software that lets you **define** (specify types and structures), **construct** (store the data), **manipulate** (query and update), and **share** a database, and run transactions on it.
- **Metadata:** data about the data (table definitions, types, constraints). It lives in the **catalog** (data dictionary).
- **Transaction:** a program or process that accesses the database one or more times as a single unit of work.

### Four characteristics of the database approach

1. **Self-describing.** The database stores its own definition in the catalog, so the DBMS can read it.
2. **Insulation between programs and data (data abstraction).** You can change how data is stored without rewriting the programs that use it.
3. **Multiple views.** Different users see different subsets of the data, including derived data that isn't stored.
4. **Data sharing and multiuser transactions.** Many users work at once without corrupting each other's work.

### ACID

|       | Property    | Meaning                                            | Think of…                               |
| ----- | ----------- | -------------------------------------------------- | --------------------------------------- |
| **A** | Atomicity   | All or nothing                                     | A bank transfer can't half-happen       |
| **C** | Consistency | The database moves from one valid state to another | Constraints are never left violated     |
| **I** | Isolation   | Concurrent transactions act as if they ran alone   | Two people can't both buy the last seat |
| **D** | Durability  | Once committed, a change survives failures         | Power loss after "Saved" loses nothing  |

### People

**Actors on the scene** (people who use the database):
- **DBA:** authorizes access, coordinates and monitors use, acquires resources, and owns security and response time.
- **Database designers:** decide what to store and how to structure it.
- **End users:** *casual* (occasional, different queries each time), *naive/parametric* (run the same canned transactions, like a bank teller), *sophisticated* (analysts who write their own queries), and *standalone* (personal databases).
- **System analysts:** figure out what end users need. **Application programmers:** build it.

**Workers behind the scene** (people who build the DBMS software itself): DBMS designers and implementers, tool developers, operators and maintenance staff.

### Advantages, and when not to use a DBMS

**Advantages:** controlled redundancy, restricted unauthorized access, efficient query processing, backup and recovery, multiple user interfaces, enforced integrity constraints, standards, flexibility, and up-to-date information for everyone.

**Skip the DBMS when** the application is simple and never changes, has strict real-time deadlines, runs on an embedded device with little storage, or needs only single-user access.

> [!note] Protection vs. security
> **System protection** guards against hardware and software *failures*. **Security protection** guards against unauthorized *users*.

---

## Chapter 2: Database Concepts and Architecture

### Data models

A **data model** is a set of concepts for describing a database's structure, plus the operations you can perform on it. There are three categories, from most abstract to least:

| Category | Describes | Example |
|---|---|---|
| **Conceptual** (high-level) | Data the way users think about it: entities, attributes, relationships | ER model |
| **Representational** (implementation) | Can be implemented directly, but hides disk details | Relational model (also hierarchical, network, object, NoSQL) |
| **Physical** (low-level) | Exactly how data sits on disk: record formats, indexes, access paths | Internal DBMS details |

### Schema vs. state

- The **schema** is the *description* of the database: table names, attributes, types, constraints. It's specified at design time and rarely changes.
- The **state** (also called *instance* or *snapshot*) is the *data* in the database at one moment. It changes with every insert, update and delete.
- The **initial state** is the first data loaded. A **valid state** satisfies the schema's structure and constraints.

> [!tip] Analogy
> The schema is a blank form. The state is the stack of filled-in forms right now.

### Three-schema architecture

```
External level     [View 1]   [View 2]   [View 3]     ← what each user group sees
                         \        |        /
Conceptual level    [ Whole database structure ]       ← entities, relations, constraints
                                  |
Internal level      [ Physical storage on disk ]       ← files, indexes, record layout
```

The point is to separate what users see from how data is stored. The DBMS translates (*maps*) requests between levels.

### Data independence

You can change one level without forcing changes at the level above it.

| Type | What changes | What doesn't have to change |
|---|---|---|
| **Physical** data independence | Internal schema (add an index, move files) | Conceptual schema |
| **Logical** data independence | Conceptual schema (add an attribute or table) | External schemas and the programs that use them |

> [!tip] Memory trick
> Each type is named after the level you're *changing*. Logical independence is harder to achieve, because changes to the logical structure tend to ripple into views.

### Languages

| Language | Purpose | SQL example |
|---|---|---|
| **DDL** (data definition) | Define the conceptual schema | `CREATE TABLE` |
| **SDL** (storage definition) | Define the internal schema | (mostly DBMS-specific settings) |
| **VDL** (view definition) | Define external views | `CREATE VIEW` |
| **DML** (data manipulation) | Retrieve, insert, update, delete | `SELECT`, `INSERT`, `UPDATE`, `DELETE` |
| **DCL** (data control) | Grant or revoke access | `GRANT`, `REVOKE` |

In SQL, one language covers all of these. There are two kinds of DML:
- **High-level (nonprocedural):** declarative and *set-at-a-time*. You say what you want, and one statement can touch many records. SQL is the example.
- **Low-level (procedural):** *record-at-a-time*. You loop through records yourself, usually embedded in a host language like C or Java.

### Interfaces, components and utilities

- **Interfaces:** menu-based, forms-based, graphics-based (such as QBE), natural language, keyword search, parametric (for naive users), and DBA interfaces.
- **Main DBMS components:** DDL compiler (writes into the catalog), query compiler and optimizer, runtime processor, stored data manager, buffer manager, concurrency control, and backup/recovery.
- **Utilities:** loading (bulk import), backup, file reorganization, performance monitoring, and report generation.

### Architectures

- **Centralized (legacy):** everything runs on one machine.
- **Two-tier client/server:** the server handles queries and transactions; the client handles the interface and often the business logic.
- **Three-tier (web era):** browser, then an application server (business logic, security), then the database server. This is the most common setup today because it scales well and is more secure.

DBMSs can be classified by data model, number of users, number of sites (centralized vs. distributed), cost and licensing, and purpose.

---

## Chapter 3: Entity-Relationship (ER) Model

### Where ER fits

```
Requirements → Conceptual design (ER diagram) → Logical design (relational schema) → Physical design
```

The ER model is used for **conceptual design**: a picture of the data, independent of any DBMS.

### Entities

- An **entity** is a real-world thing with independent existence (an employee, a project).
- An **entity type** is a set of entities with the same attributes. It's drawn as a **rectangle**, with the name in UPPERCASE and singular (EMPLOYEE, not Employees).
- A **strong entity** has its own key. A **weak entity** doesn't (see below).

### Attributes

| Kind | Meaning | Drawn as | Example |
|---|---|---|---|
| Simple (atomic) | Can't be divided | Oval | Salary |
| **Composite** | Made of parts | Oval with sub-ovals | Name (First, Last), Address (Street, City, Zip) |
| Single-valued | One value per entity | Oval | Birthdate |
| **Multivalued** | Several values per entity | **Double oval** | Phone numbers, college degrees |
| Stored | Actually saved | Oval | Birthdate |
| **Derived** | Calculated from others | **Dashed oval** | Age (from Birthdate) |
| **Key** | Uniquely identifies the entity | **Underlined** | SSN |
| Complex | Composite and multivalued nested together | `{ }` and `( )` notation | A set of addresses, each with parts |

Any attribute can be **NULL** when its value is unknown or doesn't apply. Each attribute has a **value set** (domain) of allowed values.

### Relationships

- A **relationship type** connects entity types. It's drawn as a **diamond**, usually named with a verb (WORKS_FOR, MANAGES).
- **Degree** is the number of entity types involved: binary (2), ternary (3), and so on.
- A **recursive relationship** connects an entity type to itself, so you need **role names** to tell the sides apart. Example: SUPERVISION on EMPLOYEE, with roles *supervisor* and *supervisee*.
- If an attribute of one entity *refers to* another entity, model it as a relationship, not an attribute.

### Constraints on relationships

**Cardinality ratio** is the *maximum* number of relationship instances an entity can be in:
- **1:1**: an employee manages at most one department, and a department has one manager.
- **1:N**: a department has many employees, and each employee is in one department.
- **M:N**: an employee works on many projects, and a project has many employees.

**Participation** is the *minimum*: does every entity have to participate?
- **Total** (drawn as a **double line**): every entity must participate. Example: every employee must work for a department. This is also called *existence dependency*.
- **Partial** (single line): some entities may not participate. Example: not every employee manages a department.

Cardinality ratio plus participation together are the **structural constraints**.

**(min, max) notation** is an alternative that writes both on each line:
- min = 0 means partial participation; min ≥ 1 means total.
- max is the most relationship instances that entity can be in.
- Example: EMPLOYEE (1,1) in WORKS_FOR means each employee works for exactly one department. DEPARTMENT (0,N) means a department can have zero or many employees.

### Relationship attributes

Sometimes an attribute belongs to the relationship itself, such as Hours on WORKS_ON or StartDate on MANAGES. Where it can live depends on the cardinality:
- **1:1:** it can move to *either* entity.
- **1:N:** it can move only to the **N side** entity (each N-side entity has just one related entity, so the value is unambiguous).
- **M:N:** it *must stay on the relationship*, because it depends on the combination of both entities.

### Weak entities

A **weak entity** can't be identified by its own attributes alone. It depends on an **owner** entity.

- Drawn as a **double rectangle**.
- Connected to its owner by an **identifying relationship**, drawn as a **double diamond**.
- Always has **total participation** in the identifying relationship.
- Has a **partial key** (drawn with a **dashed underline**) that tells it apart from other weak entities *under the same owner*.
- Its full identifier is the owner's key plus the partial key.

**Classic example:** DEPENDENT is owned by EMPLOYEE, with partial key Dependent_name. Two employees can each have a dependent named "Alice". You need the employee's SSN plus "Alice" to identify one.

**Example from the recap guide:** SECTION belongs to COURSE. SectionNumber only means something within a course, semester and year, so SECTION is weak, with partial key {SectionNumber, Semester, Year}.

### Design decisions

- An attribute that refers to another entity should become a **relationship**.
- An entity with just one attribute and one relationship may be better as an **attribute**.
- A **ternary** relationship can be turned into a weak entity with three identifying relationships, or given a surrogate key, when a tool only supports binary relationships.

### Naming conventions

Entity and relationship type names are UPPERCASE. Attribute names and role names are Capitalized. Nouns in the requirements suggest entities; verbs suggest relationships.

---

## Chapter 5: Relational Data Model and Constraints

### Vocabulary

| Formal term | Informal term |
|---|---|
| Relation | Table |
| Tuple | Row |
| Attribute | Column |
| Domain | Set of allowed atomic values for a column (a name, data type and format) |
| Relation schema R(A1, …, An) | Table definition |
| **Degree (arity)** | Number of attributes |
| Relation state r(R) | The current set of rows |
| **Cardinality** | Number of tuples |

### Characteristics of relations

- **Tuples are unordered.** A relation is a *set*, so row order means nothing.
- **Values are atomic.** No composite or multivalued attributes in a flat relation; those get split into columns or separate tables.
- **No duplicate tuples**, because it's a set.
- **NULL** can mean *unknown*, *exists but not available*, or *not applicable*. NULLs make comparisons ambiguous.

### Three categories of constraints

1. **Inherent (model-based):** built into the relational model itself, like "no duplicate tuples".
2. **Schema-based (explicit):** declared in DDL. These are domain, key, entity integrity and referential integrity constraints.
3. **Application-based (semantic, business rules):** can't be stated in the schema, so they're enforced by triggers, assertions or application code. Example: "salary can't decrease." **Transition constraints** are a type of these that limit how values may change over time (a quote can become an invoice, but an invoice can't go back to a quote).

### Keys

```
Superkey  ⊇  Key (= candidate key)  →  one is chosen as the Primary key
```

- **Superkey:** any set of attributes that guarantees no two tuples are equal. It may include extra, unnecessary attributes. The set of *all* attributes is always a superkey.
- **Key:** a **minimal** superkey. Remove any attribute and it stops being unique.
- **Candidate key:** any of the keys, when a relation has more than one.
- **Primary key:** the candidate key chosen as the main identifier (underlined). The others can be declared *unique* keys.

**Example:** STUDENT(StudentID, Email, Name, Major), where StudentID and Email are each unique.
- Candidate keys: {StudentID}, {Email}
- Superkey but not a key: {StudentID, Name}. It's unique, but Name is unnecessary.

**Natural vs. surrogate keys:** a natural key comes from the real world (SSN, ISBN). A surrogate key is generated (an auto-increment ID). Relationship tables like WORKS_ON often need a **composite** key such as (Essn, Pno).

### Integrity constraints

- **Domain constraint:** each value must come from the attribute's domain. Salary = 'abc' violates it.
- **Key constraint:** no two tuples can have the same key value.
- **Entity integrity:** the **primary key can't be NULL**, or you couldn't identify the tuple.
- **Referential integrity:** a **foreign key** value must either match an existing primary key value in the referenced table, or be NULL (if allowed).

```
EMPLOYEE(SSN, Name, Dno)            DEPARTMENT(Dnumber, Dname)
                    └── FK ──────────────→ PK
```

### What each operation can violate

| Operation | Can violate | How it's handled |
|---|---|---|
| **INSERT** | Domain, key, entity integrity, referential integrity | Reject it (or ask the user to fix it) |
| **DELETE** | **Only** referential integrity (when other tuples reference the deleted one) | **RESTRICT** (reject), **CASCADE** (also delete the referencing tuples), **SET NULL / SET DEFAULT** (change the referencing FKs) |
| **UPDATE** | Changing a PK or FK acts like a delete plus an insert, with the same risks | Updating a non-key attribute only risks a domain violation |

**Worked example** (EMPLOYEE has PK SSN and FK Dno → DEPARTMENT):
- Insert with SSN = NULL → **entity integrity** violation
- Insert with a duplicate SSN → **key** violation
- Insert with Dno = 99 when department 99 doesn't exist → **referential integrity** violation

### Transactions

A **transaction** is a set of operations that must leave the database in a valid, consistent state. That's ACID from Chapter 1 applied here.

---

## Chapter 8: Relational Algebra and Relational Calculus

### The core idea

Every relational algebra operation **takes relations in and gives a relation out**. That's why you can nest operations, chain them, and draw them as a tree.

- **Relational algebra** is **procedural**: you give the *steps* to get the answer.
- **Relational calculus** is **declarative**: you describe *what* the answer looks like.
- Safe relational calculus has the same expressive power as relational algebra (that's what *relationally complete* means). SQL is based mostly on tuple relational calculus.

### The tables used in this section

These are the instructor's practice tables, so the examples match the guide.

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

### Unary operations (one relation in)

#### SELECT: σ<sub>condition</sub>(R)

Keeps the **rows** that satisfy the condition. It's a *horizontal* filter.

- Same columns as R; the same or fewer rows.
- Conditions can use =, ≠, <, ≤, >, ≥, combined with AND, OR, NOT.
- Selections can be stacked or combined: σ<sub>A</sub>(σ<sub>B</sub>(R)) = σ<sub>B</sub>(σ<sub>A</sub>(R)) = σ<sub>A AND B</sub>(R).

σ<sub>Salary>55000</sub>(EMPLOYEE) gives Ben and Dev. Eli's 55000 doesn't count, because > is strict.

#### PROJECT: π<sub>attribute list</sub>(R)

Keeps the listed **columns**. It's a *vertical* filter.

- **Removes duplicate rows**, because the result is a set. This is the most tested detail.
- π<sub>Dno</sub>(EMPLOYEE) gives **3** rows (5, 4, 1), not 5.
- If the list includes a key, no duplicates can appear, so the row count stays the same.
- (SQL's `SELECT` keeps duplicates unless you write `DISTINCT`. Formal π always removes them.)

#### RENAME: ρ

Changes the name of a relation, its attributes, or both. The data is unchanged.

- ρ<sub>S</sub>(R) renames the relation. ρ<sub>(B1, …, Bn)</sub>(R) renames the attributes. ρ<sub>S(B1, …, Bn)</sub>(R) does both.
- You need it for **self-joins** (comparing a table with itself, such as employee and supervisor) and to make attribute names match for natural join or division.

#### Assignment: ←

Stores an intermediate result under a name, so you can write a query as a sequence of steps:

```
D5_EMPS ← σ_Dno=5(EMPLOYEE)
RESULT  ← π_Name(D5_EMPS)
```

Writing queries step by step this way is easier to get right on an exam than one long nested expression.

### Set operations

All three require **union compatibility**: both relations have the **same degree**, and corresponding attributes have **the same domains**. The names don't have to match; the result uses the first relation's names.

Let A = π<sub>SSN</sub>(σ<sub>Dno=5</sub>(EMPLOYEE)) = {101, 102} and B = π<sub>SSN</sub>(σ<sub>Salary>55000</sub>(EMPLOYEE)) = {102, 104}.

| Operation | Meaning | Result | Commutative? |
|---|---|---|---|
| **A ∪ B** | In A, in B, or both (no duplicates) | {101, 102, 104} | Yes |
| **A ∩ B** | In both | {102} | Yes |
| **A − B** | In A but not in B | {101} | **No.** B − A = {104} |

The pattern **"everyone minus the ones who do X"** is how you answer "who does NOT do X":

```
ALL ← π_SSN(EMPLOYEE)
D5  ← π_SSN(σ_Dno=5(EMPLOYEE))
RESULT ← ALL − D5            → {103, 104, 105}
```

### Binary operations

#### CARTESIAN PRODUCT: R × S

Pairs **every** row of R with **every** row of S.

- Degree = deg(R) + deg(S). Rows = |R| × |S|.
- EMPLOYEE × DEPARTMENT has degree 4 + 2 = 6 and 5 × 3 = **15** rows.
- On its own it's mostly meaningless pairings. It becomes useful when followed by a σ, which is what a join is.

#### JOIN: R ⋈<sub>condition</sub> S

A join is a **Cartesian product followed by a selection**: R ⋈<sub>c</sub> S = σ<sub>c</sub>(R × S). It combines related rows from two tables.

| Kind | Condition | Columns kept |
|---|---|---|
| **Theta join** | Any comparison (<, ≥, ≠, …) | All columns from both tables |
| **Equijoin** | Only = | All columns, so **both** join columns appear |
| **Natural join** (R * S) | = on **same-named** attributes, done automatically | Shared columns appear **once** |

EMPLOYEE ⋈<sub>Dno=Dnumber</sub> DEPARTMENT matches each employee to their department:

| SSN | Name | Salary | Dno | Dnumber | Dname |
|---|---|---|---|---|---|
| 101 | Ana | 50000 | 5 | 5 | Research |
| 102 | Ben | 65000 | 5 | 5 | Research |
| 103 | Cara | 45000 | 4 | 4 | Administration |
| 104 | Dev | 70000 | 4 | 4 | Administration |
| 105 | Eli | 55000 | 1 | 1 | Headquarters |

Notice that both Dno and Dnumber are kept, because it's an equijoin. Add π<sub>Name, Dname</sub> to get the instructor's Practice 11 answer.

**Natural join details:** it only works on attributes with the same *name*. Dno and Dnumber have different names, so to natural-join EMPLOYEE and DEPARTMENT you'd first rename: EMPLOYEE * ρ<sub>(Dno, Dname)</sub>(DEPARTMENT). If two tables share no attribute names, a natural join behaves like ×.

**Inner joins drop unmatched rows.** A project nobody works on, or an employee whose Dno matches nothing, disappears from the result. If you need to keep those rows, use an outer join.

#### DIVISION: R ÷ S

Answers **"for ALL"** questions. R ÷ S returns the values in R that are paired with **every** row in S.

- If R has attributes (X, Y) and S has (Y), the result has attributes (X).
- Read it as: "the X values that appear with *all* the Y values in S."

**Worked example: employees who work on ALL department 5 projects.**

```
Step 1. Divisor:  DEPT5(Pno) ← ρ_(Pno)(π_Pnumber(σ_Dnum=5(PROJECT)))   → {1, 2}
Step 2. Dividend: π_ESSN,Pno(WORKS_ON)
Step 3. Divide:   π_ESSN,Pno(WORKS_ON) ÷ DEPT5
```

Check each employee against {1, 2}:

| ESSN | Projects | Has both 1 and 2? |
|---|---|---|
| 101 | 1, 2 | ✅ |
| 102 | 1, 2 | ✅ |
| 103 | 3 | ❌ |
| 104 | 3 | ❌ |
| 105 | 4 | ❌ |

Result: **{101, 102}**. Note the rename in step 1: the divisor's attribute name (Pno) has to match the dividend's.

> [!tip] Choosing the operation from the wording
> - "**at least one** / **any** / **some**" → **join**
> - "**all** / **every**" → **division**
> - "**not** / **never** / **no**" → **difference**
> - "**either … or**" → **union**
> - "**both … and**" (on different conditions) → **intersection**, or one σ with AND

### Additional operations

#### Generalized projection

Projection can compute expressions, not just copy columns: π<sub>Name, Salary × 1.10</sub>(EMPLOYEE) gives each name with a 10% raise applied.

#### Aggregate functions: <sub>grouping attributes</sub> ℱ <sub>function attribute</sub>(R)

Groups rows, then summarizes each group with **SUM, AVERAGE, MAXIMUM, MINIMUM** or **COUNT**.

- **Grouping attributes go on the left** of ℱ, and the functions go on the right.
- One output row per group.
- **No grouping attribute** means the whole relation is one group, so the result is a single row.

<sub>Dno</sub>ℱ<sub>COUNT SSN</sub>(EMPLOYEE):

| Dno | Count_SSN |
|---|---|
| 1 | 1 |
| 4 | 2 |
| 5 | 2 |

ℱ<sub>AVERAGE Salary</sub>(EMPLOYEE) gives one row: 57000.

Groups only form from rows that **exist**. A department with no employees doesn't show up with COUNT = 0. To keep it, outer-join first.

**Filtering on an aggregate** (the class's "departments with more than 4 employees" exercise) takes three steps: aggregate, then σ on the count, then join back for the names.

```
EMP_COUNT(Dno, Cnt) ← Dno ℱ COUNT SSN (EMPLOYEE)
BIG ← σ_Cnt>4(EMP_COUNT)
RESULT ← π_Dname(BIG ⋈_Dno=Dnumber DEPARTMENT)
```

#### Recursive closure

Questions like "all of an employee's supervisors, at every level" need recursion. Standard relational algebra can only go a **fixed number of levels**, one join per level, so it can't express unlimited-depth recursion.

### Outer joins

These keep rows that have no match, filling the missing side with **NULL**.

| Join | Keeps unmatched rows from |
|---|---|
| **Left** outer ⟕ | the left relation |
| **Right** outer ⟖ | the right relation |
| **Full** outer ⟗ | both relations |

**Example:** PROJECT ⟕<sub>Pnumber=Pno</sub> σ<sub>ESSN=101</sub>(WORKS_ON). Every project is kept, and the ones Ana doesn't work on get NULLs.

| Pnumber | Pname | Dnum | ESSN | Pno |
|---|---|---|---|---|
| 1 | Alpha | 5 | 101 | 1 |
| 2 | Beta | 5 | 101 | 2 |
| 3 | Gamma | 4 | NULL | NULL |
| 4 | Delta | 1 | NULL | NULL |

**Useful trick from class:** to find employees who *don't* manage a department, left-outer-join EMPLOYEE to DEPARTMENT on SSN = Mgr_ssn, then keep the rows where the department side is NULL. You get the same answer with the difference method.

### Query trees

A query tree is a relational algebra expression drawn as a tree:
- **Leaves** are the input relations.
- **Internal nodes** are operations.
- The **root** is the final operation (usually a π).
- It's evaluated **bottom-up**: an operation runs once its children's results are ready.

For π<sub>Fname, Lname, Pname</sub>((EMPLOYEE ⋈<sub>SSN=Essn</sub> WORKS_ON) ⋈<sub>Pno=Pnumber</sub> σ<sub>Plocation='Stafford'</sub>(PROJECT)):

```
                π Fname, Lname, Pname
                         |
                  ⋈ Pno = Pnumber
                 /               \
        ⋈ SSN = Essn        σ Plocation='Stafford'
         /        \                  |
   EMPLOYEE    WORKS_ON           PROJECT
```

Doing the σ before the join keeps the intermediate results small. That's the main idea behind query optimization.

### Operator precedence

From the slides, highest first: **Project, Select, Cross Product, Join, Division, Difference, Union, Intersection.** On an exam, use parentheses anyway.

### Relational calculus

#### Tuple relational calculus (TRC)

Form: **{ t | COND(t) }**, meaning "the set of tuples t for which COND is true."

- **t** is a *tuple variable* that ranges over the rows of a relation.
- To return only some attributes: {t.Name, t.Salary | …}

A formula is built from **atoms**:
1. **R(t)**: t is a tuple in relation R.
2. **t.A op s.B**: compare two attributes.
3. **t.A op c**: compare an attribute with a constant.

Atoms are combined with AND, OR and NOT, plus **quantifiers**:
- **∃t** ("there exists a t such that…"). Use it to bring in another table, much like a join.
- **∀t** ("for every t…"). Use it for "all" questions, much like division.

**Free vs. bound variables:** a variable introduced by ∃ or ∀ is **bound**. Any other variable is **free**. Only free variables can appear to the left of the `|`.

**Examples:**

Employees earning over 55000:
```
{ t | EMPLOYEE(t) AND t.Salary > 55000 }
```

Names of employees in the Research department (∃ acts like a join):
```
{ e.Name | EMPLOYEE(e) AND (∃d)( DEPARTMENT(d) AND d.Dname = 'Research' AND d.Dnumber = e.Dno ) }
```

Employees who work on every department 5 project (∀ acts like division):
```
{ e.Name | EMPLOYEE(e) AND
  (∀p)( NOT PROJECT(p) OR NOT (p.Dnum = 5) OR
        (∃w)( WORKS_ON(w) AND w.ESSN = e.SSN AND w.Pno = p.Pnumber ) ) }
```
Read it as: "for every tuple p, either it isn't a department 5 project, or e works on it."

**Equivalences worth knowing:**
- (∀x)(P) ≡ NOT (∃x)(NOT P)
- (∃x)(P) ≡ NOT (∀x)(NOT P)
- P → Q (if P then Q) ≡ NOT P OR Q. That's why the ∀ example uses NOT … OR.

**Safe expressions:** an expression is **safe** if it's guaranteed to return a finite answer using only values that appear in the database or the query. {t | NOT EMPLOYEE(t)} is **unsafe**: it asks for everything in the universe that isn't an employee.

**SQL connection:** SQL's SELECT–FROM–WHERE mirrors TRC. FROM declares the tuple variables, WHERE is the condition, and SELECT lists the attributes to return.

#### Domain relational calculus (DRC)

Variables range over **single attribute values** rather than whole tuples:

```
{ x1, x2, …, xn | COND(x1, …, xn, …) }
```

You list one variable per column position. For EMPLOYEE(SSN, Name, Salary, Dno), the names of employees in department 4 are:

```
{ n | (∃s)(∃sal)(∃d)( EMPLOYEE(s, n, sal, d) AND d = 4 ) }
```

**QBE (Query By Example)** is a graphical query language based on DRC. You fill in a table skeleton: `P.` means "print this column," and `_x` is an example variable.

| | Relational algebra | TRC | DRC |
|---|---|---|---|
| Style | Procedural (how) | Declarative (what) | Declarative (what) |
| Variables | none | whole tuples | single values |
| Linked to | query trees and optimization | SQL | QBE |

---

## One-Page Summary

| Topic | Remember |
|---|---|
| Flat files | Redundancy and inconsistency, hard access, integrity, atomicity, concurrency, security |
| DBMS | Define, construct, manipulate, share |
| Database approach | Self-describing, program-data insulation, multiple views, sharing |
| ACID | All-or-nothing · valid states · act alone · survives crashes |
| Schema vs. state | Description vs. current data |
| Three schemas | External (views) · conceptual (whole DB) · internal (storage) |
| Independence | Physical = change internal · logical = change conceptual |
| DML | High-level = declarative, set-at-a-time · low-level = procedural, record-at-a-time |
| ER shapes | Rectangle = entity · double rectangle = weak · diamond = relationship · double diamond = identifying · oval = attribute · double oval = multivalued · dashed oval = derived · underline = key · dashed underline = partial key · double line = total |
| Relationship attributes | 1:1 → either side · 1:N → N side · M:N → stays on the relationship |
| Keys | Superkey ⊇ key (minimal) → candidate keys → one primary |
| Integrity | Entity = PK not NULL · referential = FK matches or is NULL |
| Violations | Insert: all four · delete: referential only (restrict / cascade / set null) |
| σ / π | Rows / columns (π removes duplicates) |
| Set operations | Need union compatibility; − isn't commutative |
| × | Degrees add, rows multiply |
| Joins | Theta: any comparison · equijoin: =, both columns kept · natural: same names, one copy kept |
| Outer joins | Keep unmatched rows from left / right / both, padded with NULL |
| ÷ | "All / every" |
| ℱ | Grouping on the left; one row per group |
| Calculus | Declarative; TRC uses tuple variables (→ SQL), DRC uses value variables (→ QBE); ∀P ≡ ¬∃¬P; safe = finite |
