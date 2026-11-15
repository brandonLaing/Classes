---
type: concept
courses: [CS470]
aliases: ["Database Management System"]
tags: [database, fundamentals]
---
# DBMS

**In one sentence:** A Database Management System — a collection of programs that lets users **define, construct, manipulate and share** databases.

| Function | Meaning |
|---|---|
| Define | Specify data types, structures, constraints (stored as [[Database Catalog|meta-data]]) |
| Construct | Store the data on a storage medium |
| Manipulate | Query, update, generate reports |
| Share | Let many users and programs access it concurrently |

Also: protection (security, crash recovery) and maintenance over a long lifetime.

## Characteristics of the database approach
Self-describing ([[Database Catalog]]) · program-data insulation ([[Data Abstraction]]) · multiple [[View|views]] · shared multi-user [[Transaction|transactions]].

## Cross-class
A DBMS is like an OS for data — it does its own scheduling ([[Ch21 - Concurrency Control Techniques|concurrency control]]), buffering ([[Ch16 - Disk Storage, Basic File Structures, and Hashing#16.4 Buffer Management|§16.4]]) and access control ([[Access Control]]) → [[Storage, Files & Indexing]].

## Related
- [[Database]] · [[DBMS Architectures]] · [[Ch1 - Introduction]]
