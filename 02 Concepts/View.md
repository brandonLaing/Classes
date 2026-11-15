---
type: concept
courses: [CS470]
aliases: ["Views", "Virtual Table", "User View"]
tags: [database]
---
# View

**In one sentence:** A virtual table — a subset or derivation of the database defined by a query — so different users see only the data relevant to them.

## Uses
- **Multiple views** of the same data for different user groups (a characteristic of the database approach)
- **Security** — hide sensitive columns or rows
- **Simplicity** — hide complex joins

A view is usually not stored; it's computed when queried. It's the **external level** of the [[Three-Schema Architecture]].

## Related
- [[Ch1 - Introduction]] · [[Access Control]] · [[Ch7 - More SQL]]
