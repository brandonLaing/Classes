---
tags: [moc, CS470]
type: moc
course: CS470
---
# Ch2 - DB Architecture - MOC

## Core Concepts

- [[Data Model]] — concepts for describing DB structure
- [[Schema]] — blueprint/description of the DB (intension)
- [[Schema|Database State]] — actual data at a point in time (extension)
- [[Schema|Schema Evolution]] — changing schema as requirements change
- [[Three-Schema Architecture]] — external / conceptual / internal levels
- [[Data Independence]] — changing one schema level without affecting another
- [[Data Independence|Logical Data Independence]] — change conceptual without breaking external views
- [[Data Independence|Physical Data Independence]] — change internal without breaking conceptual

## Languages

| Language | Abbreviation | Controls |
|----------|-------------|---------|
| Data Definition Language | DDL | Conceptual schema |
| Storage Definition Language | SDL | Internal schema |
| View Definition Language | VDL | External schemas |
| Data Manipulation Language | DML | Querying & updating data |
| Data Control Language | DCL | Permissions & access |

## Data Model Categories

| Category | Example |
|----------|---------|
| Conceptual / High-level | [[ER Model]] |
| Representational | [[Ch5 - Relational Model\|Relational Model]], Object, NoSQL |
| Physical / Low-level | Index structures, file formats |

## Three-Schema Architecture Levels

| Level | Alias | Content |
|-------|-------|---------|
| External | View level | Per-user / per-group views |
| Conceptual | Community / Logical | Whole DB structure, no storage details |
| Internal | Physical | Actual disk file structures |

## DML Subtypes

- **High-level DML** — Declarative, set-at-a-time, nonprocedural (SQL SELECT)
- **Low-level DML** — Procedural, record-at-a-time, embedded in host language

## Architecture Models

- [[DBMS Architectures|Centralized Architecture]] — mainframe + dumb terminals (legacy)
- [[DBMS Architectures|Two-Tier Client-Server]] — client app + DB server (ODBC/JDBC)
- [[DBMS Architectures|Three-Tier Client-Server]] — browser + app server + DB server (web standard)

## Related Chapters

- [[Ch1 - Introduction]] — DBMS overview, data abstraction motivation
- [[Ch3 - ER Model]] — conceptual-level design (external -> conceptual design tool)
- [[Ch5 - Relational Model]] — the dominant representational model
