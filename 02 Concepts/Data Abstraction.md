---
type: concept
courses: [CS470]
aliases: ["Program-Data Independence", "Program-Operation Independence"]
tags: [database]
---
# Data Abstraction

**In one sentence:** A DBMS hides storage details from users and programs, giving them a conceptual view of the data — so programs don't break when storage changes.

## Program-data independence
In flat-file systems, the file structure is embedded in every program; change the format and every program must change. With a DBMS, the structure lives in the [[Database Catalog]], so programs are insulated from it.

## Program-operation independence
In object-oriented databases, operations are defined by an interface (signature) separate from their implementation.

## Cross-class
The same idea as the OS as an "extended machine" — hiding hardware behind abstractions → [[Introduction#Role 2: OS as an Extended Machine|CS431 Introduction]].

## Related
- [[Data Model]] · [[Data Independence]] · [[Ch1 - Introduction]]
