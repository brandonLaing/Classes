---
type: course
course: CS361
term: Fall 2026
---
# CS361 - Cybersecurity
*Information security — CIA triad, threat landscape, MITRE ATT&CK* · Fall 2026 · [[Home]]

## Lectures & study material
- [[Week 1 - Cybersecurity Foundations & NIST CSF - MOC]] · [[Week 1 - Cybersecurity Foundations & NIST CSF|full notes]]
- [[Week 2 - Threat Landscape & MITRE ATT&CK - MOC]] · [[Week 2 - Threat Landscape & MITRE ATT&CK|full notes]]
- [[Quiz-StudyNotes|Quiz Study Notes]]

## Assignments
- [[Module 5 - Blue River Security Protection Challenge]] — group report, 20 pts

## Class notes
```base
filters:
  and:
    - file.inFolder("01 Courses/CS361 - Cybersecurity/Class Notes")
views:
  - type: table
    name: Class notes
    order:
      - file.name
      - date
    sort:
      - property: date
        direction: DESC
```

## Concepts from this class
- [[CIA Triad]]
- [[Access Control]]
```base
filters:
  and:
    - type == "concept"
    - courses.contains("CS361")
views:
  - type: table
    name: Concepts tagged CS361
    order:
      - file.name
      - courses
```

## Bridges to other classes
- [[Security Across the Stack]]
- [[Ethics & Bias in Computing]]
