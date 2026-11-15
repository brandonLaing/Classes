---
type: concept
courses: [CS470]
aliases: ["Centralized Architecture", "Two-Tier Client-Server", "Three-Tier Client-Server", "Client-Server Architecture"]
tags: [database, architecture]
---
# DBMS Architectures

**In one sentence:** Where DBMS functionality runs — all on one machine (centralized) or split across clients and servers (two-tier, three-tier).

| Architecture | Layout | Notes |
|---|---|---|
| **Centralized** | Mainframe does everything; users on dumb terminals | Legacy |
| **Two-tier client/server** | Client runs UI + app; server runs DBMS (via ODBC/JDBC) | Desktop apps |
| **Three-tier (web)** | Client (browser) ↔ **application / web server** (business logic) ↔ database server | Adds security — clients never touch the DB directly |

Your class note: *"Don't let customers touch the database"* ([[CS470 2026-08-27]]) is exactly why three-tier exists.

## Cross-class
The middle tier is where [[Access Control]] and input validation stop [[SQL Injection]] → [[Security Across the Stack]].

## Related
- [[Ch2 - DB Architecture#9. Centralized vs. Client-Server Architecture|Ch2 §9]]
