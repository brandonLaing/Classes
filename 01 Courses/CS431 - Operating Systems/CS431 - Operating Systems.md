---
type: course
course: CS431
term: Fall 2026
---
# CS431 - Operating Systems
*Processes, scheduling, memory, concurrency, file systems, security* · Fall 2026 · [[Home]]

## Lectures & study material
- [[Introduction - MOC]]
- [[Processes, Threads & Resources - MOC]]
- [[CPU Scheduling - MOC]]
- [[Concurrency - MOC]]
- [[Deadlocks - MOC]]
- [[Memory Management - MOC]]
- [[Virtual Memory - MOC]]
- [[File System - MOC]]
- [[Disk Scheduling - MOC]]
- [[Parallel Processing - MOC]]
- [[Security and Protection - MOC]]
- [[x86-64 Assembly - MOC]]

## Study guides
- [[CS431 Midterm Prep]]

## Class notes
```base
filters:
  and:
    - file.inFolder("01 Courses/CS431 - Operating Systems/Class Notes")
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
- [[Deadlock]]
- [[CIA Triad]]
- [[Access Control]]
```base
filters:
  and:
    - type == "concept"
    - courses.contains("CS431")
views:
  - type: table
    name: Concepts tagged CS431
    order:
      - file.name
      - courses
```

## Bridges to other classes
- [[Concurrency & Transactions]]
- [[Storage, Files & Indexing]]
- [[Security Across the Stack]]
