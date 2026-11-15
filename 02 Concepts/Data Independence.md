---
type: concept
courses: [CS470]
aliases: ["Logical Data Independence", "Physical Data Independence"]
tags: [database, architecture]
---
# Data Independence

**In one sentence:** The ability to change the schema at one level of the [[Three-Schema Architecture]] without changing the schema at the next level up.

| Type | Change at | Without changing | Example | Difficulty |
|---|---|---|---|---|
| **Logical** | Conceptual schema | External schemas / programs | Add a column or table | Harder |
| **Physical** | Internal schema | Conceptual schema | Add an index, move files | Easier — common |

Only the **mapping** between levels changes.

## Related
- [[Data Abstraction]] · [[Ch2 - DB Architecture#4. Data Independence|Ch2 §4]]
