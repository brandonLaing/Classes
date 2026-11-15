---
tags: [CS470, lecture, chapter-1]
type: lecture
course: CS470
---
# Introduction to Database Systems
**CS470 — Database Management Systems**
*University of Missouri-Kansas City | Zachary Theiss*

---

> [!tip] How to use these notes
> This file was pre-built from the Chapter 1 lecture slides. During lecture, add your own observations, examples, and clarifications inside the `[!note] Class Notes` callouts — or write directly below any section. Park questions in the `[!question]` callouts to revisit after class.

---

## 0. Chapter Overview *(Slide 2)*

Chapter 1 lays the foundation for everything in this course. The core question: why do we use databases at all instead of just storing data in files? The answer comes from understanding the real problems that flat file systems create — and then seeing how a [[DBMS]] systematically solves each one. We also cover who uses and builds databases, and under what circumstances a DBMS is actually overkill.

---

## 1. Types of Databases *(Slide 3)*

Databases started as hierarchical data and flat files, then evolved into the systems we use today:

- **Hierarchical / Flat Files** — the original approach; what we're moving away from
- **RDBMS** — relational database management systems; the dominant model and focus of this course
- **Multimedia databases** — store images, audio, video
- **Geographic Information Systems (GIS)** — spatial data
- **Data Warehouses / OLAP** — online analytical processing; analytics at scale

> [!note] Class Notes
> 

---

## 2. Flat File Drawbacks *(Slides 4–5)*

Before databases, data was stored in flat files managed by application programs. This caused serious, recurring problems:

### Data Redundancy and Inconsistency
The same data was stored in multiple places in different formats. When you updated one copy you might miss another — leading to inconsistent records.

### Difficulty Accessing Data
Every new type of query required writing a new program. There was no general-purpose query language.

### Integrity Problems
Business rules like "invoice total must be > 0" were buried in application code rather than enforced centrally. Adding or changing a constraint meant hunting through all the code.

### Atomicity of Updates
If a multi-step operation (like a bank transfer: debit one account, credit another) was interrupted halfway, the database was left in a corrupt state. Flat files had no way to guarantee all-or-nothing execution.

### Concurrent Access
Multiple programs accessing the same file simultaneously could collide — one overwriting the other's changes. There was no coordination mechanism.

### Security Problems
Access control rules were buried in application code, not enforced at the data level.

> [!note] Class Notes
> 

> [!question] Questions to revisit
> 

---

## 3. What is a Database? *(Slide 6)*

A [[Database]] is a collection of related data — known facts that can be recorded and that have implicit meaning.

**Three key properties:**
- **Miniworld (Universe of Discourse)** — a database represents some specific aspect of the real world, not everything
- **Logical coherence** — the data has inherent meaning; a random collection of numbers is not a database
- **Built for a purpose** — every database has an intended set of users and applications

> [!note] Class Notes
> 

---

## 4. Real-World Database Scale *(Slide 7)*

To put the scale in perspective (these figures are from ~2006, so imagine them much larger today):

| Organization | Data Size |
|---|---|
| Library of Congress | 20 TB of text |
| Amazon | 42 TB |
| YouTube | 45 TB |
| AT&T | 323 TB |
| Sprint | 2.85 trillion rows |

Even a mid-size business today can easily accumulate 50GB–1TB of data. This is why we need systems designed for scale.

> [!note] Class Notes
> 

---

## 5. Database Management System (DBMS) *(Slides 8–10)*

A [[DBMS]] is a collection of programs that enables users to create and maintain a database. It facilitates four core operations:

- **Defining** — specifying data types, structures, and constraints (the schema)
- **Constructing** — the process of storing data on physical storage
- **Manipulating** — querying, updating, generating reports; includes transactions
- **Sharing** — allowing multiple users and programs to access the database simultaneously

**[[Database Catalog|Meta-data]]** is the database definition itself — descriptive information about the structure, stored by the DBMS in a database catalog or dictionary. The catalog is what makes a database *self-describing*.

**Other DBMS functions:** system & security protection, and maintaining the system as requirements evolve over time.

> [!note] Class Notes
> 

> [!question] Questions to revisit
> 

---

## 6. An Example — UNIVERSITY Database *(Slides 11–14)*

The running example for this chapter is a UNIVERSITY database. It tracks:

**Data records:** Student, Course, Section, Grade-report, Prerequisite

Each record type has a defined structure with typed fields (String, Integer, Character, Date, etc.). The DBMS stores all of this and tracks the relationships between them — for example, a Grade-report links a Student to a Section and stores their grade.

**Operations on this database include:**
- Query: retrieve all students in a given section
- Update: change Smith's class year to sophomore
- Update: create a new section for the Database course this semester
- Update: enter a grade of A for Smith in the Database section from last semester

> [!note] Class Notes
> 

---

## 7. Characteristics of the Database Approach *(Slides 15–19)*

What makes a DBMS fundamentally different from a file system?

### Self-Describing Nature
The database system contains a complete definition of its own structure and constraints — stored as [[Database Catalog|Meta-data]] in the catalog. A file processing system does not store this; each program has the structure hard-coded.

### Insulation Between Programs and Data (Data Abstraction)
**Program-data independence** — the structure of data files is stored in the DBMS catalog *separately* from the access programs. If you change the structure of the data (add a column), you don't have to change every program that uses it.

**Program-operation independence** — operations (functions) are defined by their interface (name + argument types). The implementation can change without affecting programs that call them.

**[[Data Abstraction]]** is the umbrella concept: a [[Data Model]] provides a conceptual representation of the data that hides the physical storage details.

### Support for Multiple Views
A [[View]] is a subset of the database — possibly including virtual data derived from stored data but not itself stored. A multiuser DBMS must support multiple views so different users see the data relevant to them.

### Data Sharing and Multiuser Transaction Processing
A [[Transaction]] is an executing program or process that includes one or more database accesses. The DBMS uses **concurrency control software** to ensure that concurrent transactions don't corrupt each other's data.

> [!note] Class Notes
> 

> [!question] Questions to revisit
> 

---

## 8. ACID Properties *(Slide 24)*

Every transaction in a DBMS must satisfy the **ACID** properties:

| Property | Meaning |
|---|---|
| **Atomicity** | Each transaction completes all its actions, or none. No partial updates. |
| **Consistency** | The transaction leaves the database in a consistent state — all DB rules upheld at the end. |
| **Isolation** | Concurrent transactions execute as if they are the only transaction running. |
| **Durability** | Once a transaction commits, it is permanent — survives power loss, crashes, etc. |

> [!note] Class Notes
> 

> [!question] Questions to revisit
> 

---

## 9. Actors on the Scene *(Slides 25–26)*

The people who *use* databases:

**Database Administrator (DBA)**
- Authorizes access to the database
- Coordinates and monitors its use
- Acquires software and hardware resources
- Responsible for security and response times ("buck stops here")

**Database Designers**
- Identify what data needs to be stored
- Choose appropriate structures to represent and store that data

**End Users** — people whose jobs require database access:
- *Casual* — occasional queries, different each time
- *Naïve / Parametric* — run the same canned transactions repeatedly (bank tellers, etc.)
- *Sophisticated* — analysts and engineers who write their own queries
- *Standalone* — maintain personal databases

**System Analysts** — determine the requirements of end users

**Application Programmers** — implement those requirements as programs

> [!note] Class Notes
> 

---

## 10. Workers Behind the Scene *(Slide 27)*

The people who *build* the database infrastructure (not users of a specific DB):

- **DBMS designers & implementers** — design and implement the DBMS modules and interfaces as a software package
- **Tool developers** — build tools for DB design, performance monitoring, etc.
- **Operators & maintenance personnel** — run and maintain the hardware and software environment

> [!note] Class Notes
> 

---

## 11. Advantages of Using a DBMS *(Slides 28–34)*

- **Controlled redundancy** — data stored once; controlled replication only when needed for performance
- **Restricted unauthorized access** — security and authorization subsystem; privileged software
- **Efficient query processing** — indexes, buffering/caching, query optimization built in
- **Backup and recovery** — recovery subsystem handles crashes and failures automatically
- **Multiple user interfaces** — GUIs, query languages, programming APIs
- **Complex relationship representation** — many interrelated data types handled natively
- **Enforced integrity constraints** — data types, field lengths, referential integrity, key uniqueness, business rules
- **Rules-based inferencing** — deductive database systems can derive new facts from stored facts
- **Additional benefits** — standard enforcement, reduced dev time, flexibility, up-to-date info, economies of scale

> [!note] Class Notes
> 

---

## 12. When NOT to Use a DBMS *(Slide 35)*

A DBMS has overhead — setup cost, complexity, runtime cost. It's overkill when:

- The application is simple, well-defined, and not expected to change
- You have stringent real-time requirements the DBMS overhead would violate
- You're on an embedded system with very limited storage
- Only single-user access is needed

> [!note] Class Notes
> 

---

## After Class Review

**What were the 2–3 most important ideas from today?**
- 

**Still fuzzy on:**
- 

**Connects to later chapters:**
- ACID → Ch20 (Transaction Processing), Ch21 (Concurrency Control)
- Data Model → Ch2 (DB Architecture), Ch3 (ER Model)
- SQL / Querying → Ch6, Ch7