---
type: concept
courses: [CS470]
aliases: ["INSERT", "DELETE", "UPDATE", "Update Operations"]
tags: [database, relational]
---
# Relational Update Operations

**In one sentence:** The three modifications — INSERT, DELETE, UPDATE — and which [[Relational Integrity Constraints]] each can violate.

| Operation | Can violate | Typical responses |
|---|---|---|
| **INSERT** | Domain, key, entity integrity, referential integrity | Reject |
| **DELETE** | Referential integrity only (orphaned foreign keys) | Restrict (reject), **cascade**, or set NULL / default |
| **UPDATE** | Updating a primary key = delete + insert; updating a foreign key → referential; other attributes → domain | Same options |

In SQL these are set with `ON DELETE` / `ON UPDATE` → [[Ch6 - SQL#Referential Triggered Actions (ON DELETE / ON UPDATE)|Ch6]].

## Related
- [[Ch5 - Relational Model#5.8 Update Operations and Constraint Violations|Ch5 §5.8]] · [[Transaction]]
