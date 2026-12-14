---
course: CS470
exam: Final (comprehensive)
chapters: [1, 2, 3, 5, 6, 7, 8, 9, 14, 16, 17, 18, 20]
tags: [cs470, exam-prep, databases, review, final]
---

# CS470 Final Review

Everything on the comprehensive final, based on the instructor's **CS 470 Comprehensive Final Exam Study Guide & Practice**. Part 1 is a read-through refresher of every topic on the guide. Part 2 has every practice question from the guide, with answers hidden in collapsed callouts (click the callout to open it).

Deeper notes live in the lecture files: [[Ch1 - Introduction]] · [[Ch2 - DB Architecture]] · [[Ch3 - ER Model]] · [[Ch5 - Relational Model]] · [[Ch6 - SQL]] · [[Ch7 - More SQL]] · [[Ch8 - Relational Algebra]] · [[Ch9 - Relational DB Design]] · [[Ch14 - Normalization]] · [[Ch16 - Disk Storage, Basic File Structures, and Hashing]] · [[Ch18 - Algorithms for Query Processing and Optimization]] · [[Ch20 - Introduction to Transaction Processing]]. The earlier exam material is also in [[CS470 Exam 1 Review]].

> [!summary] What the final covers (from the instructor's guide)
> | Review unit | What you should be able to do |
> |---|---|
> | Chs. 1–6 | DBMS, architecture, ER cardinality, keys, FKs, SQL DDL |
> | Chs. 7–9 | Joins, aggregates, EXISTS, relational algebra, ER mapping |
> | Ch. 14 | FDs, 1NF/2NF, BCNF versus 3NF, update anomalies |
> | Ch. 16 | Buffer pages, RAID, SAN, heaps, blocking factor |
> | Ch. 18 | Clustering/B+-tree indexes, join methods, optimization |
> | Ch. 20 | ACID, dirty/unrepeatable reads, schedules, serializability |

> [!tip] The written problems are the big-ticket items
> The practice set has nine written problems: two SQL queries, one relational algebra expression, two ER-to-relational mappings, two normalization problems, one blocking-factor calculation, and one serializability test. If time is short, make sure you can do each of those by hand. The [[#Quick Reference Sheet]] at the end of Part 1 has every rule and formula on one screen.

---

# Part 1: Refresher

## 1. Database Foundations and Architecture (Ch. 1–2)

### Why a DBMS?

Before databases, every application kept its own files. The same fact got stored in several places, and when one copy was changed and another wasn't, the copies disagreed. A **DBMS** (database management system) fixes this by managing related data with **shared definitions**, **integrity constraints**, and **access controls**. Because everyone works from one controlled copy, it limits duplicated and inconsistent facts.

The six flat-file problems a DBMS solves:

| Flat-file problem | What goes wrong |
|---|---|
| Redundancy and inconsistency | The same fact is stored in several files and the copies drift apart. |
| Difficulty accessing data | Every new question needs a new program. |
| Integrity problems | Rules (like "balance ≥ 0") are buried in code. |
| Atomicity of updates | A crash halfway through leaves data half-updated. |
| Concurrent access | Two users editing at once overwrite each other. |
| Security problems | Access rules are scattered and hard to enforce. |

**Key definitions**

- **Database:** a collection of related data that represents some part of the real world (the *miniworld*).
- **DBMS:** software to **define**, **construct**, **manipulate**, and **share** a database.
- **Metadata:** data about the data (table definitions, types, constraints), stored in the **catalog**.
- **Transaction:** a program or process that accesses the database as one logical unit of work.

**Four characteristics of the database approach:** it's self-describing (the catalog), it insulates programs from data (data abstraction), it supports multiple views, and it supports data sharing with multiuser transactions.

**When not to use a DBMS:** a simple application that never changes, strict real-time deadlines, embedded devices with little storage, or single-user access only.

### Schema vs. instance (state)

- The **schema** describes the structure and constraints: table names, attributes, types, keys. It rarely changes.
- The **instance** (also called the **state** or snapshot) is the actual data at a particular moment. It changes with every insert, update, and delete.

> [!tip] Analogy
> The schema is a blank form. The instance is the stack of filled-in forms right now.

### Three-schema architecture and data independence

```
External level     [View 1]   [View 2]   [View 3]     ← what each user group sees
                         \        |        /
Conceptual level    [ Whole database structure ]       ← tables, relationships, constraints
                                  |
Internal level      [ Physical storage on disk ]       ← files, indexes, record layout
```

**Data independence** means you can change one level without forcing changes at the level above.

| Type | What you change | What does NOT have to change | Example |
|---|---|---|---|
| **Physical** data independence | Storage: where pages live on disk, file organization, adding an index | The conceptual tables and the queries | DBA moves table pages to a new disk; apps unchanged |
| **Logical** data independence | The conceptual schema: add a column or table | External views and the programs that use them (the unaffected ones) | Add a `Phone` column; existing reports keep working |

> [!tip] Memory trick
> Each type is named after the level you're *changing*. Physical = storage changes. Logical = table-structure changes. Logical independence is harder to achieve.

### Languages and architectures (quick review)

- **DDL** defines the schema (`CREATE TABLE`), **DML** manipulates data (`SELECT`, `INSERT`, `UPDATE`, `DELETE`), **VDL** defines views (`CREATE VIEW`), **DCL** controls access (`GRANT`, `REVOKE`). SQL covers all of them.
- **Two-tier client/server:** client plus database server. **Three-tier:** browser, application server, database server. Three-tier is the common modern setup.

---

## 2. ER Modeling and Relational Rules (Ch. 3 and 5)

### ER basics

| ER construct | Drawn as | Example |
|---|---|---|
| Entity type | Rectangle | EMPLOYEE |
| Weak entity | Double rectangle | DEPENDENT |
| Attribute | Oval | Salary |
| Key attribute | Underlined | SSN |
| Multivalued attribute | Double oval | PhoneNumbers |
| Derived attribute | Dashed oval | Age |
| Relationship | Diamond | WORKS_FOR |
| Identifying relationship | Double diamond | HAS_DEPENDENT |

### Cardinality ratios

Cardinality is the **maximum** number of relationship instances an entity can participate in.

| Ratio | Meaning | Example |
|---|---|---|
| **1:1** | Each side relates to at most one on the other side | An employee manages at most one department; each department has one manager |
| **1:N** | One on the "1" side relates to many on the "N" side; each N-side entity relates to one | One LIBRARY_BRANCH holds many BOOK_COPYs; each copy belongs to one branch |
| **M:N** | Both sides can relate to many | A READER subscribes to many MAGAZINEs; a magazine has many readers |

**How to read a cardinality question:** Ask the question twice, once from each side. "How many copies can one branch have?" Many. "How many branches can one copy belong to?" One. Many on one side and one on the other is **1:N**. Many both ways is **M:N**.

**Participation** is the **minimum**: **total** (double line, every entity must participate) or **partial** (single line, some may not). In (min, max) notation, min = 0 means partial and min ≥ 1 means total.

**Relationship attributes:** On a 1:1 they can move to either entity. On a 1:N they can move to the N side. On an M:N they **must stay on the relationship**, because the value depends on the combination (Hours on WORKS_ON, Quantity on a purchase line, JoinDate on a club membership).

**Weak entities** have no key of their own. They're identified by the owner's key plus a **partial key**, and always have total participation in the identifying relationship. Example: DEPENDENT identified by (Essn, Dependent_name).

### Keys

```
Superkey  ⊇  Candidate key (= minimal superkey)  →  one chosen as the Primary key
```

- **Superkey:** any set of attributes that uniquely identifies a row. It may contain extra attributes.
- **Candidate key:** a **minimal** superkey. Remove any attribute and it's no longer unique.
- **Primary key:** the candidate key you choose as the main identifier.
- **Composite key:** a key with more than one attribute. In REGISTRATION(StudentNo, WorkshopNo, Status), if the pair is unique but neither part is unique alone, (StudentNo, WorkshopNo) is a **composite candidate key**.
- **Prime attribute:** an attribute that is part of *any* candidate key. **Nonprime** attributes are in no candidate key. (These two terms matter in normalization.)

### Integrity constraints

| Constraint | Rule | Violation example |
|---|---|---|
| Domain | Values come from the attribute's domain | Salary = 'abc' |
| Key | No two rows share a key value | Duplicate SSN |
| **Entity integrity** | The primary key can't be NULL | Insert with SSN = NULL |
| **Referential integrity** | A non-NULL foreign key must match an existing primary key in the referenced (parent) table | ORDER.CustomerID = 999 when no customer 999 exists |

So if `ORDER.CustomerID` references `CUSTOMER.CustomerID` and is NOT NULL, the only valid value is **an existing value in CUSTOMER.CustomerID**.

**What each operation can violate:** INSERT can violate all four. DELETE can only violate referential integrity (when children still point at the deleted parent). UPDATE of a key or FK acts like a delete plus an insert.

---

## 3. SQL Definition, Joins, and Aggregation (Ch. 6–7)

### DDL: creating and changing tables

```sql
CREATE TABLE DEPARTMENT (
    DeptID    INT          PRIMARY KEY,
    DeptName  VARCHAR(30)  NOT NULL UNIQUE
);

CREATE TABLE EMPLOYEE (
    EmpID     INT          PRIMARY KEY,
    Name      VARCHAR(40)  NOT NULL,
    Salary    DECIMAL(10,2) CHECK (Salary > 0),
    DeptID    INT          NOT NULL,
    FOREIGN KEY (DeptID) REFERENCES DEPARTMENT(DeptID)
        ON DELETE CASCADE
        ON UPDATE CASCADE
);
```

| Statement | What it does |
|---|---|
| `CREATE TABLE` | Defines a new table |
| `ALTER TABLE` | Changes an existing table's definition. `ALTER TABLE CUSTOMER ADD Phone VARCHAR(20);` adds a column (existing rows get NULL or the DEFAULT) |
| `DROP TABLE` | Removes the table itself (`DELETE` only removes rows) |
| `UPDATE` | Changes data values in existing rows, not the table structure |
| `INSERT` | Adds rows |

**Common constraints:** `NOT NULL`, `DEFAULT`, `CHECK`, `PRIMARY KEY` (implies NOT NULL and unique), `UNIQUE` (alternate key), `FOREIGN KEY ... REFERENCES`.

**Referential actions** (what happens to child rows when the parent changes):

| Action | Effect on referencing child rows |
|---|---|
| `RESTRICT` / `NO ACTION` (default) | Reject the delete/update |
| **`ON DELETE CASCADE`** | **Delete the child rows that reference the deleted parent** |
| `SET NULL` | Set the child FK to NULL |
| `SET DEFAULT` | Set the child FK to its default value |

### SELECT: clause order and what each clause does

**Write SQL in this order:**

```sql
SELECT ... FROM ... JOIN ... ON ... WHERE ... GROUP BY ... HAVING ... ORDER BY ... ;
```

**The DBMS evaluates it (conceptually) in this order:** FROM/JOIN → WHERE → GROUP BY → HAVING → SELECT → ORDER BY.

| Clause | Job |
|---|---|
| `WHERE` | Filters **input rows** before grouping. **No aggregates allowed here.** |
| `GROUP BY` | Creates groups. Every non-aggregate column in SELECT must be in GROUP BY. |
| `HAVING` | Filters **groups** using aggregate results (`HAVING SUM(Hours) > 100`). |
| `ORDER BY` | Sorts the output (`ASC` default, `DESC` for highest first). |
| `EXISTS` | Tests whether a subquery returns **any rows at all**. |

> [!warning] WHERE vs. HAVING
> If the condition uses `SUM`, `AVG`, `COUNT`, `MAX`, or `MIN`, it goes in **HAVING**. `WHERE SUM(Hours) > 100` is an error.

### Joins

| Join | Keeps |
|---|---|
| `INNER JOIN` (or just `JOIN`) | Only rows with a match in both tables |
| **`LEFT JOIN`** (LEFT OUTER JOIN) | **Every row of the left table**, with NULLs on the right where there's no match |
| `RIGHT JOIN` | Every row of the right table |
| `FULL OUTER JOIN` | Every row from both |
| `CROSS JOIN` | Every combination (Cartesian product) |
| `NATURAL JOIN` | Inner join on all same-named columns |

**To keep every STORE even when it has no SALES:** put STORE on the left: `STORE LEFT JOIN SALES`. (`SALES LEFT JOIN STORE` would keep every sale instead.)

### Aggregates and the COUNT trap

| Function | Counts / computes |
|---|---|
| `COUNT(*)` | All rows, including rows full of NULLs |
| `COUNT(col)` | Non-NULL values in `col` |
| `COUNT(DISTINCT col)` | Distinct non-NULL values |
| `SUM`, `AVG`, `MAX`, `MIN` | Ignore NULLs |

> [!important] Counting zero matches as zero
> After a LEFT JOIN, an unmatched left row still produces **one row** with NULLs on the right. `COUNT(*)` counts that row and gives **1**. `COUNT(right_table.ID)` skips the NULL and gives **0**. So use **`COUNT(right_table.ID)`**, not `COUNT(*)`.

**Worked example: number of courses per instructor, including instructors with none**

```sql
SELECT I.InstructorName, COUNT(C.CourseID) AS NumCourses
FROM INSTRUCTOR I
LEFT JOIN COURSE C ON C.InstructorID = I.InstructorID
GROUP BY I.InstructorID, I.InstructorName
ORDER BY NumCourses DESC;
```

**Worked example: averages with a group filter**

```sql
SELECT D.DeptName, AVG(E.Salary) AS AvgSalary
FROM DEPARTMENT D
JOIN EMPLOYEE E ON E.DeptID = D.DeptID
WHERE E.Salary IS NOT NULL          -- row filter (optional here)
GROUP BY D.DeptID, D.DeptName
HAVING AVG(E.Salary) > 60000        -- group filter
ORDER BY AvgSalary DESC;
```

### Subqueries and EXISTS

```sql
-- Customers with at least one invoice (correlated EXISTS)
SELECT C.CustomerName
FROM CUSTOMER C
WHERE EXISTS (SELECT * FROM INVOICE I WHERE I.CustomerID = C.CustomerID);

-- Customers with no invoices
SELECT C.CustomerName
FROM CUSTOMER C
WHERE NOT EXISTS (SELECT * FROM INVOICE I WHERE I.CustomerID = C.CustomerID);
```

- A **correlated** subquery refers to the outer row (`C.CustomerID`), so it's re-evaluated for each outer row.
- `EXISTS` is TRUE if the subquery returns **one or more rows**. It doesn't care what the rows contain.
- `IN` checks membership in a set. `> ALL (...)` means greater than every value; `> ANY (...)` means greater than at least one.

### NULL rules

- Use `IS NULL` / `IS NOT NULL`, never `= NULL`.
- Any comparison with NULL is UNKNOWN, and WHERE only keeps rows that are TRUE.

### Views (quick review)

`CREATE VIEW name AS SELECT ...` defines a virtual table. Querying it works like querying a table. `WITH CHECK OPTION` blocks updates through the view that would fall outside the view's WHERE condition.

---

## 4. Relational Algebra (Ch. 8)

Every operation takes relations in and returns a relation, so operations can be nested.

| Operation | Symbol | What it does | SQL analogy |
|---|---|---|---|
| **Selection** | $\sigma_{condition}(R)$ | Keeps **rows** that match (horizontal filter) | `WHERE` |
| **Projection** | $\pi_{attributes}(R)$ | Keeps **columns** (vertical filter), removes duplicate rows | `SELECT DISTINCT cols` |
| **Join** | $R \bowtie_{condition} S$ | Combines related tuples on a matching key; equals $\sigma_c(R \times S)$ | `JOIN ... ON` |
| Cartesian product | $R \times S$ | Every pairing; degree adds, row counts multiply | `CROSS JOIN` |
| Rename | $\rho$ | Renames a relation or its attributes | `AS` |
| Union / Intersection / Difference | $\cup$ / $\cap$ / $-$ | Set operations; need union-compatible relations | `UNION` / `INTERSECT` / `EXCEPT` |
| Division | $R \div S$ | "For **all**" questions | `NOT EXISTS ... NOT EXISTS` |
| Aggregate | ${}_{G}\mathcal{F}_{f(A)}(R)$ | Group by G, compute f(A) | `GROUP BY` |
| Left / right / full outer join | ⟕ ⟖ ⟗ | Keep unmatched rows, pad with NULL | `LEFT/RIGHT/FULL JOIN` |

> [!tip] Selection vs. projection
> **σ (sigma) = rows** ("s" for **s**elect rows). **π (pi) = columns** ("p" for **p**ick columns). Only keeping EmployeeID and Salary is $\pi_{EmployeeID, Salary}(EMPLOYEE)$.

### The standard pattern: select, join, project

To answer "names of X where condition on table A and condition on table B":

1. **Select** early on each table (keeps intermediate results small).
2. **Join** on the matching key.
3. **Project** the columns you want last.

**Worked example:** names of employees earning over 60000 in the Research department, using EMPLOYEE(EmpID, Fname, Lname, Salary, DeptID) and DEPARTMENT(DeptID, DeptName):

$$\pi_{Fname,\ Lname}\Big(\sigma_{Salary>60000}(EMPLOYEE)\ \bowtie_{EMPLOYEE.DeptID = DEPARTMENT.DeptID}\ \sigma_{DeptName='Research'}(DEPARTMENT)\Big)$$

Or step by step with assignment:

```
RICH     ← σ Salary>60000 (EMPLOYEE)
RESEARCH ← σ DeptName='Research' (DEPARTMENT)
BOTH     ← RICH ⋈ RICH.DeptID = RESEARCH.DeptID RESEARCH
RESULT   ← π Fname, Lname (BOTH)
```

**Wording to operation:** "at least one / some" → join. "All / every" → division. "Not / never" → difference. "Either/or" → union. "Both" → intersection.

---

## 5. ER-to-Relational Mapping (Ch. 9)

### The mapping steps

| Step | ER construct | Becomes |
|---|---|---|
| 1 | Regular (strong) entity | A table with its own PK. Composite attributes become their component columns. |
| 2 | Weak entity | A table whose PK = owner's PK (as FK) + partial key |
| 3 | 1:1 relationship | FK on one side, preferably the side with **total participation** |
| 4 | **1:N relationship** | **FK on the N side**, referencing the 1 side's PK. Relationship attributes go on the N side too. |
| 5 | **M:N relationship** | **A new associative (bridge) table** with FKs to both entities. The two FKs together usually form the PK. Relationship attributes go here. |
| 6 | Multivalued attribute | A new table: (owner PK, value), both together as the PK |
| 7 | N-ary relationship | A new table with FKs to all participating entities |

> [!warning] Never store several IDs in one field
> Putting "101, 205, 330" in a single `ItemIDs` column breaks 1NF and makes joins impossible. An M:N relationship always gets its own bridge table, one row per pairing.

### Worked example

**Scenario:** Each PATIENT(PatientID, PatientName) has exactly one primary DOCTOR(DoctorID, DoctorName), and a doctor has many patients (1:N). Patients and MEDICATIONs(MedID, MedName) are M:N through PRESCRIBED, which records Dosage.

```
DOCTOR(DoctorID PK, DoctorName)
PATIENT(PatientID PK, PatientName, DoctorID FK → DOCTOR.DoctorID)
MEDICATION(MedID PK, MedName)
PRESCRIBED(PatientID PK/FK → PATIENT.PatientID,
           MedID     PK/FK → MEDICATION.MedID,
           Dosage)
```

**Explain it using PK, FK, and cardinality:** DOCTOR to PATIENT is 1:N, so DoctorID goes into PATIENT as a foreign key (the N side). PATIENT to MEDICATION is M:N, so it becomes the PRESCRIBED bridge table. Its composite primary key is (PatientID, MedID), and each part is also a foreign key. Dosage describes one patient–medication pairing, so it lives in the bridge.

### Repeated relationships (when the bridge key needs a third column)

If the same pair can occur more than once, the two FKs alone aren't unique. Add the attribute that distinguishes the repeats to the PK. Example: a student can take the same course in different semesters, so TAKES gets PK (StudentID, CourseID, Semester). (Alternatively, use a surrogate key like EnrollmentID, but the textbook answer adds the distinguishing attribute.)

---

## 6. Functional Dependencies and Normalization (Ch. 14)

### Update anomalies (why we normalize)

When a table mixes facts about more than one thing, duplicated data causes three anomalies:

| Anomaly | What happens | Example |
|---|---|---|
| **Update** | A duplicated fact must be changed in many rows; missing one leaves the copies inconsistent | An instructor's office appears in 400 rows; changing only 399 leaves disagreement |
| **Insertion** | You can't add one fact without also inventing another | You can't record a new course title until someone enrolls in it |
| **Deletion** | Removing one fact unintentionally removes another | Deleting the only offering of a course erases the only copy of its title |

### Functional dependencies

**X → Y** means: whenever two rows agree on X, they must agree on Y. X is the **determinant**.

- **Trivial FD:** Y is a subset of X, like (A, B) → A. Always true, never interesting.
- **Full dependency:** Y depends on the *whole* key.
- **Partial dependency:** a nonprime attribute depends on only **part** of a composite candidate key. Only possible when the key is composite.
- **Transitive dependency:** Key → B → C, where B is not a key. C depends on the key only *through* a nonkey attribute. Example: TaskID → DeptID → DeptPhone, so TaskID → DeptPhone is transitive through DeptID.

**Inference rules (Armstrong's axioms) you may need to reason about FDs:**
- **Reflexive:** if Y ⊆ X, then X → Y (trivial FDs).
- **Augmentation:** if X → Y, then XZ → YZ.
- **Transitive:** if X → Y and Y → Z, then X → Z.
- Derived: **decomposition** (X → YZ gives X → Y and X → Z) and **union** (X → Y and X → Z give X → YZ).
- **Closure X⁺:** everything X determines. If X⁺ contains every attribute, X is a superkey. That's how you test a candidate key.

See also [[CS470 Exam 2 Prep]] for the normalization drill set.

### The normal forms

| Normal form | Rule | Violation looks like |
|---|---|---|
| **1NF** | Every field holds one **atomic** value; no repeating groups or lists in a field | `PhoneNumbers = '555-1234, 555-9876'` |
| **2NF** | 1NF, and every **nonprime** attribute is **fully** dependent on **every** candidate key (no partial dependencies) | Key (EmpID, JobID) with EmpID → EmpName |
| **3NF** | 2NF, and no nonprime attribute is **transitively** dependent on a key. Formally: for every nontrivial FD X → A, either X is a superkey **or** A is a prime attribute | EquipmentID → VendorID → VendorName |
| **BCNF** | For every nontrivial FD X → A, **X is a superkey**. No exception for prime attributes. | Instructor → Course when Instructor isn't a superkey |

> [!important] BCNF vs. 3NF
> BCNF is **stricter**. Every BCNF table is also in 3NF, but a 3NF table is not always BCNF. The difference is the 3NF exception: 3NF allows X → A when A is a *prime* attribute even if X isn't a superkey. BCNF does not allow that.
>
> Classic case: TEACH(Student, Course, Instructor) with {Student, Course} → Instructor and Instructor → Course. Course is prime (part of the key {Student, Course}), so Instructor → Course is allowed in 3NF. But Instructor isn't a superkey, so it violates BCNF. Decomposing to BCNF can lose a dependency, which is why 3NF is sometimes preferred.

### How to normalize, step by step

1. **Find the candidate key(s).** Underline them.
2. **1NF check:** are all values atomic? If a field holds a list, split it into rows or a separate table.
3. **2NF:** if the key is composite, look for FDs whose left side is **part** of the key. Each one becomes its own table (the partial key becomes that table's PK), and the attributes it determines move with it. What's left (attributes depending on the whole key) stays with the composite key.
4. **3NF:** look for FDs where a **nonkey** attribute determines another nonkey attribute. Move the dependent attributes into a new table keyed by that determinant, and leave the determinant behind as a foreign key.
5. **Name the PK and FK in every final table.**

> [!warning] Only go as far as the question asks
> If the question says "produce 2NF tables" or "do not normalize to 3NF", stop after removing partial dependencies, even if a transitive dependency is still visible. The instructor's own answer leaves GuestID → GuestName inside the 2NF table on purpose.

### Worked example (both steps)

ENROLL(StudentID, CourseID, StudentName, CourseTitle, InstructorID, InstructorOffice, Grade), key (StudentID, CourseID).

FDs: StudentID → StudentName; CourseID → CourseTitle, InstructorID; InstructorID → InstructorOffice; (StudentID, CourseID) → Grade.

**Partial dependencies:** StudentID → StudentName and CourseID → CourseTitle, InstructorID (and InstructorOffice through InstructorID).

**2NF:**

```
STUDENT(StudentID PK, StudentName)
COURSE(CourseID PK, CourseTitle, InstructorID, InstructorOffice)
ENROLLMENT(StudentID PK/FK → STUDENT, CourseID PK/FK → COURSE, Grade)
```

**3NF** (COURSE still has CourseID → InstructorID → InstructorOffice, a transitive dependency):

```
STUDENT(StudentID PK, StudentName)
COURSE(CourseID PK, CourseTitle, InstructorID FK → INSTRUCTOR)
INSTRUCTOR(InstructorID PK, InstructorOffice)
ENROLLMENT(StudentID PK/FK → STUDENT, CourseID PK/FK → COURSE, Grade)
```

Now each instructor's office is stored once, so the "399 of 400 rows" update anomaly can't happen.

**Higher forms (lower priority):** 4NF removes multivalued dependencies (independent multivalued facts in one table). 5NF removes join dependencies. **Denormalization** deliberately re-adds redundancy for read performance.

---

## 7. Storage and File Organization (Ch. 16)

### Memory hierarchy and disks

RAM is fast but volatile. Disk (HDD/SSD) is persistent but thousands of times slower, so **every database algorithm is measured in disk block reads and writes**. HDD access time = seek time + rotational delay + transfer time, and seek time dominates.

### Buffer management

The DBMS keeps disk pages in a **buffer pool** in memory. Each buffer frame has:

| Field | Meaning |
|---|---|
| **Pin count** | How many current users need the page. It can't be evicted while pinned. |
| **Dirty bit** | Set to 1 when the cached page has been **modified** and now differs from the copy on disk. A dirty page must be **written back (flushed)** before it's evicted. |

Replacement policies: LRU, Clock (an LRU approximation), FIFO. DBMSs use their own buffer manager because they know the access patterns (for example, MRU works better than LRU for repeated sequential scans).

### RAID

| Level | Technique | Survives | Notes |
|---|---|---|---|
| RAID 0 | Striping only | 0 failures | Fastest, no redundancy |
| **RAID 1** | **Mirroring** (exact copy on a second disk) | 1 failure | 2× storage cost |
| RAID 5 | Striping + distributed parity | 1 failure | Common for databases, needs ≥ 3 disks |
| RAID 6 | Striping + dual parity | 2 failures | Needs ≥ 4 disks |
| RAID 10 | Mirror, then stripe | 1 per mirror pair | Fast and robust, expensive |

### SAN

A **storage area network (SAN)** is a dedicated storage network (fabric) that connects many application servers to centrally managed disk arrays. It's many-to-many and block-level, usually Fibre Channel or iSCSI. Contrast with **NAS**, which shares at the file level.

### File organizations

| Organization | How records are stored | Good at | Bad at |
|---|---|---|---|
| **Heap (unordered)** | Records go wherever there's room, usually appended at the end | **Fast, simple inserts**; full scans | Searching (linear scan, about b/2 blocks on average) |
| Sorted (sequential) | Ordered by an ordering field | Binary search (log₂ b), range queries on that field | Inserts (must find the spot and shift; uses overflow files) |
| Hashed | h(key) picks a bucket | Equality lookup (about 1 block) | Range queries |

### Blocking factor calculations (unspanned records)

**Unspanned** means a record can't be split across two blocks, so leftover space at the end of each block is wasted.

| Quantity | Formula | Rounding |
|---|---|---|
| Blocking factor (records per block) | $bfr = \lfloor B / R \rfloor$ | **Floor** (only whole records fit) |
| Blocks needed | $b = \lceil r / bfr \rceil$ | **Ceiling** (a partial block is still a block) |
| Allocated bytes | $b \times B$ | |
| Record bytes | $r \times R$ | |
| Unused bytes | allocated − record bytes | Includes the partially filled last block |

where B = block size, R = record size, r = number of records.

**Worked example:** 2,500 records of 300 bytes, 4,096-byte blocks.

1. bfr = ⌊4096 bytes ÷ 300 bytes⌋ = ⌊13.65⌋ = **13 records/block**
2. b = ⌈2500 records ÷ 13 records/block⌉ = ⌈192.3⌉ = **193 blocks**
3. Allocated = 193 × 4096 = 790,528 bytes
4. Record bytes = 2500 × 300 = 750,000 bytes
5. Unused = 790,528 − 750,000 = **40,528 bytes**

Check: each full block wastes 4096 − 13×300 = 196 bytes, and 192 full blocks waste 192 × 196 = 37,632. The last block holds 2500 − 2496 = 4 records (1,200 bytes), wasting 2,896. Total 37,632 + 2,896 = 40,528. ✓

> [!tip] Show units on every line
> The guide says to write the units in each calculation and to count the unused space in the partially filled final block. The allocated-minus-used method handles the last block automatically.

**Spanned** records can cross block boundaries (with a pointer to the continuation), which wastes no space and is required when a record is bigger than a block.

### Hashing (lower priority)

Static hashing has a fixed number of buckets M (h(K) = K mod M) and overflows as the file grows. **Extendible hashing** uses a directory of 2^d entries (global depth d) and splits only the full bucket, doubling the directory when local depth = global depth. **Linear hashing** has no directory and splits buckets in order using a split pointer.

---

## 8. Indexing and Query Optimization (Ch. 17–18)

> [!note] Gap filled from the textbook
> The guide lists clustering and B+-tree indexes under Ch. 18. In the Elmasri textbook these come from Ch. 17 (Indexing), which doesn't have a lecture note in the vault, so this section uses the standard textbook material.

### Types of single-level index

| Index | Built on | Entries | Dense or sparse | How many per file |
|---|---|---|---|---|
| **Primary index** | The **ordering key** field (unique) of a sorted file | One per **block** (the block's first record, its "anchor") | Sparse | At most one |
| **Clustering index** | The **ordering nonkey** field of a sorted file (duplicates allowed, so equal values are adjacent) | One per **distinct value**, pointing to the first block holding that value | Sparse | At most one |
| **Secondary index** | Any **non-ordering** field (key or nonkey) | One per record (or per value with a list of pointers) | Dense | Many |

A file can have **either** a primary index **or** a clustering index (it can only be physically sorted one way), plus any number of secondary indexes.

**Example:** EMPLOYEE is physically ordered by nonunique DeptID, so all employees of department 5 are next to each other. The index aligned with that ordering is a **clustering index on DeptID**.

- **Dense index:** an entry for every search-key value (every record).
- **Sparse index:** entries for only some values (one per block).

### Multilevel indexes and B+-trees

A **multilevel index** treats the index itself as a sorted file and indexes it again, until the top level fits in one block. Search cost becomes about the number of levels instead of log₂ of the block count.

A **B+-tree** is the dynamic multilevel index nearly every DBMS uses:

- **Balanced:** every leaf is at the same depth, so every lookup costs the same (height + 1 block reads).
- **Internal nodes** hold only keys and child pointers, so they have a high fan-out and the tree stays short.
- **Leaf nodes** hold every key with its record pointer, and **leaves are linked** left to right in key order.
- Nodes stay at least half full; inserts split nodes and deletes merge them.

> [!important] Why B+-trees fit range predicates
> For `WHERE Amount BETWEEN 100 AND 500`, the tree finds the leaf for 100, then walks the linked leaves in order until it passes 500. A **hash index** can't do this, because hashing scatters neighboring values. Hash is for equality only; B+-trees handle equality **and** ranges (`<`, `>`, `BETWEEN`, `ORDER BY`).

(A **B-tree** stores record pointers in internal nodes too, so it doesn't have the linked-leaf range scan and has lower fan-out.)

### Query processing pipeline

SQL → **parser/validator** (syntax and names) → **internal form** (relational algebra / query tree) → **optimizer** (picks a plan) → **code generator** → **runtime processor** → result.

### Selection algorithms (short version)

Linear scan (works for anything, costs b), binary search (sorted file), primary index (height + 1), clustering index (height + matching blocks), secondary B+-tree (height + one block per matching record, which can lose to a linear scan if many records match).

### Join algorithms

| Algorithm | How it works | Best when | Cost (blocks) |
|---|---|---|---|
| **Nested-loop (J1)** | For each block of the outer relation, scan the whole inner relation | Small relations | $b_R + \lceil b_R/(n_B-2)\rceil \times b_S$ |
| Index nested-loop (J2) | For each outer row, use an index on the inner join column | Index exists on the inner join attribute | $b_R + r_R \times$ index cost |
| **Sort-merge (J3)** | Sort both on the join key, then merge-scan them together | **Inputs are already sorted on the join key** | $b_R + b_S$ if already sorted |
| Hash join (J4) | Hash both on the join key into partitions, then join matching partitions | Large unsorted inputs, equijoins | about $3(b_R + b_S)$ |

> [!tip] Why a smaller outer input helps nested-loop
> The inner relation is scanned once for every outer block (or tuple). Fewer outer blocks means **fewer repeated inner scans**. So put the **smaller relation on the outside**. It doesn't eliminate inner access; it just reduces how many times it happens.

> [!tip] Why sorted input helps sort-merge
> Sort-merge has two phases: sort, then merge. If both inputs are already sorted on the join key (say, from a clustering index or an earlier ORDER BY), the expensive sort phase disappears and only the single merge pass is left.

### Query optimization

**Heuristic (rule-based) optimization** rewrites the query tree using equivalence rules:

1. Break up conjunctive selections (σ_{A AND B} = σ_A(σ_B)).
2. **Push selections down** as close to the leaves as possible.
3. Put the most restrictive selections and joins first.
4. Replace × followed by σ with a ⋈.
5. **Push projections down** to drop unneeded columns early.

**Cost-based optimization** generates alternative plans and estimates the cost of each, then picks the cheapest. It uses catalog **statistics**:

- **Estimated cardinalities** (number of rows r, number of blocks b)
- **Selectivity** (fraction of rows a condition keeps; distinct-value counts)
- **Disk I/O cost** (block reads/writes, the main cost)
- Index heights, CPU and memory costs

Things like the number of SQL comments, table-name alphabet order, or column-name capitalization have nothing to do with cost.

---

## 9. Transactions and Schedules (Ch. 20)

### Transactions and ACID

A **transaction** is one logical unit of work (one or more reads and writes) that ends with a completion outcome: **commit** or **abort**.

| Property | Meaning | Example | Enforced by |
|---|---|---|---|
| **Atomicity** | All or nothing | Insert the booking **and** reserve the seat, or do neither | Recovery (undo using the log) |
| **Consistency** | A successful transaction takes the database from one valid state to another, **preserving declared constraints** | A transfer never leaves a balance below its CHECK constraint | Application logic + constraints |
| **Isolation** | Concurrent transactions behave as if they ran alone | Two buyers can't both get the last seat | Concurrency control (locking) |
| **Durability** | Once committed, effects **survive failures** | A committed payment is still there after a crash and restart | Recovery (log, redo) |

**Transaction states:** Active → Partially committed → Committed, or Active/Partially committed → Failed → Aborted. The **log** records [start, T], [write, T, X, old, new], [commit, T], and is force-written at commit.

### Concurrency anomalies

| Anomaly | What happens |
|---|---|
| **Dirty read** | T2 reads a value written by T1 **before T1 commits**. If T1 aborts, T2 used a value that never really existed. |
| **Unrepeatable read** | T1 reads an item, another transaction updates and commits it, and T1 reads it again and gets a **different value** within the same transaction. |
| **Lost update** | Two transactions read the same value, both update it, and the second write overwrites the first. |
| Incorrect summary | An aggregate reads some items before and some after another transaction's updates. |
| Phantom | Re-running a query returns new rows inserted by another transaction. |

**Telling dirty from unrepeatable:** If the value read was **uncommitted**, it's a dirty read. If the value read was **committed** but changed between two reads, it's an unrepeatable read.

### Schedules and conflicts

A **schedule** interleaves the operations of several transactions, keeping each transaction's own order. Notation: r1(A) = T1 reads A, w2(B) = T2 writes B, c1 = T1 commits, a1 = T1 aborts.

**Two operations conflict if and only if all three hold:**

1. They're in **different transactions**,
2. They access the **same item**, and
3. **At least one is a write.**

| Pair | Conflict? | Why |
|---|---|---|
| r1(A), r2(A) | No | Both reads |
| r1(A), r2(B) | No | Different items |
| w1(A), r2(A) | **Yes** | Different transactions, same item, one write |
| w1(A), w2(A) | **Yes** | Write-write |
| r1(A), w1(A) | No | Same transaction |
| c1, c2 | No | Commits aren't reads or writes on an item |

### Conflict serializability and the precedence graph

A schedule is **serializable** if it's equivalent to some serial (one-at-a-time) schedule. It's **conflict serializable** if it can be turned into a serial schedule by swapping non-conflicting adjacent operations.

**Precedence graph test:**

1. Draw one node per transaction.
2. For every conflicting pair, draw an edge **from the transaction whose operation comes first to the transaction whose operation comes later** (earlier → later), in schedule order.
3. **Cycle → NOT conflict serializable. No cycle → conflict serializable**, and a topological order of the graph gives the equivalent serial order.

**Worked example 1 (serializable):** S = r1(X), w1(X), r2(X), w2(X), r1(Y), w1(Y)

- On X: r1(X)…w2(X), w1(X)…r2(X), w1(X)…w2(X) → all T1 → T2.
- On Y: only T1 touches Y, so no conflicts.
- Graph: T1 → T2 only. No cycle, so it's **conflict serializable**, equivalent to T1 then T2.

**Worked example 2 (not serializable):** S = r1(X), r2(X), w2(X), w1(X), c1, c2

- r1(X) before w2(X) → T1 → T2.
- r2(X) before w1(X) → T2 → T1.
- w2(X) before w1(X) → T2 → T1.
- Graph has T1 → T2 and T2 → T1, which is a cycle, so it's **not conflict serializable**. (This is the lost-update pattern: T1's write overwrites T2's.)

(**View serializability** is a looser test that also accepts some schedules with blind writes. Every conflict-serializable schedule is view serializable, but not the other way around.)

### Recoverability

From most to least permissive (each level contains the next): All schedules ⊃ **Recoverable** ⊃ **Cascadeless** (ACA) ⊃ **Strict** ⊃ Serial.

| Property | Rule | Why it matters |
|---|---|---|
| **Recoverable** | If Tj reads from Ti, **Ti commits before Tj commits** (a reader commits after the writer it depends on) | A committed transaction never has to be undone |
| **Cascadeless** (avoids cascading aborts) | Transactions **read only committed writes** | One abort can't force others to abort |
| **Strict** | No other transaction may **read or write** an item written by T until T **commits or aborts** | Undo is just restoring the old value |

Example of **not recoverable:** w1(X), r2(X), c2, a1. T2 read T1's uncommitted X and committed, then T1 aborted, and T2 can't be undone.

### SQL isolation levels

| Level | Dirty read | Unrepeatable read | Phantom |
|---|---|---|---|
| READ UNCOMMITTED | Possible | Possible | Possible |
| READ COMMITTED | Prevented | Possible | Possible |
| REPEATABLE READ | Prevented | Prevented | Possible |
| SERIALIZABLE | Prevented | Prevented | Prevented |

---

## Quick Reference Sheet

> [!abstract] One-screen summary
> **Foundations:** schema = structure; instance = data now. Physical independence = change storage, tables unchanged. Logical independence = change tables, views unchanged.
>
> **Keys:** superkey ⊇ candidate key (minimal) → primary key. Composite = more than one attribute. A non-NULL FK must match an existing parent PK.
>
> **Cardinality → mapping:** 1:N → FK on the N side. M:N → bridge table with both FKs as a composite PK; relationship attributes go in the bridge. Repeats allowed → add the distinguishing attribute to the PK. Never a comma-separated ID list.
>
> **SQL order:** SELECT, FROM, JOIN … ON, WHERE, GROUP BY, HAVING, ORDER BY. WHERE = rows, HAVING = groups (aggregates). LEFT JOIN keeps all left rows; count zeros with COUNT(right.ID). EXISTS = "subquery returns any row". ALTER TABLE … ADD changes structure. ON DELETE CASCADE deletes children.
>
> **Relational algebra:** σ rows, π columns, ⋈ combine on key. Pattern: π( σ(A) ⋈ σ(B) ).
>
> **Normalization:** 1NF atomic. 2NF no partial deps (composite keys). 3NF no transitive deps (X superkey or A prime). BCNF every determinant is a superkey; BCNF ⊂ 3NF. Anomalies: update, insertion, deletion. Stop at the form the question asks for.
>
> **Storage:** dirty bit = page modified, flush before evicting. RAID 1 = mirroring. SAN = storage network. Heap = unordered, easy inserts. bfr = ⌊B/R⌋, blocks = ⌈r/bfr⌉, unused = b×B − r×R.
>
> **Indexes:** primary = ordering key, clustering = ordering nonkey, secondary = non-ordering (dense). B+-tree = balanced, linked leaves, great for ranges. Hash = equality only.
>
> **Joins:** nested loop → smaller outer. Sort-merge → already sorted inputs. Cost-based optimizer → cardinalities, selectivity, I/O.
>
> **Transactions:** ACID. Dirty read = uncommitted value. Unrepeatable read = committed value changed between two reads. Conflict = different transactions + same item + at least one write. Edge earlier → later; cycle = not conflict serializable. Recoverable: writer commits first. Cascadeless: read only committed. Strict: no read or write until the writer finishes.

---

# Part 2: Practice Questions

These are the instructor's practice items from the guide (not copied from the actual final). Try each one before opening its answer.

## Multiple Choice

### Ch. 1–2: Foundations and architecture

**1.** A college replaces multiple locally managed student spreadsheets with a shared database. Which benefit most directly addresses inconsistent student addresses?

- A. Every department stores a separate copy permanently
- B. Shared definitions and controlled updates reduce conflicting copies
- C. The database removes all application requirements
- D. All data must be stored as unstructured files

> [!example]- Answer
> **B.** A DBMS can centralize definitions and integrity rules, reducing redundant copies and inconsistent updates.

**2.** A DBA changes where table pages reside on disk without changing tables or application queries. Which principle is illustrated?

- A. Physical data independence
- B. Logical data independence
- C. Referential integrity
- D. Entity participation

> [!example]- Answer
> **A.** Physical data independence separates storage-level changes from the conceptual schema.

### Ch. 3 and 5: ER modeling and keys

**3.** A single LIBRARY_BRANCH holds many BOOK_COPY entities; each copy belongs to exactly one branch. What is the branch-to-copy cardinality?

- A. 1:1
- B. M:N
- C. 1:N
- D. Ternary

> [!example]- Answer
> **C.** One branch may relate to many copies, while each copy has one branch.

**4.** A READER may subscribe to several MAGAZINEs and each magazine may have many readers. Which cardinality applies?

- A. M:N
- B. 1:1
- C. 1:N from reader only
- D. Recursive 1:1

> [!example]- Answer
> **A.** Both entities can participate in multiple occurrences of the relationship.

**5.** For REGISTRATION(StudentNo, WorkshopNo, Status), the pair (StudentNo, WorkshopNo) is unique and neither component is unique alone. The pair is a:

- A. Foreign key only
- B. Composite candidate key
- C. Multivalued attribute
- D. Nullable superkey

> [!example]- Answer
> **B.** The minimal combination of attributes that uniquely identifies a row is a composite candidate key.

**6.** ORDER.CustomerID references CUSTOMER.CustomerID. Which inserted CustomerID is valid if the foreign key is NOT NULL?

- A. Any new value not in CUSTOMER
- B. A duplicate order identifier
- C. An existing value in CUSTOMER.CustomerID
- D. A product identifier

> [!example]- Answer
> **C.** A non-NULL foreign key must match a referenced parent key (referential integrity).

### Ch. 6–7: SQL

**7.** Which statement adds a new Phone column to an existing CUSTOMER table?

- A. `UPDATE CUSTOMER SET Phone = NULL;`
- B. `CREATE VIEW CUSTOMER.Phone;`
- C. `INSERT INTO CUSTOMER (Phone);`
- D. `ALTER TABLE CUSTOMER ADD Phone VARCHAR(20);`

> [!example]- Answer
> **D.** ALTER TABLE modifies an existing table definition.

**8.** CHILD.ParentID references PARENT.ID with ON DELETE CASCADE. Deleting a parent row normally:

- A. Removes referencing child rows
- B. Leaves invalid child foreign keys
- C. Changes every child row in the entire database
- D. Automatically sets ParentID to a new ID

> [!example]- Answer
> **A.** ON DELETE CASCADE deletes child rows referencing the deleted parent.

**9.** Which join retains all STORE rows when some stores have no SALES rows?

- A. STORE INNER JOIN SALES
- B. STORE LEFT JOIN SALES
- C. SALES LEFT JOIN STORE
- D. STORE CROSS JOIN SALES

> [!example]- Answer
> **B.** A LEFT JOIN retains every row from its left-hand input, and STORE is on the left.

**10.** A report shows only project groups having SUM(Hours) > 100. Which clause should express that filter?

- A. WHERE SUM(Hours) > 100
- B. ORDER BY SUM(Hours) > 100
- C. HAVING SUM(Hours) > 100
- D. DISTINCT SUM(Hours) > 100

> [!example]- Answer
> **C.** HAVING filters grouped results after aggregation.

**11.** A correlated EXISTS subquery searches for at least one matching INVOICE row per CUSTOMER. What does EXISTS test?

- A. Whether the subquery returns any row
- B. Whether every invoice has an index
- C. Whether the invoice has no NULLs
- D. Whether the outer query is sorted

> [!example]- Answer
> **A.** EXISTS evaluates to true if its subquery returns one or more rows.

### Ch. 8–9: Relational algebra and ER mapping

**12.** Which expression retains only EmployeeID and Salary columns from EMPLOYEE?

- A. σ_{Salary>0}(EMPLOYEE)
- B. EMPLOYEE ∪ PROJECT
- C. EMPLOYEE × PROJECT
- D. π_{EmployeeID, Salary}(EMPLOYEE)

> [!example]- Answer
> **D.** Projection (π) chooses attributes, whereas selection (σ) chooses rows.

**13.** A CLIENT can have many SERVICE_TICKETs; each ticket belongs to one client. Under the standard mapping, ClientID is stored as a foreign key in:

- A. CLIENT only
- B. Both tables as separate primary keys
- C. SERVICE_TICKET
- D. A mandatory third table

> [!example]- Answer
> **C.** For a standard binary 1:N relationship, the N-side relation receives the foreign key.

**14.** STUDENT and CLUB have an M:N MEMBERSHIP relationship with JoinDate. How should JoinDate be stored?

- A. In a membership bridge table with both foreign keys
- B. In every CLUB name
- C. In a comma-separated STUDENT field
- D. Discarded as a derived attribute

> [!example]- Answer
> **A.** An M:N relationship maps to an associative relation that also stores relationship attributes.

### Ch. 14: Normalization

**15.** Which feature violates first normal form in an ordinary relational table?

- A. A composite primary key
- B. A foreign key
- C. Several rows per customer
- D. A PhoneNumbers field containing a list of values

> [!example]- Answer
> **D.** 1NF requires atomic attribute values rather than multivalued lists in a single field.

**16.** WORK_LOG(EmpID, JobID, EmpName, Hours) has key (EmpID, JobID) and FD EmpID → EmpName. Which issue exists?

- A. Partial dependency
- B. No possible candidate key
- C. Physical data independence
- D. A join dependency only

> [!example]- Answer
> **A.** EmpName depends on only part of the composite candidate key, violating 2NF.

**17.** TASK(TaskID, DeptID, DeptPhone) has TaskID → DeptID and DeptID → DeptPhone. Which chain is transitive?

- A. DeptPhone → TaskID
- B. TaskID → DeptPhone through DeptID
- C. TaskID → TaskID
- D. DeptPhone → DeptID

> [!example]- Answer
> **B.** A nonkey value (DeptPhone) is determined via another nonkey determinant (DeptID), creating a transitive dependency.

**18.** Which relationship between 3NF and BCNF is correct?

- A. Every 3NF table must be BCNF
- B. Every BCNF table violates 3NF
- C. Every BCNF table meets 3NF, but not conversely
- D. BCNF does not consider functional dependencies

> [!example]- Answer
> **C.** BCNF imposes a stricter determinant condition than 3NF.

**19.** Removing the only COURSE_OFFERING row for a course also erases the only stored CourseTitle. This is a(n):

- A. Deletion anomaly
- B. Deadlock
- C. Block overflow
- D. Unrepeatable read

> [!example]- Answer
> **A.** Deleting one fact unintentionally removes another independent fact.

**20.** An instructor office number appears in 400 STUDENT_COURSE rows; changing only 399 rows leaves disagreement. This is a(n):

- A. Atomicity success
- B. Lost disk block
- C. Insertion anomaly
- D. Update anomaly

> [!example]- Answer
> **D.** Duplicated values create a risk of inconsistent updates.

### Ch. 16: Storage

**21.** The dirty bit on a cached disk page is set. What should the DBMS infer?

- A. The page is read-only
- B. The cached contents have changed from the disk copy
- C. The index is sparse
- D. A deadlock is present

> [!example]- Answer
> **B.** A dirty page has been modified in memory and may need flushing to disk.

**22.** Which RAID level is based on storing mirrored copies of data?

- A. RAID 0
- B. RAID 5
- C. RAID 1
- D. RAID 6

> [!example]- Answer
> **C.** RAID 1 mirrors the same data across disks.

**23.** A shared storage fabric connects application servers to centrally managed disk arrays. It is a:

- A. Storage area network (SAN)
- B. Transaction manager
- C. Group-by operator
- D. Primary index

> [!example]- Answer
> **A.** A SAN provides storage connectivity between servers and storage resources.

**24.** A data file receives frequent inserts but has no required record ordering. Which organization commonly supports simple insert placement?

- A. Sorted sequential file only
- B. RAID 1
- C. Clustered index
- D. Unordered/heap file

> [!example]- Answer
> **D.** Heap files do not require maintaining a specific sort order for each insertion.

### Ch. 18: Indexing and query processing

**25.** An EMPLOYEE file is ordered by nonunique DeptID, so equal department values are adjacent. Which index is most directly aligned with that ordering?

- A. Primary index on a unique SSN
- B. Clustering index on DeptID
- C. Transaction log index
- D. Hash-only index on Salary

> [!example]- Answer
> **B.** A clustering index is defined on an ordering nonkey field.

**26.** Which predicate is a natural fit for a B+-tree index on Amount?

- A. Amount BETWEEN 100 AND 500
- B. SELECT * without any predicate
- C. COMMIT TRANSACTION
- D. GROUP BY an unrelated column only

> [!example]- Answer
> **A.** B+-trees support ordered retrieval over ranges.

**27.** Why can selecting a smaller outer input improve a simple nested-loop join?

- A. It eliminates every inner relation access
- B. It changes the join into a cross product
- C. It can reduce repeated inner scans
- D. It guarantees all matches are unique

> [!example]- Answer
> **C.** Basic nested loops may repeatedly scan the inner relation for each outer tuple or block, so fewer outer blocks means fewer inner scans.

**28.** A sort-merge join is often appealing when:

- A. There is no join key
- B. Every relation has one row
- C. The data must be encrypted first
- D. Both inputs are already sorted on the join keys

> [!example]- Answer
> **D.** Existing sorted order reduces or removes the preliminary sorting work.

**29.** Which data is most helpful to a cost-based query optimizer?

- A. Number of SQL comments
- B. Estimated cardinalities, selectivity, and I/O costs
- C. Alphabetical table names
- D. Capitalization of column names

> [!example]- Answer
> **B.** The optimizer uses statistics and cost estimates to select a plan.

### Ch. 20: Transactions

**30.** Which phrase best describes a database transaction?

- A. A logical unit of related work with a completion outcome
- B. A single disk track
- C. A foreign-key value
- D. An automatically ordered index

> [!example]- Answer
> **A.** A transaction contains one or more operations that act as one unit of work.

**31.** A reservation workflow must insert a booking and reserve a seat together, or do neither. Which ACID property is central?

- A. Availability
- B. Isolation only
- C. Atomicity
- D. Data independence

> [!example]- Answer
> **C.** Atomicity requires all-or-nothing effects.

**32.** Which ACID property requires a successful transaction to preserve declared constraints?

- A. Durability
- B. Consistency
- C. Atomicity only
- D. Physical independence

> [!example]- Answer
> **B.** Consistency preserves valid database states according to constraints.

**33.** A committed payment must still be reflected after the database restarts following a crash. Which property applies?

- A. Durability
- B. Deletion anomaly
- C. Projection
- D. Selection

> [!example]- Answer
> **A.** Durability ensures committed effects survive failures.

**34.** T1 writes X but has not committed. T2 reads that value; then T1 aborts. T2 performed a:

- A. Clean read
- B. Durable read
- C. Projection
- D. Dirty read

> [!example]- Answer
> **D.** The reader saw another transaction's uncommitted data.

**35.** Which pair conflicts in a schedule?

- A. r1(A) and r2(B)
- B. r1(A) and r2(A)
- C. w1(A) and r2(A)
- D. c1 and c2

> [!example]- Answer
> **C.** Conflicting operations must be from different transactions, access the same item, and include at least one write. (A uses different items, B is read-read, D isn't a read or write on an item.)

**36.** Which policy prevents a transaction from reading another transaction's uncommitted writes?

- A. Commit all readers before writers
- B. Read only values written by committed transactions
- C. Allow dirty reads with fast disks
- D. Disable all foreign keys

> [!example]- Answer
> **B.** Cascadeless schedules prohibit reading data from uncommitted writers.

**37.** In a strict schedule, another transaction cannot read or write an item written by T1 until:

- A. T1 commits or aborts
- B. T1 only starts
- C. T2 reads a different item
- D. The table is indexed

> [!example]- Answer
> **A.** Strictness protects uncommitted writes from both other reads and writes.

**38.** T1 reads Price=10. T2 updates and commits Price=12. T1 rereads Price=12 in the same transaction. What anomaly is shown?

- A. Dirty read
- B. Lost update
- C. Deletion anomaly
- D. Unrepeatable read

> [!example]- Answer
> **D.** The same transaction observes different committed values on repeated reads. (It isn't a dirty read because T2 had committed.)

---

## Written Problems

### W1 | SQL: join, group, sort

Use STAFF(StaffID, FirstName, Pay, DivisionID) and DIVISION(DivisionID, DivisionName). Write SQL returning each division name and average staff pay. Include only divisions with an average pay above 70000, and sort from highest to lowest average. Use a standard INNER JOIN; an empty division does not need to appear.

> [!example]- Answer
> ```sql
> SELECT D.DivisionName, AVG(S.Pay) AS AvgPay
> FROM DIVISION D
> JOIN STAFF S ON S.DivisionID = D.DivisionID
> GROUP BY D.DivisionID, D.DivisionName
> HAVING AVG(S.Pay) > 70000
> ORDER BY AvgPay DESC;
> ```
> **Why it works:** JOIN identifies matching staff; GROUP BY creates one result per division; HAVING filters the aggregated groups (an aggregate can't go in WHERE); ORDER BY … DESC sorts the averages from highest to lowest.

### W2 | SQL: outer join and counts

Using STAFF(StaffID, FirstName, Pay, DivisionID) and DIVISION(DivisionID, DivisionName), write SQL returning the name and number of employees for every division, including divisions with zero employees.

> [!example]- Answer
> ```sql
> SELECT D.DivisionName, COUNT(S.StaffID) AS StaffCount
> FROM DIVISION D
> LEFT JOIN STAFF S ON S.DivisionID = D.DivisionID
> GROUP BY D.DivisionID, D.DivisionName;
> ```
> **Why it works:** Keep DIVISION on the left side of a LEFT JOIN so every division appears. COUNT(S.StaffID) produces 0 for an unmatched division because its StaffID is NULL. COUNT(*) would wrongly give 1.

### W3 | Relational algebra: select, join, project

Use STAFF(StaffID, FirstName, LastName, Pay, DivisionID) and DIVISION(DivisionID, DivisionName). Write one relational algebra expression returning first and last names of staff paid more than 85000 in the Engineering division.

> [!example]- Answer
> $$\pi_{FirstName,\ LastName}\Big(\sigma_{Pay>85000}(STAFF)\ \bowtie_{STAFF.DivisionID=DIVISION.DivisionID}\ \sigma_{DivisionName='Engineering'}(DIVISION)\Big)$$
>
> Plain-text version: `π FirstName,LastName ( σ Pay>85000 (STAFF) ⋈ STAFF.DivisionID=DIVISION.DivisionID σ DivisionName='Engineering' (DIVISION) )`
>
> **Why it works:** Selection restricts Pay and DivisionName, the join connects the two relations by the division key, and projection keeps only the two name attributes.

### W4 | ER mapping: 1:N and M:N

Create a relational schema with primary keys and foreign keys for CUSTOMER(CustomerID, CustomerName), PURCHASE(PurchaseID, PurchaseDate), and ITEM(ItemID, ItemName). A customer may make many purchases; each purchase belongs to one customer. A purchase contains many items, and an item may occur in many purchases. The purchase-item relationship records Quantity.

> [!example]- Answer
> - CUSTOMER(**CustomerID** PK, CustomerName)
> - PURCHASE(**PurchaseID** PK, PurchaseDate, CustomerID FK → CUSTOMER.CustomerID)
> - ITEM(**ItemID** PK, ItemName)
> - PURCHASE_ITEM(**PurchaseID** PK/FK → PURCHASE.PurchaseID, **ItemID** PK/FK → ITEM.ItemID, Quantity)
>
> **Why it works:** CustomerID goes on the N side (PURCHASE). The PURCHASE–ITEM M:N relationship is resolved with the PURCHASE_ITEM bridge; its two foreign keys form the composite primary key, and Quantity lives there because it describes one purchase–item pairing.

### W5 | ER mapping: section and participation

Draw or describe a relational diagram for PROGRAM(ProgramID, ProgramName), COURSE(CourseID, Title), and STUDENT(StudentID, StudentName). One PROGRAM offers many COURSEs; every COURSE belongs to one PROGRAM. STUDENT and COURSE have an M:N TAKES relationship with an attribute Semester. Assume a student can take a given course in multiple semesters; represent repeated enrollment correctly.

> [!example]- Answer
> - PROGRAM(**ProgramID** PK, ProgramName)
> - COURSE(**CourseID** PK, Title, ProgramID FK → PROGRAM.ProgramID, NOT NULL because every course belongs to a program)
> - STUDENT(**StudentID** PK, StudentName)
> - TAKES(**StudentID** PK/FK → STUDENT.StudentID, **CourseID** PK/FK → COURSE.CourseID, **Semester** PK)
>
> ```
> PROGRAM 1 ──< COURSE        (1:N, FK ProgramID in COURSE)
> STUDENT 1 ──< TAKES >── 1 COURSE   (M:N resolved through TAKES)
> ```
>
> **Why it works:** The bridge uses (StudentID, CourseID, Semester) as its composite primary key because the same student/course pair may recur in different semesters. PROGRAM is 1:N with COURSE, and STUDENT is M:N with COURSE through TAKES.

### W6 | Normalization: 1NF to 2NF

Consider RESERVATION_LINE(ReservationID, RoomID, ReservationDate, GuestID, GuestName, RoomType, NightlyRate, Nights). Composite primary key: (ReservationID, RoomID).

Functional dependencies:
- ReservationID → ReservationDate, GuestID
- GuestID → GuestName
- RoomID → RoomType, NightlyRate
- (ReservationID, RoomID) → Nights

State whether 1NF is satisfied (assume each field is atomic). Identify partial dependencies. Produce the final 2NF tables with PK and FK designations. Do not normalize to 3NF.

> [!example]- Answer
> - **1NF:** already satisfied because all values are atomic.
> - **Partial FDs:** ReservationID → ReservationDate, GuestID (and GuestName through GuestID); RoomID → RoomType, NightlyRate. Each depends on only part of the composite key.
> - **2NF tables:**
>     - RESERVATION(**ReservationID** PK, ReservationDate, GuestID, GuestName)
>     - ROOM(**RoomID** PK, RoomType, NightlyRate)
>     - RESERVATION_ROOM(**ReservationID** PK/FK → RESERVATION.ReservationID, **RoomID** PK/FK → ROOM.RoomID, Nights)
>
> **Why it works:** GuestID → GuestName remains a transitive dependency inside RESERVATION. That's allowed for the requested 2NF result; the task does not ask for 3NF. (For 3NF you'd split out GUEST(GuestID PK, GuestName) and leave GuestID as an FK.)

### W7 | Normalization: 3NF decomposition

Consider EQUIPMENT(EquipmentID, EquipmentName, VendorID, VendorName). Primary key: EquipmentID. FDs: EquipmentID → EquipmentName, VendorID; VendorID → VendorName.

Identify the transitive dependency and decompose into 3NF relations. Name the primary and foreign keys.

> [!example]- Answer
> - **Transitive dependency:** EquipmentID → VendorID → VendorName.
> - EQUIPMENT(**EquipmentID** PK, EquipmentName, VendorID FK → VENDOR.VendorID)
> - VENDOR(**VendorID** PK, VendorName)
>
> **Why it works:** The decomposition stores each vendor name once and removes the nonkey-to-nonkey dependency from EQUIPMENT.

### W8 | Disk blocking factor and allocated space

An unspanned file stores 1,320 fixed-length records. Each record is 180 bytes; disk blocks are 4,096 bytes. Ignore block headers and other overhead.

Calculate (a) blocking factor, (b) blocks required, and (c) unused bytes across all allocated data blocks. Show each calculation.

> [!example]- Answer
> - **(a)** bfr = ⌊4096 bytes ÷ 180 bytes/record⌋ = ⌊22.76⌋ = **22 records per block**
> - **(b)** blocks = ⌈1320 records ÷ 22 records/block⌉ = ⌈60⌉ = **60 blocks**
> - **(c)** allocated = 60 blocks × 4096 bytes = 245,760 bytes; data = 1320 records × 180 bytes = 237,600 bytes; unused = 245,760 − 237,600 = **8,160 bytes**
>
> Check: each block wastes 4096 − 22×180 = 4096 − 3960 = 136 bytes, and 60 × 136 = 8,160. Here 1320 divides evenly by 22, so the last block is full.
>
> **Why it works:** Use floor for the number of whole unspanned records per block, ceiling for blocks needed, and subtract actual stored bytes from total allocated block capacity.

### W9 | Transactions: conflict serializability

Given schedule S: r1(A), r2(B), w1(A), w2(A), w2(B), r1(B), c1, c2.

Identify every conflict between T1 and T2, draw or describe the precedence graph, and state whether S is conflict serializable.

> [!example]- Answer
> - **Conflicts on A:** r1(A) before w2(A), and w1(A) before w2(A) → edge **T1 → T2**.
> - **Conflict on B:** w2(B) before r1(B) → edge **T2 → T1**. (r2(B) and r1(B) are both reads, so they don't conflict.)
> - **Graph:** T1 → T2 and T2 → T1, which is a cycle.
>
> ```
>  T1 ──(A)──▶ T2
>   ▲          │
>   └───(B)────┘
> ```
>
> - **Conclusion:** S is **not conflict serializable** because its precedence graph contains a directed cycle.
>
> **Why it works:** Read/read is not a conflict; a conflicting pair needs different transactions, the same item, and at least one write.
