---
tags: [moc, CS470]
type: moc
course: CS470
---
# Ch3 - ER Model - MOC

## Core Concepts

- [[Entity Type]] — set of entities with same attributes
- [[Entity Type|Entity Set]] — current instances in the DB (extension)
- [[Attribute]] — property of an entity or relationship
- [[Entity Type|Key Attribute]] — uniquely identifies an entity (underlined in ER)
- [[Weak Entity Type|Partial Key]] — identifies weak entities within their owner (dashed underline)
- [[Weak Entity Type]] — no key of its own; identified through owner + partial key
- [[Relationship Type]] — association among entity types
- [[Weak Entity Type|Identifying Relationship]] — links weak entity to its owner (double diamond)

## Attribute Types

| Type | Description | ER Symbol |
|------|-------------|-----------|
| Simple/Atomic | Indivisible | Single oval |
| Composite | Has sub-parts | Nested ovals |
| Multivalued | Multiple values | Double oval |
| Derived | Computed from another | Dashed oval |
| Complex | Multivalued + Composite | Both |

## Relationship Constraints

| Constraint | Description |
|------------|-------------|
| [[Structural Constraints\|Cardinality Ratio]] | Max instances: 1:1, 1:N, M:N |
| [[Structural Constraints\|Participation Constraint]] | Total (double line) or Partial (single line) |
| [[Structural Constraints\|Structural Constraint]] | Both together |
| [[Structural Constraints\|min-max Notation]] | (min, max) on each entity's participation |

## COMPANY Database Entities

- [[COMPANY Database|EMPLOYEE]] — Ssn (key), Name (composite), Bdate, Address, Sex, Salary
- [[COMPANY Database|DEPARTMENT]] — Number (key), Name, Locations (multivalued)
- [[COMPANY Database|PROJECT]] — Number (key), Name, Location
- [[COMPANY Database|DEPENDENT]] — weak; Dependent_name (partial key), Sex, Birth_date, Relationship

## COMPANY Relationships

| Relationship | Cardinality | Notes |
|--------------|-------------|-------|
| WORKS_FOR (Emp:Dept) | N:1 | Employee total participation |
| MANAGES (Emp:Dept) | 1:1 | Employee partial participation |
| CONTROLS (Dept:Project) | 1:N | Project total participation |
| WORKS_ON (Emp:Project) | M:N | Has attribute: Hours |
| SUPERVISION (Emp:Emp) | 1:N recursive | Roles: supervisor/supervisee |
| DEPENDENTS_OF (Emp:Dep) | 1:N | DEPENDENT is weak |

## ER Notation Quick Reference

| Symbol | Meaning |
|--------|---------|
| Rectangle | Entity |
| Double rectangle | Weak entity |
| Diamond | Relationship |
| Double diamond | Identifying relationship |
| Single line | Partial participation |
| Double line | Total participation |
| Dashed oval | Derived attribute |
| Double oval | Multivalued attribute |

## Related Chapters

- [[Ch2 - DB Architecture]] — three-schema architecture; ER at conceptual level
- [[Ch5 - Relational Model]] — implementation model; ER maps to relations
- [[Ch9 - Relational DB Design]] — formal ER-to-Relational mapping rules
