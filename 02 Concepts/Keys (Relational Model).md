---
type: concept
courses: [CS470]
aliases: ["Superkey", "Candidate Key", "Primary Key", "Foreign Key", "Unique Key"]
tags: [database, relational]
---
# Keys (Relational Model)

**In one sentence:** Sets of attributes that uniquely identify tuples — from any unique set (superkey) down to the chosen identifier (primary key) and cross-table references (foreign key).

| Key | Definition | Example (EMPLOYEE) |
|---|---|---|
| **Superkey** | Any attribute set with no two tuples equal on it | {Ssn, Lname} |
| **Key** (minimal superkey) | Superkey where removing any attribute breaks uniqueness | {Ssn} |
| **Candidate key** | Any of several keys a relation has | Ssn; maybe an employee ID |
| **Primary key** | The candidate key chosen to identify tuples — underlined; cannot be NULL | Ssn |
| **Unique key** (alternate) | A candidate key not chosen as primary — `UNIQUE` in SQL | Dname in DEPARTMENT |
| **Foreign key** | Attributes that reference another relation's primary key | Dno → DEPARTMENT.Dnumber |

Every key is a superkey; not every superkey is a key.

## Where they show up
- Enforced by [[Relational Integrity Constraints]]
- Defined in SQL DDL → [[Ch6 - SQL#6.5 SQL Constraints|Ch6 §6.5]]
- Drive [[Normalization]] (prime vs. non-prime attributes) → [[Ch14 - Normalization#14.4 Key Definitions|Ch14 §14.4]]

## Related
- [[Ch5 - Relational Model#5.4 Key Constraints|Ch5 §5.4]]
