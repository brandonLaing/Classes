---
tags: [CS470, lecture, chapter-3]
type: lecture
course: CS470
---
# Ch3 - ER Model

## 1. Overview and Design Process

The **Entity-Relationship (ER) Model** is a high-level conceptual data model used for the initial design phase of a database. It describes data in terms of **entities**, **attributes**, and **relationships** — close to how humans perceive information.

> [!note] Class Notes
> 

> [!question] Questions to revisit
> 

### Database Design Process

```
Requirements Collection & Analysis
        |
        v
Conceptual Design  <-- ER Model used HERE
(ER Schema / ER Diagram)
        |
        v
Logical Design (Mapping to Relational Schema)
        |
        v
Physical Design
```

**Running example throughout Ch3**: COMPANY database — Departments, Projects, Employees, Dependents.

---

## 2. Entities and Entity Types

> [!note] Class Notes
> 

> [!question] Questions to revisit
> 

- **Entity** — a thing or object in the real world with independent existence (physical or conceptual)
- **Entity type** — a collection (or set) of entities that share the same attributes; described by its name and list of attributes
  - Example: EMPLOYEE entity type with attributes (Fname, Minit, Lname, Ssn, Bdate, Address, Sex, Salary)
- **Entity set (extension)** — the current set of entity instances in the database at a point in time
  - Entity type = the blueprint; Entity set = the data

### Strong vs. Weak Entities

| Type | Description | ER Symbol |
|------|-------------|-----------|
| **Strong entity** | Has its own key attribute; can be uniquely identified without help | Single rectangle |
| **Weak entity** | Has no key of its own; identified only through its relationship with an owner entity | Double rectangle |

---

## 3. Attributes

> [!note] Class Notes
> 

> [!question] Questions to revisit
> 

Each entity type is described by a set of attributes. Types of attributes:

| Attribute Type | Description | ER Notation |
|----------------|-------------|-------------|
| **Simple / Atomic** | Cannot be divided further (e.g., Ssn, Sex) | Single oval |
| **Composite** | Can be subdivided into sub-parts (e.g., Name -> Fname, Minit, Lname; Address -> Street, City, State, Zip) | Nested ovals |
| **Single-valued** | Only one value per entity (e.g., Ssn) | Single oval |
| **Multivalued** | Can have multiple values (e.g., multiple phone numbers, Locations of a department) | Double oval |
| **Derived** | Computed from another attribute (e.g., Age derived from Birthdate) | Dashed oval |
| **Complex** | Both composite AND multivalued | Nested ovals + double |

> [!tip] Exam Tip
> Derived attributes are stored logically, not physically — the database computes them when needed. Multivalued attributes often become separate tables in the relational mapping.

### Key Attributes

- A **key attribute** uniquely identifies each entity in the entity set
- Shown with **underlined** attribute name in ER diagram
- An entity type can have **more than one key** (candidate keys)
- An entity identified only by a **composite key** — e.g., CAR identified by both Vehicle_id OR the composite (Registration_Number, State)
- Entity type without any key = **weak entity type**

### Value Sets (Domains)

- Each attribute has a **value set (domain)** — the set of allowed values
- Example: Age has domain of integers 0–150; Name has domain of character strings

---

## 4. Relationship Types and Sets

> [!note] Class Notes
> 

> [!question] Questions to revisit
> 

- **Relationship type R** among n entity types E1, E2, ..., En — defines a set of associations
- **Relationship instance** ri — associates n individual entities (e1, e2, ..., en) from the respective entity types
- When an attribute of one entity *refers* to another entity type, represent it as a **relationship**, not an attribute

### Relationship Degree

| Degree | Name | Description |
|--------|------|-------------|
| 2 participating entity types | **Binary** | Most common — e.g., EMPLOYEE WORKS_FOR DEPARTMENT |
| 3 participating entity types | **Ternary** | e.g., SUPPLIER SUPPLY PROJECT (supplies parts to projects) |
| n participating entity types | **n-ary** | Rare |

### Role Names

- Each entity type participates in a relationship in a **role**
- Role names clarify meaning (especially important for recursive relationships)
- Example: SUPERVISION is a recursive relationship on EMPLOYEE with roles **supervisor** and **supervisee**

### Recursive (Self-Referencing) Relationships

- Same entity type participates **more than once** in the same relationship in **different roles**
- Must specify role names to distinguish
- Example: EMPLOYEE (role: supervisor, 1) — SUPERVISION — EMPLOYEE (role: supervisee, N)

---

## 5. Constraints on Relationships

> [!note] Class Notes
> 

> [!question] Questions to revisit
> 

The **structural constraint** of a relationship = **cardinality ratio** + **participation constraint** together.

### Cardinality Ratio (for Binary Relationships)

Specifies the **maximum** number of relationship instances an entity can participate in.

| Ratio | Meaning | Example |
|-------|---------|---------|
| **1:1** | Each entity on both sides participates in at most one instance | EMPLOYEE MANAGES DEPARTMENT |
| **1:N** | One entity on left maps to many on right | DEPARTMENT CONTROLS PROJECT |
| **N:1** | Many on left map to one on right | EMPLOYEE WORKS_FOR DEPARTMENT |
| **M:N** | Many on both sides | EMPLOYEE WORKS_ON PROJECT |

### Participation Constraint

Specifies whether **every** entity must participate in at least one relationship instance.

| Type | Meaning | ER Notation |
|------|---------|-------------|
| **Total participation** | Every entity MUST participate (existence dependency) | Double line |
| **Partial participation** | Some entities may not participate | Single line |

- Example: Every EMPLOYEE must work for a department -> **total participation** of EMPLOYEE in WORKS_FOR
- Not every EMPLOYEE manages a department -> **partial participation** of EMPLOYEE in MANAGES

### (min, max) Notation — Alternative

Associates a pair (min, max) with each entity type's participation in a relationship:
- **min = 0** = partial participation
- **min > 0** = total participation
- **max** = cardinality ratio limit; max = N means unlimited

Example from COMPANY:
- EMPLOYEE in WORKS_FOR: (1,1) — every employee works for exactly one department
- DEPARTMENT in WORKS_FOR: (4,N) — each department has at least 4 employees

---

## 6. Attributes of Relationship Types

> [!note] Class Notes
> 

> [!question] Questions to revisit
> 

Relationship types can have their own attributes (e.g., WORKS_ON has attribute Hours):

| Cardinality | Where attribute goes |
|-------------|---------------------|
| **1:1** | Can migrate to either participating entity |
| **1:N** | Must migrate to the entity on the **N-side** |
| **M:N** | Must stay as a **relationship attribute** (determined by the combination of both entities) |

---

## 7. Weak Entity Types

> [!note] Class Notes
> 

> [!question] Questions to revisit
> 

A **weak entity type** does NOT have key attributes of its own. It is identified by:
1. Being related to a specific **owner entity** (strong entity type)
2. Having a **partial key** (attributes that distinguish weak entities belonging to the same owner)

### Properties of Weak Entities

- Shown as **double rectangle** in ER diagram
- The **identifying relationship** (connecting weak to owner) is shown as **double diamond**
- The identifying relationship always has **total participation** on the weak entity side
- **Partial key** — shown with dashed underline; combined with owner's key = full unique identifier

### Example: DEPENDENT

- DEPENDENT is weak — two dependents can have the same name but belong to different employees
- Owner: EMPLOYEE
- Identifying relationship: DEPENDENTS_OF (1:N, EMPLOYEE to DEPENDENT)
- Partial key: Dependent_name
- Full identifier: (Employee_Ssn, Dependent_name)

> [!tip] Common Misconception
> Not all entities with total participation are weak. DRIVER_LICENSE cannot exist without PERSON (total participation), but DRIVER_LICENSE has its own key — it is NOT a weak entity.

---

## 8. COMPANY Database — Complete ER Schema

The complete ER diagram (Figure 7.2) for COMPANY:

| Relationship | Entities | Cardinality | Participation |
|--------------|---------|-------------|---------------|
| WORKS_FOR | EMPLOYEE : DEPARTMENT | N:1 | Total (Employee), Partial (Dept) |
| MANAGES | EMPLOYEE : DEPARTMENT | 1:1 | Partial (Employee), Total (Dept) |
| CONTROLS | DEPARTMENT : PROJECT | 1:N | Partial (Dept), Total (Project) |
| WORKS_ON | EMPLOYEE : PROJECT | M:N | Total (Employee), Total (Project) |
| SUPERVISION | EMPLOYEE : EMPLOYEE | 1:N | Partial (supervisor), Partial (supervisee) |
| DEPENDENTS_OF | EMPLOYEE : DEPENDENT | 1:N | Partial (Employee), Total (Dependent) |

### Entity Attributes Summary

**EMPLOYEE**: Fname, Minit, Lname, *Ssn* (key), Bdate, Address, Sex, Salary
- Derived: Age (from Bdate), Number_of_employees (on DEPARTMENT)
- Name is composite (Fname, Minit, Lname)

**DEPARTMENT**: *Number* (key), Name, Locations (multivalued), Manager_start_date
**PROJECT**: *Number* (key), Name, Location, Controlling_department
**DEPENDENT** (weak): Dependent_name (partial key, dashed underline), Sex, Birth_date, Relationship

---

## 9. ER Notation Summary

> [!note] Class Notes
> 

> [!question] Questions to revisit
> 

| Symbol | Meaning |
|--------|---------|
| Rectangle | Entity type |
| Double rectangle | Weak entity type |
| Diamond | Relationship type |
| Double diamond | Identifying relationship (for weak entity) |
| Oval | Attribute |
| Underlined oval | Key attribute |
| Double oval | Multivalued attribute |
| Nested ovals | Composite attribute |
| Dashed oval | Derived attribute |
| Single line | Partial participation |
| Double line | Total participation |
| 1, N, M on lines | Cardinality ratio |
| (min, max) on line | Structural constraint (alternative notation) |

---

## 10. Naming Conventions

> [!note] Class Notes
> 

> [!question] Questions to revisit
> 

- **Entity types and Relationship types**: ALL CAPS (EMPLOYEE, WORKS_FOR)
- **Attributes and Role names**: First Letter Capitalized (Fname, Salary)
- **Use singular names**: EMPLOYEE, not EMPLOYEES
- Entity type names come from **nouns**; relationship names come from **verbs**
- Name binary relationships so the ER diagram reads naturally left-to-right, top-to-bottom

---

## 11. Design Issues and Refinements

> [!note] Class Notes
> 

> [!question] Questions to revisit
> 

### Attribute vs. Relationship Decision

- If an attribute of one entity *refers* to another entity type, convert it to a **relationship type**
- If an entity type has only one attribute and participates in only one relationship, it may be better modeled as an **attribute** (downgrade entity to attribute)
- Attributes may be **refined into entities** when multiple entities share the same referenced object

### Binary vs. Ternary

- Some ER tools only support binary relationships
- A **ternary relationship** (3 entities) can be converted to a **weak entity type** with three identifying relationships
- Alternative: introduce an artificial/surrogate key and make it a regular entity type

---

## 12. UML Class Diagram Notation

> [!note] Class Notes
> 

> [!question] Questions to revisit
> 

UML is widely used in software design. For databases, the **class diagram** is most relevant:

| UML Concept | ER Equivalent |
|-------------|--------------|
| Class (box with 3 sections) | Entity type |
| Association (line between classes) | Relationship type |
| Link | Relationship instance |
| Multiplicity (1..1, 0..*,  4.*) | Cardinality ratio / participation |
| Link attribute (dashed box) | Relationship attribute |
| Aggregation (diamond on line) | Part-of relationship |
| Structured domain | Composite attribute |

- UML multiplicity (min..max): `1..1` = exactly one; `0..*` = zero or more; `4.*` = at least 4
- Associations can be unidirectional or bidirectional

---

## After Class Review

- Practice drawing the full COMPANY ER diagram from memory
- Know all ER notation symbols — likely on exams
- Understand [[Weak Entity Type]] — partial key, identifying relationship, total participation
- Cardinality ratios: practice determining 1:1 vs 1:N vs M:N from requirements text
- (min,max) notation vs cardinality/participation notation — know both
- Look ahead to [[Ch5 - Relational Model]] — Ch9 covers ER-to-Relational mapping