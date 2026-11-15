---
type: concept
courses: [CS361]
aliases: ["ID.AM", "Asset Inventory"]
tags: [security, framework]
---
# Asset Management (ID.AM)

**In one sentence:** The NIST CSF category for identifying and inventorying everything the organization depends on — *you can't protect what you don't know you have.*

| Subcategory | Inventory of |
|---|---|
| ID.AM-01 | Hardware |
| ID.AM-02 | Software, services, systems |
| ID.AM-03 | Authorized network communication and data flows |
| ID.AM-04 | Supplier services |
| ID.AM-05 | Prioritization by classification, criticality, impact |
| ID.AM-07 | Data and metadata |
| ID.AM-08 | Lifecycle management |

## Example — dental office laptop
Physical laptop → Windows 10, Chrome, Dentrix → sends PHI to cloud EHR → depends on Carbonite → used by front desk and Dr. Lin → outdated OS is a [[Vulnerability]].

## Cross-class
ID.AM-07 (data and metadata inventory) ≈ a [[Database Catalog]] for the whole organization.

## Related
- [[NIST CSF 2.0]] · [[Vulnerability Management]] (step 1 is inventory) · [[Week 1 - Cybersecurity Foundations & NIST CSF#Asset Management (ID.AM)|Week 1]]
