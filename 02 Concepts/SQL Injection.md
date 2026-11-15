---
type: concept
courses: [CS470, CS361]
aliases: ["SQLi"]
tags: [database, security, attack]
---
# SQL Injection

**In one sentence:** An attack where user input is interpreted as part of an SQL command, letting the attacker read or change data they shouldn't.

## Example
```sql
-- app builds: SELECT * FROM users WHERE name = '<input>'
-- attacker types:  ' OR '1'='1
SELECT * FROM users WHERE name = '' OR '1'='1'   -- returns every row
```

## Defenses
- **Parameterized queries / prepared statements** (the real fix)
- Input validation, least-privilege DB accounts ([[Access Control]])
- Three-tier architecture so clients never reach the DB ([[DBMS Architectures]])

## How each class uses it
- **CS470** — [[Ch30 - Database Security#30.10 SQL Injection|Ch30 §30.10]]
- **CS361** — a CWE category and OWASP Top 10 item (Week 6); an [[Exploit]] of an input-handling [[Vulnerability]]
- Same bug class as [[Security and Protection#Exploits: Buffer Overflow|buffer overflow]] (CS431) — *data treated as code*

## Related
- [[Security Across the Stack]]
