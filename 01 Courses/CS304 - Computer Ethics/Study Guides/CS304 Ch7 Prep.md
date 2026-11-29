---
course: CS304
chapter: 7
topic: Computer and Network Security
source: Chapter 7 Review Questions (instructor handout)
tags: [CS304, ethics, security, exam-prep]
---

# CS304 Ch7 Prep: Computer and Network Security

**Covers:** Quinn Chapter 7 (Computer and Network Security)
**Source:** Chapter 7 Review Questions (instructor handout), all 17 questions in the handout's order, plus a key-term drill
**Read first:** [[CS304 Ch7 Review]] explains everything referenced here.

> [!tip] How to use this note
> Every answer is hidden in a collapsed callout. Answer out loud or on paper **before** you expand it. For ethics essay questions, a strong answer has three parts: **define** the concept, **give an example or case**, and **evaluate** it with at least one ethical theory ([[Kantianism]], [[Act Utilitarianism|utilitarianism]], [[Social Contract Theory|social contract]], [[Virtue Ethics|virtue ethics]]). Tag anything you miss with `#review`.

---

## Attacks and Defenses

**Q1.** Define "hacker" and explain the main methods hackers use to gain unauthorized access to systems.
> [!check]- Answer
> **Hacker:** originally (1950s–60s MIT) a skilled, curious programmer exploring systems (the "hacker ethic"); today, usually someone who gains **unauthorized access** to computers or networks (white hat = authorized, black hat = criminal, gray hat = in between).
>
> **Methods:**
> - **Social engineering:** tricking people into revealing passwords or access.
> - **Dumpster diving:** finding sensitive information in trash.
> - **Phishing / spear-phishing:** fake messages (mass or targeted) to steal credentials.
> - **Password attacks:** guessing, **brute force** (every combination), **dictionary attacks** (common words, leaked lists).
> - **Eavesdropping / sidejacking:** capturing traffic or session cookies on unencrypted networks.
> - **Exploiting vulnerabilities:** unpatched software, default passwords, misconfiguration, SQL injection, XSS.

**Q2.** What is multifactor authentication, and why is it considered effective against most account-compromising attacks?
> [!check]- Answer
> **MFA** requires two or more **different kinds** of evidence: something you **know** (password), **have** (phone, security key) and **are** (fingerprint, face).
>
> **Why effective:** most account takeovers depend on a **stolen or guessed password** (phishing, breach reuse, brute force). With MFA, the password alone doesn't work; the attacker also needs your device or body, which is much harder to get remotely. Microsoft reports MFA blocks **over 99.9%** of automated account-compromise attacks.
>
> **Limits:** SMS codes vulnerable to SIM swapping; MFA-fatigue push spam; real-time phishing proxies. **Hardware keys / passkeys** resist phishing best.

**Q3.** Describe the primary differences between a virus, a worm, and a Trojan horse.
> [!check]- Answer
> | | Virus | Worm | Trojan horse |
> |---|---|---|---|
> | Form | Attaches to a **host** program or file | **Standalone** program | Disguised as **useful** software |
> | Spread | Runs when the host runs; copies into other files | **Spreads itself** over networks by exploiting flaws | Doesn't replicate; user installs it |
> | User action | **Needed** | **Not needed** | **Needed** (tricked into installing) |
> | Example | Macro virus | Morris worm, WannaCry, Stuxnet | Fake "free antivirus" |

**Q4.** Explain how a denial-of-service (DoS) attack differs from a distributed denial-of-service (DDoS) attack.
> [!check]- Answer
> Both aim to make a service unavailable by overwhelming it or exploiting a flaw.
> - **DoS:** comes from **one** source; can be stopped by blocking that source.
> - **DDoS:** comes from **many** sources at once, usually a **botnet** of compromised machines. Much harder to stop: traffic comes from thousands of addresses and looks like normal users; needs filtering services, rate limiting and large-capacity networks.
> - **Example:** Mirai's 2016 DDoS on Dyn's DNS service took down Twitter, Netflix and Reddit for much of the U.S. East Coast.

**Q5.** What is the Computer Fraud and Abuse Act, and what types of activities does it criminalize?
> [!check]- Answer
> The **CFAA (1986)** is the main U.S. federal anti-hacking law. It criminalizes:
> - Accessing a computer **without authorization** or **exceeding authorized access** to obtain information (government, financial, or any "protected" internet-connected computer).
> - **Transmitting code** (viruses, worms) that intentionally **causes damage**.
> - Unauthorized access to commit **fraud**.
> - **Trafficking in passwords**.
> - **Extortion** by threatening to damage computers.
>
> Robert Morris was the first person convicted (1990). Critics call it **vague** (the Aaron Swartz prosecution); ***Van Buren v. U.S.* (2021)** narrowed "exceeds authorized access" to entering areas you're not allowed in, not misusing data you may access.

---

## Ethical Cases

**Q6.** Summarize the ethical arguments for and against releasing the Firesheep browser extension.
> [!check]- Answer
> **Background:** Eric Butler's 2010 Firefox extension made **sidejacking** (stealing session cookies on open Wi-Fi) point-and-click for Facebook, Twitter and others that encrypted only the login page.
>
> **For:**
> - The flaw was **already known** and used by skilled attackers; Firesheep made it visible.
> - Sites had **ignored** warnings for years; public pressure **forced HTTPS adoption** that protected millions (**utilitarian**).
> - Educated users about open Wi-Fi risks.
>
> **Against:**
> - Gave **anyone** an easy tool to hijack accounts; real people's accounts were accessed.
> - **Kantian:** users were treated as **means** to pressure companies; invading accounts without consent.
> - **Rule utilitarian / social contract:** "release attack tools to make a point" is a dangerous general rule; coordinated disclosure was available.
> - Possibly illegal interception (ECPA).
>
> **Balanced view:** the outcome was largely good, but a less harmful path (coordinated disclosure with a deadline) existed.

**Q7.** Consider the FBI–Apple case involving the locked iPhone. Analyze the ethical arguments on both sides using two ethical frameworks (e.g., utilitarianism and Kantian ethics).
> [!check]- Answer
> **Case:** after the 2015 San Bernardino shooting, a court ordered Apple (under the All Writs Act) to build a special iOS to disable the iPhone's auto-erase and delays so the FBI could brute-force the passcode. Apple refused; the FBI dropped the case in 2016 after a third party unlocked it.
>
> **Utilitarian:**
> - *FBI:* evidence of accomplices or future plots could save lives; one phone, one case.
> - *Apple:* the tool could **leak** or be demanded by other governments (including authoritarian ones), endangering **hundreds of millions** of users; once built, can't be unbuilt. Expected harm greater than expected benefit, especially since nothing significant was found.
>
> **Kantian:**
> - *FBI:* duty to justice and victims; law applies equally to companies.
> - *Apple:* forcing engineers to write code against their conscience treats them as **mere means**; the universal maxim "companies must weaken their security when government asks" would undermine everyone's security and can't be universalized without contradiction.
>
> **Conclusion:** both frameworks give stronger support to Apple's position, mostly because the harm reaches far beyond one case.

**Q8.** Evaluate the University of Calgary's decision to teach a course on computer viruses and malware. Should teaching how to write malicious code be considered unethical if done in a controlled, academic environment?
> [!check]- Answer
> **Case:** Prof. John Aycock's 2003 course had students write viruses in an **isolated lab** with no outside network; code couldn't leave. Antivirus companies objected.
>
> **For:** you can't defend against what you don't understand (like medical students studying pathogens); controlled environment; trains **defenders**; techniques are already public.
> **Against:** might legitimize or train virus writers; knowledge is **dual use**; risk of escape.
>
> **Evaluation:** not inherently unethical. **Utilitarian:** more skilled defenders outweigh a small, controlled risk. **Virtue ethics:** education aimed at protecting others is a good end. Conditions: strict containment, student screening, an **ethics component**, and no release of code. Today, offensive security is standard in cybersecurity programs.

**Q9.** Why are Internet-of-Things (IoT) devices particularly vulnerable to security issues?
> [!check]- Answer
> - **Default or hard-coded passwords** rarely changed.
> - **No update mechanism**, or support ends quickly.
> - **Cheap, low-margin**: manufacturers skip security.
> - **Limited processing power** for encryption.
> - **Long lifespans** and **huge numbers**.
> - **Always on**, often directly exposed to the internet.
> - Users don't think of them as computers.
> - Connected to the **physical world** (locks, cars, medical devices).
>
> Example: **Mirai** hijacked hundreds of thousands of cameras and DVRs using default passwords.

**Q10.** A company allows employees to use personal devices to access corporate data ("bring your own device"). What ethical and security issues arise from this policy, and how might they be mitigated?
> [!check]- Answer
> **Security issues:** lost or stolen devices; malware from personal apps; unpatched OS; insecure home Wi-Fi; data leakage between work and personal use.
> **Ethical issues:** **employee privacy** (company monitoring or remote-wiping personal content); **fairness** (employees pay for devices and data plans); **consent** and **work–life boundaries** (always reachable); legal discovery reaching personal devices.
>
> **Mitigations:**
> - **Mobile device management** (MDM): required lock screen, encryption, OS updates.
> - **Containerization:** separate work profile; monitor and **wipe only the work container**.
> - VPN and access controls; MFA.
> - A **clear written policy** employees agree to upfront.
> - Stipends or reimbursement.
> - Offboarding procedures to remove work data.

**Q11.** Discuss whether it is ethically permissible to use an unsecured neighbor's Wi-Fi network for Internet access. Apply at least one ethical theory in your answer.
> [!check]- Answer
> - **Kantian:** using someone's property without consent treats them as a **means**; the maxim "use others' resources whenever they fail to lock them" can't be universalized. **Not permissible** without permission.
> - **Social contract:** rational people agree not to use others' property without permission; an unlocked door isn't an invitation. **Not permissible.**
> - **Act utilitarian:** light, occasional use may harm no one, so it could be allowed. But it could slow their service, violate their ISP contract, or make them look responsible for your activity.
> - **Rule utilitarian:** a general rule of using any open network leads to more locked networks and misuse. **Not permissible.**
> - **Legal:** may count as unauthorized access.
>
> **Conclusion:** **ask permission**; with consent, it's fine.

**Q12.** Using the case of the Mirai botnet attack on Dyn, analyze how poor password management contributed to large-scale service disruptions. What policies or design principles could reduce these risks?
> [!check]- Answer
> **How passwords caused it:** Mirai scanned for IoT devices (cameras, DVRs, routers) still using **factory-default credentials**, logging in over Telnet with a list of about 60 common username/password pairs. Many devices shipped with **identical defaults**, users weren't required to change them, and some couldn't be changed or updated. Hundreds of thousands were enslaved and used in an October 2016 **DDoS on Dyn's DNS service**, taking down Twitter, Netflix, Reddit and GitHub for much of the U.S. East Coast. The published source code spawned copycats.
>
> **Policies and design principles:**
> - **Unique default passwords** per device (California law since 2020; UK since 2024).
> - **Force a password change** at setup.
> - **Disable unnecessary services** (Telnet) by default.
> - **Automatic security updates** for the product's life.
> - **Secure by design / secure by default**; certification and labeling (U.S. Cyber Trust Mark).
> - ISPs **filtering** attack traffic; network segmentation at home.
> - Manufacturer **liability** for insecure defaults.

**Q13.** Suppose you discover a new vulnerability that could be exploited by malicious actors. Should you disclose it publicly, report it privately to the vendor, or keep it secret? Justify your decision ethically.
> [!check]- Answer
> **Best answer: coordinated (responsible) disclosure.** Report privately to the vendor, give a reasonable deadline (e.g., 90 days), then publish once patched or when the deadline passes.
>
> - **Keep secret:** others may find and exploit it; users stay exposed. Governments stockpiling exploits backfired (NSA's EternalBlue leaked → WannaCry, 2017).
> - **Immediate public disclosure:** forces action but hands attackers a weapon before a patch exists.
> - **Private report with no deadline:** vendor may ignore it forever.
>
> **Justification:** **utilitarian:** minimizes the window of harm while ensuring a fix. **Kantian:** respects users (warning them) and the vendor (chance to fix). **ACM 1.2** (avoid harm) and **2.9** (robust security). Bug bounties reward this behavior.

**Q14.** The Stuxnet worm was used to disable Iran's nuclear centrifuges. Is this a legitimate act of cyber warfare or an unethical form of sabotage? Discuss your reasoning.
> [!check]- Answer
> **Facts:** discovered in 2010; attributed to the U.S. and Israel; targeted Siemens controllers at Natanz, secretly altering centrifuge speeds while showing normal readings; destroyed about 1,000 centrifuges; spread worldwide beyond its target.
>
> **Legitimate:**
> - Aimed at a **military/nuclear** target to slow weapons development.
> - **No deaths**; arguably a less violent alternative to airstrikes (**utilitarian**).
> - Precise targeting (it activated only on specific configurations).
>
> **Unethical:**
> - An act of force against a country **not at declared war**; violates sovereignty.
> - **Escaped** onto civilian computers worldwide; its techniques were copied by others.
> - **Normalized** attacks on industrial infrastructure, inviting retaliation (rule utilitarian concern).
> - Secret, no accountability.
>
> **Reasonable conclusion:** it fits **just-war** criteria better than many alternatives (discrimination of targets, proportionality), but its **spread** and the **precedent** it set are serious ethical costs. Either position can earn credit if supported.

**Q15.** Explain how Kantian ethics and virtue ethics might evaluate the actions of Robert Tappan Morris in releasing the Internet worm.
> [!check]- Answer
> **Facts:** in 1988, the Cornell grad student released a worm reportedly to measure the internet; a replication bug made it reinfect machines, crashing about 6,000 computers. First CFAA conviction.
>
> **Kantian:** **wrong.** He used thousands of system owners as **means** to his experiment without consent. The maxim "release self-replicating code onto others' computers to learn something" can't be universalized. Kant judges the **will** behind an act, not its outcome; even if harmless, he willed unauthorized use of others' property.
>
> **Virtue ethics:** curiosity and skill are admirable, but releasing untested code showed **recklessness**, lack of **prudence**, and lack of **respect** for others. A virtuous programmer would have tested in a closed environment or asked permission. His cooperation afterward showed some responsibility; his later career suggests the character can grow.

**Q16.** Should governments be allowed to mandate "backdoors" in encryption software for national security purposes? Consider both the potential benefits and harms.
> [!check]- Answer
> **Benefits:** access to terrorists' and criminals' communications (the "going dark" problem); child exploitation and kidnapping investigations; evidence for prosecutions.
>
> **Harms:**
> - **No backdoor works only for good guys:** keys get stolen or leaked (NSA tools leaked → WannaCry).
> - Authoritarian governments would demand the same access.
> - Weakens security for banks, hospitals, infrastructure and everyone's devices.
> - Criminals switch to non-backdoored or foreign tools, so the benefit shrinks.
> - Privacy and free expression suffer; trust in tech companies drops.
>
> **Conclusion (most experts):** **no mandated backdoors**. The security harm to everyone outweighs the investigative benefit (**utilitarian**); requiring everyone's security to be weakened treats citizens as suspects (**Kantian**). Alternatives: targeted lawful hacking with warrants, metadata, device forensics.

**Q17.** Consider the role of personal responsibility in cybersecurity. To what extent should users, corporations, and governments each be accountable for protecting information systems?
> [!check]- Answer
> - **Users:** reasonable care: strong unique passwords, MFA, updates, caution with links, backups.
> - **Corporations:** **most responsibility** for what they build and hold: secure-by-design products, no default passwords, patches for the product's life, protecting customer data, breach disclosure, employee training.
> - **Governments:** laws and standards (IoT rules, breach notification), prosecuting crime, protecting infrastructure, sharing threat intelligence, and **not weakening** security (backdoors, stockpiled exploits).
>
> **Balance:** users can't fix flaws they can't see, so responsibility should track **knowledge and power**. Blaming only users (rejecting **technological determinism**, design choices matter) shifts responsibility away from those best able to prevent harm. **ACM 2.9:** professionals must design robustly and usably secure systems.

---

## Key Terms Drill

Cover the right column and define each term.

| Term | Definition |
|---|---|
| Dumpster diving | Searching trash for sensitive information |
| Brute-force vs. dictionary attack | Every combination vs. common words and leaked passwords |
| Sidejacking | Stealing session cookies on unencrypted networks |
| Backdoor Trojan | Trojan that opens hidden remote access |
| Rootkit | Hides malware deep in the OS |
| Bot herder | Person controlling a botnet |
| Ransomware | Encrypts files, demands payment |
| Cross-site scripting | Injecting scripts into trusted websites |
| Drive-by download | Malware installed by visiting a page |
| SQL injection | SQL commands through input fields |
| SCADA | Control systems for physical infrastructure |
| ECPA | Prohibits interception and unauthorized access to stored communications |
| Anonymous | Hacktivist collective |
| BYOD | Personal devices used for work |
| Technological determinism | Technology drives social change on its own |
| Cyber warfare | Nation-state attacks on another country's systems |

---

## Exam Traps

> [!warning] Mistakes that cost points
> - **Worms don't need user action**; viruses and Trojans do.
> - **Trojans don't self-replicate.**
> - **DDoS = many sources (botnet).** DoS = one.
> - **MFA = different kinds** of factors. Two passwords isn't MFA.
> - **Morris** was the **first CFAA conviction**; the worm's damage came from a **replication bug**.
> - **Firesheep** exploited **session cookies**, not passwords.
> - **Mirai** used **default passwords**, not a software exploit; it attacked **Dyn (DNS)**.
> - **Stuxnet** targeted **SCADA/industrial controllers** and caused **physical** damage.
> - **FBI–Apple:** Apple was asked to build **new software**, not hand over existing data.
> - **Coordinated disclosure** is the professional norm.

---

## Self-Test

Answer from memory, then check against the answers above.

1. Name five ways hackers gain access.
2. Explain MFA's three factor types and why it beats stolen passwords.
3. Virus vs. worm vs. Trojan in one line each.
4. List four activities the CFAA criminalizes.
5. Give two arguments for and two against releasing Firesheep.
6. Analyze FBI vs. Apple with utilitarianism and Kantianism.
7. Why are IoT devices vulnerable? Give four reasons.
8. How did Mirai work, and name three fixes?
9. Which disclosure approach is best, and why?
10. Evaluate Morris with Kantian and virtue ethics.
