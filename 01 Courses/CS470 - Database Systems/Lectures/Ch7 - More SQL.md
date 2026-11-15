---
tags: [CS470, SQL, advanced-queries, views, aggregation]
chapter: 7
type: lecture
course: CS470
---

# Ch7 - More SQL

## 7.1 Overview

> [!note] Class Notes
> 

Topics covered:
- NULL comparisons and three-valued logic
- Nested (subqueries) and correlated queries
- EXISTS / NOT EXISTS
- Joined tables and outer joins
- Aggregate functions (COUNT, SUM, MAX, MIN, AVG)
- GROUP BY and HAVING
- CREATE ASSERTION and CREATE TRIGGER
- Views (virtual tables)
- ALTER TABLE and DROP

> [!question] Questions to Revisit
> 

---

## 7.2 NULL and Three-Valued Logic

> [!note] Class Notes
> 

### Meanings of NULL
| Meaning | Example |
|---------|---------|
| **Unknown value** | A person's date of birth not recorded |
| **Unavailable/withheld** | Phone number exists but not shared |
| **Not applicable** | Maiden name for a man |

Each individual NULL is considered different from every other NULL — you cannot compare NULLs with `=`.

### Three-Valued Logic Truth Tables

**AND:**
| | TRUE | FALSE | UNKNOWN |
|---|---|---|---|
| **TRUE** | TRUE | FALSE | UNKNOWN |
| **FALSE** | FALSE | FALSE | FALSE |
| **UNKNOWN** | UNKNOWN | FALSE | UNKNOWN |

**OR:**
| | TRUE | FALSE | UNKNOWN |
|---|---|---|---|
| **TRUE** | TRUE | TRUE | TRUE |
| **FALSE** | TRUE | FALSE | UNKNOWN |
| **UNKNOWN** | TRUE | UNKNOWN | UNKNOWN |

**NOT:**
| | Result |
|---|---|
| TRUE | FALSE |
| FALSE | TRUE |
| UNKNOWN | UNKNOWN |

> [!tip] Key Rule
> A WHERE clause only selects tuples where the condition evaluates to **TRUE**. Tuples with UNKNOWN are rejected.

### IS NULL / IS NOT NULL

Use `IS NULL` or `IS NOT NULL` — never `= NULL`:
```sql
-- Q18: Retrieve employees who have no supervisor
SELECT Fname, Lname
FROM EMPLOYEE
WHERE Super_ssn IS NULL;
```

> [!question] Questions to Revisit
> 

---

## 7.3 Nested Queries (Subqueries)

> [!note] Class Notes
> 

### IN Operator
`IN` compares a value *v* with a set *V* and returns TRUE if *v* is in *V*:

```sql
-- Q4A: Projects involving Smith as employee OR as manager
SELECT DISTINCT Pnumber FROM PROJECT
WHERE Pnumber IN
    (SELECT Pnumber FROM PROJECT, DEPARTMENT, EMPLOYEE
     WHERE Dnum=Dnumber AND Mgr_ssn=Ssn AND Lname='Smith')
OR Pnumber IN
    (SELECT Pno FROM WORKS_ON, EMPLOYEE
     WHERE Essn=Ssn AND Lname='Smith');
```

### Tuple Comparisons with IN
You can compare tuples of values:
```sql
-- Find employees working same (project, hours) as employee 123456789
SELECT DISTINCT Essn FROM WORKS_ON
WHERE (Pno, Hours) IN
    (SELECT Pno, Hours FROM WORKS_ON WHERE Essn='123456789');
```

### ANY / SOME and ALL Operators
Compare a single value against a set returned by a subquery:

| Operator | Meaning |
|---------|---------|
| `= ANY` (or `= SOME`) | Equivalent to `IN` |
| `> ANY` | Greater than at least one value in set |
| `> ALL` | Greater than every value in set |
| `<> ALL` | Equivalent to `NOT IN` |

```sql
-- Find employees who earn more than ALL dept 5 employees
SELECT Lname, Fname FROM EMPLOYEE
WHERE Salary > ALL (SELECT Salary FROM EMPLOYEE WHERE Dno=5);
```

> [!question] Questions to Revisit
> 

---

## 7.4 Correlated Nested Queries

> [!note] Class Notes
> 

```sql
-- Q16: Employees who have a dependent with same first name and sex
SELECT E.Fname, E.Lname
FROM EMPLOYEE AS E
WHERE E.Ssn IN
    (SELECT Essn FROM DEPENDENT AS D
     WHERE E.Fname = D.Dependent_name AND E.Sex = D.Sex);
```

Here `E.Fname` and `E.Sex` refer to the outer EMPLOYEE tuple — so the subquery changes for each outer row.

> [!tip] Best Practice
> Always use aliases for all tables in queries with subqueries to avoid ambiguity.

---

## 7.5 EXISTS and NOT EXISTS

> [!note] Class Notes
> 

| Function | Returns TRUE when... |
|---------|----------------------|
| `EXISTS(Q)` | Q returns at least one tuple |
| `NOT EXISTS(Q)` | Q returns no tuples |
| `UNIQUE(Q)` | Q returns no duplicate tuples |

```sql
-- Find employees who have a dependent with same name and sex (using EXISTS)
SELECT E.Fname, E.Lname
FROM EMPLOYEE AS E
WHERE EXISTS
    (SELECT * FROM DEPENDENT AS D
     WHERE E.Ssn = D.Essn AND E.Sex = D.Sex
     AND E.Fname = D.Dependent_name);

-- Find employees who have NO dependents (using NOT EXISTS)
SELECT Fname, Lname
FROM EMPLOYEE
WHERE NOT EXISTS
    (SELECT * FROM DEPENDENT WHERE Ssn = Essn);
```

> [!question] Questions to Revisit
> 

---

## 7.6 Explicit Sets and Renaming

> [!note] Class Notes
> 

```sql
-- Find projects with numbers 1, 2, or 3
SELECT * FROM PROJECT WHERE Pnumber IN (1, 2, 3);
```

**Renaming result attributes with AS:**
```sql
-- Q8A: Show supervisor names with meaningful column names
SELECT E.Lname AS Employee_name, S.Lname AS Supervisor_name
FROM EMPLOYEE AS E, EMPLOYEE AS S
WHERE E.Super_ssn = S.Ssn;
```

---

## 7.7 Joined Tables and Outer Joins

> [!note] Class Notes
> 

### Inner Join (default)
Only returns tuples with a match in both tables:
```sql
-- Q1A: Same as Q1 using explicit JOIN syntax
SELECT Fname, Lname, Address
FROM (EMPLOYEE JOIN DEPARTMENT ON Dno=Dnumber)
WHERE Dname='Research';
```

### Join Types

| Join Type | Returns | NULL Padding |
|-----------|---------|--------------|
| `INNER JOIN` (default) | Only matching tuples | None |
| `NATURAL JOIN` | Matching on same-named attributes (implicit EQUIJOIN) | None |
| `LEFT OUTER JOIN` | All left tuples | Right attributes NULL if no match |
| `RIGHT OUTER JOIN` | All right tuples | Left attributes NULL if no match |
| `FULL OUTER JOIN` | All tuples from both sides | NULLs on whichever side has no match |

```sql
-- LEFT OUTER JOIN: all employees, even those without a department
SELECT E.Lname, D.Dname
FROM EMPLOYEE E LEFT OUTER JOIN DEPARTMENT D
ON E.Dno = D.Dnumber;

-- NATURAL JOIN: joins on common attribute names automatically
SELECT Fname, Lname, Dname
FROM EMPLOYEE NATURAL JOIN DEPARTMENT;
```

> [!tip] Exam Tip
> INNER JOIN = only matched pairs. LEFT OUTER JOIN = all from left, NULLs on right for unmatched. RIGHT = opposite. FULL = all from both.

> [!question] Questions to Revisit
> 

---

## 7.8 Aggregate Functions

> [!note] Class Notes
> 

| Function | Description |
|---------|-------------|
| `COUNT(*)` | Count all rows in result |
| `COUNT(attr)` | Count non-NULL values of attr |
| `COUNT(DISTINCT attr)` | Count distinct non-NULL values |
| `SUM(attr)` | Sum of numeric values |
| `MAX(attr)` | Maximum value |
| `MIN(attr)` | Minimum value |
| `AVG(attr)` | Average (mean) value |

```sql
-- Q20: Stats for Research department salaries
SELECT SUM(Salary), MAX(Salary), MIN(Salary), AVG(Salary)
FROM (EMPLOYEE JOIN DEPARTMENT ON Dno=Dnumber)
WHERE Dname='Research';

-- Q21: Count all employees
SELECT COUNT(*) FROM EMPLOYEE;

-- Q22: Count employees in Research dept
SELECT COUNT(*) FROM EMPLOYEE, DEPARTMENT
WHERE Dno=Dnumber AND Dname='Research';
```

> [!question] Questions to Revisit
> 

---

## 7.9 GROUP BY and HAVING

> [!note] Class Notes
> 

### GROUP BY
- Creates one result tuple per group
- **Rule:** Every non-aggregate attribute in SELECT must appear in GROUP BY
- NULLs in the grouping attribute form their own separate group

```sql
-- Q24: Count and average salary per department
SELECT Dno, COUNT(*), AVG(Salary)
FROM EMPLOYEE
GROUP BY Dno;
```

### HAVING
Filters groups based on aggregate conditions (applied *after* grouping):

```sql
-- Q28: Dept numbers where >5 employees, count earning >$40,000
SELECT Dnumber, COUNT(*)
FROM DEPARTMENT, EMPLOYEE
WHERE Dnumber=Dno AND Salary>40000
AND Dno IN (SELECT Dno FROM EMPLOYEE GROUP BY Dno HAVING COUNT(*)>5)
GROUP BY Dnumber;
```

### Full SELECT Syntax

```sql
SELECT <attribute and function list>
FROM <table list>
[ WHERE <condition> ]
[ GROUP BY <grouping attribute(s)> ]
[ HAVING <group condition> ]
[ ORDER BY <attribute list> ];
```

**Execution order (conceptual):** FROM → WHERE → GROUP BY → HAVING → SELECT → ORDER BY

> [!tip] WHERE vs HAVING
> - `WHERE` filters individual rows **before** grouping
> - `HAVING` filters groups **after** grouping
> - You cannot use aggregate functions in WHERE; use HAVING instead

> [!question] Questions to Revisit
> 

---

## 7.10 Assertions and Triggers

> [!note] Class Notes
> 

### CREATE ASSERTION
Specifies general constraints using a CHECK condition. Use when CHECK on a column or table is insufficient:

```sql
-- No employee can earn more than their department manager
CREATE ASSERTION SALARY_CONSTRAINT
CHECK (NOT EXISTS
    (SELECT * FROM EMPLOYEE E, EMPLOYEE M, DEPARTMENT D
     WHERE E.Salary > M.Salary
     AND E.Dno = D.Dnumber
     AND D.Mgr_ssn = M.Ssn));
```

The assertion is violated if the SELECT returns any rows (NOT EXISTS fails).

### CREATE TRIGGER
Specifies automatic actions triggered by database events. A trigger has three components:

| Component | Description |
|-----------|-------------|
| **Event** | INSERT, DELETE, or UPDATE on a specific table |
| **Condition** | Optional WHEN clause |
| **Action** | SQL statements to execute |

```sql
CREATE TRIGGER SALARY_VIOLATION
BEFORE INSERT OR UPDATE OF Salary ON EMPLOYEE
FOR EACH ROW
WHEN (NEW.Salary > (SELECT Salary FROM EMPLOYEE WHERE Ssn = NEW.Super_ssn))
    SIGNAL SQLSTATE '75001' SET MESSAGE_TEXT = 'Salary exceeds supervisor';
```

> [!question] Questions to Revisit
> 

---

## 7.11 Views (Virtual Tables)

> [!note] Class Notes
> 

### CREATE VIEW
```sql
-- V1: Simple view joining employee, project, works_on
CREATE VIEW WORKS_ON1
AS SELECT Fname, Lname, Pname, Hours
   FROM EMPLOYEE, PROJECT, WORKS_ON
   WHERE Ssn=Essn AND Pno=Pnumber;

-- V2: Aggregate view with renamed columns
CREATE VIEW DEPT_INFO(Dept_name, No_of_emps, Total_sal)
AS SELECT Dname, COUNT(*), SUM(Salary)
   FROM DEPARTMENT, EMPLOYEE
   WHERE Dnumber=Dno
   GROUP BY Dname;
```

### Querying Views
Views can be queried exactly like base tables:
```sql
SELECT Fname, Lname FROM WORKS_ON1 WHERE Pname='ProductX';
```

### DROP VIEW
```sql
DROP VIEW WORKS_ON1;
```

### View Implementation Approaches

| Approach | Description | Drawback |
|---------|-------------|----------|
| **Query Modification** | Rewrite view query against base tables at query time | Inefficient for complex views |
| **View Materialization** | Physically create a temporary table when view is first queried | Requires incremental update strategy when base tables change |

### Updating Views
- **Simple views** (single table, no aggregates): updates can be mapped to base table
- **Join views**: often ambiguous — DBMS cannot determine which base table to update
- `WITH CHECK OPTION`: ensures updates through a view satisfy the view's WHERE condition
- **In-line views**: view defined directly in the FROM clause of a query

```sql
-- View with WITH CHECK OPTION
CREATE VIEW DEPT5_EMP
AS SELECT * FROM EMPLOYEE WHERE Dno=5
WITH CHECK OPTION;  -- Cannot insert rows with Dno != 5 through this view
```

> [!question] Questions to Revisit
> 

---

## 7.12 Schema Change Statements

> [!note] Class Notes
> 

### DROP Command
Removes schema elements (tables, views, domains, constraints):

```sql
DROP SCHEMA COMPANY CASCADE;   -- Drops schema and all its elements
DROP TABLE EMPLOYEE CASCADE;   -- Drops table and all dependent elements
DROP TABLE EMPLOYEE RESTRICT;  -- Drops only if no other elements reference it
```

| Option | Behavior |
|--------|----------|
| `CASCADE` | Also drops all dependent elements |
| `RESTRICT` | Fails if any dependent elements exist |

### ALTER TABLE Command
Modifies an existing table's structure:

```sql
-- Add a new column (existing rows get NULL or DEFAULT)
ALTER TABLE COMPANY.EMPLOYEE ADD COLUMN Job VARCHAR(12);

-- Drop a column
ALTER TABLE COMPANY.EMPLOYEE DROP COLUMN Address CASCADE;

-- Add a named constraint
ALTER TABLE COMPANY.EMPLOYEE
ADD CONSTRAINT VALID_SALARY CHECK (Salary > 0);

-- Drop a named constraint
ALTER TABLE COMPANY.EMPLOYEE DROP CONSTRAINT EMPSUPERFK CASCADE;
```

> [!tip] Key Point
> ALTER TABLE ADD COLUMN sets the new column to NULL in all existing rows (unless a DEFAULT is specified). Adding a NOT NULL column without a DEFAULT will fail if the table has existing rows.

> [!question] Questions to Revisit
> 

---

## Chapter Summary

| Topic                 | Key Concepts                                                     |
| --------------------- | ---------------------------------------------------------------- |
| NULL / 3-valued logic | TRUE/FALSE/UNKNOWN; IS NULL; NULLs rejected by WHERE             |
| Nested queries        | IN, NOT IN, ANY/SOME, ALL; uncorrelated vs correlated            |
| EXISTS / NOT EXISTS   | Check if subquery result is empty                                |
| Joined tables         | INNER, LEFT/RIGHT/FULL OUTER, NATURAL JOIN                       |
| Aggregate functions   | COUNT, SUM, MAX, MIN, AVG; NULLs discarded                       |
| GROUP BY / HAVING     | Partition → aggregate → filter groups                            |
| Assertions            | CREATE ASSERTION ... CHECK (NOT EXISTS ...)                      |
| Triggers              | Event-Condition-Action; CREATE TRIGGER                           |
| Views                 | CREATE VIEW ... AS SELECT; query modification vs materialization |
| Schema changes        | DROP (CASCADE/RESTRICT), ALTER TABLE                             |

**Related Chapters:** [[Ch6 - SQL]] | [[Ch8 - Relational Algebra]] | [[Ch9 - Relational DB Design]]