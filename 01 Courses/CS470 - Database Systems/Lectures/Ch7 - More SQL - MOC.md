---
tags: [CS470, SQL, MOC]
chapter: 7
type: moc
course: CS470
---

# Ch7 - More SQL — Map of Contents

## Core Concepts
- [[Ch7 - More SQL#7.2 NULL and Three-Valued Logic|NULL & Three-Valued Logic]]
- [[Ch7 - More SQL#7.3 Nested Queries (Subqueries)|Nested Queries & IN]]
- [[Ch7 - More SQL#7.4 Correlated Nested Queries|Correlated Subqueries]]
- [[Ch7 - More SQL#7.5 EXISTS and NOT EXISTS|EXISTS / NOT EXISTS]]
- [[Ch7 - More SQL#7.7 Joined Tables and Outer Joins|Joined Tables & Outer Joins]]
- [[Ch7 - More SQL#7.8 Aggregate Functions|Aggregate Functions]]
- [[Ch7 - More SQL#7.9 GROUP BY and HAVING|GROUP BY & HAVING]]
- [[Ch7 - More SQL#7.10 Assertions and Triggers|Assertions & Triggers]]
- [[Ch7 - More SQL#7.11 Views (Virtual Tables)|Views]]
- [[Ch7 - More SQL#7.12 Schema Change Statements|ALTER & DROP]]

---

## NULL Quick Reference

| Test | Syntax |
|------|--------|
| Is NULL | `WHERE attr IS NULL` |
| Is not NULL | `WHERE attr IS NOT NULL` |
| Three-valued logic result | TRUE / FALSE / UNKNOWN |
| WHERE behavior | Only selects rows where condition = TRUE |

**Truth table shortcuts:**
- `FALSE AND anything` = FALSE
- `TRUE OR anything` = TRUE
- `UNKNOWN AND FALSE` = FALSE
- `UNKNOWN OR TRUE` = TRUE
- `NOT UNKNOWN` = UNKNOWN

---

## Subquery Operators

| Operator | Meaning | Example |
|---------|---------|---------|
| `IN` | Value in set | `WHERE Ssn IN (SELECT ...)` |
| `NOT IN` | Value not in set | `WHERE Ssn NOT IN (SELECT ...)` |
| `= ANY` / `= SOME` | Equal to at least one | Equivalent to IN |
| `> ANY` | Greater than at least one | |
| `> ALL` | Greater than all | |
| `<> ALL` | Not equal to any | Equivalent to NOT IN |
| `EXISTS` | Subquery not empty | `WHERE EXISTS (SELECT ...)` |
| `NOT EXISTS` | Subquery is empty | `WHERE NOT EXISTS (SELECT ...)` |

---

## Join Types

| Join | What it returns |
|------|----------------|
| `INNER JOIN` (default) | Only matching tuples |
| `NATURAL JOIN` | Matching on same-named attributes |
| `LEFT OUTER JOIN` | All left tuples; NULLs on right for unmatched |
| `RIGHT OUTER JOIN` | All right tuples; NULLs on left for unmatched |
| `FULL OUTER JOIN` | All tuples from both sides |

```sql
FROM T1 JOIN T2 ON condition          -- inner join
FROM T1 LEFT OUTER JOIN T2 ON cond   -- left outer
FROM T1 NATURAL JOIN T2               -- natural join
```

---

## Aggregate Functions

| Function | Ignores NULLs? | Use Case |
|---------|---------------|----------|
| `COUNT(*)` | No | Count all rows |
| `COUNT(attr)` | Yes | Count non-NULL values |
| `COUNT(DISTINCT attr)` | Yes | Count distinct values |
| `SUM(attr)` | Yes | Total |
| `AVG(attr)` | Yes | Mean |
| `MAX(attr)` | Yes | Maximum |
| `MIN(attr)` | Yes | Minimum |

---

## GROUP BY / HAVING Pattern

```sql
SELECT grouping_attr, AGG_FUNC(attr)
FROM table
WHERE row_filter          -- filters rows BEFORE grouping
GROUP BY grouping_attr
HAVING group_filter       -- filters groups AFTER grouping
ORDER BY ...;
```

> **WHERE ≠ HAVING**: WHERE filters rows; HAVING filters groups. Aggregates can only appear in SELECT or HAVING, not WHERE.

---

## Full SELECT Syntax

```sql
SELECT [DISTINCT] <attrs/functions>
FROM <tables/joins>
[ WHERE <row condition> ]
[ GROUP BY <grouping attrs> ]
[ HAVING <group condition> ]
[ ORDER BY <attr> [ASC|DESC] ];
```

---

## Views Quick Reference

```sql
-- Create
CREATE VIEW ViewName[(col1, col2, ...)]
AS SELECT ... FROM ... WHERE ...;

-- Query (same as a table)
SELECT * FROM ViewName WHERE ...;

-- Delete
DROP VIEW ViewName;
```

**Updateable view:** single base table, no aggregates, no GROUP BY, no DISTINCT
**WITH CHECK OPTION:** enforces view's WHERE when inserting/updating through view

---

## Schema Change Quick Reference

```sql
-- Add column
ALTER TABLE T ADD COLUMN col type;

-- Drop column
ALTER TABLE T DROP COLUMN col CASCADE;

-- Add constraint
ALTER TABLE T ADD CONSTRAINT name CHECK (...);

-- Drop constraint
ALTER TABLE T DROP CONSTRAINT name CASCADE;

-- Drop table
DROP TABLE T CASCADE;      -- removes dependent objects
DROP TABLE T RESTRICT;     -- fails if dependencies exist

-- Drop schema
DROP SCHEMA name CASCADE;
```

---

## Related Chapters

| Chapter | Topic | Link |
|---------|-------|------|
| Ch6 | Basic SQL | [[Ch6 - SQL]] |
| Ch8 | Relational Algebra | [[Ch8 - Relational Algebra]] |
| Ch9 | Relational DB Design | [[Ch9 - Relational DB Design]] |
| Ch14 | Normalization | [[Ch14 - Normalization]] |
