---
type: concept
courses: [CS470]
aliases: ["Database State", "Database Schema", "Schema Evolution", "Instance"]
tags: [database]
---
# Schema

**In one sentence:** The description of a database — its structure and constraints — specified at design time and rarely changed; the **database state** is the actual data at a given moment.

| Term | Meaning | Changes |
|---|---|---|
| **Schema** (intension) | Description: relation names, attributes, types, constraints | Rarely |
| **Schema diagram** | A picture of part of the schema | — |
| **Database state / instance / snapshot** (extension) | The data stored right now | Every update |
| **Empty state** | Schema defined, no data yet | — |
| **Valid state** | Satisfies all the schema's constraints | — |
| **Schema evolution** | Changing the schema as requirements change (e.g. adding a column) | — |

## Analogy
Schema = a class definition; database state = the current set of objects. Same idea as [[Relation|relation schema vs. relation state]].

## Related
- [[Three-Schema Architecture]] · [[Database Catalog]] · [[Ch2 - DB Architecture#2. Schemas, Instances, and Database State|Ch2 §2]]
