---
tags: [CS470, security, DAC, MAC, RBAC, SQL-injection, encryption, MOC]
chapter: 30
type: moc
course: CS470
---

# Ch30 - Database Security — Map of Contents

## Core Concepts
- [[Ch30 - Database Security#30.5 Sensitive Data|Sensitive Data Classification]]
- [[Ch30 - Database Security#30.6 Discretionary Access Control (DAC)|DAC — Access Matrix & SQL GRANT/REVOKE]]
- [[Ch30 - Database Security#30.7 Mandatory Access Control (MAC)|MAC — Security Levels, Simple + Star Properties]]
- [[Ch30 - Database Security#30.8 Role-Based Access Control (RBAC)|RBAC — Role Assignment]]
- [[Ch30 - Database Security#30.10 SQL Injection|SQL Injection — Attacks & Prevention]]
- [[Ch30 - Database Security#30.11 Statistical Database Security and Inference Control|Statistical DB & Inference Control]]
- [[Ch30 - Database Security#30.12 Flow Control|Flow Control & Covert Channels]]
- [[Ch30 - Database Security#30.13 Encryption|Encryption — RSA, AES, DES]]

---

## Security Threats & Controls

| Threat | Control |
|--------|---------|
| Loss of Integrity | Access Control |
| Loss of Availability | Access Control |
| Loss of Confidentiality | Inference Control, Flow Control, Encryption |

---

## DAC — Relation-Level Privileges

| Privilege | Includes |
|-----------|---------|
| **SELECT** | Read all rows and columns |
| **MODIFY** | INSERT, UPDATE, DELETE |
| **REFERENCE** | Use as foreign key |

```sql
GRANT SELECT ON Employees TO Carol;
GRANT SELECT, INSERT ON Projects TO Bob WITH GRANT OPTION;
REVOKE SELECT ON Employees FROM Carol CASCADE;
```

---

## Access Matrix Model

| Subject ↓ \ Object → | Table A | Table B | View C |
|----------------------|---------|---------|--------|
| **DBA** | R/W/D | R/W/D | R/W/D |
| **Carol** | R/W | R | R |
| **Bob** | R | — | R/W |

Rows = Subjects (users). Columns = Objects (tables/views). Cells = Privileges.

---

## MAC — Security Classes

```
TOP SECRET (TS)  ≥  SECRET (S)  ≥  CONFIDENTIAL (C)  ≥  UNCLASSIFIED (U)
```

| Property | Rule | Direction |
|----------|------|-----------|
| **Simple Security** (Read) | `class(Subject) ≥ class(Object)` | Read down OK, read up NEVER |
| **Star Property** (Write) | `class(Subject) ≤ class(Object)` | Write up OK, write down NEVER |

```
No Read Up   (you can't read above your clearance)
No Write Down (you can't write below your clearance — would leak data)
```

### MAC Relation Schema

```
R(A₁, C₁, A₂, C₂, ..., Aₙ, Cₙ, TC)
  Aᵢ = data attribute
  Cᵢ = classification of Aᵢ
  TC = tuple class = MAX classification in tuple
```

Inaccessible fields appear as **NULL** at the querying user's clearance level.

### Polyinstantiation

Multiple tuples with same primary key at different classification levels — prevents write-up inference attacks.

| Sub_id | C_id | Location | C_location | TC |
|--------|------|----------|------------|----|
| S001 | U | Location Y | U | U |
| S001 | S | Location X | S | S |

---

## RBAC — Role-Based Access Control

```sql
CREATE ROLE CSR;
GRANT SELECT ON Accounts TO CSR;
GRANT CSR TO alice;
GRANT CSR TO MANAGER;  -- hierarchy: MANAGER inherits CSR
```

| Consideration | Description |
|--------------|-------------|
| **Mutual exclusion** | Some roles cannot coexist (Buyer ≠ Auditor) |
| **Role hierarchy** | Senior roles inherit junior role privileges |

---

## SQL Injection Quick Reference

### Attack Pattern
```python
# Vulnerable
query = "SELECT * FROM users WHERE user='" + user + "' AND pass='" + pass + "'"

# Injected input: pass = "x' OR '1'='1"
# Result: WHERE pass='x' OR '1'='1'  → always true!
```

### Prevention
| Defense | Example |
|---------|---------|
| **Parameterized query** | `cursor.execute("SELECT ... WHERE id = %s", (id,))` |
| **Stored procedure** | `CREATE PROCEDURE auth(@u VARCHAR, @p VARCHAR) AS ...` |
| **Input filtering** | Escape single quotes → `''` |
| **Restrict functions** | `REVOKE EXECUTE ON UTL_HTTP FROM PUBLIC` |

---

## Inference Control (Statistical DBs)

| Technique | Description |
|-----------|-------------|
| **Minimum threshold k** | Refuse result if fewer than k records match |
| **Add noise** | Perturb aggregate result slightly |
| **Limit repetition** | Cap how many similar queries one user can issue |
| **Known set sizes** | Only answer queries over publicly-known populations |

**Complementary attack:** Query A − Query B = individual's exact value (even if both pass threshold).

---

## Flow Control Policy

| Flow | Allowed? |
|------|---------|
| N → N | ✓ |
| N → C | ✓ |
| C → C | ✓ |
| C → N | ✗ — NEVER |

**Covert channel** — unintended communication channel that leaks info despite access controls (timing, storage patterns, side channels).

---

## Encryption

| Type | Key | Algorithm | Use Case |
|------|-----|-----------|---------|
| **Asymmetric (Public Key)** | Public + Private | **RSA** | Key exchange, digital signatures |
| **Symmetric (Private Key)** | Shared secret | **AES**, **DES** | Bulk data encryption (faster) |

```
RSA Flow:
  Bob publishes public key → Alice encrypts with Bob's public key
  → Only Bob's private key decrypts → Secure channel established

AES/DES Flow:
  C = E(K, Plaintext)   Encrypt
  P = D(K, Ciphertext)  Decrypt
  (Same key K used for both)
```

---

## Full Security Control Comparison

| Control | Mechanism | Protects Against | Limitation |
|---------|-----------|-----------------|------------|
| **DAC** | GRANT/REVOKE, access matrix | Unauthorized outsiders | Authorized users can share data |
| **MAC** | Security levels + properties | Data leaking downward | Rigid; polyinstantiation complexity |
| **RBAC** | Roles assigned to users | Overprivileged accounts | Role explosion; mutual exclusion |
| **Inference Control** | Thresholds, noise | Statistical inference | Complementary queries |
| **Flow Control** | Information flow policy | Covert channels | Hard to fully eliminate covert channels |
| **SQL Injection Defense** | Parameterized queries | Injection attacks | Developer discipline required |
| **Encryption** | Ciphertext at rest/transit | Data theft | Key management complexity |

---

## Related Chapters

| Chapter | Topic | Link |
|---------|-------|------|
| Ch20 | Transaction Processing | [[Ch20 - Introduction to Transaction Processing]] |
| Ch21 | Concurrency Control | [[Ch21 - Concurrency Control Techniques]] |
