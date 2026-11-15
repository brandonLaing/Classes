---
tags: [CS470, security, DAC, MAC, RBAC, SQL-injection, encryption, database]
chapter: 30
type: lecture
course: CS470
---

# Ch30 - Database Security

## 30.1 Introduction

Database security encompasses the **protection of a database against intentional or accidental threats**. A DBMS must enforce security policies to ensure that only authorized users can access data in permitted ways.

**Three Primary Security Threats:**

| Threat | Description |
|--------|-------------|
| **Loss of Integrity** | Data is modified by an unauthorized user or in an unauthorized way |
| **Loss of Availability** | Data is withheld from authorized users (denial of service) |
| **Loss of Confidentiality** | Data is disclosed to unauthorized users |

**Four Types of Security Controls:**

| Control | Purpose |
|---------|---------|
| **Access Control** | Restrict who can access which data and in what ways |
| **Inference Control** | Prevent users from deducing sensitive data from aggregates |
| **Flow Control** | Restrict information flow between security classifications |
| **Encryption** | Protect data in transit and at rest |

---

## 30.2 Security vs. Precision

**Security** — ensuring data is protected from corruption or unauthorized access.

**Precision** — protecting sensitive data while keeping non-sensitive data freely accessible.

These two goals often conflict. A highly secure system may withhold too much information; a highly precise system may leak sensitive data.

---

## 30.3 Information Security vs. Privacy

| Concept | Definition |
|---------|-----------|
| **Information Security** | The technology and policies that protect data systems from unauthorized access, disclosure, disruption, or destruction |
| **Privacy** | An individual's right to control the collection, storage, and use of information about themselves |

These two concepts are related but distinct. Security focuses on system integrity and protection mechanisms; privacy focuses on individual rights and social norms around personal data.

---

## 30.4 The DBA's Security Role

The **Database Administrator (DBA)** is the central authority responsible for database security. The DBA operates using a superuser account (`dba` or `sa`) that has unrestricted privileges.

**DBA responsibilities:**

- **Account creation** — create user accounts and passwords
- **Account deletion** — remove accounts that are no longer needed
- **Privilege granting** — grant appropriate access rights to users
- **Privilege revocation** — remove access rights when users' roles change
- **Security level assignment** — assign users to security classifications (for MAC systems)

---

## 30.5 Sensitive Data

Not all data requires equal protection. Data is considered sensitive based on several factors:

**Types of Sensitive Data:**

| Type | Description | Example |
|------|-------------|---------|
| **Inherently sensitive** | Sensitive by nature | Social Security numbers, medical records |
| **Sensitive source** | Sensitive because of where it came from | Information from a confidential informant |
| **Declared sensitive** | Owner explicitly marks it sensitive | A company designates salary data as confidential |
| **Sensitive attribute/record** | The combination of fields reveals sensitive info | Name + medical condition |
| **Sensitive in context** | Sensitive when combined with other disclosed data | Job title alone is harmless; job title + floor number narrows identity |

**Factors in determining whether to reveal data:**
1. **Data availability** — Is the data accessible at all?
2. **Access acceptability** — Does the requester have a legitimate purpose?
3. **Authenticity assurance** — Can the data source be verified?

---

## 30.6 Discretionary Access Control (DAC)

**DAC** grants access based on the identity of the user and explicit authorization rules. Access rights can be granted and revoked by owners and the DBA.

### Account-Level Privileges (System Level)

These control what operations a user can perform on the database as a whole:

| Privilege | Description |
|-----------|-------------|
| `CREATE SCHEMA` | Create a new database schema |
| `CREATE TABLE` | Create new base tables |
| `CREATE VIEW` | Create virtual views |
| `ALTER` | Modify table structures |
| `DROP` | Delete tables or schemas |
| `SELECT` | Query data (can be table-level too) |

### Relation-Level Privileges (Access Control Matrix)

The **access matrix model** specifies precisely which users can perform which operations on which objects.

- **Rows (Subjects):** Users or roles (e.g., DBA, Carol, Bob)
- **Columns (Objects):** Tables, views, or other database objects
- **Cells (Privileges):** The permitted operations

**Access Matrix Example:**

| Subject | Employees | Salaries | Projects |
|---------|-----------|----------|---------|
| **DBA** | R/W/D | R/W/D | R/W/D |
| **Carol** | R/W | R | R |
| **Bob** | R | — | R/W |

**Relation-Level Privilege Types:**

| Privilege | Includes |
|-----------|---------|
| **SELECT** | Read all rows and columns |
| **MODIFY** | INSERT, UPDATE, DELETE |
| **REFERENCE** | Use attribute in foreign key constraint |

**Granting Privileges in SQL:**

```sql
GRANT SELECT ON Employees TO Carol;
GRANT SELECT, INSERT ON Projects TO Bob WITH GRANT OPTION;
```

`WITH GRANT OPTION` — allows the grantee to pass the privilege on to others.

**Revoking Privileges in SQL:**

```sql
REVOKE SELECT ON Employees FROM Carol;
REVOKE SELECT ON Employees FROM Carol CASCADE;  -- also revokes privileges Carol granted
REVOKE SELECT ON Employees FROM Carol RESTRICT;  -- fails if Carol has granted to others
```

**Views for Access Restriction:**

Views can enforce both horizontal (row) and vertical (column) restrictions.

```sql
-- Vertical restriction: hide salary column
CREATE VIEW PublicEmployee AS
  SELECT Emp_id, Name, Department FROM Employees;

-- Horizontal restriction: show only own department
CREATE VIEW MyDept AS
  SELECT * FROM Employees WHERE Department = CURRENT_USER_DEPT;
```

> [!note] DAC Limitations
> 

---

## 30.7 Mandatory Access Control (MAC)

**MAC** enforces security policies based on **security classifications** that are assigned to both subjects (users) and objects (data). Users cannot override or circumvent these policies.

### Security Classification Levels

```
TOP SECRET (TS)  — highest
     ≥
  SECRET (S)
     ≥
CONFIDENTIAL (C)
     ≥
UNCLASSIFIED (U)  — lowest
```

### MAC Rules

**Simple Security Property (for READS):**
> A subject S may READ object O only if `class(S) ≥ class(O)`.
> A TOP SECRET user can read all levels; an UNCLASSIFIED user can only read UNCLASSIFIED data.

**Star Property (*-property, for WRITES):**
> A subject S may WRITE to object O only if `class(S) ≤ class(O)`.
> This prevents leaking high-clearance data down to a lower-clearance object. A SECRET user cannot write to an UNCLASSIFIED file.

```
Read Up:    NEVER  (no reading above your clearance)
Read Down:  OK     (read at or below your clearance)
Write Up:   OK     (write to level equal or above)
Write Down: NEVER  (would leak high data to low level)
```

### MAC Relation Schema

Under MAC, each attribute in a relation has an associated **classification attribute**:

```
R(A₁, C₁, A₂, C₂, ..., Aₙ, Cₙ, TC)

Where:
  Aᵢ  = data attribute
  Cᵢ  = classification of attribute Aᵢ
  TC  = tuple class = highest classification level in the tuple
```

**Example:**

| Emp_id | C_id | Name | C_name | Salary | C_salary | TC |
|--------|------|------|--------|--------|----------|----|
| E001 | U | Alice | U | 95000 | S | S |
| E002 | U | Bob | U | 110000 | TS | TS |

A user with SECRET clearance querying this table would see:
- Alice's salary replaced with NULL (salary is SECRET — equal, so visible... wait, S ≥ S → visible)
- Bob's salary replaced with NULL (TS clearance required, user only has S)

Inaccessible fields are returned as **NULL** at the user's clearance level.

### Polyinstantiation

**Polyinstantiation** occurs when MAC allows multiple tuples with the **same primary key but different classification levels**.

**Why it's needed:**
Suppose a SECRET record shows a submarine at location X. An UNCLASSIFIED user tries to INSERT the same submarine at location Y. Without polyinstantiation, this would update the real SECRET location — but that reveals to the UNCLASSIFIED user that the key already exists at some SECRET location (an inference!).

**Solution:** Allow both tuples to coexist at different classification levels:

| Sub_id | C_id | Location | C_location | TC |
|--------|------|----------|------------|----|
| S001 | U | Location Y | U | U |
| S001 | S | Location X | S | S |

Each clearance level sees only its own version. Prevents "write-up" inference attacks.

---

## 30.8 Role-Based Access Control (RBAC)

**RBAC** assigns privileges to **roles** (job functions) rather than directly to individual users. Users are then assigned to one or more roles.

**Benefits:**
- Privileges reflect organizational structure
- Easier administration (change role, not individual users)
- Users can have multiple roles
- Roles can be structured in a hierarchy

**Example Roles:**

| Role | Privileges |
|------|-----------|
| CLIENT | SELECT on own account |
| CSR (Customer Service Rep) | SELECT on all accounts, INSERT new accounts |
| SALES | SELECT on Products, INSERT Orders |
| MANAGER | All CSR privileges + UPDATE salary |

**RBAC SQL:**

```sql
-- Create roles
CREATE ROLE CSR;
CREATE ROLE MANAGER;

-- Grant privileges to roles
GRANT SELECT ON Accounts TO CSR;
GRANT UPDATE ON Employees TO MANAGER;

-- Assign users to roles
GRANT CSR TO alice;
GRANT MANAGER TO bob;

-- Role hierarchy
GRANT CSR TO MANAGER;  -- MANAGER inherits CSR privileges
```

**Role Considerations:**
- **Mutual exclusion of roles:** Some roles cannot be held simultaneously (e.g., Buyer and Auditor) to prevent conflicts of interest
- **Role hierarchy:** Senior roles inherit privileges of junior roles

---

## 30.9 Label-Based (Row-Level) Security

An extension of DAC that attaches a **security label** to each row in a table. Each user is also assigned a label. A user can only access rows whose label is less than or equal to their own label.

- Built on top of DAC mechanisms
- Labels are assigned by the DBA
- Finer granularity than table-level access control
- Users see only the rows they are permitted to see

**Example:**

| Row | Label |
|-----|-------|
| Public account data | 1 |
| VIP account data | 3 |
| Executive account data | 5 |

A user with label 3 can see rows labeled 1, 2, and 3 but not 4 or 5.

---

## 30.10 SQL Injection

**SQL injection** is the most common and dangerous database attack vector. It occurs when an attacker inserts malicious SQL code into an input field that is then executed by the database.

### How SQL Injection Works

An application concatenates user input directly into a SQL string:

```python
# Vulnerable code
query = "SELECT * FROM users WHERE username='" + username + "' AND password='" + password + "'"
```

**Normal input:** `username = alice`, `password = secret123`
```sql
SELECT * FROM users WHERE username='alice' AND password='secret123'
```

**Injected input:** `password = "password' OR '1'='1"`
```sql
SELECT * FROM users WHERE username='alice' AND password='password' OR '1'='1'
-- '1'='1' is always true → authentication bypassed!
```

### Types of SQL Injection

| Type | Description |
|------|-------------|
| **Classic SQL Injection** | Inserts SQL into input to alter query logic |
| **Code Injection** | Injects function calls (e.g., `UTL_HTTP.REQUEST`) to execute OS commands |
| **Function Call Injection** | Calls built-in DB functions to execute system commands |

**Other injection attack vectors:**
- **Unauthorized privilege escalation** — exploiting misconfigured permissions
- **Privilege abuse** — using legitimate privileges for illegitimate purposes
- **Denial of service** — overwhelming the DB with injected queries
- **Weak authentication** — exploiting poor password policies or session management

### SQL Injection Risks

- **Database fingerprinting** — determine DB type/version to tailor attacks
- **Authentication bypass** — log in without valid credentials
- **Data exfiltration** — retrieve all data from tables
- **Identifying injectable parameters** — enumerate all attack surfaces
- **Remote command execution** — run OS-level commands via DB
- **Privilege escalation** — gain DBA-level access

### SQL Injection Prevention

| Defense | Mechanism | Example |
|---------|-----------|---------|
| **Bind variables** | Use parameterized queries so input is never treated as code | `PREPARE stmt FROM 'SELECT * FROM users WHERE id = ?'` |
| **Stored procedures** | Pre-compiled SQL with typed parameters | `CALL getUser(?)` |
| **Input filtering** | Escape or strip dangerous characters | Escape single quotes: `''` in SQL |
| **Function security** | Restrict access to dangerous built-in functions | Revoke EXECUTE on `UTL_HTTP` from PUBLIC |

```python
# Safe: parameterized query
cursor.execute("SELECT * FROM users WHERE username = %s AND password = %s", (username, password))
```

```sql
-- Safe: stored procedure
CREATE PROCEDURE AuthUser (@username VARCHAR(50), @password VARCHAR(50))
AS
  SELECT * FROM users WHERE username = @username AND password = @password;
```

> [!warning] Never Concatenate User Input
> Even a single un-escaped field can compromise the entire database. Always use parameterized queries or stored procedures.

---

## 30.11 Statistical Database Security and Inference Control

**Statistical databases** expose only aggregate queries (COUNT, SUM, AVG, MIN, MAX) — individual records are never returned directly. The goal is to protect individual privacy while allowing statistical analysis.

**The Inference Problem:**
Even aggregate queries can leak individual-level data:

```sql
-- Innocent-looking query
SELECT AVG(Salary) FROM Employees WHERE Dept = 'IT' AND Gender = 'F';
-- If result set has only 1 person, salary is revealed!
```

### Inference Control Techniques

| Technique | Description |
|-----------|-------------|
| **Minimum threshold** | Refuse to return results if the query covers fewer than k records |
| **Add noise** | Perturb the result slightly so the exact value cannot be used to identify individuals |
| **Limit query repetition** | Prevent users from issuing the same or complementary queries too many times |
| **Known set sizes only** | Only allow queries whose result set size is publicly known |

**Complementary Attack Example:**
```
Query 1: SELECT SUM(Salary) WHERE Age > 30          → Result A
Query 2: SELECT SUM(Salary) WHERE Age > 30 AND Name != 'Alice'  → Result B
A - B = Alice's exact salary (even if both queries passed the threshold!)
```
This is why limiting query repetition and tracking query history are important defenses.

---

## 30.12 Flow Control

**Flow control** governs where information is allowed to move — it prevents high-security information from being inferred by observing low-security channels.

### Simple Flow Policy

Two classes: **C** (Confidential) and **N** (Non-confidential).

**Allowed flows:**
- N → N (non-confidential to non-confidential) ✓
- N → C (non-confidential to confidential) ✓
- C → C (confidential to confidential) ✓

**Disallowed flow:**
- C → N (confidential data must not flow to non-confidential) ✗

**Covert Channels:**
A **covert channel** is a mechanism that allows information to flow in violation of security policy — an unintended communication channel that bypasses access controls. Examples:
- Observing timing of responses
- Observing storage patterns
- Side-channel attacks based on resource consumption

Covert channels are difficult to eliminate entirely and represent a fundamental limitation of flow control in practice.

---

## 30.13 Encryption

**Encryption** protects data in storage (at rest) and in transit (in motion) by transforming plaintext into ciphertext that unauthorized users cannot read.

### Encryption Types

| Type | Description | Algorithm | Key |
|------|-------------|-----------|-----|
| **Asymmetric (Public Key)** | Two keys: one public, one private. Public key encrypts; private key decrypts. | **RSA** | Public/private key pair |
| **Symmetric (Private Key)** | Same key for encryption and decryption. Faster but requires secure key exchange. | **AES**, **DES** | Shared secret key |

**Public Key Encryption (RSA):**
```
Alice wants to send secure data to Bob:
  1. Bob publishes his public key
  2. Alice encrypts data with Bob's public key
  3. Only Bob's private key can decrypt it
  4. Even Alice cannot decrypt it after encryption
```

**Symmetric Encryption (AES/DES):**
```
Alice and Bob share a secret key K:
  Encrypt: C = E(K, P)   (plaintext P → ciphertext C)
  Decrypt: P = D(K, C)   (ciphertext C → plaintext P)
```

**Key Management is Critical:**
- Keys must be stored securely (not in the database alongside the data)
- Key rotation (periodic replacement) reduces exposure from key compromise
- Hardware Security Modules (HSMs) are dedicated devices for secure key storage

**Common Database Encryption Levels:**
- **Transparent Data Encryption (TDE):** Entire database files encrypted at rest; transparent to the application
- **Column-level encryption:** Individual sensitive columns encrypted (e.g., SSN, credit card)
- **Application-level encryption:** Application encrypts before storing; DB never sees plaintext

---

## Summary Table: Security Controls

| Control | Mechanism | Protects Against | Limitation |
|---------|-----------|-----------------|------------|
| **DAC** | Access matrix, GRANT/REVOKE | Unauthorized access by outsiders | Authorized users can share data |
| **MAC** | Security levels, simple+star properties | Authorized users leaking data downward | Inflexible; polyinstantiation complexity |
| **RBAC** | Role assignments | Overprivileged individual accounts | Role explosion; mutual exclusion needed |
| **Inference Control** | Thresholds, noise | Statistical database inference | Complementary queries; tracking overhead |
| **Flow Control** | Information flow policies | Covert channels | Covert channels hard to eliminate |
| **SQL Injection Defense** | Parameterized queries, filtering | Injection attacks | Developer discipline required |
| **Encryption** | Ciphertext storage | Data theft at rest/in transit | Key management complexity |

---

## Related Chapters

| Chapter | Topic | Link |
|---------|-------|------|
| Ch20 | Transaction Processing | [[Ch20 - Introduction to Transaction Processing]] |
| Ch21 | Concurrency Control | [[Ch21 - Concurrency Control Techniques]] |