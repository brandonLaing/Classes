---
tags: [CS431, operating-systems, security, protection, CIA-triad, authentication, access-control, ACL, capability-list, DAC, MAC, RBAC, buffer-overflow, malware]
topic: Security and Protection
type: lecture
course: CS431
---

# Security and Protection

## What is Computer Security & Protection?

**Computer security** (NIST definition) is the practice of defending systems and data from unauthorized **access**, **use**, **disclosure**, **disruption**, **modification**, or **destruction**.

**Protection** is the mechanism that **enforces** security policy — access control, updates, firewalls. Security defines the rules; protection implements them.

The OS is involved because any program running on the machine has access to its resources. Without security, any user could modify system files, one app could read another's passwords, or a program could crash the system on purpose.

> [!note]
> 

---

## The CIA Triad — Security's Core Goals

Every threat attacks one of these three goals; every defence protects one of them.

| Goal | What it means | Example mechanisms |
|------|-------------|-------------------|
| **Confidentiality** | Keep data secret | Encrypted files, access control |
| **Integrity** | Ensure data has not been altered | Checksums, version control, signatures |
| **Availability** | Ensure resources are accessible when needed | Prevent DoS, redundancy |

> [!note]
> 

> [!question]
> 

---

## Common Threat Categories

| Category | Examples |
|----------|---------|
| **Insider** | Logic bombs, backdoors, information leaking |
| **Malware** | Trojans, viruses, worms |
| **Deception** | Login spoofing, phishing |
| **Exploits** | Buffer overflows |

Threats can be accidental or malicious — defence must cover both. **A firewall alone stops none of the specific threats listed above**, because each exploits something the firewall has already allowed in.

> [!note]
> 

---

## Insider Threats

### Logic Bomb

Malicious code embedded in legitimate software that **activates on a specific trigger event** (date, login, file deletion).

- Example: A disgruntled employee embeds code that deletes data the moment their account is terminated.
- Dangerous because: hard to detect before activation; the code sits dormant.

### Backdoor (Trapdoor)

A **hidden method to bypass authentication** — a secret account or hardcoded login the attacker can use at will.

- Example: Slack-GitHub backdoor; a developer embeds a special username that always authenticates.
- Dangerous because: bypasses all normal authentication; may remain for years undetected.

### Information Leaking

Sensitive data accidentally or maliciously shared with unauthorised parties.

- Example: API keys committed to a public GitHub repository.

> [!note]
> 

> [!question]
> 

---

## Malware: Trojans, Viruses, and Worms

### Trojan Horse

A program **disguised as something legitimate** that hides malicious behaviour. The user installs it willingly.

- Appears useful; hides a keylogger, backdoor, or data exfiltration routine.

### Virus

**Infects host files** and **replicates** itself. Spreads when the infected host is executed.

- Requires a host file to exist and propagate.
- Detection: antivirus uses signatures and heuristics.

### Worm

**Self-replicating malware that spreads over networks** without needing a host file. Can carry exploits as its payload.

- The Morris Worm (1988) — first major internet worm; exploited sendmail and finger vulnerabilities.
- A worm may use exploits to propagate, but it is still classified as malware.

> [!note]
> 

> [!question]
> 

---

## Deception: Spoofing and Phishing

### Login Spoofing

A **fake login screen** that mimics a legitimate one (OS, website, or app). Captures credentials from unsuspecting users.

### Phishing

**Deceptive emails or messages** trick users into revealing credentials or clicking links to fake websites that look identical to the real ones.

**Prevention:** Visual indicators (HTTPS lock icon), system-level authentication handling, browser phishing protection. The key insight: the OS can make the genuine login screen visually unforgeable so spoofing is obvious.

> [!note]
> 

---

## Exploits: Buffer Overflow

Writing **past the end of a buffer in memory** can overwrite adjacent memory — including return addresses — allowing an attacker to **inject and execute arbitrary code**.

```
Stack:
  [  buffer (N bytes)  ][ return addr ][ ... ]
  attacker writes N+k bytes:
  [ ...shellcode... ][ hijacked return addr ]
```

**Why a firewall cannot stop a buffer overflow:** the exploit arrives inside traffic the firewall has already decided to allow (e.g., a web request). The overflow happens inside the process.

**Prevention (inside the process):**
- Bounds checking — language or library-level
- Non-executable stack (NX / DEP) — hardware marks stack pages no-execute
- Stack canaries — random value before return address; check on function return
- ASLR (Address Space Layout Randomisation) — randomises load addresses so injected code cannot predict where to jump

> [!note]
> 

> [!question]
> 

---

## Containing Threats: Mobile Code and Sandboxes

**Mobile code** is executable code (JavaScript, applets) transferred across a network and executed locally. It is a threat because the user did not explicitly install it.

**Sandbox:** a **memory-constrained, isolated environment** where mobile code can run without harming the broader system. The code sees a restricted view of resources.

- Historical use: Java applets sandboxed in the browser
- Modern use: JVM and .NET server-side; browser JavaScript engines; container isolation

> [!note]
> 

---

## User Authentication

**Authentication** is verifying identity before granting access. There are three classic categories:

| Category | Factor | Examples |
|----------|--------|---------|
| **Something you know** | Knowledge | Password, PIN |
| **Something you have** | Possession | Hardware token, smartphone (TOTP app) |
| **Something you are** | Biometric | Fingerprint, face, iris, voice |

Emerging categories: **geolocation** ("somewhere you are") and **behavioral biometrics** ("something you do" — keystroke dynamics, gait).

Most systems combine two or more categories — **Multi-Factor Authentication (MFA)**.

> [!note]
> 

> [!question]
> 

---

## Password Authentication Techniques

### One-Way Hash Functions

Passwords are stored as hashes, not plaintext. Hash functions are **not reversible** — given `H(pw)`, you cannot recover `pw` directly.

### Salted Hashes

A **random value (salt)** is appended to the password before hashing:  `H(salt || pw)`. The salt is stored alongside the hash.

**Why salting matters:** without salt, identical passwords produce identical hashes — an attacker can precompute a rainbow table (all `H(pw)` for a dictionary). Salting makes every hash unique, defeating precomputed tables.

### One-Time Passwords

Each code can be **used only once**, so a stolen code is useless. Example: TOTP codes sent via SMS or an authenticator app.

### Challenge-Response

```
1. System sends a unique random challenge r to the user
2. User computes H(r, pw) and sends it back
3. System independently computes H(r, pw) and compares

Attacker captures: r (useless — changes each session)
                   H(r, pw) (useless — r changes, so H changes)
```

The password itself never travels over the network. Intercepting the session gives nothing reusable.

> [!note]
> 

> [!question]
> 

---

## Biometric Authentication

| Method | Accuracy | Cost | Convenience |
|--------|---------|------|------------|
| Fingerprint analysis | High | Medium | Medium |
| Face recognition | Medium | Medium | High |
| Hand geometry | Medium | Low | High |
| Retina scan | High | High | Low |
| Iris scan | High | High | Medium |
| Signature recognition | Low | Medium | High |
| Voice analysis | Low | Medium | High |

**Advantages:** hard to steal or forget. **Risks:** false positives; biometric data leaks are permanent (you cannot change your fingerprint). Increasingly used as a second factor in 2FA or mobile systems.

> [!note]
> 

---

## Access Control

**Access control** decides who can access what and how.

| Term | Definition |
|------|-----------|
| **Subject** | User or process requesting access |
| **Object** | Resource being accessed (file, device, memory, printer) |
| **Access Right** | Operation a subject can perform on an object (read, write, execute, own) |
| **Protection Domain** | A set of (Object, Access Right) pairs belonging to one subject |

---

## The Access Matrix

The **access matrix** is the conceptual model for protection domains.

- **Rows** = protection domains D₁ … Dₙ (one per user or process)
- **Columns** = objects O₁ … Oₘ (files, devices, …)
- **Cell [i][j]** = set of rights domain Dᵢ has on object Oⱼ

```
             O₁       O₂       Oj       Om
   D₁      rw                 rwxo
   D₂      rwxo                          rw
   D₃      x        r
   Di                rwxo
   Dn      rwx      rwx       rwx       rwxo
```

**Special rights:**
- **o (owner):** only the owner may destroy the object
- **xc (copy flag):** holder can propagate the x-right to another domain

**Operations:** `Add(Subject, Object, Right)`, `Grant(Subject, Object, Right)`, add/delete users and objects.

**Challenges:** the matrix can grow very large and sparse (most cells empty) — needs an efficient implementation.

> [!note]
> 

> [!question]
> 

---

## Implementing the Access Matrix

The access matrix is never stored as a literal 2D array. Two practical representations:

### Access Control List (ACL) — per Object

Store **each column** with its object: a list of `(Domain, Rights)` pairs.

```
File1 ACL: [(Admin, rwx), (Student, r), (Guest, r)]
Printer ACL: [(Admin, rw)]
```

- **Revocation is easy:** edit the object's own ACL
- **Delegation is limited:** hard to propagate rights across domains
- **Audit per object:** easy to answer "who can access File1?"

### Capability List (CL) — per Domain/Subject

Store **each row** with its subject: a list of `(Object, Rights)` pairs.

```
D₃ capabilities: [(O₁, x), (O₂, r)]
Dn capabilities: [(O₁, rwx), (O₂, rwx), (Oj, rwx), (Om, rwxo)]
```

- **Delegation is easy:** pass or clone the capability token
- **Revocation is hard:** to revoke access to an object, you must find and remove the capability from **every** domain's list
- **Audit per user:** easy to answer "what can D₃ access?"

| Feature | ACL | Capability List |
|---------|-----|----------------|
| Ownership | Object-centric | Subject-centric |
| Revocation ease | Easy (edit object's list) | Hard (must scan all lists) |
| Delegation | Limited | Easy (pass/clone token) |
| Audit view | Per object | Per user |

Most real systems use **hybrid models** — Unix uses ACLs (the nine permission bits are a compressed ACL), while Kerberos tickets are a form of capability.

> [!note]
> 

> [!question]
> 

---

## Unix Permissions — ACL in Nine Bits

Unix compresses the ACL into **9 bits**: `owner × rwx | group × rwx | other × rwx`.

```
-rwxr-xr--   = 111 101 100 = 754
-rw-r--r--   = 110 100 100 = 644
-rwxr-xr-x   = 111 101 101 = 755
```

| Octal | Symbolic | Meaning |
|-------|---------|---------|
| 7 | rwx | read + write + execute |
| 6 | rw- | read + write |
| 5 | r-x | read + execute |
| 4 | r-- | read only |
| 0 | --- | no access |

Useful commands: `ls -l` (show permissions), `chmod 644 file`, `umask` (default permission mask), `getfacl` (full POSIX ACL), `id -Z` (SELinux label).

> [!note]
> 

---

## Who Sets the Policy? DAC, MAC, RBAC

The access matrix says **what** rights exist. It does not say **who is allowed to change them**. Three models answer that question:

### DAC — Discretionary Access Control

**The object's owner decides who may use it.**

- Every object has an owner. The owner grants and revokes rights freely and can pass ownership on.
- Implementation: `chmod`, `chown`, Windows Security tab — all DAC.
- **Good at:** protecting users from each other; flexible; matches how people think about their own files → every general-purpose OS ships it.
- **Fatal weakness:** a program you run inherits your full rights. Nothing in DAC distinguishes "you want to share this file" from "a Trojan you launched wants to share this file" — the OS sees the same UID and allows it.
- Found in: Linux/macOS file permissions, NTFS

### MAC — Mandatory Access Control

**A central authority assigns labels; users cannot override them.**

- Security labels (e.g., Confidential, Secret, Top Secret) are assigned to subjects and objects by administration.
- A subject can access an object only if its label dominates the object's label.
- Users cannot grant their own rights to others.
- Found in: SELinux, military/government systems, iOS app sandboxing

### RBAC — Role-Based Access Control

**Rights attach to roles; users are assigned roles; nobody is granted anything directly.**

```
users  ---(assigned)-->  roles  ---(granted)-->  permissions

adu    --> instructor  --> read+write gradebook, read roster
sam    --> student     --> read own record
lee    --> instructor
       --> chair       --> approve overrides
```

**Why it scales:** 5,000 people × 2,000 objects = 10 million matrix cells. With 50 roles: 5,000 user-role assignments + a few thousand role-permission grants. A job change is **one edit**, not 2,000 ACL changes.

**Key RBAC principles:**

| Principle | What it means |
|-----------|--------------|
| **Least privilege** | A role carries only what the job requires. An admin does routine work under an ordinary role and switches up deliberately. |
| **Separation of duty (static)** | A user may never hold both the "raise payment" and "approve payment" roles at the same time. |
| **Separation of duty (dynamic)** | A user may hold both roles but may never **activate** both in the same session. |

**Weakness:** says nothing about data flow — a role that can read a file can still leak what it reads. MAC is needed to prevent that.

Found in: AWS IAM, Kubernetes RBAC, enterprise Active Directory, university enrollment systems.

> [!note]
> 

> [!question]
> 

---

## DAC vs. RBAC Quick Comparison

| | DAC | RBAC |
|--|-----|------|
| Who sets policy | Object's owner | Central authority defines roles; admins assign them |
| Rule looks like | (subject, object, right) | (role, permission) + (user, role) |
| Protects against | Other users | Permission sprawl as people change jobs |
| Fatal weakness | Trojan inherits your rights | Says nothing about data flow |
| Where you meet it | chmod, NTFS | AWS IAM, Kubernetes, enterprise directories |

> [!note]
> 

---

## Language-Based Protection

An alternative to OS-enforced protection: use **programming language features** to enforce access control at compile time or runtime.

| Mechanism | What it enforces |
|-----------|----------------|
| **Encapsulation** | Hides internal data (private/public access modifiers) |
| **Type safety** | Ensures variables are used as intended — prevents reinterpreting memory |
| **Memory safety** | Ensures all memory accesses are in bounds — prevents buffer overflows |

The **JVM** is the canonical example:
- Each class, field, and method is assigned a protection domain
- Access modifiers (private, protected, public) are enforced at runtime
- Historically used for applet sandboxing; now used for server-side isolation in managed runtimes (JVM, .NET)

Often used when hardware-level enforcement is not feasible (e.g., inside a virtual machine).

> [!note]
> 

---

## Summary

- **Security defines goals; protection enforces them.** The CIA triad (Confidentiality, Integrity, Availability) is the frame — every attack violates one, every defence protects one.
- **Threats come from inside and outside.** Logic bombs and backdoors (insider), Trojans/viruses/worms (malware), spoofing/phishing (deception), buffer overflows (exploits). A firewall alone stops none of these.
- **Authentication is what you know, have, or are.** Combining categories is MFA. Salting defeats precomputed tables; challenge-response makes captured values worthless.
- **The access matrix is the model; ACLs and capability lists are the implementations.** ACLs are per-object (revocation easy, delegation hard). Capability lists are per-subject (delegation easy, revocation hard). Unix permissions are an ACL in 9 bits.
- **DAC and RBAC answer who sets the policy.** DAC = the owner; RBAC = a central authority via roles. Real systems layer all three (DAC + MAC + RBAC) to handle different threat models simultaneously.

---

## Related Topics

| Topic | Link |
|-------|------|
| File System | [[File System]] |
| Memory Management | [[Memory Management]] |
| Processes & Threads | [[Processes, Threads & Resources]] |
