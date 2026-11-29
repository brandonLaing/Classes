---
type: study-guide
course: CS470
exam: Exam 2
chapters: [6, 7, 9, 14, 30]
tags: [cs470, exam-prep, databases, normalization]
---

# CS470 Exam 2 Prep
*[[CS470 - Database Systems]] · Exam 2 · covers [[Ch6 - SQL - MOC|SQL]], [[Ch7 - More SQL - MOC|More SQL]], [[Ch9 - Relational DB Design - MOC|ER→Relational Mapping]], [[Ch14 - Normalization - MOC|Normalization]], [[Ch30 - Database Security - MOC|Database Security]]*

**Source:** [[CS470_Exam2_Study_Guide.pdf|Exam 2 Study Guide (instructor PDF)]], expanded with extra practice
**Concept notes:** [[Functional Dependency]] · [[Normalization]] · [[Keys (Relational Model)]] · [[ER Model]] · [[CIA Triad]] · [[Access Control]] · [[SQL Injection]]

> [!info] What you should be ready to do
> | Area | Core skills |
> |---|---|
> | **SQL foundations** | Recognize DDL; know DISTINCT, WHERE, GROUP BY, HAVING, ORDER BY |
> | **SQL problem solving** | Joins, group counts *including zero matches*, average-salary filters, outer joins |
> | **ER mapping** | FK on the N side for 1:N; associative relation for M:N |
> | **Normalization** | Recognize 1NF, partial deps → 2NF, transitive deps → 3NF; name PKs/FKs |
> | **Security** | CIA, SQL injection prevention, authentication vs authorization, RBAC, least privilege |

> [!tip] How to use this note
> Read sections 1–5, then do the practice at the bottom *before* opening the folded answers. **Normalization quiz first?** Jump to §4 and the Normalization Drill.

---

## 1. SQL Foundations

### Clause order (write it) vs. evaluation order (how it runs)

```
Written:    SELECT → FROM → WHERE → GROUP BY → HAVING → ORDER BY
Evaluated:  FROM/JOIN → WHERE → GROUP BY → HAVING → SELECT → ORDER BY
```

| Concept | What to say on the exam |
|---|---|
| **DDL** | Defines structure: `CREATE TABLE`, `ALTER TABLE`, `DROP TABLE`. (DML changes rows: `INSERT`, `UPDATE`, `DELETE`.) |
| **PRIMARY KEY** | Enforces **unique + non-NULL** identifier. |
| **DISTINCT** | Removes duplicate result rows. |
| **WHERE** | Filters **individual rows**, *before* grouping. Cannot use aggregates. |
| **GROUP BY** | Forms groups so aggregates return one value per group. |
| **HAVING** | Filters **groups**, *after* aggregation. This is where `AVG(...) > x` and `COUNT(*) >= 4` go. |
| **ORDER BY ... DESC** | Sorts greatest → least. Column doesn't need to be in SELECT. |

> [!tip] WHERE vs HAVING one-liner
> **WHERE** asks about one row ("is *this* staff member's salary > 70k?"). **HAVING** asks about a group ("is *this division's* average > 80k?").

## 2. Joins and Counting

| Join | Result |
|---|---|
| **INNER JOIN** | Only matched row combinations. |
| **LEFT JOIN** | Every row from the **left** table; unmatched right-side columns become **NULL**. |
| **CROSS JOIN** | Every combination (Cartesian product). |

- "Keep every DIVISION even with no staff" → `DIVISION LEFT JOIN STAFF` (the table you must keep goes on the **left**).
- `STAFF LEFT JOIN DIVISION` keeps staff with NULL DivisionID; their division columns show NULL.

### COUNT(*) vs COUNT(column) — the zero-count trap

| Expression | Counts | Empty division after LEFT JOIN |
|---|---|---|
| `COUNT(*)` | Every row, including the NULL-extended one | **1** ❌ |
| `COUNT(S.StaffID)` | Non-NULL values only | **0** ✅ |

```sql
-- Staff count per division, including divisions with zero staff
SELECT D.DivisionName, COUNT(S.StaffID) AS NumStaff
FROM DIVISION D
LEFT JOIN STAFF S ON S.DivisionID = D.DivisionID
GROUP BY D.DivisionID, D.DivisionName;
```

### Grouped averages (W3/W4 pattern)

```sql
SELECT D.DivisionName, AVG(S.Salary) AS AvgSalary
FROM DIVISION AS D
JOIN STAFF AS S ON S.DivisionID = D.DivisionID
GROUP BY D.DivisionID, D.DivisionName
HAVING AVG(S.Salary) > 80000
ORDER BY AvgSalary DESC;
```
INNER JOIN is fine here: a division with no staff has no average to pass the filter.

## 3. ER → Relational Mapping

| Relationship | Rule | Example |
|---|---|---|
| **1:N** | Put the FK on the **N side**. | `STAFF(StaffID PK, ..., DivisionID FK → DIVISION)` |
| **M:N** | Create an **associative relation** with both FKs; together they form the composite PK. | `ASSIGNED_TO(StaffID PK/FK, ProjectID PK/FK, Hours)` |
| **Relationship attribute** | Goes on the associative relation — it describes one *pairing*. | `Hours`, `JoinDate`, `Score` |

> [!warning] Never
> Store a list of IDs in one column (`ClubIDs = "3,7,9"`) — that breaks 1NF and is how *not* to do M:N.

## 4. Normalization ⭐ (quiz focus)

### Vocabulary

| Term | Meaning |
|---|---|
| **Functional dependency X → Y** | Any two rows that agree on X must agree on Y. "X determines Y." |
| **Superkey** | Attribute set that determines *every* attribute in the relation. |
| **Candidate key** | A *minimal* superkey (remove any attribute and it stops being a key). |
| **Primary key** | The candidate key you choose. |
| **Prime attribute** | Part of *some* candidate key. |
| **Nonprime attribute** | Not part of any candidate key. |
| **Partial dependency** | Nonprime attribute depends on only **part** of a composite key. |
| **Transitive dependency** | Key → X → Y, where X is **not** a key and Y is nonprime. |
| **Determinant** | The left side of an FD. |

> [!important] Judge FDs from the *stated rules*, not the sample data
> A small sample table can *disprove* an FD (two rows agree on X but differ on Y) but can never *prove* one.

### Inference rules you'll actually use

- **Transitivity:** A → B and B → C ⇒ **A → C**
- **Reflexivity:** if Y ⊆ X then X → Y
- **Augmentation:** A → B ⇒ AC → BC
- **Union / Decomposition:** A → B and A → C ⇔ A → BC

### The normal-form diagnostic

| Form | Question to ask | Fix |
|---|---|---|
| **1NF** | Are all values **atomic**, no repeating groups / list columns? | Put repeating values in separate rows or a separate relation. |
| **2NF** | (1NF, and) does any nonprime attribute depend on only **part** of a candidate key? | Move each partial dependency into its own relation. |
| **3NF** | (2NF, and) does a **nonkey determinant** determine a nonprime attribute (transitive)? | Split the independently determined fact into its own relation. |
| *BCNF* | *Every determinant is a superkey.* | *(Stricter than 3NF — this is NOT the 2NF definition.)* |

> [!tip] Fast check
> - **Single-attribute key?** 2NF is automatic (nothing to be "part" of). Go straight to 3NF.
> - **Composite key?** For each nonprime attribute ask: "does it need the *whole* key, or just a piece?"
> - **3NF:** look for an FD whose left side is **not a key**.

### Anomalies — *why* we normalize

| Anomaly | Example (dept location repeated per employee) |
|---|---|
| **Update** | Change the location in some rows but not others → inconsistent data. |
| **Insertion** | Can't record a new department until it has an employee. |
| **Deletion** | Deleting the last employee destroys the department's location. |

### Step-by-step procedure

1. **Find the key(s).** Which attributes determine everything? (Use transitivity.)
2. **1NF:** any lists / repeating groups? Assume atomic unless told otherwise.
3. **2NF:** composite key? Find FDs whose left side is a *proper subset* of the key → split each into `NEWTABLE(determinant PK, dependents)`. What stays depends on the full key.
4. **3NF:** find FDs where the left side is a non-key attribute → split into `NEWTABLE(determinant PK, dependents)`; leave the determinant behind as an **FK**.
5. **Label every PK and FK.**

### Worked: 1NF → 2NF (W8)
`R(StudentID, CourseID, StudentName, CourseTitle, Score)`, key (StudentID, CourseID)
FDs: StudentID → StudentName · CourseID → CourseTitle · (StudentID, CourseID) → Score

- (a) In **1NF** (values atomic, no repeating attributes).
- (b) StudentID → StudentName and CourseID → CourseTitle are **partial** (each determinant is part of the composite key). Score needs the full key.

```
STUDENT(StudentID PK, StudentName)
COURSE(CourseID PK, CourseTitle)
ENROLLMENT(StudentID PK/FK → STUDENT, CourseID PK/FK → COURSE, Score)
```

### Worked: 2NF → 3NF (W9)
`R(StaffID, StaffName, DivisionID, DivisionName)`; StaffID → StaffName, DivisionID; DivisionID → DivisionName; StaffID only key.

- Single key → already 2NF.
- **StaffID → DivisionID → DivisionName** is transitive. DivisionID isn't a superkey and DivisionName is nonprime → violates 3NF.

```
DIVISION(DivisionID PK, DivisionName)
STAFF(StaffID PK, StaffName, DivisionID FK → DIVISION)
```
DivisionName is now stored once → no update anomaly.

## 5. Database Security

| Principle | Meaning | Grade-record example |
|---|---|---|
| **Confidentiality** | Only authorized users can *see* sensitive data. | Stop unauthorized disclosure. |
| **Integrity** | Data stays accurate; modified only as authorized. | Stop unauthorized grade changes. |
| **Availability** | Authorized users can access it when needed. | Recovery after an outage. |
| **Authentication** | *Who are you?* — verifies identity (password, MFA). | |
| **Authorization** | *What may you do?* — permitted operations and resources. | |
| **RBAC** | Permissions → **roles**; users → roles. | `enrollment_viewer` role |
| **Least privilege** | Only the operations *and* data the role needs. | SELECT on enrollment totals only |
| **Parameterized SQL** | Binds user input as **data**, never as executable SQL. | |

> [!tip] MFA succeeded but access denied?
> **Authentication succeeded; authorization denied the action.** They are separate steps.

### SQL injection (W11)
Concatenating user input lets crafted text (e.g. `' OR '1'='1`) change the SQL's *structure*. Fix — prepare once, bind the value:
```sql
SELECT * FROM STAFF WHERE LastName = :last_name;
```
Placeholder syntax varies by driver (`?`, `%s`, `:name`); the idea is the same.

### Least privilege (W10)
TA needs enrollment totals only → grant **SELECT** on a view of enrollment totals; no UPDATE on grades, no access to financial data, no admin rights. Full credit needs **narrow operation** (read-only) **and** **narrow scope** (only that data).

---

## Practice — Multiple Choice (from the instructor guide)

1. Define a new relation COURSE? A) ADD COURSE B) CREATE TABLE COURSE C) UPDATE COURSE D) SELECT COURSE
2. Make each program name appear once? A) CHECK B) HAVING C) DISTINCT D) REFERENCES
3. Keep every DIVISION even with no STAFF? A) DIVISION LEFT JOIN STAFF B) DIVISION INNER JOIN STAFF C) STAFF LEFT JOIN DIVISION D) DIVISION CROSS JOIN STAFF
4. Only staff with Salary > 70000 *before* averages? A) ORDER BY B) HAVING C) WHERE D) GROUP BY
5. Restrict to groups with 4+ staff? A) HAVING COUNT(*) >= 4 B) WHERE COUNT(*) >= 4 C) SORT COUNT(*) >= 4 D) SELECT COUNT(*) >= 4
6. Greatest → least salary? A) GROUP BY Salary DESC B) ORDER BY Salary DESC C) HAVING Salary DESC D) WHERE Salary DESC
7. Report 0 staff for an empty division after LEFT JOIN? A) COUNT(*) B) COUNT(1) C) COUNT(S.StaffID) D) COUNT(D.DivisionID)
8. DivisionName + AVG(Salary) per division? A) GROUP BY DivisionID, DivisionName with AVG(Salary) B) Only ORDER BY C) WHERE AVG(Salary) > 0 D) DISTINCT Salary
9. Staff with NULL DivisionID in STAFF LEFT JOIN DIVISION? A) Removed B) Appear with NULL division attributes C) Attached to every division D) Become division records
10. Unique and non-NULL identifier? A) ORDER BY B) PRIMARY KEY C) HAVING D) LEFT JOIN
11. One LIBRARY, many COPY — where's the FK? A) Only LIBRARY B) In COPY C) Both D) Never stored
12. STUDENT–CLUB M:N? A) Comma-separated column B) Merge into STUDENT C) STUDENT_CLUB with two FKs D) ClubID on STUDENT
13. JoinDate per student-club pair lives in? A) STUDENT_CLUB/MEMBERSHIP B) STUDENT C) CLUB D) List column
14. Which is NOT 1NF? A) PERSON(PersonID, LastName) B) CLASS(ClassID, Title) C) STUDENT(StudentID, PhoneNumbers list) D) PRODUCT(ProductID, Price)
15. Dept location repeated per employee, changed inconsistently? A) Deletion anomaly only B) Update anomaly C) Physical independence D) RBAC
16. A → B, B → C. Infer? A) C → A B) A → C C) B → A D) C → B
17. R(StudentID, ClassID, StudentName, Mark), key (StudentID, ClassID), StudentID → StudentName. Issue? A) Partial dependency B) Not 1NF (numeric IDs) C) Multivalued attribute D) Lock needed
18. R(EmployeeID, UnitID, UnitName), EmployeeID → UnitID, UnitID → UnitName. Why not 3NF? A) Must be numeric B) Extra PK C) Nonkey determinant UnitID determines UnitName D) Two indexes
19. True about 2NF? A) No FKs B) Requires 1NF + removes partial deps on candidate keys C) Every determinant a superkey D) Forbids joins
20. Prevent disclosure of grades? A) Availability B) Confidentiality C) Optimization D) Durability
21. Prevent unauthorized grade modification? A) Integrity B) Availability C) Physical independence D) Sorting
22. Recovery keeps portal usable after outage? A) Confidentiality B) Atomicity C) Availability D) Normalization
23. MFA passes, table access denied? A) Authn succeeded; authz denied B) Authn failed C) Table corrupted D) RBAC disabled

> [!success]- Answer key
> 1 B · 2 C · 3 A · 4 C · 5 A · 6 B · 7 C · 8 A · 9 B · 10 B · 11 B · 12 C · 13 A · 14 C · 15 B · 16 B · 17 A · 18 C · 19 B · 20 B · 21 A · 22 C · 23 A
> - **7:** COUNT of the nullable right-side key skips the NULL-extended row.
> - **19:** Option C is the *BCNF* definition — a classic distractor.

## Normalization Drill (extra practice)

**N1.** `ORDER_LINE(OrderID, ProductID, OrderDate, CustomerID, ProductName, Qty)`; key (OrderID, ProductID). FDs: OrderID → OrderDate, CustomerID · ProductID → ProductName · (OrderID, ProductID) → Qty. Decompose to 2NF.

> [!example]- Answer
> Partial deps: OrderID → OrderDate, CustomerID and ProductID → ProductName.
> ```
> ORDERS(OrderID PK, OrderDate, CustomerID)
> PRODUCT(ProductID PK, ProductName)
> ORDER_LINE(OrderID PK/FK, ProductID PK/FK, Qty)
> ```

**N2.** `EMPLOYEE(EmpID, EmpName, ZipCode, City, State)`; EmpID → EmpName, ZipCode; ZipCode → City, State. Highest normal form? Fix it.

> [!example]- Answer
> Single key → 2NF. ZipCode → City, State is transitive (ZipCode not a key) → **not 3NF**.
> ```
> ZIP(ZipCode PK, City, State)
> EMPLOYEE(EmpID PK, EmpName, ZipCode FK → ZIP)
> ```

**N3.** `PATIENT(PatientID, Name, Allergies)` where Allergies = "peanuts, penicillin". What's wrong?

> [!example]- Answer
> Not atomic → violates **1NF**. Fix: `PATIENT(PatientID PK, Name)` + `PATIENT_ALLERGY(PatientID PK/FK, Allergy PK)`.

**N4.** `R(A, B, C, D)`; key (A, B). FDs: AB → C, B → D. Normal form?

> [!example]- Answer
> B → D: D depends on part of the key → **partial dependency → 1NF only**. Decompose: `R1(A PK, B PK/FK, C)`, `R2(B PK, D)`.

**N5.** `R(A, B, C, D)`; key A. FDs: A → B, A → C, C → D. Normal form?

> [!example]- Answer
> Single key → 2NF. C → D, C isn't a key → transitive → **not 3NF**. Decompose: `R1(A PK, B, C FK)`, `R2(C PK, D)`.

**N6.** `COURSE_SECTION(CourseID, Section, Semester, Instructor, InstructorOffice)`; key (CourseID, Section, Semester). FDs: key → Instructor; Instructor → InstructorOffice. What's the issue?

> [!example]- Answer
> No partial deps (Instructor needs the full key) → 2NF. Instructor → InstructorOffice is transitive → **not 3NF**.
> ```
> INSTRUCTOR(Instructor PK, InstructorOffice)
> COURSE_SECTION(CourseID PK, Section PK, Semester PK, Instructor FK)
> ```

**N7.** Given A → B and B → C on `R(A, B, C)`, what's the candidate key, and why?

> [!example]- Answer
> **A**. A → B directly, and A → C by transitivity, so A determines everything and is minimal.

## Practice — Written (W1–W11)

Work these from the PDF, then check against §1–§5 above (W1, W2, W4, W7, W8, W9, W10, W11 are all worked there).
