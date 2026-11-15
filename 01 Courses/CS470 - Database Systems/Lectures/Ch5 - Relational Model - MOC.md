---
tags: [CS470, MOC, relational-model, chapter5]
aliases: [Ch5 MOC, Relational Model MOC]
type: moc
course: CS470
---

# Ch5 - Relational Model - MOC

## Core Concepts

- [[Relation|relation]] — table of values; set of tuples over Cartesian product of domains
- [[Relation|tuple]] — row in a relation; ordered list of atomic values <v1, v2, ..., vn>
- [[Attribute|attribute]] — column; has a domain dom(Ai)
- [[Relation|domain]] — set of atomic values for an attribute
- [[Relation|relation schema]] — R(A1, ..., An); name + attribute list; defines degree
- [[Relation|relation state]] — r(R) ⊆ dom(A1) × ... × dom(An); the actual data
- [[Relation|degree]] — number of attributes (n); fixed in schema
- [[Relation|cardinality]] — number of tuples (m); changes with data

## Key Notation

| Symbol | Meaning |
|--------|---------|
| R(A1,...,An) | Relation schema |
| r(R) | Relation state (actual table) |
| t[Ai] or t.Ai | Value of attribute Ai in tuple t |
| t[Au,Aw,...] | Sub-tuple of selected attributes |
| Q, R, S | Schema names (convention) |
| q, r, s | Relation states (convention) |
| t, u, v | Tuples (convention) |

## Three Types of Constraints

- [[Relational Integrity Constraints|inherent constraint]] — implicit; built into model (no duplicates, atomic values)
- [[Relational Integrity Constraints|schema-based constraint]] — explicit; expressed in DDL (domain, key, null, entity, referential)
- [[Relational Integrity Constraints|application constraint]] — business rules; enforced in code (triggers, app layer)

## Key Types

| Key Type | Definition |
|----------|-----------|
| [[Keys (Relational Model)\|superkey]] | Unique combination; may have redundant attributes |
| [[Keys (Relational Model)\|key]] | Minimal superkey; no redundant attributes |
| [[Keys (Relational Model)\|candidate key]] | Any key; schema may have multiple |
| [[Keys (Relational Model)\|primary key]] | Designated candidate key; underlined; cannot be NULL |
| [[Keys (Relational Model)\|unique key]] | Non-PK candidate keys |
| Natural key | Real-world attribute (SSN, ISBN) |
| Surrogate key | Auto-increment or GUID; artificial |

## Integrity Constraints

- [[Relational Integrity Constraints|entity integrity constraint]] — No primary key value can be NULL
- [[Relational Integrity Constraints|referential integrity constraint]] — FK values must exist as PK in referenced relation (or be NULL)
- [[Keys (Relational Model)|foreign key]] — dom(FK) = dom(PK); links two relations
- [[Relational Integrity Constraints|domain constraint]] — values must be atomic and from correct domain

## COMPANY Schema

| Relation | Primary Key | Foreign Keys |
|----------|-------------|-------------|
| EMPLOYEE(Fname,Minit,Lname,**Ssn**,Bdate,Address,Sex,Salary,Super_ssn,Dno) | Ssn | Super_ssn→EMPLOYEE.Ssn; Dno→DEPARTMENT.Dnumber |
| DEPARTMENT(Dname,**Dnumber**,Mgr_ssn,Mgr_start_date) | Dnumber | Mgr_ssn→EMPLOYEE.Ssn |
| DEPT_LOCATIONS(**Dnumber**,**Dlocation**) | Dnumber+Dlocation | Dnumber→DEPARTMENT.Dnumber |
| PROJECT(Pname,**Pnumber**,Plocation,Dnum) | Pnumber | Dnum→DEPARTMENT.Dnumber |
| WORKS_ON(**Essn**,**Pno**,Hours) | Essn+Pno | Essn→EMPLOYEE.Ssn; Pno→PROJECT.Pnumber |
| DEPENDENT(**Essn**,**Dependent_name**,Sex,Bdate,Relationship) | Essn+Dependent_name | Essn→EMPLOYEE.Ssn |

## Update Operations

| Operation | Constraints It Can Violate | Violation Response |
|-----------|---------------------------|-------------------|
| [[Relational Update Operations\|INSERT]] | Domain, Key, Entity integrity, Referential integrity | Reject insertion |
| [[Relational Update Operations\|DELETE]] | Referential integrity only | RESTRICT / CASCADE / SET NULL |
| [[Relational Update Operations\|UPDATE]] | Same as insert/delete depending on attribute | Reject or cascade |

## DELETE Violation Strategies

| Strategy | Description |
|----------|-------------|
| RESTRICT | Reject the deletion |
| CASCADE | Delete all referencing tuples |
| SET NULL / SET DEFAULT | Nullify or default FK in referencing tuples |

## Related Chapters

- [[Ch3 - ER Model]] — ER design mapped to relational in Ch9
- [[Ch2 - DB Architecture]] — DBMS architecture and schemas
- [[Ch6 - SQL]] — SQL implements relational model operations
- [[Ch8 - Relational Algebra]] — Formal query operations on relations
- [[Ch9 - Relational DB Design]] — ER-to-relational mapping algorithms
- [[Ch14 - Normalization]] — Formal theory for good schema design
- [[Ch20 - Introduction to Transaction Processing|Ch20 - Transaction Processing]] — ACID; transactions and consistency
