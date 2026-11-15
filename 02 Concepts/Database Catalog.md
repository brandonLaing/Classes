---
type: concept
courses: [CS470]
aliases: ["Meta-data", "Metadata", "Self-Describing Database", "System Catalog"]
tags: [database]
---
# Database Catalog

**In one sentence:** Where a DBMS stores **meta-data** — the complete definition of the database's structure and constraints — which is what makes a database **self-describing**.

## Meta-data includes
Table (relation) names, column names and types, constraints, [[Keys (Relational Model)|keys]], [[View|views]], users and privileges, storage details.

## Self-describing
Because the definition is stored *with* the data, the DBMS software can work with any database — unlike flat-file programs where the structure lives in the code.

## Cross-class
- In CS431, the file system's equivalent is the [[File System#File Control Block (FCB) and i-node|FCB / i-node]] — meta-data about files.
- In CS361, a data inventory with metadata is subcategory ID.AM-07 → [[Asset Management (ID.AM)]].

## Related
- [[Ch1 - Introduction]] · [[Ch2 - DB Architecture#Database / System Catalog|Ch2 system catalog]] · [[Schema]]
