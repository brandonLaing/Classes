---
type: concept
courses: [CS470]
aliases: ["ER Diagram", "Entity-Relationship Model", "ERD"]
tags: [database, design]
---
# ER Model

**In one sentence:** The Entity-Relationship model — a high-level conceptual [[Data Model]] that describes data as **entities**, their **attributes**, and the **relationships** among them.

## Building blocks
| Concept | ER diagram shape |
|---|---|
| [[Entity Type]] | Rectangle |
| [[Weak Entity Type]] | Double rectangle |
| [[Attribute]] | Oval (key attribute underlined; multivalued = double oval; derived = dashed) |
| [[Relationship Type]] | Diamond (identifying = double diamond) |
| [[Structural Constraints]] | 1/N/M labels; single vs. double lines |

## Design process
Requirements → **conceptual design (ER)** → logical design (map to relations, [[Ch9 - Relational DB Design|Ch9]]) → physical design.

## Running example
[[COMPANY Database]]

## Related
- [[Ch3 - ER Model]] · [[Ch9 - Relational DB Design]]
