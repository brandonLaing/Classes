---
course: CS304
chapter: 6
topic: Privacy and the Government
source: Chapter 6 Review (instructor handout)
tags: [CS304, ethics, privacy, surveillance, government, exam-prep]
---

# CS304 Ch6 Prep: Privacy and the Government

**Covers:** Quinn Chapter 6 (Privacy and the Government)
**Source:** Chapter 6 Review (instructor handout), all 18 questions in the handout's order, plus a key-term drill
**Read first:** [[CS304 Ch6 Review]] explains everything referenced here.

> [!tip] How to use this note
> Every answer is hidden in a collapsed callout. Answer out loud or on paper **before** you expand it. For ethics essay questions, a strong answer has three parts: **define** the concept, **give an example or case**, and **evaluate** it with at least one ethical theory ([[Kantianism]], [[Act Utilitarianism|utilitarianism]], [[Social Contract Theory|social contract]], [[Virtue Ethics|virtue ethics]]). Tag anything you miss with `#review`.

---

## Frameworks and Laws

**Q1.** How does Solove's Taxonomy of Privacy categorize different types of privacy violations, and why is this taxonomy significant in evaluating modern government surveillance practices?
> [!check]- Answer
> Daniel Solove (2006) replaced a single definition of privacy with **16 harmful activities in 4 groups**, following information from the person outward:
> 1. **Information collection:** surveillance, interrogation.
> 2. **Information processing:** aggregation, identification, insecurity, secondary use, exclusion.
> 3. **Information dissemination:** breach of confidentiality, disclosure, exposure, increased accessibility, blackmail, appropriation, distortion.
> 4. **Invasion:** intrusion, decisional interference.
>
> **Significance for government surveillance:**
> - It shows harm can occur **without revealing a secret**: bulk collection and data mining cause *aggregation*, *secondary use* and *exclusion* harms even when each fact is public.
> - Modern surveillance harms are mostly in **processing**, which older "secret exposed" ideas of privacy miss.
> - It lets policymakers weigh **specific harms** against **specific benefits** instead of an abstract "privacy vs. security" argument.
> - Example: Census data used for WWII internment = **secondary use**; secret watch lists = **exclusion**; NSA metadata = **surveillance + aggregation**.

**Q2.** Compare and contrast the Employee Polygraph Protection Act, the Children's Online Privacy Protection Act, and the Genetic Information Nondiscrimination Act in terms of their impact on information collection and individual rights.
> [!check]- Answer
> | | EPPA (1988) | COPPA (1998) | GINA (2008) |
> |---|---|---|---|
> | Protects | Private-sector **workers** | **Children under 13** online | Everyone's **genetic information** |
> | Mechanism | **Bans a collection method** (lie-detector tests) | **Requires parental consent** before collection | **Bans use** for discrimination (health insurance, employment) |
> | Solove harm | Interrogation | Collection, secondary use | Exclusion, secondary use |
> | Gaps | Exempts government, security firms, pharma, some contractors; allows tests in specific theft probes | Only under-13; false birthdates; teens unprotected | Doesn't cover life, disability, long-term-care insurance or employers under 15 workers |
>
> **Similarities:** each targets a **specific power imbalance** (employer, website, insurer) and a **vulnerable group**; each is **narrow** (the U.S. sectoral approach).
> **Differences:** EPPA stops **collection**; COPPA conditions collection on **consent**; GINA allows collection but stops **misuse**.
> **Rights protected:** dignity and mental privacy (EPPA), parental authority and child safety (COPPA), equal treatment (GINA).

**Q3.** In what ways has the U.S. government's use of the Census and IRS data raised privacy concerns throughout history? Provide specific examples.
> [!check]- Answer
> **Census:**
> - **WWI:** gave the Justice Department names and ages of young men to find **draft evaders**.
> - **WWII:** the Second War Powers Act (1942) suspended confidentiality; the Bureau gave the Army data on **where Japanese Americans lived** for **internment**, and in 1943 names and addresses to the Secret Service. Denied for decades; confirmed in 2007.
> - **2019:** proposed **citizenship question** blocked by the Supreme Court; fear it would be used for enforcement and depress responses.
>
> **IRS:**
> - **Nixon** tried to use audits against his **"enemies list"**; cited in the articles of impeachment.
> - **1990s:** hundreds of employees **"browsing"** celebrities' and neighbors' returns → Taxpayer Browsing Protection Act (1997).
> - **2013:** extra scrutiny of conservative ("Tea Party") groups' tax-exempt applications.
> - **2025–2026:** IRS agreed to share taxpayer addresses with **ICE**; a court blocked it (Nov 2025), found about 42,695 illegal disclosures (Feb 2026), and the D.C. Circuit affirmed (Sept 2026).
>
> **Common thread:** **secondary use**: data given under a promise of confidentiality is turned to another purpose, which destroys trust and discourages honest participation.

**Q4.** Discuss the ethical implications of police use of facial recognition software. How should false positive risks influence law enforcement policies?
> [!check]- Answer
> **Ethical implications:**
> - **Wrongful arrests** from false matches: Robert Williams (Detroit, 2020), Porcha Woodruff (2023, eight months pregnant), Nijeer Parks (NJ). All Black.
> - **Bias:** NIST (2019) found many algorithms have much higher false-positive rates for **Black and Asian faces** and for women: an **equal protection** problem.
> - **Mass surveillance** of crowds and protests ends anonymity in public; **chills free assembly**.
> - **No consent**: license photos and scraped social media (Clearview AI).
> - **Automation bias**: officers trust the computer and skip investigation.
>
> **Policy implications of false positives:**
> - A match is a **lead, never probable cause** (Detroit's 2024 settlement rule).
> - **Independent corroborating evidence** before arrest.
> - **Trained human review**; no lineups built from the match.
> - **Accuracy and bias testing**; minimum image-quality thresholds.
> - **Disclosure** to defendants; **audits** and public reporting.
> - Limit or ban **real-time** scanning; consider **warrant** requirements.
>
> **Theories:** **utilitarian:** benefits (solving crimes) must be weighed against concentrated harms to innocent people. **Kantian:** arresting someone on an unverified match treats them merely as a means. **Justice:** errors falling on one group are unfair.

**Q5.** Explain the main provisions of the Fourth Amendment and how they relate to modern forms of digital surveillance.
> [!check]- Answer
> **Provisions:**
> 1. Protects "persons, houses, papers, and effects" against **unreasonable searches and seizures**.
> 2. **Warrants** require **probable cause**, sworn under oath.
> 3. Warrants must **particularly describe** the place and things (no general warrants).
> 4. (Court-made) **exclusionary rule**: illegally obtained evidence can be excluded.
>
> **Interpretation over time:**
> - *Olmstead* (1928): wiretap outside the home not a search (property-based).
> - *Katz* (1967): "protects **people, not places**"; **reasonable expectation of privacy**.
> - *Smith* / *Miller*: **third-party doctrine**: no privacy in information given to a business.
> - *Kyllo* (2001) thermal imaging, *Jones* (2012) GPS tracker, *Riley* (2014) phone search, *Carpenter* (2018) cell-site data: all require warrants.
>
> **Digital relevance:**
> - Almost all digital data is held by **third parties**, so a literal third-party doctrine would leave it unprotected.
> - **Bulk collection** resembles the **general warrants** the Amendment was written to stop.
> - Open issues: **geofence warrants**, tower dumps, real-time tracking, **buying data from brokers** to avoid warrants, facial recognition, and FISA 702 "backdoor searches" of Americans.

**Q6.** Describe Operation Shamrock and the Carnivore Surveillance System. How did these programs influence later debates about national security and privacy?
> [!check]- Answer
> **Operation Shamrock (1945–1975):** Western Union, RCA and ITT secretly gave the Army and then the **NSA** copies of **essentially all international telegrams**, with no warrants or legal authority (up to ~150,000 messages a month analyzed). Exposed by the **Church Committee** in 1975, alongside programs watching antiwar and civil rights activists.
>
> **Carnivore (late 1990s–~2005):** an **FBI packet sniffer** installed at ISPs to capture a suspect's internet traffic under court order. Controversial because it had access to **all customers' traffic** and the public had to trust it filtered correctly. Renamed DCS1000 and abandoned for commercial tools.
>
> **Influence:**
> - Shamrock led to **FISA (1978)** and the **FISA court**: the principle that intelligence surveillance needs **judicial oversight**.
> - Carnivore started the **internet surveillance** debate and the "**see everything, look at only some**" trust problem.
> - Both showed **corporate cooperation** with secret government collection, a pattern repeated in **AT&T Room 641A** and **PRISM**.
> - Both are cited as proof that secret programs **expand beyond their purpose** and only face limits once **exposed**.

**Q7.** Evaluate the effects of the USA PATRIOT Act on individual privacy and constitutional rights. Was it an ethical response to the events of September 11, 2001?
> [!check]- Answer
> **Provisions:** internet pen registers/trap-and-trace; **roving wiretaps**; **Section 215** business records ("library provision") with gag orders; **sneak-and-peek** warrants; vastly expanded **National Security Letters** (no judge, gag orders); information sharing between intelligence and police.
>
> **Effects:**
> - **4th Amendment:** less judicial oversight; "relevance" instead of probable cause; delayed notice.
> - **1st Amendment:** gag orders; chilling effect on reading and speech.
> - **Due process:** secrecy makes challenges hard.
> - **§215** secretly used for **bulk collection of nearly all Americans' phone records**; NSLs misused (2007 IG report).
> - Burdens fell heavily on **Muslim and Arab Americans** (see Mayfield).
> - Later: **USA FREEDOM Act (2015)** ended bulk collection; §215 expired in 2020.
>
> **Was it ethical?**
> - **For:** real, urgent threat; government's duty to protect; better information sharing was needed (**act utilitarian**).
> - **Against:** passed in **six weeks** with almost no debate; benefits unproven; costs on millions of innocent people; secrecy kept the public from judging it. **Kantian:** treats all citizens as suspects. **Social contract:** citizens never got to weigh the terms. **Rule utilitarian:** "crisis justifies suspending rights" leads to permanent emergency powers.
> - **Balanced verdict:** some response was justified, but its **breadth, secrecy and weak oversight** made it ethically flawed.

**Q8.** What was the significance of the PRISM program, and how did Edward Snowden's disclosures alter public perception of privacy and government oversight?
> [!check]- Answer
> **PRISM:** an NSA program under **FISA Section 702** (from 2007) collecting stored communications from **Microsoft, Yahoo, Google, Facebook, YouTube, Skype, AOL, Apple** and others. Aimed at foreigners, but Americans' communications were collected "incidentally" and could be searched without a warrant.
>
> **Snowden (June 2013):** NSA contractor who leaked documents to *The Guardian* and *The Washington Post*, revealing PRISM, **bulk phone metadata** (the Verizon order under §215), backbone tapping and encryption weakening. Charged under the Espionage Act; lives in Russia.
>
> **Effects:**
> - **Public perception:** most people hadn't known the scale; trust in government and tech companies fell; split views on Snowden (whistleblower or traitor).
> - **Law:** **USA FREEDOM Act (2015)** ended bulk collection, added FISA court amici and declassification.
> - **Courts:** *ACLU v. Clapper* (2015) and *U.S. v. Moalin* (2020) found the bulk program unlawful.
> - **Industry:** default **encryption**, transparency reports.
> - **International:** EU struck down **Safe Harbor** (2015) and **Privacy Shield** (2020).
> - **Oversight:** exposed weaknesses of a **one-sided secret court** and of congressional oversight.
> - **Today:** Section 702 **lapsed on June 12, 2026** amid disputes over a warrant requirement for searching Americans' data.

**Q9.** How do the Code of Fair Information Practices and the Privacy Act of 1974 attempt to regulate data management? What limitations do they have? What legal effect did they have in the United States, and in Europe?
> [!check]- Answer
> **Code of Fair Information Practices** (1973, HEW): 1) **no secret** record systems; 2) people can **find out** what's recorded and how it's used; 3) **no use for another purpose** without consent; 4) people can **correct** records; 5) organizations must ensure **reliability** and prevent **misuse**.
>
> **Privacy Act of 1974:** applies the FIPs to **federal agencies**: public notice of record systems, access and correction, limits on disclosure.
>
> **Limitations:**
> - **Federal government only**; doesn't cover private companies (or, mostly, states).
> - Only records **retrieved by name or identifier**.
> - **No enforcement agency**; agencies police themselves; individuals must sue.
> - **"Routine use"** loophole enables **computer matching** across agencies.
>
> **Legal effect:**
> - **U.S.:** government-only law, followed by **sectoral** laws (FERPA, HIPAA, VPPA, COPPA); most private data unregulated.
> - **Europe:** adopted the FIPs **comprehensively**: OECD Guidelines (1980), Convention 108 (1981), EU Data Protection Directive (1995), **GDPR** (2018), covering government **and** private sector with independent regulators and fines. An American idea, applied more fully in Europe.

**Q10.** What ethical dilemmas arise from the government's use of data mining and profiling techniques?
> [!check]- Answer
> **Examples:** IRS audit selection, syndromic surveillance, **predictive policing**, NSA metadata link analysis, **no-fly lists**, Total Information Awareness (defunded 2003).
>
> **Dilemmas:**
> - **False positives:** for rare events (terrorism), most people flagged are innocent.
> - **Presumption of innocence** reversed: everyone is a suspect until cleared.
> - **Bias and feedback loops:** models trained on biased policing data reproduce it.
> - **Due process / exclusion:** people listed without knowing why or how to appeal.
> - **Secondary use and function creep.**
> - **Chilling effects** on speech, religion and association.
> - **Opacity and accountability:** who is responsible for an algorithm's error?
> - **Aggregation / mosaic effect.**
>
> **Benefits:** fraud detection, disease outbreak detection, efficient use of resources.
>
> **Theories:** utilitarian weighing must include costs to the wrongly flagged; Kantian concern about treating people as data points; justice concerns about disparate impact. **Answer:** safeguards (transparency, appeal, auditing, limits on use), not necessarily a ban.

**Q11.** Discuss the arguments for and against implementing a national identification card in the United States. What ethical principles are at stake?
> [!check]- Answer
> **For:**
> - Many democracies have one.
> - Harder to forge; reduces **identity theft**.
> - Helps enforce **immigration** and employment law.
> - Simplifies verification for travel, benefits, voting.
> - Could replace the overused **Social Security number** (already a de facto national ID).
>
> **Against:**
> - **No evidence it stops terrorism**: the 9/11 hijackers had valid IDs.
> - Becomes a **universal identifier** linking every database (**aggregation**).
> - **Function creep** toward "papers, please."
> - **Errors** lock people out; a central database is a **hacking target**.
> - **Cost**; burdens people who lack documents.
> - **Historical abuse**: Rwanda's ethnic ID cards in the 1994 genocide.
>
> **Principles at stake:** **liberty and privacy** vs. **security and efficiency**; **equality** (burdens on the poor, elderly, minorities); **trust** in government; **proportionality** (benefits must be proven to justify risks).

---

## Cases and Specific Laws

**Q12.** Explain the implications of Carpenter v. United States (2018) for digital privacy rights. How does this case reinterpret the Fourth Amendment in the context of cell phone data?
> [!check]- Answer
> **Facts:** police investigating robberies (RadioShack and T-Mobile stores) got **127 days** of Timothy Carpenter's **historical cell-site location information (CSLI)** from his carriers with a court order under the Stored Communications Act, which requires less than probable cause.
>
> **Holding (5–4, Roberts):** getting **7 or more days** of historical CSLI is a **search**; police need a **warrant** based on probable cause.
>
> **Reinterpretation:**
> - **Third-party doctrine narrowed:** *Smith* and *Miller* don't automatically apply to digital records just because a company holds them. Carrying a phone isn't truly "voluntary" sharing in modern life.
> - Location data is **detailed, comprehensive and effortlessly compiled**, revealing "the privacies of life" (home, doctor, church, political meetings): a near-perfect **surveillance** record, retroactively.
> - Builds on *Jones* (GPS) and *Riley* (phones): **digital is different**.
>
> **Limits:** decision was **narrow**: didn't address real-time CSLI, **tower dumps**, conventional business records, or national security. Courts are still split on related issues like **geofence warrants**.

**Q13.** What lessons can be learned from the Brandon Mayfield case about the intersection of technology, law enforcement, and civil liberties?
> [!check]- Answer
> **Case:** after the 2004 **Madrid train bombings** (191 killed), the FBI's automated fingerprint system matched a partial print to **Brandon Mayfield**, a Portland lawyer and Muslim convert. Three FBI examiners called it a 100% match; **Spanish police disagreed**. The FBI secretly searched his home and office, tapped his phone (using FISA/PATRIOT Act authority), and jailed him as a **material witness** for about two weeks. Spain matched the print to an Algerian man; the FBI apologized and paid **$2 million**. The Inspector General found **confirmation bias**; his religion made investigators less likely to doubt the match.
>
> **Lessons:**
> - **Technology produces candidates, not conclusions**: huge databases guarantee close but wrong matches.
> - **Human bias** (confirmation bias, prejudice) turns errors into injustice.
> - **Expanded surveillance powers** magnify mistakes and make them harder to challenge.
> - **Independent review** caught the error; checks and balances matter.
> - **Civil liberties** of minorities are most at risk in security crises.
> - Directly relevant to **facial recognition** today.

**Q14.** Analyze how the Real ID Act has changed the concept of identity verification in the United States. Is this a justified trade-off between convenience and privacy?
> [!check]- Answer
> **The Act (2005):** federal minimum standards for state licenses and IDs: proof of **identity, birth date, SSN and lawful status**; digital photo; machine-readable data; states **keep copies** of documents and **share databases**. Needed (or a passport) for **domestic flights** and some federal facilities. Enforcement began **May 7, 2025** after nearly 20 years of delays.
>
> **How it changed identity verification:** the state driver's license became a **federally standardized** document linked through shared databases, which critics call a **de facto national ID**. Verification shifts from "show a card" to "prove your identity against federal standards and databases."
>
> **For:** harder to get fraudulent IDs (a 9/11 Commission concern); one-time inconvenience; consistent standards.
> **Against:** databases of birth certificates and SSNs become **hacking targets**; burdens people who struggle to get documents; **function creep**; states' rights; limited proven security gain.
>
> **Judgment:** standardization itself is defensible; the **privacy risk lies in linked databases and stored documents**, which need strict limits. Without those, the trade-off leans toward privacy loss for uncertain benefit.

**Q15.** How do federal laws like FERPA, HIPAA, and the Video Privacy Protection Act attempt to limit information dissemination? Are they sufficient in the digital age?
> [!check]- Answer
> - **FERPA (1974):** schools need **consent** to release **education records**; parents and adult students can view and correct them. Exceptions: directory information, school officials, some others.
> - **HIPAA (1996, Privacy Rule 2003):** **covered entities** (providers, insurers, clearinghouses) and business associates must limit disclosure of **health information**, give patients access, and secure data.
> - **VPPA (1988):** video providers can't disclose **viewing history** without consent ($2,500 per violation). Passed after **Robert Bork's** rental records were published.
>
> **Not sufficient:**
> - **Sectoral:** same kind of data gets different protection depending on who holds it (health data in an **app or fitness tracker** isn't covered by HIPAA).
> - **Outdated:** written for paper records and videotapes; courts disagree about streaming and tracking pixels under VPPA.
> - **Weak enforcement:** FERPA's only penalty (loss of funding) has never been used; no private lawsuits.
> - Regulate **disclosure** by specific holders, not **aggregation and inference** by data brokers and AI.
> - Ed-tech platforms collect student data in gray areas.
> - Contrast: **GDPR** covers all personal data.

**Q16.** What ethical concerns are associated with the use of advanced imaging technology scanners at airports?
> [!check]- Answer
> - **Dignity / bodily privacy:** early scanners produced **near-nude images** (Solove's *exposure*); fears of storage or leaks.
> - **Health:** **backscatter X-ray** used ionizing radiation; those machines were removed in **2013**.
> - **Coerced consent:** opting out means an invasive **pat-down**, so the "choice" carries a penalty.
> - **Effectiveness:** a 2015 DHS Inspector General test reportedly found a **95%** failure rate detecting test weapons and explosives: **security theater** concerns.
> - **Disparate impact:** **transgender** travelers flagged when the selected gender doesn't match; people with **prosthetics, disabilities** or **religious clothing** get extra searches.
> - **Cost vs. benefit** for billions spent.
> - **Response:** **automated target recognition** now shows a **generic outline** instead of the body.
>
> **Theories:** utilitarian (does a small, uncertain security gain justify burdens on millions?); Kantian (respect for dignity); justice (unequal burdens).

---

## Responsibility and the Big Tension

**Q17.** Should computer professionals in the public sector (local, state, or Federal government) have special responsibilities in protecting privacy rights? Why or why not?
> [!check]- Answer
> **Yes, a heightened responsibility:**
> - Government has **coercive power** (arrest, prosecution, taxation, deportation).
> - Citizens **can't opt out** of government systems.
> - Huge, sensitive datasets (tax, census, criminal, health, immigration).
> - **History of misuse** (Census in WWII, IRS under Nixon, Shamrock).
> - They hold a **public trust**; their client is the public.
> - **Legal duties** (Privacy Act, FISA minimization).
> - **ACM Code:** 1.6 respect privacy, 1.2 avoid harm, 2.3 respect rules and challenge unethical ones, **3.1 the public good is the central concern**.
>
> **Counterarguments:**
> - All professionals should protect privacy equally; companies hold massive data too.
> - Government employees must follow **lawful orders**; policy is set by elected officials.
> - Raises hard questions about **whistleblowing** (Snowden).
>
> **Conclusion and practice:** a heightened duty is justified. In practice: **data minimization**, **access controls and audit logs**, **refusing to build illegal systems**, raising concerns through **proper channels** first, and supporting **oversight**.

**Q18.** How does the tension between national security and individual privacy illustrate ethical dilemmas for policymakers and technologists?
> [!check]- Answer
> **Why it's a genuine dilemma:**
> - **Both values are legitimate**: protecting lives is government's first duty, and liberty is part of what's being protected.
> - **Uncertain benefits, diffuse costs**: hard to prove what surveillance prevented; costs (chilling, errors, discrimination) spread across millions.
> - **Secrecy** prevents public judgment, but openness can tip off adversaries.
> - **Ratchet effect**: emergency powers rarely end (PATRIOT Act).
> - **Disparate impact** on minorities and dissenters (Mayfield).
>
> **For technologists:**
> - Requests for encryption **backdoors** (Apple vs. FBI, San Bernardino iPhone, 2016): a weakness for police is a weakness for criminals and foreign governments.
> - Building systems (like Carnivore or PRISM) that can see everything but promise to look at only some.
> - Deciding whether and how to **object or blow the whistle**.
>
> **Theories:** **utilitarian:** weigh lives saved against widespread harm (often with secret evidence). **Kantian:** mass surveillance treats everyone as a suspect. **Social contract:** citizens accept surveillance only under transparent, accountable rules. **Virtue:** prudence, justice, honesty.
>
> **Guiding principles:** **necessity, proportionality, targeted** rather than bulk collection, **judicial oversight**, **sunset clauses**, **transparency**, **remedies** for the wrongly targeted. Franklin: "Those who would give up essential Liberty, to purchase a little temporary Safety, deserve neither."

---

## Key Terms Drill

Cover the right column and define each term.

| Term | Definition |
|---|---|
| National Security Letters | FBI demands for records without a judge, with gag orders |
| FISA | 1978; secret court approves foreign-intelligence surveillance |
| Section 702 | 2008 FISA amendment; basis for PRISM; lapsed June 2026 |
| Section 215 | PATRIOT Act business-records provision; used for bulk phone metadata |
| Third-party doctrine | No expectation of privacy in data given to businesses (*Smith*, *Miller*) |
| Reasonable expectation of privacy | *Katz* test: "people, not places" |
| Syndromic surveillance | Public-health monitoring to detect outbreaks early |
| Do Not Call Registry | 2003; blocks telemarketers |
| CALM Act | 2010; ads can't be louder than programs |
| CALEA | 1994; networks must be wiretap-capable (don't confuse with CALM) |
| Routine use | Privacy Act loophole enabling inter-agency sharing |
| Computer matching | Comparing government databases to find people |
| Church Committee | 1975 Senate investigation that exposed Shamrock |
| USA FREEDOM Act | 2015; ended bulk phone-record collection |
| Civil liberties | Freedoms protected from government interference |
| Government oversight | Courts, Congress, inspectors general and the public checking government power |

---

## Exam Traps

> [!warning] Mistakes that cost points
> - **Katz** (1967) gives the "reasonable expectation of privacy" test; **Olmstead** (1928) was the trespass test it replaced.
> - **Carpenter** is about **historical cell-site location data** (7+ days), not GPS (that's *Jones*) or searching the phone itself (that's *Riley*).
> - **Shamrock** = telegrams, NSA, 1945–75 → FISA. **Carnivore** = FBI, internet, ISPs.
> - **PRISM** = Section **702** (tech companies). **Bulk phone metadata** = Section **215** (phone companies). Both revealed by Snowden.
> - **NSLs** need **no judge**.
> - **Privacy Act** covers **federal agencies only**.
> - **GINA** doesn't cover **life insurance**. **COPPA** = under **13**. **EPPA** doesn't cover **government** employers.
> - **HIPAA** doesn't cover **health apps or fitness trackers**.
> - **CALM Act ≠ CALEA.**
> - **Mayfield** was a **fingerprint** error, not facial recognition (same lessons, though).
> - **FIPs** came from the U.S. (HEW 1973) but were adopted more fully by **Europe**.

---

## Self-Test

Answer from memory, then check against the answers above.

1. Name Solove's four groups and two harms in each.
2. Compare EPPA, COPPA and GINA in one sentence each.
3. Give two Census and two IRS examples of secondary use.
4. Put these in order and state each holding: Katz, Carpenter, Olmstead, Riley, Jones.
5. What were Operation Shamrock and Carnivore, and what did each lead to?
6. List four PATRIOT Act provisions and one constitutional concern for each.
7. What did Snowden reveal, and name three consequences.
8. List the five Fair Information Practices and three limits of the Privacy Act.
9. What happened to Brandon Mayfield, and what are two lessons?
10. Give two arguments for and two against a national ID, and the principle at stake.
