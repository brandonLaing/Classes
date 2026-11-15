---
tags: [moc, CS470]
type: moc
course: CS470
---
# MOC — Introduction to Database Systems
*Chapter 1 | [[Ch1 - Introduction|→ Full Notes]]*

---

## Core Concepts

### What is a Database?
- [[Database]] — collection of related data with implicit meaning; built for a specific purpose
- [[Database|Miniworld]] — the "universe of discourse" a database represents (subset of the real world)
- [[Database Catalog|Meta-data]] — data describing the database structure; stored in the database catalog/dictionary

### What is a DBMS?
- [[DBMS]] — collection of programs that enables defining, constructing, manipulating, and sharing a database
- [[Database Catalog]] — where the DBMS stores meta-data; used by both the software and users
- [[Data Abstraction]] — hides storage details; exposed via a data model

### Database vs. Flat Files

| Flat File Problems | DBMS Solution |
|---|---|
| Data redundancy & inconsistency | Controlled redundancy |
| Difficulty accessing data | Query language (SQL) |
| Integrity problems buried in code | Enforced integrity constraints |
| Atomicity failures (partial updates) | [[Transaction]] / ACID |
| Concurrent access collisions | Concurrency control software |
| Security buried in code | Security & authorization subsystem |

---

## Characteristics of the Database Approach

- [[Database Catalog|Self-Describing Database]] — system contains full definition of structure and constraints (the catalog)
- [[Data Abstraction|Program-Data Independence]] — structure stored in catalog separately from access programs; changes to structure don't break programs
- [[Data Model]] — type of data abstraction providing conceptual representation
- [[View]] — subset of the database; may contain virtual data derived from stored data
- [[Transaction]] — executing process with one or more DB accesses; must satisfy ACID
- [[ACID Properties|ACID Properties]] — Atomicity, Consistency, Isolation, Durability

---

## Actors on the Scene

| Role | Responsibility |
|---|---|
| [[Database Roles\|DBA]] | Authorize access, monitor use, acquire resources, security & response time |
| [[Database Roles\|Database Designer]] | Identify data to store, choose appropriate structures |
| End Users | Access data for their jobs (casual, naive, sophisticated, standalone) |
| System Analysts | Determine end-user requirements |
| Application Programmers | Implement specifications as programs |

## Workers Behind the Scene

- DBMS system designers & implementers — build the DBMS software package
- Tool developers — build tools for DB development
- Operators & maintenance — run and maintain hardware/software environment

---

## Advantages of Using a DBMS

- Controlled redundancy — data stored once, no inconsistency
- Restricted unauthorized access — security & authorization subsystem
- Efficient query processing — indexes, buffering, query optimization
- Backup and recovery — recovery subsystem handles crashes
- Enforced integrity constraints — referential integrity, key uniqueness, business rules

## When NOT to Use a DBMS

- Simple, static, well-defined app unlikely to change
- Stringent real-time requirements (DBMS overhead too costly)
- Embedded systems with limited storage
- Single-user access only
