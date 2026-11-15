---
tags: [CS470, lecture, chapter-2]
type: lecture
course: CS470
---
# Ch2 - DB Architecture

## 1. Data Models

A **data model** is a collection of concepts used to describe the structure of a database — data types, relationships, and constraints. It provides the means to achieve data abstraction.

> [!note] Class Notes
> 

> [!question] Questions to revisit
> 

### Categories of Data Models

| Category | Description | Examples |
|----------|-------------|---------|
| **High-level / Conceptual** | Close to how users perceive data; uses Entities, Attributes, Relationships | ER Model |
| **Representational / Implementation** | Hides physical storage but can be implemented directly in a DBMS | Relational, Hierarchical, Network, Object, NoSQL |
| **Low-level / Physical** | Describes exactly how data is stored on disk; record formats, access paths, indexes | (internal DBMS details) |

- **Relational model** is the dominant representational model today
- **Object model** and **NoSQL (e.g., MongoDB)** represent future/alternative directions
- Older representational models: **hierarchical** and **network**

---

## 2. Schemas, Instances, and Database State

> [!note] Class Notes
> Primary key for a table means the table can only have 1 copy of that data

> [!question] Questions to revisit
> 

- **Schema** — the description of the database (structure, data types, constraints). Defined at design time and rarely changes. Also called the *intension* of the database.
- **Schema diagram** — a displayed schema showing *selected* aspects (usually data types and relationships, but not all constraints)
- **Database state (snapshot / extension)** — the actual data stored in the DB at a particular moment in time
- **Empty state** — the state right after the DB is created (before data is loaded)
- **Valid state** — a state that satisfies all constraints defined in the schema
- **Schema evolution** — changing the schema as requirements change; should be minimized because it is costly

> [!tip] Key Distinction
> Schema = the blueprint (changes rarely). State = the data today (changes constantly with every insert/update/delete).

---

## 3. Three-Schema Architecture

The **Three-Schema Architecture** (ANSI/SPARC) separates the user's view from the physical storage. It defines three levels:

> [!note] Class Notes
> 

> [!question] Questions to revisit
> 

```
External Level   <- View 1 | View 2 | View 3   (what individual users/groups see)
        v  (logical mapping)
Conceptual Level <- Whole community view of the DB (structure, types, constraints, no storage details)
        v  (internal mapping)
Internal Level   <- Physical storage structures, access paths, indexes
```

| Level      | Also Called         | Purpose                                                              |
| ---------- | ------------------- | -------------------------------------------------------------------- |
| External   | View level          | Tailored views for different user groups; hides irrelevant data      |
| Conceptual | Community / Logical | Complete logical description of the entire DB; hides storage details |
| Internal   | Physical            | Actual file structures on disk                                       |

**Key point**: Most DBMSs do not fully implement all three levels, but the architecture guides design.

---

## 4. Data Independence

**Data independence** = the ability to change the schema at one level without affecting the schema at the next higher level.

> [!note] Class Notes
> 

> [!question] Questions to revisit
> 

| Type | Change Made | What Is Protected |
|------|-------------|------------------|
| **Logical data independence** | Change conceptual schema (add/remove entity or attribute) | External schemas and application programs are unaffected |
| **Physical data independence** | Change internal schema (add index, reorganize files) | Conceptual schema is unaffected |

- **Physical independence** is easier to achieve and more commonly supported by DBMSs
- **Logical independence** is harder — if you add an attribute, views that project it must be updated

---

## 5. DBMS Languages

> [!note] Class Notes
> 

> [!question] Questions to revisit
> 

| Language | Full Name | Purpose |
|----------|-----------|---------|
| **DDL** | Data Definition Language | Define conceptual schema (CREATE TABLE, etc.) |
| **SDL** | Storage Definition Language | Define internal/physical schema |
| **VDL** | View Definition Language | Define external schemas / views |
| **DML** | Data Manipulation Language | Query and update data |
| **DCL** | Data Control Language | Permissions, access control |

> [!tip] SQL in Practice
> In most modern RDBMS, SQL combines DDL, VDL, and DML in a single language. SDL is handled separately or internally.

### DML Subtypes

| Subtype | Also Called | Style | Example |
|---------|-------------|-------|---------|
| **High-level DML** | Nonprocedural / Declarative / Set-at-a-time | Specify *what* data, not *how* to get it | SQL SELECT |
| **Low-level DML** | Procedural / Record-at-a-time | Embedded in a host language; loops over records | Embedded SQL, JDBC |

---

## 6. DBMS Interfaces

> [!note] Class Notes
> 

> [!question] Questions to revisit
> 

- **Menu-based**: web or browsing interfaces with pick-lists
- **Forms-based**: forms with field names to fill in
- **Graphics-based**: QBE (Query By Example) — visual query tools
- **Natural language**: NL queries (experimental / emerging)
- **Keyword-based**: full-text search (information retrieval style)
- **Parametric / DBA**: administrative interfaces for tuning, loading, recovery

---

## 7. DBMS Component Architecture

> [!note] Class Notes
> 

> [!question] Questions to revisit
> 

### Query Processing Side

```
DML Query -> Query Compiler -> Query Optimizer -> Execution Engine
                                                       |
                                             Stored Data Manager
                                                       |
                                              Disk Storage (DB + Catalog)
```

### Database / System Catalog

- Stores meta-data: schemas, constraints, data types, user info, statistics
- Accessed by the query optimizer and DDL compiler

### Storage & Buffer Management

- **Buffer manager** — manages transfer of data between disk and memory (RAM)
- **Stored data manager** — controls access to DBMS information on disk
- **Concurrency control manager** — handles transactions and locks
- **Recovery manager** — ensures atomicity and durability (crash recovery)

### Application Programmers Path

```
Application Program (host language + embedded DML)
  -> Precompiler (extract DML)
  -> DML Compiler
  -> Execution Engine
```

### Compiled Transactions

- **Canned transactions** — predefined, high-frequency transactions compiled in advance (e.g., ATM withdrawal)
- Reduce overhead by pre-optimizing and compiling the query plan

---

## 8. DB System Utilities

> [!note] Class Notes
> 

> [!question] Questions to revisit
> 

| Utility | Function |
|---------|----------|
| **Loading** | Bulk-load data from external files (CSV, etc.) into the DB |
| **Backup** | Copy DB to backup storage for disaster recovery |
| **File reorganization** | Reorganize files to improve access performance |
| **Performance monitoring** | Collect and analyze usage statistics for tuning |
| **Report generation** | Statistical reports on DB usage |

---

## 9. Centralized vs. Client-Server Architecture

> [!note] Class Notes
> 

> [!question] Questions to revisit
> 

### Centralized (Legacy)
- All processing on one mainframe; users connect via dumb terminals
- Rare today

### Two-Tier Client/Server
```
Client (UI + application logic)  <->  Database Server (DBMS)
```
- Client sends SQL queries; server executes and returns results
- ODBC/JDBC are standard APIs for this communication

### Three-Tier Client/Server (Web Era)
```
Client (browser / thin client) <-> Application Server (business logic) <-> Database Server
```
- Most common architecture today for web applications
- Application server handles session management, security, business rules
- Improves scalability and security

---

## After Class Review

- Review [[Three-Schema Architecture]] and draw the figure from memory
- Understand the difference between [[Data Independence|Logical Data Independence]] and [[Data Independence|Physical Data Independence]]
- Know which DBMS language maps to which schema level: DDL->Conceptual, SDL->Internal, VDL->External
- [[Data Model]] categories — be able to give examples of each
- [[Schema]] vs [[Schema|Database State]] — classic exam distinction
- Understand how [[Ch18 - Algorithms for Query Processing and Optimization|Query Processing]] flows through the DBMS components
- Look ahead to Ch3 ([[ER Model]]) — the conceptual-level design tool