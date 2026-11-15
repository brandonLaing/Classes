---
course: CS304
chapter: 6
topic: Privacy and the Government
tags: [CS304, ethics, privacy, surveillance, government, exam-prep, review]
---
test
# CS304 Ch6 Review: Privacy and the Government

A read-through review of Quinn Chapter 6. No questions here, just the material explained. For practice, use [[CS304 Ch6 Prep]], which answers every question on the instructor's review sheet.

> [!summary] If you only have 10 minutes
> Read **The Big Picture**, **Solove's taxonomy**, the **Fourth Amendment timeline** (Olmstead → Katz → Carpenter), the **PATRIOT Act → Snowden → USA FREEDOM** story, and the **laws table**. Most questions build on those.

---

## The Big Picture

Chapter 5 was about privacy and *companies*. Chapter 6 is about privacy and the *government*, which is different because the government can **compel** you to hand over information, **arrest** you, and you **can't opt out** of it.

The chapter tells one story:

1. **A vocabulary for privacy harms:** Solove's taxonomy breaks "privacy" into 16 specific harms.
2. **Laws that limit what can be collected** (polygraphs, children's data, genetic data) and **what can be shared** (FERPA, HIPAA, VPPA).
3. **The government collects a lot openly:** Census, IRS, crime databases, cameras, license-plate readers, scanners.
4. **It has also collected secretly:** Operation Shamrock, Carnivore, NSA programs.
5. **The Fourth Amendment** is the main constitutional limit, and courts keep reinterpreting it for new technology (wiretaps → GPS → cell-site data).
6. **After 9/11** the PATRIOT Act expanded surveillance; **Snowden** (2013) revealed how far; Congress partly pulled back.
7. **Data mining, national ID, Real ID** and **facial recognition** raise the same question: how much privacy should we trade for security, and who decides?

```
Solove's taxonomy (vocabulary of harms)
        ↓
Limits on collection & dissemination  ⇄  Government collection (open & covert)
        ↓
Fourth Amendment (Olmstead → Katz → Kyllo → Jones → Riley → Carpenter)
        ↓
9/11 → PATRIOT Act → PRISM & bulk metadata → Snowden → USA FREEDOM Act
        ↓
Data mining, national ID / Real ID, facial recognition: security vs. liberty
```

---

## 1. Solove's Taxonomy of Privacy

Law professor **Daniel Solove** ("A Taxonomy of Privacy," 2006) argued that "privacy" is too vague to be one thing. Instead he identified **16 kinds of harmful activities** in **4 groups**, following information as it moves from the person to others.

| Group | Activities | Government example |
|---|---|---|
| **1. Information collection** | **Surveillance** (watching, listening, recording) · **Interrogation** (pressuring people to reveal information) | Wiretaps, CCTV, license-plate readers; polygraphs, compelled questioning |
| **2. Information processing** | **Aggregation** (combining data) · **Identification** (linking data to a person) · **Insecurity** (failing to protect data) · **Secondary use** (using data for a new purpose without consent) · **Exclusion** (not letting people know about or correct their data) | Data mining, fusion centers; facial recognition; government data breaches (OPM 2015); Census data used for internment; secret watch lists with no appeal |
| **3. Information dissemination** | **Breach of confidentiality** · **Disclosure** (revealing true but private information) · **Exposure** (revealing nudity, grief, bodily functions) · **Increased accessibility** (making public records easier to get) · **Blackmail** · **Appropriation** (using someone's identity for another's purposes) · **Distortion** (spreading false or misleading information) | IRS employees leaking returns; airport body-scanner images; putting court records online |
| **4. Invasion** | **Intrusion** (disturbing someone's solitude) · **Decisional interference** (government intruding on personal decisions) | Home searches, drones over backyards; laws about contraception, marriage, reproduction |

**Why it matters for government surveillance:**
- It shows that harm can happen **without anything secret being revealed**. Aggregation, secondary use and exclusion are harms even when every individual fact is "public."
- Most modern government surveillance harm is in **processing** (bulk collection and data mining), which older ideas of privacy (a secret being exposed) miss.
- It gives policymakers **specific harms to weigh** against specific benefits, instead of an abstract "privacy vs. security" argument.
- Quinn uses it to organize the chapter: laws restricting **collection**, government **collection**, covert **surveillance**, laws restricting **dissemination**, and **invasion**.

---

## 2. Laws Restricting Information Collection

| Law | Year | What it does | Gaps |
|---|---|---|---|
| **Employee Polygraph Protection Act (EPPA)** | 1988 | Most **private employers can't require or use lie-detector tests** for hiring or firing | Exempts **government** employers, security-guard firms, pharmaceutical companies, some defense/intelligence contractors; allows tests in a specific theft investigation with reasonable suspicion |
| **Children's Online Privacy Protection Act (COPPA)** | 1998 | Websites and apps **directed at children under 13** must get **verifiable parental consent** before collecting personal information; FTC enforces (YouTube paid $170M in 2019; Epic Games $275M in 2022) | Only under-13s; easy to evade with false birthdays; teens unprotected; incentivizes sites to say "not for kids" |
| **Genetic Information Nondiscrimination Act (GINA)** | 2008 | **Health insurers and employers can't use genetic information** (or family history) to set coverage, rates or employment decisions | Doesn't cover **life, disability or long-term-care insurance**, or employers with fewer than 15 employees |

**Comparing them:**
- **EPPA** protects a **worker** from a **coercive collection method** (an unreliable test that intrudes on the mind). It addresses Solove's *interrogation*.
- **COPPA** protects a **vulnerable group** by requiring **consent** (opt-in through parents). It addresses *collection* and *secondary use*.
- **GINA** doesn't stop collection; it stops **use** of collected data for **discrimination**. It addresses *exclusion* and *secondary use*.
- Together they show the **U.S. sectoral approach**: narrow laws for specific harms, each with large gaps, rather than one general privacy law.

### Do Not Call Registry and the CALM Act

Quinn lists these as laws limiting **intrusive** activities (Solove's *intrusion*):
- **National Do Not Call Registry (2003):** FTC list; telemarketers can't call registered numbers. Exempts charities, political calls, surveys and companies you already do business with. Now undermined by illegal **robocalls** from overseas.
- **CALM Act** (Commercial Advertisement Loudness Mitigation Act, 2010): TV commercials can't be louder on average than the programs around them; FCC enforces (since 2012).

> [!warning] Don't confuse
> **CALM Act** = loud TV ads. **CALEA** (Communications Assistance for Law Enforcement Act, 1994) = phone networks must be built so they can be wiretapped. Different laws, similar names.

---

## 3. Information Collection by the Government

### The Census

The Constitution requires a census every 10 years (since 1790). Answers are supposed to be confidential (today, by Title 13, records are sealed for **72 years**). But history shows confidentiality wasn't absolute:

- **World War I:** the Census Bureau gave the Justice Department names and ages of young men to help find **draft evaders**.
- **World War II:** the Second War Powers Act (1942) suspended confidentiality. The Bureau gave the Army data showing **where Japanese Americans lived** (by neighborhood) to help carry out the **internment** of about 120,000 people, and in 1943 gave the Secret Service **names and addresses** of Japanese Americans in the Washington, D.C. area. The Bureau denied this for decades; researchers confirmed it in 2007.
- **2018–2019:** the plan to add a **citizenship question** to the 2020 census raised fears the data would be used for immigration enforcement and would depress responses; the Supreme Court blocked it (*Department of Commerce v. New York*, 2019).

### The IRS

The IRS holds detailed financial information on nearly every adult, which makes it a tempting tool.

- **Nixon** tried to use IRS audits against people on his **"enemies list"**; misuse of the IRS was part of the 1974 articles of impeachment.
- **1990s:** hundreds of IRS employees were found **"browsing"** the tax returns of celebrities, neighbors and relatives out of curiosity, leading to the **Taxpayer Browsing Protection Act** (1997).
- **2013:** the IRS was found to have given extra scrutiny to tax-exemption applications from conservative ("Tea Party") groups (later reviews found progressive groups had also been flagged).
- **2025–2026:** the IRS signed an April 2025 agreement to let **ICE** check names and addresses against tax records for immigration enforcement. A federal judge blocked it in November 2025, ruled in February 2026 that the IRS had broken the law about 42,695 times by sharing addresses, and a D.C. Circuit panel affirmed in September 2026.

**Pattern:** data collected for **one purpose** (counting people, collecting taxes) gets used for **another** (finding draftees, internment, political targeting, deportation). That is **secondary use**, and it erodes trust: people answer the Census honestly and file taxes only if they believe the data won't be turned against them.

### Other government collection

| System | What it does | Concern |
|---|---|---|
| **FBI National Crime Information Center (NCIC)** (1967) | Database of warrants, stolen property, missing persons, criminal records, available to police nationwide | Errors lead to wrongful stops and arrests; expanded to non-criminal records |
| **Closed-circuit TV (CCTV)** | Cameras in public spaces (London is the classic example) | Mass recording of innocent people; little evidence it prevents crime (it helps solve some) |
| **License-plate readers** | Cameras scan every passing plate, record time and location | Builds a **location history** of everyone, not just suspects |
| **Police drones** | Aerial surveillance | Can look into backyards; cheap enough for constant use |
| **Syndromic surveillance** | Public-health systems that monitor ER visits, 911 calls and pharmacy sales to spot **disease outbreaks or bioterrorism** early | Mostly aggregated and beneficial, but involves health data; risk of function creep |
| **Advanced imaging (body) scanners** | Airport scanners (see §9) | Dignity, consent, effectiveness |

---

## 4. The Fourth Amendment

> "The right of the people to be secure in their persons, houses, papers, and effects, against **unreasonable searches and seizures**, shall not be violated, and no **Warrants** shall issue, but upon **probable cause**, supported by Oath or affirmation, and **particularly describing** the place to be searched, and the persons or things to be seized."

**Main provisions:**
1. Protection against **unreasonable** searches and seizures (not all searches).
2. **Warrants** require **probable cause**, sworn by oath.
3. Warrants must **particularly describe** what is searched and seized (no "general warrants," which the colonists hated).
4. Evidence obtained illegally can be excluded at trial (the **exclusionary rule**, from court decisions).

### How courts applied it to technology

| Case | Year | Holding | Principle |
|---|---|---|---|
| ***Olmstead v. U.S.*** | 1928 | Wiretapping phone lines **outside** the home isn't a search (no physical trespass) | Privacy tied to **property**. Justice Brandeis dissented: the Constitution protects "the right to be let alone" |
| ***Nardone v. U.S.*** | 1937 | The Communications Act of 1934 bans federal agents from using wiretap evidence | Congress, not the Court, limited wiretaps first |
| ***Katz v. U.S.*** | 1967 | Bugging a **public phone booth** is a search | The Fourth Amendment **"protects people, not places."** Test: **reasonable expectation of privacy** |
| ***Smith v. Maryland*** / ***U.S. v. Miller*** | 1979 / 1976 | Numbers you dial, and bank records, aren't protected | **Third-party doctrine:** no expectation of privacy in information you **voluntarily give to a third party** |
| ***Kyllo v. U.S.*** | 2001 | Using a **thermal imager** on a home is a search | Technology that reveals inside the home needs a warrant |
| ***U.S. v. Jones*** | 2012 | Attaching a **GPS tracker** to a car is a search | Long-term location tracking is different |
| ***Riley v. California*** | 2014 | Police need a **warrant to search a phone** seized at arrest | Phones hold "the privacies of life" |
| ***Carpenter v. U.S.*** | 2018 | Police need a **warrant** to get historical **cell-site location data** | Third-party doctrine doesn't automatically apply to digital records |

**Statutes on wiretapping:**
- **Title III of the Omnibus Crime Control and Safe Streets Act (1968):** police may wiretap with a **court order** for serious crimes.
- **Electronic Communications Privacy Act (ECPA, 1986):** extends protection to email and cell phones; allows **roving wiretaps** (following a person across phones); includes the **Stored Communications Act**.
- **CALEA (1994):** phone networks must be designed so authorized wiretaps are possible.
- **Foreign Intelligence Surveillance Act (FISA, 1978):** created the secret **FISA court (FISC)** to approve surveillance of **foreign powers and their agents** on a lower standard than criminal warrants. Passed after the Church Committee revealed abuses (see Operation Shamrock).

### Modern digital surveillance and the Fourth Amendment

- **Third-party doctrine vs. the cloud:** nearly all digital data (email, location, search history) is held by companies. Read literally, *Smith* and *Miller* would leave it all unprotected. *Carpenter* started to limit that.
- **Bulk vs. targeted:** the Amendment assumes searches of **particular** people and places; bulk collection of everyone's records is the modern "general warrant."
- **Open questions:** real-time tracking, **geofence warrants** (all phones near a crime scene; courts are split), **tower dumps**, **purchasing data from brokers** (agencies buying what they'd need a warrant to demand), facial recognition in public, and foreign-intelligence collection that sweeps in Americans.

---

## 5. Covert Government Surveillance

### Operation Shamrock (1945–1975)

- After WWII, the major telegraph companies (**Western Union, RCA Global, ITT World Communications**) secretly gave the Army, and later the **NSA**, copies of **essentially all international telegrams** entering or leaving the U.S.
- No warrants, no law authorizing it; at its peak the NSA analyzed about **150,000 messages a month**.
- Exposed in **1975** by the **Church Committee** (Senate investigation of intelligence abuses), along with related programs that watched **antiwar activists and civil rights leaders** (Operation Minaret).
- **Influence:** directly led to **FISA (1978)** and the **FISA court**, the idea that foreign-intelligence surveillance needs **judicial oversight**, and permanent congressional intelligence committees.

### Carnivore (late 1990s–early 2000s)

- An **FBI packet sniffer** installed at **internet service providers** to capture a suspect's email and internet traffic under a court order.
- **Controversy:** it ran inside the ISP, so it had access to **all customers' traffic**; the FBI said it filtered only the target, but the public had to trust the FBI's software; ISPs objected.
- Renamed **DCS1000**, then **abandoned** (around 2005) in favor of commercial tools and ISP cooperation.
- **Influence:** first big public debate about **internet surveillance**; raised the question of whether you can trust a system that **sees everything but promises to look at only some**. The same argument returned with PRISM and bulk collection.

### After 9/11

- **NSA warrantless wiretapping** (the "Terrorist Surveillance Program"): authorized by President Bush after 9/11 without FISA court approval; revealed by the *New York Times* in **2005**.
- **AT&T Room 641A:** whistleblower Mark Klein (2006) revealed an NSA room in an AT&T building in San Francisco copying internet traffic.
- **Total Information Awareness** (DARPA, 2002): a plan to mine all available data to find terrorists; Congress **defunded** it in 2003 after public outcry (parts reportedly moved to other agencies).
- **FISA Amendments Act (2008):** added **Section 702**, legalizing warrantless collection of foreigners' communications from U.S. companies. This became the basis for **PRISM**.

---

## 6. The USA PATRIOT Act

Passed **October 26, 2001**, six weeks after 9/11, with almost no debate (98–1 in the Senate).

**Key provisions:**
- **Pen registers and trap-and-trace** (who you contact) extended to **internet** traffic, with a low standard (relevance to an investigation).
- **Roving wiretaps** for foreign-intelligence investigations.
- **Section 215 ("business records" or "library" provision):** FBI can get "any tangible things" (library, bookstore, medical, phone records) relevant to a terrorism investigation, with a **gag order** on the recipient.
- **"Sneak and peek" warrants:** search a home and delay telling the owner.
- **National Security Letters (NSLs)** greatly expanded: the FBI issues them **itself, without a judge**, to get phone, financial and internet records, with a **gag order**. Tens of thousands per year; a 2007 Inspector General report found widespread misuse.
- Easier **information sharing** between intelligence agencies and law enforcement (tearing down "the wall").
- Broader definition of **domestic terrorism**.

**Effects on privacy and constitutional rights:**
- **Fourth Amendment:** less judicial oversight (NSLs need no judge); low "relevance" standards instead of probable cause; delayed notice.
- **First Amendment:** gag orders silence recipients; library records chill reading and speech.
- **Due process:** secrecy makes it hard to challenge surveillance in court.
- **Section 215** was later secretly used to justify **bulk collection of nearly all Americans' phone records**.
- **Successes claimed:** better intelligence sharing; prosecutions of terror cells. Critics point out few terrorism cases depended on the new powers, and some (Mayfield) went badly wrong.

**What happened next:** most provisions were renewed in 2006 and 2011. After Snowden, the **USA FREEDOM Act (2015)** ended bulk phone-record collection (records stay with phone companies and require specific requests). Section 215 **expired in March 2020**.

**Was it ethical?**
- **Utilitarian case for:** the threat was real and urgent; even a small chance of preventing another attack could justify broad powers.
- **Case against:** passed in **panic**, without reading or debate; benefits unclear; costs fell on **millions of innocent people** and disproportionately on Muslims and Arab Americans; secrecy prevented the public from judging it. **Kantian:** treats all citizens as suspects. **Social contract:** citizens never got to consider the terms. **Rule utilitarian:** a rule that crises justify suspending rights leads to permanent emergency powers.
- A balanced verdict: some response was justified, but the **breadth, secrecy and lack of oversight** made it ethically flawed. Sunset clauses (built in for some provisions) were the right idea.

---

## 7. PRISM and Edward Snowden

### PRISM

- An **NSA program under FISA Section 702** (started 2007) that collected stored communications (email, chats, photos, files) from major U.S. tech companies: **Microsoft, Yahoo, Google, Facebook, YouTube, Skype, AOL, Apple** and others.
- Targets were supposed to be **foreigners abroad**, but communications with Americans were collected "incidentally," and the FBI could later **search that data for Americans** without a warrant ("backdoor searches").

### Snowden's disclosures (June 2013)

- **Edward Snowden**, an NSA contractor (Booz Allen Hamilton), gave journalists (Glenn Greenwald at *The Guardian*, Barton Gellman at *The Washington Post*, Laura Poitras) thousands of classified documents.
- Revealed **PRISM**, the **Section 215 bulk phone-metadata program** (a secret court order requiring Verizon to hand over all call records daily), **upstream** collection tapping internet backbone cables, spying on allied leaders, and efforts to weaken encryption.
- Charged under the **Espionage Act**; fled to Hong Kong, then Russia, which granted him citizenship in 2022.

### How it changed perception and oversight

| Area | Effect |
|---|---|
| **Public awareness** | Most Americans hadn't known the scale of surveillance; polls showed a sharp rise in concern. People were split on whether Snowden was a whistleblower or a traitor |
| **Law** | **USA FREEDOM Act (2015)** ended bulk phone collection, required FISA court to consider outside experts (amici), and declassification of significant opinions |
| **Courts** | *ACLU v. Clapper* (2nd Cir., 2015): bulk collection exceeded Section 215. *U.S. v. Moalin* (9th Cir., 2020): the program was likely illegal and possibly unconstitutional |
| **Tech industry** | Default **encryption** (iPhone 2014, end-to-end messaging); transparency reports; legal fights over government demands |
| **International** | EU court struck down the EU–U.S. **Safe Harbor** data-transfer deal (*Schrems I*, 2015) and its successor **Privacy Shield** (*Schrems II*, 2020) because of U.S. surveillance |
| **Behavior** | Documented **chilling effects**: fewer searches for sensitive terms, self-censorship |
| **Oversight** | Exposed the weakness of a secret court hearing only the government's side and of congressional oversight based on misleading testimony |

### Section 702 today

Section 702 was renewed in 2012, 2018 and 2024 (for two years). Congress couldn't agree on reforms (especially a **warrant requirement for searching Americans' data**), and **Section 702 lapsed on June 12, 2026** for the first time. Collection continues under existing court certifications, reported to run until about **March 2027**, and as of late October 2026 Congress had not reauthorized it.

---

## 8. Fair Information Practices, the Privacy Act, and Data Mining

### Code of Fair Information Practices (1973)

From a U.S. **Department of Health, Education, and Welfare** report (*Records, Computers and the Rights of Citizens*). Five principles:

1. **No secret** personal-data record-keeping systems.
2. People must be able to **find out what information** about them is in a record and how it's used.
3. People must be able to **prevent information collected for one purpose from being used for another** without consent.
4. People must be able to **correct or amend** records about them.
5. Organizations must ensure data is **reliable** for its intended use and **prevent misuse**.

### Privacy Act of 1974

Put a version of the FIPs into law for **federal agencies**:
- Agencies must publish notice of record systems, let people see and correct their records, and not disclose records without consent (with exceptions).

**Limitations (Quinn):**
- Applies **only to federal government** records, not states (mostly) and **not private companies**.
- Covers only "systems of records" **retrieved by a person's name or identifier**, so data organized another way escapes it.
- **No agency enforces it**; agencies largely police themselves, and people must sue.
- The **"routine use" exception** lets agencies share records for purposes "compatible" with the original, which became a loophole for **computer matching** (e.g., comparing federal employees against welfare rolls). The Computer Matching and Privacy Protection Act (1988) added some procedural limits.

### Legal effect in the U.S. vs. Europe

| | United States | Europe |
|---|---|---|
| What followed the FIPs | Privacy Act (government only), then **sector-by-sector** laws (FERPA, HIPAA, VPPA, COPPA, GINA) | **OECD Privacy Guidelines (1980)**, Council of Europe Convention 108 (1981), **EU Data Protection Directive (1995)**, **GDPR (2018)** |
| Coverage | Patchwork; most private-sector data unregulated | **Comprehensive**: government **and** private sector |
| Enforcement | Lawsuits, the FTC for unfair or deceptive practices | Independent **data protection authorities**, large fines |
| View of privacy | Mostly a consumer or market issue | A **fundamental right** (EU Charter) |

The FIPs were an American idea that Europe adopted much more fully.

### Government data mining and profiling

**Examples:**
- **IRS** audit selection by scoring returns.
- **Syndromic surveillance** for outbreaks.
- **Predictive policing** (predicting where crime will occur or who will be involved), e.g., Chicago's "Strategic Subject List."
- **NSA** link analysis of call metadata; **Total Information Awareness**.
- **No-fly and watch lists**; fusion centers combining federal, state and local data.

**Ethical dilemmas:**
- **False positives:** with rare events like terrorism, even accurate systems flag far more innocent people than guilty ones.
- **Presumption of innocence:** everyone becomes a suspect until the data clears them.
- **Bias:** models trained on biased data (past policing) reproduce it, a feedback loop.
- **Exclusion and due process:** people are put on lists without knowing why and can't challenge them.
- **Secondary use and function creep:** data collected for one purpose flows to another.
- **Chilling effect** on lawful speech, association and religion.
- **Accountability:** opaque algorithms make it hard to know who is responsible.
- **But:** real benefits (fraud detection, disease surveillance), so the question is **safeguards**, not all-or-nothing.

---

## 9. National ID, Real ID, and Airport Scanners

### A national identification card

The U.S. has no national ID card, but the **Social Security number** functions as a de facto national identifier (though it was never designed for that, and it's easy to steal).

| For | Against |
|---|---|
| Many democracies have one (most of Europe) | **No evidence** it prevents terrorism; the 9/11 hijackers had valid IDs |
| Harder to forge than current documents; reduces **identity theft** | Becomes a **universal identifier** that makes it easy to link every database (aggregation, mosaic effect) |
| Helps enforce **immigration** and employment law | **Function creep**: needed for more and more ("papers, please") |
| Simplifies verification for **voting, travel, benefits** | **Errors** could lock people out of jobs, travel or benefits; a central database is a **hacking target** |
| Could replace the overused SSN | **Cost**; **historical abuse**: Rwanda's ethnic ID cards were used to identify victims in the 1994 genocide |

**Ethical principles at stake:** **liberty** and **privacy** vs. **security** and **efficiency**; **equality** (burdens on people who lack documents: the poor, elderly, minorities); **trust** in government; **proportionality** (are the benefits proven enough to justify the risks?).

### The Real ID Act (2005)

- Passed after the 9/11 Commission noted hijackers obtained state IDs.
- Sets **federal minimum standards** for state driver's licenses and ID cards: proof of identity, birth date, **Social Security number**, and **lawful status**; a digital photo; machine-readable technology; states keep copies of documents and **share databases**.
- Without a compliant ID (or a passport), you **can't board domestic flights or enter some federal facilities**. After nearly 20 years of delays, enforcement began on **May 7, 2025**.
- **How it changed identity verification:** the state driver's license became a **federally standardized** ID linked through shared databases, so critics call it a **de facto national ID**.
- **Concerns:** state databases of scanned birth certificates and SSNs become targets; burden on people who struggle to get documents; states' rights (many states initially refused to comply); limited security benefit.
- **Trade-off:** defenders say it makes fraudulent IDs harder and the burden is a one-time trip; critics say it creates the national-ID infrastructure Congress never openly approved. A reasonable view is that standardization is defensible, but the **linked databases and document storage** are where the privacy risk is, and they need strong limits.

### Advanced imaging technology (AIT) scanners

TSA began deploying full-body scanners widely in **2007–2010** (and accelerated after the 2009 "underwear bomber").
- Two types: **millimeter-wave** and **backscatter X-ray**.
- Early versions produced **near-nude images** viewed by officers in another room.

**Ethical concerns:**
- **Dignity and bodily privacy:** revealing images (Solove's *exposure*); concerns about images being stored or leaked.
- **Health:** backscatter used low-dose **ionizing radiation**; backscatter machines were **removed in 2013** when the maker couldn't provide privacy software in time.
- **Consent:** the alternative is an **invasive pat-down**, so "opting out" is a penalty.
- **Effectiveness:** a **2015 DHS Inspector General** test reportedly found screeners missed weapons and fake explosives in **95%** of trials. Critics call it **"security theater."**
- **Disparate impact:** **transgender** travelers flagged when the officer's male/female selection doesn't match the body; people with **prosthetics, disabilities** or **religious clothing** subjected to extra searches.
- **Response:** scanners now use **automated target recognition** that shows a **generic outline** with flagged areas instead of the actual body.

---

## 10. Laws Restricting Information Dissemination

| Law | Year | Protects | Limits | Gaps in the digital age |
|---|---|---|---|---|
| **FERPA** (Family Educational Rights and Privacy Act) | 1974 | **Student education records** | Parents (or students 18+ or in college) can see and correct records; schools need **consent** to release them, except "directory information" and some exceptions | Only penalty is losing federal funding (never imposed); **no private lawsuits** (*Gonzaga v. Doe*, 2002); weak coverage of **ed-tech** apps that collect student data |
| **Video Privacy Protection Act (VPPA)** | 1988 | **Video rental and viewing history** | Video providers can't disclose what you watched without consent; $2,500 per violation | Passed after a newspaper published **Robert Bork's** rental history during his Supreme Court nomination. Now applied to **streaming** (Netflix settled in 2012) and websites with tracking pixels, but courts disagree about what counts. Meanwhile, nothing protects your **book, music or search** history the same way |
| **HIPAA** (Health Insurance Portability and Accountability Act) | 1996 (Privacy Rule 2003) | **Health information** held by **covered entities** (providers, insurers, clearinghouses) and their business associates | Limits disclosure; gives patients access; requires security safeguards | Doesn't cover **health apps, fitness trackers, period trackers, consumer DNA companies** or data brokers selling health inferences; "HIPAA-compliant" doesn't mean private |

**Are they sufficient?** Mostly **no**:
- They're **sectoral**: each covers one type of record in one setting; data that's the same in substance (health information in an app vs. a doctor's office) gets different protection.
- They were written for **paper or older technology** (videotapes!).
- **Weak enforcement** (FERPA's penalty has never been used).
- They regulate **disclosure by specific holders**, not **aggregation** or **inference** by data brokers and AI.
- Contrast with **GDPR**, which covers all personal data regardless of sector.

---

## 11. Facial Recognition and the Brandon Mayfield Case

### Police use of facial recognition

Police compare images (surveillance stills, social media) against mugshot or driver's-license databases, or commercial databases like **Clearview AI** (billions of scraped photos).

**Ethical implications:**
- **False positives** lead to **wrongful arrests**: **Robert Williams** (Detroit, 2020, arrested in front of his family for a theft he didn't commit), **Porcha Woodruff** (Detroit, 2023, arrested while eight months pregnant), **Nijeer Parks** (New Jersey). All were Black.
- **Bias:** a 2019 **NIST** study found many algorithms had much higher false-positive rates for **Black and Asian faces** and for women.
- **Mass surveillance:** running every face in a crowd or protest removes anonymity in public and chills **free assembly**.
- **Consent:** most people never agreed to their license photo or social media photos being used.
- **Automation bias:** officers trust the match and skip real investigation.

**How false-positive risk should shape policy:**
- A match is an **investigative lead only**, never **probable cause** for arrest on its own (Detroit adopted this rule in its 2024 settlement with Williams).
- Require **independent corroborating evidence** before arrest.
- **Human review** by trained examiners; avoid suggestive photo lineups built from the match.
- **Accuracy and bias testing** before purchase; minimum quality thresholds for probe images.
- **Disclosure** to defendants when facial recognition was used.
- **Audits, logs and public reporting**; limits or bans on **real-time** mass scanning (San Francisco banned city use in 2019).
- Some argue for **warrants** for searches.

### The Brandon Mayfield case (2004)

- **March 2004:** terrorists bombed commuter trains in **Madrid**, killing 191 people. Spanish police found a **partial fingerprint** on a bag of detonators.
- The **FBI** ran it through its automated fingerprint system (**IAFIS**), which returned candidates including **Brandon Mayfield**, a lawyer in Portland, Oregon, and a **convert to Islam**, whose prints were on file from military service.
- **Three FBI examiners** (and a court-appointed expert) declared a "100% match." **Spanish police disagreed.**
- The FBI secretly **searched his home and office**, tapped his phone (under **FISA** and **PATRIOT Act** authority), and **arrested him as a material witness**; he was held about **two weeks**.
- Spain then matched the print to an **Algerian man, Ouhnane Daoud**. Mayfield was released; the FBI **apologized** and paid **$2 million** (2006).
- The DOJ Inspector General found the FBI's examiners showed **confirmation bias**; Mayfield's **religion** and his having represented a terrorism defendant in a custody case made investigators less willing to doubt the match.

**Lessons:**
- **Technology produces candidates, not answers**: automated matches in huge databases always produce close but wrong matches.
- **Confirmation bias** and **prejudice** can turn a technical error into an injustice.
- **Expanded surveillance powers** (secret searches, material-witness detention) magnify mistakes and make them harder to challenge.
- **Independent review** (the Spanish police) caught the error; **checks and balances** matter.
- Same lessons apply to **facial recognition** today.

---

## 12. Responsibilities and the Security–Privacy Tension

### Should public-sector computer professionals have special responsibilities?

**Yes, arguments:**
- The government has **coercive power** (arrest, prosecution, taxation) that companies don't.
- Citizens **can't opt out** of government systems the way they can quit a service.
- **Scale and sensitivity:** tax, census, criminal, health and immigration records on nearly everyone.
- History shows **misuse** (Census in WWII, IRS under Nixon, Shamrock).
- They hold a **public trust** and serve the public, not just an employer.
- **Legal duties** already exist (Privacy Act, FISA minimization rules).
- **ACM Code:** 1.6 respect privacy; 1.2 avoid harm; 2.3 know and respect the rules (and challenge unethical ones); 3.1 ensure the **public good** is the central concern.

**Counterarguments:**
- **All** computing professionals should protect privacy equally; private companies also hold massive data.
- They must follow lawful orders; the job is to implement policy, not set it.
- Special responsibility raises hard questions about **whistleblowing** (Snowden: hero or lawbreaker?) and proper channels.

**Reasonable conclusion:** yes, a **heightened** responsibility, because of coercive power and the impossibility of opting out. In practice: **minimize** data, build **audit logs** and access controls, **refuse** to build illegal systems, raise concerns through proper channels first, and advocate for oversight.

### The national security vs. privacy tension

Why it's a real dilemma for policymakers and technologists:
- **Both values are legitimate**: the government's first duty is to protect people, and liberty is part of what's being protected.
- **Uncertain benefits, diffuse costs**: it's hard to prove surveillance stopped an attack; the costs (chilling effects, errors, discrimination) are spread across millions of people and hard to see.
- **Secrecy** prevents the public from weighing the trade-off, but publicity can tip off adversaries.
- **The ratchet effect**: emergency powers rarely go away (PATRIOT Act provisions lasted 14+ years).
- **Disparate impact**: costs fall heavily on minorities and dissenters.
- **For technologists**: requests for **backdoors** in encryption (Apple vs. FBI over the San Bernardino iPhone, 2016) can't be limited to "good guys": a weakness for police is a weakness for criminals and foreign governments too.
- **Trust**: overreach (Snowden) damages trust in government and U.S. tech companies worldwide.

**Through the theories:**
- **Utilitarian:** weigh expected lives saved against harm to millions; requires evidence that's often secret.
- **Kantian:** mass surveillance treats every citizen as a suspect, a means to an end.
- **Social contract:** citizens accept some surveillance for security, but only under **transparent, accountable rules** they could consent to.
- **Virtue ethics:** prudence and justice: proportionate, honest, fair measures.

> "Those who would give up essential Liberty, to purchase a little temporary Safety, deserve neither Liberty nor Safety." (Benjamin Franklin, 1755)

**Principles policymakers use:** **necessity**, **proportionality**, **targeted** rather than bulk collection, **judicial oversight**, **sunset clauses**, **transparency** (at least after the fact), and **remedies** for people wrongly targeted.

---

## Key Terms Glossary

| Term | Definition |
|---|---|
| **Solove's Taxonomy of Privacy** | 16 privacy harms in 4 groups: collection, processing, dissemination, invasion |
| **Fourth Amendment** | No unreasonable searches and seizures; warrants need probable cause and particularity |
| **Employee Polygraph Protection Act** | 1988; most private employers can't use lie detectors |
| **Children's Online Privacy Protection Act** | 1998; parental consent to collect data from kids under 13 |
| **Genetic Information Nondiscrimination Act** | 2008; insurers and employers can't use genetic information |
| **USA PATRIOT Act** | 2001; expanded surveillance after 9/11 (Section 215, NSLs, roving wiretaps, sneak and peek) |
| **PRISM Program** | NSA collection from U.S. tech companies under FISA Section 702; revealed by Snowden in 2013 |
| **Foreign Intelligence Surveillance Act (FISA)** | 1978; secret FISA court approves foreign-intelligence surveillance; Section 702 added 2008, lapsed June 2026 |
| **Code of Fair Information Practices** | 1973 HEW: no secret systems, access, no secondary use without consent, correction, reliability and security |
| **Privacy Act of 1974** | FIPs for federal agencies; limited by coverage, self-enforcement, "routine use" |
| **Data mining** | Searching large datasets for patterns |
| **Profiling** | Using data patterns to classify or predict individuals |
| **Real ID Act** | 2005; federal standards for state IDs; enforced since May 2025 |
| **Facial recognition** | Matching faces to identities; higher error rates for some groups |
| **Carpenter v. United States** | 2018; warrant needed for historical cell-site location data |
| **Brandon Mayfield case** | 2004; FBI wrongly matched his fingerprint to the Madrid bombing |
| **Operation Shamrock** | 1945–1975; telegraph companies gave NSA copies of international telegrams |
| **Carnivore Surveillance System** | FBI internet packet sniffer at ISPs, late 1990s; abandoned |
| **National Security Letters** | FBI demands for records without a judge, with gag orders |
| **HIPAA** | 1996; health information held by providers and insurers |
| **FERPA** | 1974; student education records |
| **Video Privacy Protection Act** | 1988; video rental/viewing history (after Bork) |
| **Syndromic surveillance systems** | Public-health monitoring of symptoms and sales to detect outbreaks |
| **Do Not Call Registry** | 2003; blocks telemarketing calls |
| **CALM Act** | 2010; TV ads can't be louder than programs |
| **Advanced imaging technology scanners** | Airport full-body scanners; now show generic outlines |
| **Ethics of surveillance** | Weighing security against privacy, dignity, equality and trust |
| **Civil liberties** | Freedoms protected from government interference (speech, assembly, privacy, due process) |
| **Digital privacy** | Privacy of electronic data and communications |
| **Government oversight** | Courts, Congress, inspectors general and the public checking government power |

---

## One-Page Summary

| Topic | Remember |
|---|---|
| Solove | Collection · processing · dissemination · invasion (16 harms); harm without secrets |
| EPPA / COPPA / GINA | No polygraphs (private employers) · parental consent under 13 · no genetic discrimination (health insurance, jobs) |
| Census / IRS | WWI draftees, WWII Japanese American internment · Nixon, browsing, 2013, IRS–ICE (blocked 2025–26) |
| Fourth Amendment | Unreasonable searches; probable cause; particularity |
| Case timeline | Olmstead (trespass) → Katz (expectation of privacy) → Smith/Miller (third party) → Kyllo → Jones → Riley → Carpenter |
| Shamrock | NSA got all international telegrams 1945–75 → Church Committee → FISA |
| Carnivore | FBI sniffer at ISPs; "trust us" problem |
| PATRIOT Act | §215, NSLs, roving wiretaps, sneak and peek; USA FREEDOM 2015 ended bulk collection |
| PRISM / Snowden | 702 collection from tech companies; bulk metadata; encryption, Schrems, reforms |
| FIPs / Privacy Act | 5 principles; federal only, self-enforced, routine-use loophole; Europe → OECD, Directive, GDPR |
| Data mining | False positives, bias, due process, function creep |
| National ID / Real ID | Security, efficiency vs. universal identifier, errors, abuse; Real ID enforced May 2025 |
| FERPA / HIPAA / VPPA | Sectoral, outdated, weak enforcement, gaps (apps, brokers) |
| AIT scanners | Dignity, health, coerced consent, effectiveness, transgender/disability impact; now generic outline |
| Facial recognition | False arrests (Williams); bias (NIST); match = lead, not probable cause |
| Mayfield | Database match + confirmation bias + secret powers = wrongful detention |
| Public-sector professionals | Heightened duty: coercive power, can't opt out |
| Security vs. privacy | Necessity, proportionality, targeting, oversight, sunsets, transparency |

---

## Sources for recent developments

- IRS–ICE data sharing: [Appeals Court Upholds Block on IRS-ICE Taxpayer Data Sharing Agreement (CPA Practice Advisor, Sept 2026)](https://www.cpapracticeadvisor.com/2026/09/09/appeals-court-upholds-block-on-irs-ice-taxpayer-data-sharing-deal/189889/)
- Section 702 lapse: [Strauss Center, FISA's Section 702: What's Next After Lapse?](https://www.strausscenter.org/?p=43323) · [Brennan Center, Section 702 2026 Resource Page](https://www.brennancenter.org/our-work/research-reports/section-702-foreign-intelligence-surveillance-act-fisa-2026-resource-page) · [Washington Times, May 7, 2026](https://www.washingtontimes.com/news/2026/may/7/fisa-spy-law-snagged-nearly-two-decade-fight-feds-snooping-americans/)
