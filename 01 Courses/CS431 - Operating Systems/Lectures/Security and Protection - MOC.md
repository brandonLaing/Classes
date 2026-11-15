---
tags: [CS431, operating-systems, security, protection, CIA-triad, authentication, ACL, capability-list, DAC, MAC, RBAC, buffer-overflow, MOC]
topic: Security and Protection
type: moc
course: CS431
---

# Security and Protection — Map of Contents

## Core Concepts
- [[Security and Protection#What is Computer Security and Protection?|Security vs. Protection]]
- [[Security and Protection#The CIA Triad|CIA Triad]]
- [[Security and Protection#Common Threat Categories|4 Threat Categories]]
- [[Security and Protection#Insider Threats|Insider Threats — Logic Bomb, Backdoor, Leaking]]
- [[Security and Protection#Malware Trojans Viruses and Worms|Malware — Trojan, Virus, Worm]]
- [[Security and Protection#Deception Spoofing and Phishing|Deception — Spoofing & Phishing]]
- [[Security and Protection#Exploits Buffer Overflow|Exploits — Buffer Overflow]]
- [[Security and Protection#User Authentication|User Authentication — 3 Factors]]
- [[Security and Protection#Password Authentication Techniques|Passwords — Hash, Salt, OTP, Challenge-Response]]
- [[Security and Protection#Biometric Authentication|Biometrics Table]]
- [[Security and Protection#The Access Matrix|Access Matrix]]
- [[Security and Protection#Implementing the Access Matrix|ACL vs. Capability List]]
- [[Security and Protection#Unix Permissions|Unix Permissions (octal / symbolic)]]
- [[Security and Protection#Who Sets the Policy DAC MAC RBAC|DAC / MAC / RBAC]]
- [[Security and Protection#Language-Based Protection|Language-Based Protection]]

---

## CIA Triad

| Goal | Meaning | Example |
|------|---------|---------|
| **Confidentiality** | Keep data secret | Encryption, access control |
| **Integrity** | Data not altered | Checksums, version control |
| **Availability** | Resources accessible | Prevent DoS, redundancy |

---

## Threat × CIA × Defence

| Threat | CIA violated | Defence |
|--------|------------|---------|
| Logic bomb | Integrity / Availability | Code audits, separation of duty |
| Backdoor | Confidentiality | Code review, MFA |
| Trojan | All three | Sandboxing, least privilege |
| Virus / Worm | Integrity / Availability | AV signatures, patching |
| Phishing | Confidentiality | Visual indicators, system-level auth |
| Buffer overflow | All three (code exec) | NX/DEP, ASLR, stack canaries, bounds checking |

---

## Authentication Factors

| Factor | Category | Examples |
|--------|---------|---------|
| Something you **know** | Knowledge | Password, PIN |
| Something you **have** | Possession | Token, smartphone (TOTP) |
| Something you **are** | Biometric | Fingerprint, face, iris |

MFA = combining two or more factors.

---

## Password Techniques

| Technique | Protects against |
|-----------|----------------|
| One-way hash | Plaintext storage |
| Salted hash | Rainbow/precomputed tables |
| One-time password | Replay after theft |
| Challenge-response | Network eavesdropping |

**Challenge-response:** system sends random `r`; user computes `H(r, pw)`; attacker capturing `r` or `H(r, pw)` gets nothing reusable.

---

## Biometrics Comparison

| Method | Accuracy | Cost | Convenience |
|--------|---------|------|------------|
| Fingerprint | High | Medium | Medium |
| Face recognition | Medium | Medium | High |
| Hand geometry | Medium | Low | High |
| Retina scan | High | High | Low |
| Iris scan | High | High | Medium |
| Signature | Low | Medium | High |
| Voice | Low | Medium | High |

---

## Access Matrix

```
             O₁      O₂      Oj       Om
   D₁       rw              rwxo
   D₂       rwxo                      rw
   D₃       x       r
   Di               rwxo
   Dn       rwx     rwx     rwx      rwxo
```

- Row = protection domain (subject)
- Column = object (file, device, …)
- Cell = access rights at that intersection
- Special: **o** = owner (can destroy); **xc** = can copy right to another domain

---

## ACL vs. Capability List

| Feature | ACL (per object) | Capability List (per subject) |
|---------|-----------------|------------------------------|
| Stores | Column of matrix | Row of matrix |
| Format | (Domain, Rights) | (Object, Rights) |
| Revocation | Easy (edit one ACL) | Hard (scan all lists) |
| Delegation | Limited | Easy (pass token) |
| Audit | Per object | Per user |

Most real systems use **hybrid models**. Unix permissions = ACL compressed to 9 bits.

---

## Unix Permissions (9-bit ACL)

```
-rwxr-xr--  = 111 101 100 = 754
-rw-r--r--  = 110 100 100 = 644
-rwxr-xr-x  = 111 101 101 = 755
```

| Bits | Octal | Who |
|------|-------|-----|
| [8..6] | hundreds digit | owner |
| [5..3] | tens digit | group |
| [2..0] | units digit | other |

r=4, w=2, x=1 → sum for each group.

---

## DAC / MAC / RBAC

| | DAC | MAC | RBAC |
|--|-----|-----|------|
| Who sets policy | Object's **owner** | **Central authority** (labels) | **Central authority** (roles) |
| User can override? | Yes | No | No |
| Rule form | (subject, object, right) | (label comparison) | (role, permission) + (user, role) |
| Weakness | Trojan inherits your rights | Inflexible | Doesn't control data flow |
| Where used | chmod, NTFS | SELinux, iOS, military | AWS IAM, Kubernetes, enterprise |

**RBAC scales:** 50 roles instead of 5000×2000 matrix. Job change = 1 edit, not 2000 ACL changes.

**RBAC principles:** Least privilege (role carries only what job requires) · Separation of duty (static: never hold conflicting roles; dynamic: never activate both in one session).

---

## Related Topics

| Topic | Link |
|-------|------|
| File System | [[File System]] |
| Memory Management | [[Memory Management]] |
| Processes & Threads | [[Processes, Threads & Resources]] |
