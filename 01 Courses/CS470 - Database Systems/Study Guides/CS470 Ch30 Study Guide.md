---
course: CS470
chapter: 30
topic: Database Security
tags: [cs470, study-guide, security, DAC, MAC, RBAC, SQL-injection, encryption]
---

# CS470 Ch30 Study Guide: Database Security

**Sources:** [[Ch30 - Database Security]] lecture note, [[Ch30 - Database Security - MOC]], and the instructor's slides (`Ch30-Database Security.pdf`). Where the slides and the lecture note disagree, this guide follows the **slides**, because those are what the exam is written from.

> [!tip] How to use this note
> Part 1 is a read-through review. Part 2 has practice questions, with each answer hidden in a collapsed callout. Answer before you expand. Tag anything you miss with `#review`.

> [!summary] If you only have 10 minutes
> Memorize the **MAC read/write rules** and work through the **MAC NULL-filtering tables**. Then learn the **SQL injection `' or '1'='1` example** and the **inference attack**. Most of the testable mechanics are in those three areas.

---

# Part 1: Review

## The Big Picture

```
3 THREATS                      4 CONTROL MEASURES
Loss of integrity       ─┐     Access control  (DAC, MAC, RBAC, label-based)
Loss of availability    ─┼──►  Inference control (statistical DBs)
Loss of confidentiality ─┘     Flow control (covert channels)
                               Encryption
```

Threats can also come from **other parts of the system** (OS, web server, firewall) and still compromise the database.

**Multi-user databases.** Different users, or types of users (a CSR and a Manager, say), need different parts of the database. Two kinds of mechanism handle that:
- **Discretionary** security mechanism → grant/revoke privileges (DAC)
- **Mandatory** security mechanism → security levels (MAC)

---

## The DBA and Security

The DBA uses a superuser account (**`dba`** or **`sa`**) and performs **four actions**:
1. **Account creation and deletion**
2. **Privilege granting**
3. **Privilege revocation**
4. **Security level assignment** (used by MAC)

User accounts and passwords are also used for **logging and audits**.

---

## Sensitive Data

### Five reasons data is sensitive

| # | Type | Example (from slides) |
|---|---|---|
| 1 | **Inherently sensitive** | SSN, test results |
| 2 | **Sensitive source** | Came from an informant |
| 3 | **Declared sensitive** | The owner says it's sensitive |
| 4 | **Sensitive attribute or record** | Salary attribute, pay history record |
| 5 | **Sensitive in relation to other disclosed data** | Harmless alone, revealing when combined |

### Three factors in deciding whether to reveal data

| Factor | Slide meaning |
|---|---|
| **Data availability** | Is the data currently being edited? (ties to **concurrency control**) |
| **Access acceptability** | Is this user allowed to see it? |
| **Authenticity assurance** | Conditions on the request, e.g. **working hours only**, login from a specific location only |

> [!warning] Lecture note vs. slides
> The lecture note defines *data availability* and *authenticity assurance* differently. Use the slide meanings above.

### Two pairs of terms to keep apart

| Pair | First term | Second term |
|---|---|---|
| **Security vs. precision** | **Security:** keep data safe from corruption, with access controlled | **Precision:** protect sensitive data while keeping **all nonsensitive data available** |
| **Security vs. privacy** | **Information security:** the technology of protecting a system from unauthorized use | **Information privacy:** the ability of *individuals* to control the terms under which their personal information is acquired and used |

Security and precision pull against each other: locking down more makes the system more secure but less precise.

---

## DAC: Discretionary Access Control

> [!note] Name on the slides
> The slides title this "**Direct** Access Control." The textbook term is **Discretionary** Access Control. Both expand DAC, so recognize both names.

DAC is based on **granting and revoking privileges** for user accounts. It works at two levels.

### Account level (privileges on the account itself)
`CREATE` (schema, table, view…), `ALTER`, `DROP`, `SELECT`

### Relation level (privileges on a specific table or view)
- **SELECT:** read
- **MODIFY:** `UPDATE`, `DELETE`, `INSERT`
- **REFERENCE:** use it in a foreign key constraint

### Access matrix model
**Rows = subjects** (users), **columns = objects** (tables/views), **cells = privileges** (R, W, D).

| | Customer | Invoice | vw_custInvoice |
|---|---|---|---|
| **sa** | RWD | RWD | RWD |
| **Carol** | RW | RW | RW |
| **Bob** | R | RW | R |

### GRANT / REVOKE
```sql
GRANT SELECT ON Employees TO Carol;
GRANT SELECT, INSERT ON Projects TO Bob WITH GRANT OPTION;  -- Bob can pass it on
REVOKE SELECT ON Employees FROM Carol CASCADE;   -- also revokes what Carol granted
REVOKE SELECT ON Employees FROM Carol RESTRICT;  -- fails if Carol granted it to others
```

### Views as a security tool
- A view needs access to its **base relations**.
- Views limit information **vertically** (hide columns) or **horizontally** (hide rows).

```sql
CREATE VIEW PublicEmployee AS SELECT Emp_id, Name, Dept FROM Employees;   -- vertical
CREATE VIEW SalesOnly AS SELECT * FROM Employees WHERE Dept = 'Sales';      -- horizontal
```

### DAC's weakness (why MAC exists)
DAC only controls **who can access an object**. It does nothing about what happens to the data **afterward**. A user who is allowed to read a table can copy it into a table they own and grant that copy to anyone. Malicious code running under their account (a "Trojan horse") can do the same thing. DAC cannot stop information from flowing to unauthorized users once it has been read. MAC can.

---

## MAC: Mandatory Access Control

- **Usually used in addition to DAC**, when extra security precision is required
- Military and government driven
- Based on **security classes**:

```
TS (Top Secret)  ≥  S (Secret)  ≥  C (Confidential)  ≥  U (Unclassified)
```

### The two rules (Bell-LaPadula)

| Rule | Applies to | Condition | Slogan |
|---|---|---|---|
| **Simple security property** | **Read** | `class(S) ≥ class(O)` | **No read up** |
| **Star (*) property** | **Write** | `class(S) ≤ class(O)` | **No write down** |

> [!important] Memory trick
> Reading: your clearance must be **at least** as high as the data. Writing: the data you write must be **at least** as high as you. Information can only flow **upward**. A Secret user writing to an Unclassified file would leak secrets downward, so that's blocked.

### MAC relation schema
```
R(A1, C1, A2, C2, …, An, Cn, TC)
```
Each attribute `Ai` has a classification `Ci`. **TC (tuple classification)** = the **highest** classification in the tuple.

### Worked example: filtering by clearance (from slides)

**Base table:**

| Name | | Salary | | JobPerformance | | TC |
|---|---|---|---|---|---|---|
| Smith | U | 40000 | C | Fair | S | S |
| Brown | C | 80000 | S | Good | C | S |

**What a Confidential (C) user sees:**

| Name | | Salary | | JobPerformance | | TC |
|---|---|---|---|---|---|---|
| Smith | U | 40000 | C | **NULL** | C | C |
| Brown | C | **NULL** | C | Good | C | C |

**What an Unclassified (U) user sees:**

| Name | | Salary | | JobPerformance | | TC |
|---|---|---|---|---|---|---|
| Smith | U | **NULL** | U | **NULL** | U | U |

How filtering works:
1. Any attribute classified **above** the user's level becomes **NULL**, and its classification is lowered to the user's level.
2. If the **key** (Name) is classified above the user, the **whole tuple disappears**. Brown's name is C, so the U user doesn't see Brown at all.
3. **TC is recomputed** as the highest classification still visible.

### Polyinstantiation (from slides)

A **C** user runs:
```sql
UPDATE EMPLOYEE SET JobPerformance = 'Excellent' WHERE Name = 'Smith';
```
The C user sees Smith's JobPerformance as NULL, because the real value is classified S. The DBMS **cannot overwrite** the S value: that would be a write down. It also **cannot reject** the update, because the rejection would reveal to the C user that a hidden S value exists. Instead it **creates a second Smith tuple** at level C:

| Name | | Salary | | JobPerformance | | TC |
|---|---|---|---|---|---|---|
| Smith | U | 40000 | C | Fair | S | S |
| Smith | U | 40000 | C | **Excellent** | **C** | **C** |
| Brown | C | 80000 | S | Good | C | S |

**Polyinstantiation** = several tuples with the **same key** at **different classification levels**. Each clearance level sees its own version.

---

## RBAC: Role-Based Access Control

Privileges go to **roles** that match jobs in the organization (CSR, SALES, MANAGER, CLIENT), and **users are assigned to roles**. One user can hold **multiple roles**.

```sql
CREATE ROLE CSR;
GRANT SELECT ON Accounts TO CSR;
GRANT CSR TO alice;
GRANT CSR TO MANAGER;   -- hierarchy: MANAGER inherits CSR's privileges
```

**Two considerations:**
- **Mutual exclusion of roles.** Some roles can't be held by the same person at the same time, such as Buyer and Auditor (conflict of interest).
- **Role hierarchy.** Senior roles inherit the privileges of junior roles.

---

## Label-Based (Row-Level) Security

- **Built on top of DAC**
- The DBA sets a **label on each row**
- Each **user has a label**
- A user can access every row whose label is **equal to or lower than** their own

(XML access control and web/mobile access control policies appear on the slides as titles only.)

---

## SQL Injection

### Database attack vectors (slide list)
SQL injection · unauthorized privilege escalation · privilege abuse · denial of service · weak authentication

### The login example (from slides)
```
login = "SELECT * FROM login WHERE username = '" + txtusername +
        "' and password = '" + txtpassword + "';"
```

| Username | Password typed | Resulting query |
|---|---|---|
| garyw | `password` | `… WHERE username = 'garyw' and password = 'password'` |
| garyw | `password' or '1' = '1` | `… WHERE username = 'garyw' and password = 'password' or '1' = '1'` |

`'1' = '1'` is always true. `AND` binds tighter than `OR`, so the WHERE clause becomes `(…) OR TRUE`, which is true for **every row**. The login is bypassed. (See also xkcd 327, "Little Bobby Tables.")

### Other injection types
- **Code injection:** add extra SQL statements or commands
- **Function call injection:** call database or OS functions from inside a statement:
```sql
SELECT TRANSLATE('' || UTL_HTTP.REQUEST('http://129.107.2.1/') || '', '98765432', '9876') FROM dual;
```
This makes the database server send an HTTP request to an outside address.

### Risks of SQL injection (6)
1. Database fingerprinting (find out which DBMS/version is running)
2. Denial of service
3. Bypassing authentication
4. Identifying injectable parameters
5. Executing remote commands
6. Performing privilege escalation

### Protection (3)
| Defense | How |
|---|---|
| **Bind variables** | **Parameterized queries** and **stored procedures**. Input is passed as data and never parsed as SQL. *This is the real fix.* |
| **Filtering input** | Replace `'` with `''` or remove it. It's **impractical to catch every exploit and escape sequence**, so filtering alone isn't enough. |
| **Function security** | The logged-in user should have no access to dangerous functions or stored procedures (e.g. revoke `UTL_HTTP` from PUBLIC). |

```python
cursor.execute("SELECT * FROM login WHERE username = %s AND password = %s", (u, p))
```

---

## Statistical Database Security (Inference Control)

**Setup:** users may run **aggregate functions only** (AVG, MIN, MAX, COUNT, SUM), never look up individual records. The slide example is trying to find your friend Bob's grade.

**The attack:** narrow the condition until the group contains one person.
```sql
SELECT COUNT(*)   FROM person WHERE <condition>;  -- returns 1? the group is just Bob
SELECT AVG(grade) FROM person WHERE <condition>;  -- the "average" is Bob's grade
```

A **complementary attack** gets around a size threshold by subtracting two large groups:
`SUM(grade WHERE major='CS')` − `SUM(grade WHERE major='CS' AND name≠'Bob')` = Bob's grade.

### Four defenses
1. **Threshold:** refuse queries whose result set is too small (< k)
2. **Add noise** to results
3. **Limit conditions** so they can't be repeated (stops the subtraction attack)
4. Allow queries only over **known set sizes**

---

## Flow Control

Information flowing from A → B can violate security. The simple policy has two classes, **C** (confidential) and **N** (nonconfidential):

| Flow | Allowed? |
|---|---|
| N → N | ✓ |
| N → C | ✓ |
| C → C | ✓ |
| **C → N** | **✗** |

This is the same direction rule as MAC's star property: information never flows down.

**Covert channel:** a hidden channel that moves information from X to Y in violation of security policy. Examples are response timing and storage or resource-usage patterns. Covert channels are very hard to eliminate completely.

---

## Encryption

| | Asymmetric (public key) | Symmetric (private/shared key) |
|---|---|---|
| **Algorithm** | **RSA** | **AES**, **DES** |
| **Keys** | Public key encrypts, private key decrypts | Same key encrypts and decrypts |
| **Speed** | Slower | Faster, so used for bulk data |
| **Problem it solves** | Key exchange, digital signatures | Encrypting the data itself |

> [!warning] Slide wording
> The slides label these "**Asynchronous**" (RSA) and "**Synchronous**" (AES/DES). The correct terms are **asymmetric** and **symmetric**. Match RSA → public key and AES/DES → shared key whichever words the exam uses.

RSA flow: Bob publishes his public key → Alice encrypts with it → only Bob's private key can decrypt.

---

## Master Comparison Table

| Control | Mechanism | Protects against | Limitation |
|---|---|---|---|
| **DAC** | GRANT/REVOKE, access matrix, views | Unauthorized access | Can't stop authorized users from passing data along |
| **MAC** | Security levels, simple + star properties | Data leaking downward | Rigid; polyinstantiation complexity |
| **RBAC** | Privileges grouped into roles | Over-privileged individual accounts | Role explosion; needs mutual exclusion rules |
| **Label-based** | Row labels vs. user labels | Row-level overexposure | DBA must manage labels |
| **Inference control** | Thresholds, noise, query limits | Deducing individuals from aggregates | Complementary queries |
| **Flow control** | C ↛ N policy | Covert leakage | Covert channels are hard to eliminate |
| **Injection defense** | Bind variables, filtering, function security | SQL injection | Depends on developer discipline |
| **Encryption** | RSA / AES / DES | Data theft at rest or in transit | Key management |

---

# Part 2: Practice

## Threats, DBA and Sensitive Data

**1.** An attacker floods the database server so that legitimate users can't run queries. Which threat is this?
> [!check]- Answer
> **Loss of availability.**

**2.** A disgruntled employee changes product prices without authorization. Which threat?
> [!check]- Answer
> **Loss of integrity** (unauthorized modification).

**3.** Name the four types of control measures.
> [!check]- Answer
> **Access control, inference control, flow control, encryption.**

**4.** List the four actions the DBA performs for security.
> [!check]- Answer
> Account creation/deletion, privilege granting, privilege revocation, security level assignment.

**5.** A patient's lab test result. A tip that came from a confidential informant. Data a company marks "confidential." Classify each.
> [!check]- Answer
> Test result = **inherently sensitive**. Informant tip = **sensitive source**. Company label = **declared sensitive**.

**6.** The system only allows salary queries during business hours and from the HR office network. Which "factor in revealing data" is this?
> [!check]- Answer
> **Authenticity assurance.**

**7.** A system protects sensitive data while still making all nonsensitive data available. Security or precision?
> [!check]- Answer
> **Precision.**

**8.** "A person's right to control how their personal information is acquired and used." Security or privacy?
> [!check]- Answer
> **Privacy.** Security is the *technology* of protecting the system from unauthorized use.

## DAC

**9.** Write SQL that lets Bob read and insert into `Orders`, and lets him pass those rights to others.
> [!check]- Answer
> `GRANT SELECT, INSERT ON Orders TO Bob WITH GRANT OPTION;`

**10.** Bob granted SELECT on Orders to Dana. The DBA runs `REVOKE SELECT ON Orders FROM Bob CASCADE;`. Does Dana keep access? What if it said `RESTRICT`?
> [!check]- Answer
> **CASCADE:** Dana loses it too. **RESTRICT:** the revoke **fails**, because Bob has passed the privilege on.

**11.** The three relation-level privilege types, and what MODIFY covers?
> [!check]- Answer
> **SELECT, MODIFY, REFERENCE.** MODIFY = UPDATE, DELETE, INSERT.

**12.** In an access matrix, what are the rows, columns and cells?
> [!check]- Answer
> Rows = **subjects** (users). Columns = **objects** (tables/views). Cells = **privileges**.

**13.** HR wants staff to see employee names and departments but not salaries. Which DAC tool is this, and is it a horizontal or vertical restriction?
> [!check]- Answer
> A **view** that omits the salary column: a **vertical** restriction.

**14.** Carol has SELECT on `Salaries`. She runs `CREATE TABLE MyCopy AS SELECT * FROM Salaries;` and grants SELECT on MyCopy to everyone. Why can't DAC stop this, and what model can?
> [!check]- Answer
> DAC only checks access to the original object. Once Carol has read the data she owns the copy and can share it freely. **MAC** stops it: Carol's write into a lower-classified object violates the **star property** (no write down).

## MAC

**15.** A Secret user wants to read a Top Secret file. Allowed? Which rule?
> [!check]- Answer
> **No.** The **simple security property** requires class(S) ≥ class(O), and S < TS. No read up.

**16.** A Secret user wants to write into an Unclassified table. Allowed? Which rule?
> [!check]- Answer
> **No.** The **star property** requires class(S) ≤ class(O), and S > U. No write down, because it would leak secrets.

**17.** A Confidential user wants to write to a Top Secret file. Allowed?
> [!check]- Answer
> **Yes** under the star property (C ≤ TS). Writing up is allowed. They can't read it back, though.

**18.** A tuple has attribute classifications U, C and S. What is its TC?
> [!check]- Answer
> **S**, the highest classification in the tuple.

**19.** Using the base table below, what does a **Confidential** user see?

| Name | | Salary | | JobPerformance | | TC |
|---|---|---|---|---|---|---|
| Smith | U | 40000 | C | Fair | S | S |
| Brown | C | 80000 | S | Good | C | S |

> [!check]- Answer
> Smith U · 40000 C · **NULL C** · TC **C**
> Brown C · **NULL C** · Good C · TC **C**
> The S values become NULL and TC is recomputed to C.

**20.** Same table, **Unclassified** user. How many rows appear, and why?
> [!check]- Answer
> **One:** Smith U · NULL U · NULL U · TC U. Brown's **key** (Name) is classified C, so the whole Brown tuple is hidden.

**21.** A Confidential user runs `UPDATE EMPLOYEE SET JobPerformance='Excellent' WHERE Name='Smith';`, where Smith's real JobPerformance is S. What happens, and why doesn't the DBMS just reject it?
> [!check]- Answer
> **Polyinstantiation.** A new Smith tuple is created with JobPerformance 'Excellent' at level **C** (TC = C). The original S tuple is left as it is. Overwriting it would be a write down. Rejecting the update would tell the C user that a hidden S value exists, which is an inference leak.

## RBAC and Label-Based

**22.** A company forbids the same employee from being both Purchaser and Payment Approver. Which RBAC consideration is this?
> [!check]- Answer
> **Mutual exclusion of roles.**

**23.** Every MANAGER automatically has all CSR privileges. Which consideration? Write the SQL.
> [!check]- Answer
> **Role hierarchy.** `GRANT CSR TO MANAGER;`

**24.** Why is RBAC easier to administer than granting privileges to each user?
> [!check]- Answer
> When someone changes jobs, you change their **role assignment** instead of revoking and re-granting dozens of individual privileges. Roles match the org structure.

**25.** A user with label 4 queries a table whose rows are labeled 1, 3, 4, 6. Which rows can they see? What is this built on?
> [!check]- Answer
> Rows **1, 3, 4** (label ≤ the user's). Label-based security is **built on top of DAC**.

## SQL Injection

**26.** The application builds: `"SELECT * FROM login WHERE username='" + u + "' AND password='" + p + "'"`. What password logs in as `garyw` without knowing the password? Write the resulting query.
> [!check]- Answer
> Password: `x' or '1'='1`
> Query: `SELECT * FROM login WHERE username='garyw' AND password='x' or '1'='1'`. `'1'='1'` is always true, so the WHERE clause matches.

**27.** Which defense is the most reliable, and why is input filtering not enough by itself?
> [!check]- Answer
> **Bind variables** (parameterized queries / stored procedures). Input is always treated as data, never as SQL. Filtering is **impractical**, because you can't anticipate every exploit and escape sequence.

**28.** An attacker's injected SQL calls `UTL_HTTP.REQUEST` to make the DB server contact an outside machine. What type of injection is this, and which protection addresses it?
> [!check]- Answer
> **Function call injection.** Addressed by **function security**: revoke the logged-in user's access to dangerous functions and stored procedures.

**29.** Name four risks of SQL injection.
> [!check]- Answer
> Any four of: database fingerprinting, denial of service, bypassing authentication, identifying injectable parameters, executing remote commands, privilege escalation.

**30.** Five database attack vectors from the slides?
> [!check]- Answer
> SQL injection, unauthorized privilege escalation, privilege abuse, denial of service, weak authentication.

## Inference, Flow Control, Encryption

**31.** A statistical DB allows only aggregates. You know Bob is the only 22-year-old Physics major. How do you get his grade?
> [!check]- Answer
> `SELECT AVG(grade) FROM person WHERE age=22 AND major='Physics';` The group has one member, so the average is Bob's grade. (`COUNT(*)` first confirms it's 1.)

**32.** The DB now refuses any query that covers fewer than 5 people. How can you still get Bob's grade, and which defense stops that?
> [!check]- Answer
> **Complementary queries:** SUM over all Physics majors minus SUM over Physics majors who aren't Bob. Both groups are large, and the difference is Bob's grade. Stopped by **limiting repeated/overlapping conditions** (or by adding noise).

**33.** List the four inference control solutions.
> [!check]- Answer
> Threshold on result-set size, add noise, limit conditions so they can't be repeated, only allow queries over known set sizes.

**34.** In the simple flow policy, which flow is forbidden?
> [!check]- Answer
> **C → N** (confidential to nonconfidential). N→N, N→C and C→C are allowed.

**35.** A low-clearance process infers secret data by measuring how long a high-clearance process's queries take. What is this?
> [!check]- Answer
> A **covert channel** (here, a timing channel).

**36.** Match each to symmetric or asymmetric: RSA, AES, DES. Which is faster for bulk data?
> [!check]- Answer
> **RSA = asymmetric** (public/private key). **AES, DES = symmetric** (shared key). Symmetric is faster for bulk data.

**37.** Alice sends Bob a message with RSA. Whose key does she encrypt with, and who can decrypt?
> [!check]- Answer
> She encrypts with **Bob's public key**. Only **Bob's private key** can decrypt it.

---

## Exam Traps

- [ ] **Read rule ≥, write rule ≤.** Don't swap them. "No read up, no write down."
- [ ] In MAC filtering, a **hidden key** hides the **whole row**. A hidden non-key attribute just becomes **NULL**.
- [ ] **TC is recomputed** for the filtered view. It is not the original TC.
- [ ] Polyinstantiation = **same key, different classification levels**. It happens because rejecting or overwriting would leak information.
- [ ] MAC is usually **in addition to** DAC, not a replacement.
- [ ] Label-based security is **built on DAC**, not MAC.
- [ ] Filtering input is **not** a complete defense against injection. Bind variables are.
- [ ] A size threshold alone does **not** stop inference (complementary queries).
- [ ] The only forbidden flow is **C → N**.
- [ ] Slides say "Direct" (= Discretionary) and "Asynchronous/Synchronous" (= asymmetric/symmetric). RSA is the public-key one.
- [ ] `CASCADE` revokes down the chain. `RESTRICT` **fails** if the privilege was passed on.

#cs470 #study-guide
