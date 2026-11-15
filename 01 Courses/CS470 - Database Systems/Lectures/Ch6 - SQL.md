---
tags: [CS470, SQL, DDL, DML, database]
chapter: 6
type: lecture
course: CS470
---

# Ch6 - SQL

## 6.1 SQL Overview

> [!note] Class Notes
> 

SQL is a **comprehensive language** — it handles:
- **Data Definition Language (DDL)**: CREATE, ALTER, DROP
- **Data Manipulation Language (DML)**: SELECT, INSERT, UPDATE, DELETE
- **Constraint specification**
- **View definition**
- **Authorization** (GRANT, REVOKE)
- **Transaction control**

SQL is considered both a **data definition** and a **data manipulation** language. It operates on *relations* (tables) and returns *relations* as results, making it **closed** under the relational model.

> [!question] Questions to Revisit
> 

---

## 6.2 SQL Data Definition — Schemas and Catalogs

> [!note] Class Notes
> 

| Concept | Description |
|---------|-------------|
| **Catalog** | Named collection of schemas (like a database instance) |
| **Schema** | Named collection of related tables, views, domains, and constraints |
| **Base Table** | Physically stored relation |
| **Virtual Table / View** | Derived, not physically stored |

```sql
CREATE SCHEMA COMPANY AUTHORIZATION 'Jsmith';
```

- The schema name is `COMPANY`, owned by user `Jsmith`
- All objects (tables, views) created within this schema belong to it
- Default schema used if no schema specified

> [!question] Questions to Revisit
> 

---

## 6.3 CREATE TABLE — Defining Relations

> [!note] Class Notes
> 

**General form:**
```sql
CREATE TABLE <table_name> (
    <attribute1> <datatype> [constraints],
    <attribute2> <datatype> [constraints],
    ...
    [table-level constraints]
);
```

### COMPANY Schema — Full DDL

```sql
CREATE TABLE EMPLOYEE (
    Fname       VARCHAR(15)     NOT NULL,
    Minit       CHAR,
    Lname       VARCHAR(15)     NOT NULL,
    Ssn         CHAR(9)         NOT NULL,
    Bdate       DATE,
    Address     VARCHAR(30),
    Sex         CHAR,
    Salary      DECIMAL(10,2),
    Super_ssn   CHAR(9),
    Dno         INT             NOT NULL,
    CONSTRAINT EMPPK PRIMARY KEY (Ssn),
    CONSTRAINT EMPSUPERFK FOREIGN KEY (Super_ssn)
        REFERENCES EMPLOYEE(Ssn)
        ON DELETE SET NULL ON UPDATE CASCADE,
    CONSTRAINT EMPDEPTFK FOREIGN KEY (Dno)
        REFERENCES DEPARTMENT(Dnumber)
        ON DELETE SET DEFAULT ON UPDATE CASCADE
);

CREATE TABLE DEPARTMENT (
    Dname       VARCHAR(15)     NOT NULL,
    Dnumber     INT             NOT NULL,
    Mgr_ssn     CHAR(9)         NOT NULL,
    Mgr_start_date DATE,
    CONSTRAINT DEPTPK PRIMARY KEY (Dnumber),
    CONSTRAINT DEPTSK UNIQUE (Dname),
    CONSTRAINT DEPTMGRFK FOREIGN KEY (Mgr_ssn)
        REFERENCES EMPLOYEE(Ssn)
        ON DELETE SET DEFAULT ON UPDATE CASCADE
);

CREATE TABLE DEPT_LOCATIONS (
    Dnumber     INT             NOT NULL,
    Dlocation   VARCHAR(15)     NOT NULL,
    CONSTRAINT DEPTLOCPK PRIMARY KEY (Dnumber, Dlocation),
    CONSTRAINT DEPTLOCFK FOREIGN KEY (Dnumber)
        REFERENCES DEPARTMENT(Dnumber)
        ON DELETE CASCADE ON UPDATE CASCADE
);

CREATE TABLE PROJECT (
    Pname       VARCHAR(15)     NOT NULL,
    Pnumber     INT             NOT NULL,
    Plocation   VARCHAR(15),
    Dnum        INT             NOT NULL,
    CONSTRAINT PROJPK PRIMARY KEY (Pnumber),
    CONSTRAINT PROJSK UNIQUE (Pname),
    CONSTRAINT PROJDEPTFK FOREIGN KEY (Dnum)
        REFERENCES DEPARTMENT(Dnumber)
        ON DELETE CASCADE ON UPDATE CASCADE
);

CREATE TABLE WORKS_ON (
    Essn        CHAR(9)         NOT NULL,
    Pno         INT             NOT NULL,
    Hours       DECIMAL(3,1)    NOT NULL,
    CONSTRAINT WORKSONPK PRIMARY KEY (Essn, Pno),
    CONSTRAINT WORKSONEMPFK FOREIGN KEY (Essn)
        REFERENCES EMPLOYEE(Ssn)
        ON DELETE CASCADE ON UPDATE CASCADE,
    CONSTRAINT WORKSONPROJFK FOREIGN KEY (Pno)
        REFERENCES PROJECT(Pnumber)
        ON DELETE CASCADE ON UPDATE CASCADE
);

CREATE TABLE DEPENDENT (
    Essn        CHAR(9)         NOT NULL,
    Dependent_name VARCHAR(15)  NOT NULL,
    Sex         CHAR,
    Bdate       DATE,
    Relationship VARCHAR(8),
    CONSTRAINT DEPENDENTPK PRIMARY KEY (Essn, Dependent_name),
    CONSTRAINT DEPENDENTFK FOREIGN KEY (Essn)
        REFERENCES EMPLOYEE(Ssn)
        ON DELETE CASCADE ON UPDATE CASCADE
);
```

> [!tip] Exam Tip
> Note that EMPLOYEE and DEPARTMENT have a circular FK dependency. In practice, create both tables first (without FKs), then add FKs using ALTER TABLE.

> [!question] Questions to Revisit
> 

---

## 6.4 SQL Data Types

> [!note] Class Notes
> 

| Category | Types | Notes |
|----------|-------|-------|
| **Integer** | `INTEGER` / `INT`, `SMALLINT`, `BIGINT` | Whole numbers |
| **Floating Point** | `FLOAT(n)`, `REAL`, `DOUBLE PRECISION` | Approximate reals |
| **Fixed Decimal** | `DECIMAL(i,j)` / `NUMERIC(i,j)` | Exact; i=total digits, j=decimal places |
| **Character Fixed** | `CHAR(n)` / `CHARACTER(n)` | Padded with spaces to length n |
| **Character Variable** | `VARCHAR(n)` / `CHARACTER VARYING(n)` | Stores actual length up to n |
| **Bit String Fixed** | `BIT(n)` | Fixed-length bit string |
| **Bit String Variable** | `BIT VARYING(n)` | Variable bit string |
| **Boolean** | `BOOLEAN` | TRUE / FALSE / UNKNOWN |
| **Date** | `DATE` | Format: YYYY-MM-DD |
| **Time** | `TIME` | Format: HH:MM:SS |
| **Timestamp** | `TIMESTAMP` | DATE + TIME |
| **Interval** | `INTERVAL` | Duration of time |
| **Large Objects** | `BLOB`, `CLOB` | Binary/Character Large Objects |

**Custom types and domains:**
```sql
CREATE DOMAIN SSN_TYPE AS CHAR(9);
CREATE TYPE DOLLARS AS DECIMAL(10,2) FINAL;
```

> [!question] Questions to Revisit
> 

---

## 6.5 SQL Constraints

> [!note] Class Notes
> 

### Attribute-Level Constraints

| Constraint | Description | Example |
|-----------|-------------|---------|
| `NOT NULL` | Attribute cannot be NULL | `Ssn CHAR(9) NOT NULL` |
| `DEFAULT` | Default value if none provided | `Salary DECIMAL DEFAULT 30000` |
| `CHECK` | Restrict domain of values | `CHECK (Salary > 0 AND Salary < 500000)` |
| `PRIMARY KEY` (single-attr) | Identifies tuple uniquely; implies NOT NULL | `Ssn CHAR(9) PRIMARY KEY` |
| `UNIQUE` | Alternate key; allows one NULL | `UNIQUE (Dname)` |

### Table-Level Constraints

```sql
-- Multi-attribute primary key
CONSTRAINT WORKSONPK PRIMARY KEY (Essn, Pno)

-- Foreign key with referential actions
CONSTRAINT EMPDEPTFK FOREIGN KEY (Dno)
    REFERENCES DEPARTMENT(Dnumber)
    ON DELETE SET DEFAULT
    ON UPDATE CASCADE

-- Check constraint on tuple
CONSTRAINT DEPTMGR CHECK (Dept_create_date <= Mgr_start_date)
```

### Referential Triggered Actions (ON DELETE / ON UPDATE)

| Action | Behavior |
|--------|----------|
| `RESTRICT` (default) | Reject the operation if it would violate RI |
| `CASCADE` | Propagate the change to referencing tuples |
| `SET NULL` | Set FK to NULL in referencing tuples |
| `SET DEFAULT` | Set FK to its default value in referencing tuples |

> [!note] Class Notes
> 

> [!question] Questions to Revisit
> 

---

## 6.6 Basic SQL Retrieval Queries (SELECT)

> [!note] Class Notes
> 

```sql
SELECT <attribute list>
FROM   <table list>
[ WHERE <condition> ]
[ ORDER BY <attribute list> ];
```

| Clause | Purpose |
|--------|---------|
| `SELECT` | Projection — which attributes to return |
| `FROM` | Which tables to query (forms Cartesian product if multiple) |
| `WHERE` | Selection — filter rows (join condition + search condition) |
| `ORDER BY` | Sort the result |

### Key Concepts

**SQL is a multiset (bag) language** — unlike the relational model, SQL allows duplicate tuples in results. Use `DISTINCT` to eliminate duplicates:
```sql
SELECT DISTINCT Salary FROM EMPLOYEE;
```

**Logical comparison operators:** `=`, `<`, `<=`, `>`, `>=`, `<>` (not equal)

**Qualifying ambiguous attribute names:**
```sql
SELECT E.Fname, D.Dname
FROM EMPLOYEE E, DEPARTMENT D
WHERE E.Dno = D.Dnumber;
```

**Aliases (tuple variables) using AS:**
```sql
SELECT E.Fname, E.Lname, S.Fname, S.Lname
FROM EMPLOYEE AS E, EMPLOYEE AS S
WHERE E.Super_ssn = S.Ssn;
```

**Select all attributes:**
```sql
SELECT * FROM EMPLOYEE WHERE Dno = 5;
```

**Missing WHERE = CROSS PRODUCT** (every combination of tuples — usually an error!):
```sql
SELECT Ssn, Dname FROM EMPLOYEE, DEPARTMENT;  -- Cartesian product!
```

### Query Examples

```sql
-- Q0: Retrieve all employees in dept 5 with salary > 30000
SELECT Fname, Lname, Salary
FROM EMPLOYEE
WHERE Dno = 5 AND Salary > 30000;

-- Q1: Retrieve name and address of employees working on 'ProductX'
SELECT E.Fname, E.Lname, E.Address
FROM EMPLOYEE E, WORKS_ON W, PROJECT P
WHERE P.Pname = 'ProductX' AND P.Pnumber = W.Pno AND W.Essn = E.Ssn;

-- Self-join to find supervisor names
SELECT E.Fname, E.Lname, S.Fname AS Supervisor_Fname, S.Lname AS Supervisor_Lname
FROM EMPLOYEE AS E, EMPLOYEE AS S
WHERE E.Super_ssn = S.Ssn;
```

> [!question] Questions to Revisit
> 

---

## 6.7 Additional SELECT Features

> [!note] Class Notes
> 

### DISTINCT
Eliminates duplicate rows from result:
```sql
SELECT DISTINCT Pno FROM WORKS_ON WHERE Essn = '123456789';
```

### Set Operations

| Operator | Description | Duplicate Handling |
|---------|-------------|-------------------|
| `UNION` | Set union | Eliminates duplicates |
| `UNION ALL` | Multiset union | Keeps duplicates |
| `EXCEPT` | Set difference | Eliminates duplicates |
| `EXCEPT ALL` | Multiset difference | Keeps duplicates |
| `INTERSECT` | Set intersection | Eliminates duplicates |
| `INTERSECT ALL` | Multiset intersection | Keeps duplicates |

```sql
-- All projects involving dept 5 employees OR managed by dept 5
(SELECT DISTINCT Pnumber FROM PROJECT, DEPARTMENT, EMPLOYEE
 WHERE Dnum = Dnumber AND Mgr_ssn = Ssn AND Lname = 'Smith')
UNION
(SELECT DISTINCT Pno FROM WORKS_ON, EMPLOYEE
 WHERE Essn = Ssn AND Lname = 'Smith');
```

### LIKE — Pattern Matching

| Pattern Symbol | Meaning |
|----------------|---------|
| `%` | Any sequence of zero or more characters |
| `_` | Any single character |

```sql
-- Find employees whose address contains 'Houston, TX'
SELECT Fname, Lname FROM EMPLOYEE WHERE Address LIKE '%Houston, TX%';

-- Find employees born in the 1950s
SELECT Fname, Lname FROM EMPLOYEE WHERE Bdate LIKE '195_______';
```

### Arithmetic Operators
`+`, `-`, `*`, `/` can be used in SELECT clause:
```sql
SELECT Fname, Lname, Salary * 1.10 AS NewSalary FROM EMPLOYEE WHERE Dno = 5;
```

### BETWEEN
```sql
SELECT Fname, Lname FROM EMPLOYEE WHERE Salary BETWEEN 30000 AND 40000;
-- Equivalent to: WHERE Salary >= 30000 AND Salary <= 40000
```

### ORDER BY
```sql
SELECT Fname, Lname, Salary
FROM EMPLOYEE
ORDER BY Salary DESC, Lname ASC;
```
- `ASC` (default) = ascending (A→Z, low→high)
- `DESC` = descending (Z→A, high→low)

> [!question] Questions to Revisit
> 

---

## 6.8 INSERT, DELETE, UPDATE

> [!note] Class Notes
> 

### INSERT
Adds new tuples to a relation.

```sql
-- Insert a single tuple (all attributes in order)
INSERT INTO EMPLOYEE
VALUES ('Richard', 'K', 'Marini', '653298653', '1962-12-30',
        '98 Oak Forest, Katy, TX', 'M', 37000, '653298653', 4);

-- Insert with attribute list (specify only some attributes)
INSERT INTO EMPLOYEE (Fname, Lname, Ssn, Dno)
VALUES ('Richard', 'Marini', '653298653', 4);

-- Bulk insert from a subquery
INSERT INTO WORKS_ON_INFO (Emp_name, Proj_name, Hours_per_week)
SELECT E.Lname, P.Pname, W.Hours
FROM PROJECT P, WORKS_ON W, EMPLOYEE E
WHERE P.Pnumber = W.Pno AND W.Essn = E.Ssn;
```

### DELETE
Removes tuples from a relation.

```sql
DELETE FROM EMPLOYEE WHERE Lname = 'Brown';       -- By name
DELETE FROM EMPLOYEE WHERE Ssn = '123456789';     -- By PK
DELETE FROM EMPLOYEE WHERE Dno = 5;               -- All in dept 5
DELETE FROM EMPLOYEE;                              -- ALL tuples!
```

> [!tip] Key Point
> DELETE can remove zero, one, or many tuples. Without WHERE, it deletes ALL rows. The table structure remains — use DROP TABLE to remove the table itself.

### UPDATE
Modifies attribute values of selected tuples.

```sql
-- Change location and department number of project 10
UPDATE PROJECT
SET Plocation = 'Bellaire', Dnum = 5
WHERE Pnumber = 10;

-- Give all employees in dept 5 a 10% raise
UPDATE EMPLOYEE
SET Salary = Salary * 1.10
WHERE Dno = 5;
```

> [!question] Questions to Revisit
> 

---

## 6.9 Additional SQL Features (Preview)

> [!note] Class Notes
> 

| Feature Area | Description |
|-------------|-------------|
| **Complex Queries** | Nested queries, correlated subqueries, EXISTS, aggregation (GROUP BY, HAVING) |
| **Embedded SQL** | Using SQL in C, Java, Python programs |
| **Physical Design** | Storage parameters, file structures, indexes |
| **Transaction Control** | COMMIT, ROLLBACK, SAVEPOINT |
| **Authorization** | GRANT, REVOKE privileges |
| **Triggers** | Automatic event-action rules |
| **Object-Relational** | User-defined types, inheritance |
| **XML & OLAP** | New data models and analytics |

---

## Chapter Summary

| Topic | Key Points |
|-------|-----------|
| SQL DDL | CREATE SCHEMA, CREATE TABLE, data types, constraints |
| Constraints | NOT NULL, DEFAULT, CHECK, PRIMARY KEY, UNIQUE, FOREIGN KEY |
| Referential Actions | CASCADE, SET NULL, SET DEFAULT, RESTRICT |
| SQL DML — SELECT | SELECT-FROM-WHERE, DISTINCT, aliases, ORDER BY |
| Set Ops | UNION, EXCEPT, INTERSECT (ALL versions for multisets) |
| Pattern Matching | LIKE with % and _ |
| Arithmetic | +, -, *, / in SELECT |
| BETWEEN | Inclusive range filter |
| INSERT | Single tuple or from subquery |
| DELETE | Remove tuples matching WHERE |
| UPDATE | Modify attributes with SET clause |

**Related Chapters:** [[Ch5 - Relational Model]] | [[Ch7 - More SQL]] | [[Ch9 - Relational DB Design]]