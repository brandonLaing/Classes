---
type: concept
courses: [CS470]
aliases: ["EMPLOYEE", "DEPARTMENT", "PROJECT", "DEPENDENT", "COMPANY Schema"]
tags: [database, example]
---
# COMPANY Database

**In one sentence:** The textbook's (Elmasri & Navathe) running example schema used across Ch3, Ch5, Ch6, Ch8, Ch9 and Ch14.

## Entity types
| Entity | Key | Notable |
|---|---|---|
| **EMPLOYEE** | Ssn | Composite Name; SUPERVISION is recursive |
| **DEPARTMENT** | Dnumber (and Dname) | Multivalued Locations; MANAGES (1:1) with EMPLOYEE |
| **PROJECT** | Pnumber (and Pname) | CONTROLS (1:N) from DEPARTMENT |
| **DEPENDENT** | — (weak) | Partial key Dependent_name; owner EMPLOYEE |

## Relationships
WORKS_FOR (1:N) · MANAGES (1:1, Start_date) · CONTROLS (1:N) · WORKS_ON (M:N, Hours) · SUPERVISION (1:N recursive) · DEPENDENTS_OF (identifying)

## Relational version
EMPLOYEE, DEPARTMENT, DEPT_LOCATIONS, PROJECT, WORKS_ON, DEPENDENT → [[Ch5 - Relational Model#COMPANY Relational Database Schema|Ch5]] · DDL in [[Ch6 - SQL#COMPANY Schema — Full DDL|Ch6]]

## Related
- [[Ch3 - ER Model#8. COMPANY Database — Complete ER Schema|Ch3 §8]] · [[Weak Entity Type]]
