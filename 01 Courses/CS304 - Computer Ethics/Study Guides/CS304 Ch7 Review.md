---
course: CS304
chapter: 7
topic: Computer and Network Security
tags: [CS304, ethics, security, malware, hacking, exam-prep, review]
---

# CS304 Ch7 Review: Computer and Network Security

A read-through review of Quinn Chapter 7. No questions here, just the material explained. For practice, use [[CS304 Ch7 Prep]], which answers every question on the instructor's review sheet.

> [!summary] If you only have 10 minutes
> Read **The Big Picture**, the **virus / worm / Trojan table**, **DoS vs. DDoS**, the **CFAA**, and the **case table** (Firesheep, Morris, Stuxnet, Mirai, FBI–Apple). Nearly every review question uses one of those.

---

## The Big Picture

1. **Hacking** changed meaning: from clever, curious programming to breaking into systems.
2. Attackers get in through **people** (social engineering, phishing) and **weak authentication** (brute force, dictionary attacks). **MFA** blocks most of this.
3. **Malware** spreads in different ways: viruses need a host and a user, worms spread themselves, Trojans trick you.
4. Attacks scale through **botnets**, which power **DDoS** attacks (Mirai).
5. **Cyber crime, hacktivism and cyber warfare** (Anonymous, Stuxnet) raise the stakes from nuisance to national security.
6. **Law** (CFAA, ECPA) and **ethics** (disclosure, Firesheep, backdoors) try to keep up.
7. Responsibility is **shared** among users, companies and governments.

```
Hacking (methods: social engineering, passwords)  →  defenses (MFA)
        ↓
Malware (virus, worm, Trojan, ransomware…)  →  botnets  →  DoS/DDoS
        ↓
Online attacks (phishing, XSS, SQLi, drive-by)  →  cyber crime / hacktivism / cyber war
        ↓
Law (CFAA, ECPA)  +  ethical cases (Firesheep, Morris, Stuxnet, Mirai, FBI–Apple)
```

---

## 1. Hacking

### Then and now

- **Original meaning (1950s–60s, MIT):** a **hacker** was a skilled, curious programmer who explored systems and found clever solutions. The **"hacker ethic"** (Steven Levy): access to computers should be unlimited, information should be free, mistrust authority, judge people by their hacking, computers can make art and improve life.
- **Modern meaning:** someone who gains **unauthorized access** to computers or networks. Some distinguish **white hat** (authorized, defensive), **black hat** (criminal) and **gray hat** (unauthorized but not malicious).

### How attackers gain access

| Method | How it works |
|---|---|
| **Social engineering** | Manipulating people into revealing passwords or granting access ("Hi, this is IT, I need your password") |
| **Dumpster diving** | Searching trash for passwords, account numbers, internal documents |
| **Phishing** | Mass emails pretending to be a trusted source to steal credentials |
| **Spear-phishing** | Phishing aimed at a specific person, using personal details to look legitimate |
| **Password guessing** | Trying obvious passwords (123456, "password", pet names) |
| **Brute-force search** | Trying every possible combination; works against short passwords |
| **Dictionary attack** | Trying words from dictionaries and leaked-password lists; works against common passwords |
| **Eavesdropping / sidejacking** | Capturing traffic on unencrypted networks, such as session cookies (Firesheep) |
| **Exploiting vulnerabilities** | Unpatched software, default passwords, misconfiguration |

### Multifactor authentication (MFA)

Requires **two or more different kinds** of evidence:
- Something you **know** (password, PIN)
- Something you **have** (phone, security key, authenticator app)
- Something you **are** (fingerprint, face)

**Why it's effective:** most account takeovers rely on **stolen or guessed passwords** (phishing, data-breach reuse, brute force). With MFA, a stolen password alone isn't enough; the attacker also needs your physical device or body. Microsoft has reported MFA blocks **over 99.9%** of automated account-compromise attacks.

**Limits:** SMS codes can be intercepted (SIM swapping); "MFA fatigue" attacks spam push requests until someone approves; real-time phishing proxies can steal codes. **Hardware security keys** and passkeys resist phishing best.

---

## 2. Malware

| Type | How it spreads / works | Needs user action? | Example |
|---|---|---|---|
| **Virus** | Attaches to a **host** program or file; runs when the host runs, then copies itself into other files | **Yes** (running the infected program) | Macro viruses in Office files |
| **Worm** | **Standalone** program that **spreads itself** across networks by exploiting vulnerabilities | **No** | Morris worm (1988), WannaCry (2017), Stuxnet |
| **Trojan horse** | Pretends to be useful software but contains a hidden malicious payload; doesn't self-replicate | **Yes** (you install it) | Fake game or "free antivirus" |
| **Backdoor Trojan** | Trojan that opens a hidden way in for remote control | Yes | Remote access Trojans (RATs) |
| **Rootkit** | Hides deep in the OS to conceal itself and other malware, often with admin control | Usually installed by other malware | Sony BMG rootkit (2005) |
| **Spyware** | Secretly collects information (keystrokes, browsing) | Often bundled | Keyloggers |
| **Adware** | Displays unwanted ads, often tracks you | Often bundled | Browser toolbars |
| **Ransomware** | Encrypts files and demands payment for the key | Usually via phishing or worm | WannaCry, Colonial Pipeline (2021) |
| **Bot** | Infected computer controlled remotely | — | — |
| **Botnet** | Network of bots controlled by a **bot herder** through command-and-control servers; used for spam, DDoS, fraud | — | Mirai |

> [!tip] One-line distinction
> **Virus** = needs a host and a user. **Worm** = spreads itself. **Trojan** = tricks you into installing it.

### Online attacks

| Attack | What it does |
|---|---|
| **Cross-site scripting (XSS)** | Injects malicious script into a trusted website so it runs in other visitors' browsers (stealing cookies, sessions) |
| **SQL injection** | Inserts SQL commands into input fields so the database runs them (e.g., `' OR 1=1 --` to bypass login or dump tables) |
| **Drive-by download** | Malware installs just from visiting a compromised or malicious page, exploiting browser or plug-in flaws |
| **Phishing / spear-phishing** | See above |

### Denial-of-service

| | **DoS** | **DDoS** |
|---|---|---|
| Source | **One** attacking machine or connection | **Many** machines at once, usually a **botnet** |
| Method | Flood the target or exploit a flaw so it can't serve legitimate users | Same goal, overwhelming volume from thousands of sources |
| Defense | Block the one source address | Hard: traffic comes from everywhere and looks like normal users; needs filtering services, rate limiting, CDN absorption |
| Example | A single host flooding a server | Mirai on Dyn (2016); Estonia (2007) |

---

## 3. Cyber Crime, Hacktivism and Cyber Warfare

- **Cyber crime:** crimes for money: identity theft, fraud, ransomware, selling stolen data.
- **Cyber attack:** an attempt to damage, disrupt or gain unauthorized access, by any actor.
- **Hacktivism:** politically motivated hacking. **Anonymous** is a loose collective known for DDoS attacks and leaks against targets like the Church of Scientology (2008), and companies that cut off WikiLeaks (Operation Payback, 2010).
- **Cyber warfare:** nation-states attacking each other's infrastructure or military: **Estonia** (2007 DDoS amid a dispute with Russia), **Georgia** (2008), **Stuxnet** (2010), attacks on Ukraine's power grid (2015–2016).

### SCADA systems

**Supervisory Control and Data Acquisition** systems run physical infrastructure: power grids, water treatment, pipelines, factories. Often old, designed before the internet, hard to patch and assumed to be isolated, so they're attractive targets.

### Stuxnet

- A sophisticated **worm** discovered in **2010**, widely attributed to the **U.S. and Israel** (reported code name "Olympic Games").
- Targeted Siemens industrial controllers at Iran's **Natanz** uranium enrichment plant; spread via USB drives across the air gap.
- Changed **centrifuge speeds** to damage them while showing operators **normal readings**. Reportedly destroyed around 1,000 centrifuges.
- **Escaped** onto computers worldwide; its techniques were studied and reused by others.
- First widely known cyber weapon to cause **physical destruction**.

---

## 4. Law

### Computer Fraud and Abuse Act (CFAA, 1986)

The main U.S. federal anti-hacking law. Criminalizes:
- **Accessing a computer without authorization**, or **exceeding authorized access**, to obtain information (especially government, financial or "protected" computers, which now means almost any internet-connected computer).
- **Transmitting code** (viruses, worms) that intentionally **causes damage**.
- Accessing a computer to **commit fraud**.
- **Trafficking in passwords**.
- **Extortion** by threatening to damage a computer.
- Accessing classified information.

**Criticism:** vague terms let prosecutors stretch it (the 2013 prosecution of Aaron Swartz for mass-downloading academic articles). ***Van Buren v. U.S.* (2021)** narrowed "exceeds authorized access": misusing data you're allowed to access isn't a CFAA crime; entering areas you're not allowed to is.

**First conviction:** Robert Tappan Morris (1990).

### Electronic Communications Privacy Act (ECPA, 1986)

Prohibits intercepting communications (wiretapping) and unauthorized access to stored communications (the Stored Communications Act); extends wiretap protections to electronic communications. Relevant to sidejacking: capturing others' traffic can be illegal interception.

---

## 5. Key Cases

### Firesheep and sidejacking (2010)

- **Sidejacking:** stealing a user's **session cookie** on an unencrypted network (e.g., coffee-shop Wi-Fi) to take over their logged-in session without the password.
- **Firesheep** was a Firefox extension released by **Eric Butler** in October 2010 that made sidejacking point-and-click for Facebook, Twitter and other sites that encrypted only the login page. Downloaded hundreds of thousands of times within days.
- **Butler's goal:** expose the problem so websites would adopt **HTTPS everywhere**. It worked: Facebook, Twitter and others moved to full HTTPS soon after.

| For releasing it | Against releasing it |
|---|---|
| The vulnerability was **already known and exploited** by skilled attackers; Firesheep only made it visible | It gave **anyone** a tool to break into accounts, enabling real harm |
| Websites had **ignored** private warnings for years | People had their accounts accessed before sites fixed it |
| Public pressure **forced fixes** that protected millions (utilitarian) | **Kantian:** users were treated as means to pressure companies |
| Educated users about open Wi-Fi risk | **Social contract / rule:** "release attack tools to make a point" is a dangerous rule |

### The Morris worm (1988)

- **Robert Tappan Morris**, a Cornell graduate student, released a worm on **November 2, 1988**, reportedly to measure the size of the internet.
- It exploited flaws in **sendmail**, **finger**, and weak passwords. A **bug** in its replication logic made it reinfect machines repeatedly, crashing them.
- Infected about **6,000** computers (roughly 10% of the internet then).
- First person convicted under the **CFAA** (1990): 3 years' probation, 400 hours community service, a $10,050 fine. Later became an MIT professor and co-founded Y Combinator.
- **Kantian view:** wrong. He used thousands of system owners as means to his experiment without consent; the maxim "release self-replicating code onto others' computers to learn something" can't be universalized. Good intentions don't excuse it, since Kant judges the will and the maxim, and he willed unauthorized use of others' machines.
- **Virtue ethics view:** curiosity and technical brilliance aren't vices, but releasing it showed **recklessness** and **lack of prudence** and **respect** for others. Afterward he cooperated, which shows some responsibility. A virtuous professional would have tested in a closed environment or sought permission.

### University of Calgary virus course (2003)

- Professor **John Aycock** taught students to **write viruses and malware** in a **closed, isolated lab** with no internet access; code couldn't leave the lab.
- Antivirus companies objected that it would produce more virus writers.
- **For:** you can't defend against what you don't understand (like studying diseases in medicine); controlled environment; trains defenders; the techniques are already public.
- **Against:** may legitimize virus writing; knowledge can be misused; graduates could release malware.
- **Ethical analysis:** teaching is **dual use**. With strict containment, screening and an ethics component, it's generally defensible (utilitarian: better defenders outweigh small risk; virtue: educating for good ends). Today, security programs routinely teach offensive techniques.

### Mirai botnet attack on Dyn (2016)

- **Mirai** scanned the internet for **IoT devices** (cameras, DVRs, routers) still using **factory-default usernames and passwords**, logged in via Telnet using a list of about 60 common credential pairs, and enslaved them.
- Grew to hundreds of thousands of devices.
- **October 21, 2016:** massive DDoS on **Dyn**, a major **DNS** provider, made Twitter, Netflix, Reddit, GitHub and many others unreachable for much of the U.S. East Coast.
- Created by three young Americans originally to attack Minecraft servers; they pleaded guilty in 2017. The **source code was published**, so copycats followed.
- **Password lesson:** devices shipped with **identical default passwords** that users never changed, and many had no way to change them or receive updates.
- **Fixes:** **unique default passwords per device** (now required by California law since 2020 and the UK since 2024); force a password change on setup; disable unneeded services like Telnet; automatic **security updates**; **secure-by-design** standards and labeling (the U.S. Cyber Trust Mark); ISPs filtering attack traffic.

### FBI vs. Apple (2016)

- After the **San Bernardino** shooting (December 2015), the FBI recovered shooter Syed Farook's **iPhone 5C**, which would erase itself after 10 wrong passcodes.
- A court ordered Apple (under the 1789 **All Writs Act**) to write a special version of iOS that disabled the erase feature and delays so the FBI could brute-force the passcode.
- Apple (Tim Cook) **refused**, calling it a **backdoor** that would endanger all users and set a precedent.
- The FBI **dropped the case** in March 2016 after an outside firm unlocked the phone; nothing significant was found.

| | FBI side | Apple side |
|---|---|---|
| **Utilitarian** | Possible evidence of accomplices or plots could save lives; one phone, one case | A backdoor tool could leak or be demanded by other governments, endangering hundreds of millions of users; weakens trust and security overall |
| **Kantian** | Duty to justice and to victims; law should apply to everyone, including companies | Forcing engineers to build a tool against their will treats them as mere means; a universal rule "companies must weaken security on demand" would undermine everyone's security |

### Encryption backdoors

A **backdoor** is a deliberate way to bypass encryption for authorized parties (police, intelligence).
- **Benefits claimed:** access to criminals' and terrorists' communications ("going dark" problem); child exploitation investigations.
- **Harms:** **there's no backdoor only good guys can use**: keys can be stolen or leaked (the NSA's own hacking tools leaked in 2017, leading to WannaCry); authoritarian governments would demand the same access; weakens security for banks, hospitals, infrastructure; criminals switch to non-backdoored tools; erodes trust and privacy.
- Most security experts oppose mandated backdoors.

---

## 6. Vulnerability Disclosure

| Option | Description | Pros | Cons |
|---|---|---|---|
| **Keep it secret** | Tell no one (or sell/stockpile it) | No immediate attacker uses it via you | Others may find it; users stay exposed; governments stockpiling exploits (EternalBlue → WannaCry) |
| **Full public disclosure** | Publish immediately | Pressure to fix; users can protect themselves | Attackers get it before a patch |
| **Private report to vendor only** | Report and wait | Gives time to patch | Vendor may ignore it indefinitely |
| **Coordinated (responsible) disclosure** | Report privately, publish after a fix or a deadline (e.g., 90 days, Google Project Zero) | Balances fixing with accountability | Requires vendor cooperation |

**Bug bounty programs** pay researchers to report vulnerabilities to the vendor. Coordinated disclosure is the professional norm and fits ACM principles 1.2 (avoid harm) and 2.9 (robust security).

---

## 7. IoT, BYOD and Wi-Fi

### Why IoT devices are especially vulnerable

- **Default or hard-coded passwords** that users don't change.
- **No update mechanism**, or manufacturers stop supporting them.
- **Cheap, low-margin**: security is a cost manufacturers skip.
- **Limited computing power** for encryption or security software.
- **Long lifespans** (a thermostat lasts 10+ years) and **huge numbers**.
- **Always on, always connected**; often exposed directly to the internet.
- **Invisible**: users don't think of a camera or fridge as a computer.
- Connect to the **physical world** (locks, cars, medical devices).

### Bring Your Own Device (BYOD)

Employees use personal phones and laptops for work.

| Issues | Mitigations |
|---|---|
| **Security:** lost or stolen devices; malware from personal apps; unpatched OS; insecure home networks | **Mobile device management (MDM)**, required screen lock and encryption, remote wipe of work data |
| **Data leakage:** corporate data mixed with personal | **Containerization** (separate work profile), VPN, access controls |
| **Employee privacy:** company monitoring or wiping personal content | Clear written policy; monitor and wipe **only the work container** |
| **Fairness:** employees pay for devices and data | Stipends or reimbursement |
| **Legal:** e-discovery reaching personal devices; departing employees | Agreements signed upfront; offboarding procedures |

### Using a neighbor's unsecured Wi-Fi

- **Utilitarian:** if your use is light, the neighbor bears little cost and you gain; but it could slow their connection, violate their ISP terms, or make them liable for your activity. Act utilitarian might allow occasional use; rule utilitarian ("people may use any open network without asking") leads to more locked networks and misuse.
- **Kantian:** using someone's property without consent treats them as a means; the maxim "use others' resources when they fail to lock them" isn't universalizable (no one would leave anything unlocked). **Wrong without permission.**
- **Social contract:** rational people agree not to use others' property without permission; an unlocked door isn't an invitation. Asking permission solves the problem.
- **Legal note:** unauthorized access can fall under the CFAA or state laws.
- **Conclusion:** ask first. With permission it's fine.

---

## 8. Responsibility and Technological Determinism

**Technological determinism** is the view that technology drives social change on its own and people have to adapt. Applied to security: "attacks are inevitable." The counterview is that design choices, laws and behavior shape outcomes (see [[Technological Determinism]]).

**Shared responsibility:**

| Party | Responsibilities |
|---|---|
| **Users** | Strong, unique passwords; MFA; updates; caution with links and attachments; backups |
| **Corporations** | Secure-by-design products; patches for the product's life; no default passwords; protect customer data; disclose breaches; train employees |
| **Governments** | Laws and standards (IoT rules, breach notification); prosecute crime; protect infrastructure; share threat intelligence; **don't weaken** security (backdoors, stockpiled exploits) |

**Balance:** users can't defend against flaws they can't see, so most responsibility belongs with those who **design and sell** systems and those who **regulate** them; users are responsible for reasonable care.

---

## Key Terms Glossary

| Term | Definition |
|---|---|
| **Hacking** | Originally clever programming; now unauthorized access |
| **Dumpster diving** | Searching trash for sensitive information |
| **Social engineering** | Manipulating people into revealing information |
| **Brute-force search** | Trying every possible password |
| **Dictionary attack** | Trying common words and leaked passwords |
| **Multifactor authentication** | Two or more kinds of evidence: know, have, are |
| **Computer Fraud and Abuse Act** | 1986 federal anti-hacking law |
| **Electronic Communications Privacy Act** | 1986; protects communications from interception and stored-message access |
| **Firesheep** | 2010 Firefox extension that made sidejacking easy |
| **Sidejacking** | Stealing session cookies on unencrypted networks |
| **Malware** | Malicious software |
| **Virus** | Attaches to a host; needs a user to run it |
| **Worm** | Standalone, spreads itself over networks |
| **Trojan horse** | Disguised as useful software |
| **Backdoor Trojan** | Trojan that opens hidden remote access |
| **Spyware** | Secretly collects information |
| **Adware** | Shows unwanted ads |
| **Bot / Botnet / Bot herder** | Infected machine / network of them / the person controlling it |
| **Ransomware** | Encrypts files and demands payment |
| **Rootkit** | Hides malware deep in the OS |
| **Cross-site scripting** | Injecting scripts into trusted websites |
| **Drive-by download** | Malware installed just by visiting a page |
| **Phishing / Spear-phishing** | Fraudulent messages to steal credentials / targeted version |
| **SQL injection** | Injecting SQL commands through input fields |
| **DoS / DDoS** | Overwhelming a service from one source / from many |
| **Cyber crime** | Crime committed via computers, usually for money |
| **Cyber attack** | Attempt to damage, disrupt or access systems |
| **SCADA systems** | Control systems for physical infrastructure |
| **Stuxnet worm** | 2010 cyber weapon that damaged Iranian centrifuges |
| **Anonymous** | Hacktivist collective |
| **Mirai botnet** | IoT botnet using default passwords; attacked Dyn in 2016 |
| **BYOD** | Employees using personal devices for work |
| **Technological determinism** | View that technology drives social change |
| **Cyber warfare** | Nation-state attacks on another's systems |
| **Digital privacy** | Privacy of electronic data and communications |
| **Encryption backdoors** | Deliberate bypasses of encryption for authorized access |

---

## One-Page Summary

| Topic | Remember |
|---|---|
| Hacker | Curious programmer → unauthorized intruder |
| Methods | Social engineering, dumpster diving, phishing, brute force, dictionary, sidejacking |
| MFA | Know + have + are; stolen password alone fails; >99.9% of automated attacks blocked |
| Virus / worm / Trojan | Host + user / self-spreading / disguised |
| DoS / DDoS | One source / botnet of many |
| CFAA | Unauthorized access, exceeding access, damaging code, fraud, password trafficking; Van Buren narrowed it |
| Firesheep | Exposed known flaw → HTTPS adoption vs. handed attackers a tool |
| Morris | 1988 worm, ~6,000 machines, first CFAA conviction; Kant: wrong; virtue: reckless |
| Calgary course | Contained lab; dual-use knowledge; defensible with safeguards |
| Stuxnet | U.S./Israel worm vs. Natanz centrifuges; first physical-damage cyber weapon |
| Mirai / Dyn | Default IoT passwords → botnet → DNS DDoS; fix with unique passwords and updates |
| FBI–Apple | Help investigate vs. backdoor risk to all users |
| Disclosure | Coordinated disclosure is the norm |
| IoT | Defaults, no updates, cheap, long-lived, numerous |
| BYOD | MDM, containerization, clear policy, privacy limits |
| Neighbor's Wi-Fi | Ask permission |
| Responsibility | Shared; most on designers and regulators |
