---
type: concept
courses: [CS470]
aliases: ["Attributes", "Composite Attribute", "Multivalued Attribute", "Derived Attribute"]
tags: [database, design]
---
# Attribute

**In one sentence:** A property that describes an entity (ER model) or a column of a relation (relational model).

## In the ER model
| Kind | Meaning | Example |
|---|---|---|
| Simple (atomic) | Can't be divided | Ssn |
| Composite | Made of parts | Name = (Fname, Minit, Lname) |
| Single-valued | One value | Age |
| **Multivalued** | Set of values | College degrees |
| Stored vs. **derived** | Derived is computed | Age from Birth_date |
| Key attribute | Unique per entity | Ssn |
| NULL | Not applicable or unknown | Apartment number |

Each simple attribute has a **value set** (domain).

## In the relational model
An attribute is the **name of a role** played by a [[Relation|domain]] in a relation schema — a column header. Relational attributes must be **atomic** (that's [[Normalization|1NF]]).

## Related
- [[Entity Type]] · [[Ch3 - ER Model#3. Attributes|Ch3 §3]] · [[Ch5 - Relational Model#Relations, Tuples, and Attributes|Ch5]]
