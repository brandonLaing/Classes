---
type: course
course: CS470
term: Fall 2026
---
# CS470 - Database Systems
*Relational model, SQL, design, storage, query processing, transactions, security* · Fall 2026 · [[Home]]

## Lectures & study material
- [[Ch1 - Introduction - MOC]]
- [[Ch2 - DB Architecture - MOC]]
- [[Ch3 - ER Model - MOC]]
- [[Ch5 - Relational Model - MOC]]
- [[Ch6 - SQL - MOC]]
- [[Ch7 - More SQL - MOC]]
- [[Ch8 - Relational Algebra - MOC]]
- [[Ch9 - Relational DB Design - MOC]]
- [[Ch14 - Normalization - MOC]]
- [[Ch16 - Disk Storage, Basic File Structures, and Hashing - MOC]]
- [[Ch18 - Algorithms for Query Processing and Optimization - MOC]]
- [[Ch20 - Introduction to Transaction Processing - MOC]]
- [[Ch21 - Concurrency Control Techniques - MOC]]
- [[Ch30 - Database Security - MOC]]

## Study guides
- [[CS470 Exam 1 Review]]
- [[CS470 Exam 1 Prep]]
- [[CS470_Exam_Recap_and_Practice.pdf|Exam Recap & Practice (instructor PDF)]]
- [[CS470 Exam 2 Prep]]
- [[CS470_Exam2_Study_Guide.pdf|Exam 2 Study Guide (instructor PDF)]]

## Class notes
```base
filters:
  and:
    - file.inFolder("01 Courses/CS470 - Database Systems/Class Notes")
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
- [[Access Control]]
```base
filters:
  and:
    - type == "concept"
    - courses.contains("CS470")
views:
  - type: table
    name: Concepts tagged CS470
    order:
      - file.name
      - courses
```

## Bridges to other classes
- [[Concurrency & Transactions]]
- [[Storage, Files & Indexing]]
- [[Search & Retrieval]]
- [[Security Across the Stack]]
