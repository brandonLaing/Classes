---
tags: [CS470, SQL, MOC]
chapter: 6
type: moc
course: CS470
---

# Ch6 - SQL — Map of Contents

## Core Concepts
- [[Ch6 - SQL#6.1 SQL Overview|SQL as DDL + DML language]]
- [[Ch6 - SQL#6.2 SQL Data Definition — Schemas and Catalogs|Schemas and Catalogs]]
- [[Ch6 - SQL#6.3 CREATE TABLE — Defining Relations|CREATE TABLE]]
- [[Ch6 - SQL#6.4 SQL Data Types|SQL Data Types]]
- [[Ch6 - SQL#6.5 SQL Constraints|Constraints]]
- [[Ch6 - SQL#6.6 Basic SQL Retrieval Queries (SELECT)|SELECT queries]]
- [[Ch6 - SQL#6.7 Additional SELECT Features|DISTINCT, LIKE, BETWEEN, ORDER BY, Set Ops]]
- [[Ch6 - SQL#6.8 INSERT, DELETE, UPDATE|Data Modification]]

---

## DDL Quick Reference

| Statement | Purpose |
|-----------|---------|
| `CREATE SCHEMA name AUTHORIZATION user` | Create a new schema |
| `CREATE TABLE name (...)` | Define a new base table |
| `ALTER TABLE name ADD/DROP/MODIFY ...` | Modify existing table |
| `DROP TABLE name` | Delete table and all data |
| `CREATE DOMAIN name AS type` | Custom domain type |

---

## Data Types Quick Reference

| Type | Use Case |
|------|----------|
| `INT` / `SMALLINT` | Whole numbers |
| `DECIMAL(i,j)` | Exact decimals (e.g., money) |
| `FLOAT` / `REAL` | Approximate reals |
| `CHAR(n)` | Fixed-length string |
| `VARCHAR(n)` | Variable-length string |
| `DATE` | YYYY-MM-DD |
| `TIMESTAMP` | Date + Time |
| `BOOLEAN` | TRUE / FALSE / UNKNOWN |
| `BLOB` | Binary large object |

---

## Constraints Quick Reference

| Constraint | Level | Notes |
|-----------|-------|-------|
| `NOT NULL` | Attribute | Cannot store NULL |
| `DEFAULT value` | Attribute | Value if none given |
| `CHECK (condition)` | Attribute or Table | Domain restriction |
| `PRIMARY KEY` | Attribute or Table | Unique + NOT NULL |
| `UNIQUE` | Attribute or Table | Alternate key; allows NULL |
| `FOREIGN KEY ... REFERENCES ...` | Table | Referential integrity |

### Referential Actions

| Action | ON DELETE | ON UPDATE |
|--------|-----------|-----------|
| `RESTRICT` | Block delete if referenced | Block update if referenced |
| `CASCADE` | Delete referencing rows | Update FK in referencing rows |
| `SET NULL` | Set FK to NULL | Set FK to NULL |
| `SET DEFAULT` | Set FK to default | Set FK to default |

---

## SELECT Syntax Summary

```sql
SELECT [DISTINCT] <attribute list | *>
FROM   <table list>
[ WHERE <condition> ]
[ ORDER BY <attr> [ASC|DESC], ... ];
```

**Operators in WHERE:**
- Comparison: `=`, `<`, `<=`, `>`, `>=`, `<>`
- Pattern: `LIKE '%pattern%'`, `LIKE 'A_C'`
- Range: `BETWEEN low AND high`
- Boolean: `AND`, `OR`, `NOT`

---

## Set Operations

| Operator | Returns | Duplicates |
|---------|---------|-----------|
| `UNION` | A ∪ B | Eliminated |
| `UNION ALL` | A ∪ B | Kept |
| `EXCEPT` | A − B | Eliminated |
| `INTERSECT` | A ∩ B | Eliminated |

---

## DML Quick Reference

```sql
-- INSERT
INSERT INTO Table VALUES (...);
INSERT INTO Table (col1, col2) VALUES (...);
INSERT INTO Table SELECT ... FROM ... WHERE ...;

-- DELETE
DELETE FROM Table WHERE condition;

-- UPDATE
UPDATE Table SET col1 = val1, col2 = val2 WHERE condition;
```

---

## COMPANY Schema Tables

| Relation | Primary Key | Foreign Keys |
|---------|-------------|-------------|
| EMPLOYEE | Ssn | Super_ssn → EMPLOYEE, Dno → DEPARTMENT |
| DEPARTMENT | Dnumber | Mgr_ssn → EMPLOYEE |
| DEPT_LOCATIONS | (Dnumber, Dlocation) | Dnumber → DEPARTMENT |
| PROJECT | Pnumber | Dnum → DEPARTMENT |
| WORKS_ON | (Essn, Pno) | Essn → EMPLOYEE, Pno → PROJECT |
| DEPENDENT | (Essn, Dependent_name) | Essn → EMPLOYEE |

---

## Related Chapters

| Chapter | Topic | Link |
|---------|-------|------|
| Ch5 | Relational Model | [[Ch5 - Relational Model]] |
| Ch7 | More SQL (Subqueries, Aggregation, Views) | [[Ch7 - More SQL]] |
| Ch9 | Relational DB Design | [[Ch9 - Relational DB Design]] |
