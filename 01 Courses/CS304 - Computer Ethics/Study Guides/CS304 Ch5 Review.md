---
course: CS304
chapter: 5
topic: Information Privacy
tags: [CS304, ethics, privacy, exam-prep, review]
---

# CS304 Ch5 Review: Information Privacy

A read-through review of Quinn Chapter 5. No questions here, just the material explained. For practice, use [[CS304 Ch5 Prep]], which answers every question on the instructor's review sheet.

> [!summary] If you only have 10 minutes
> Read **The Big Picture**, the **natural vs. prudential right** section, the **opt-in vs. opt-out** table, the **mosaic effect**, and the **backlash cases** (Cambridge Analytica and Beacon). Those sit under almost every review question.

---

## The Big Picture

The chapter tells one story:

1. **What privacy is and why it matters.** Privacy gives people control over who can access them and their information. It has real benefits and some real costs.
2. **Is it a natural right?** Warren and Brandeis said yes ("the right to be let alone"). Thomson argued it's really a bundle of other rights. Quinn's conclusion: privacy is a **prudential right** that rational people would agree to grant one another.
3. **Information leaks out everywhere.** Public records, social media, loyalty cards, RFID, cookies, apps, cameras and scanners each reveal a little.
4. **Data mining combines the little pieces** into profiles that reveal far more than anyone chose to share (the **mosaic effect**, **re-identification**).
5. **Business model:** collecting and predicting behavior became the core of the online economy (**surveillance capitalism**).
6. **Responses:** consent models (**opt-in vs. opt-out**), law (**GDPR**), professional ethics (**ACM Code**), and consumer backlash.

```
Definition & value of privacy  →  Is it a right? (natural vs. prudential)
        ↓
Disclosure (public records, social media, RFID, cookies, apps, cameras)
        ↓
Data mining (secondary use, profiling, mosaic effect, re-identification)
        ↓
Surveillance capitalism  →  Responses (consent, GDPR, ACM Code, backlash)
```

---

## 1. Perspectives on Privacy

### Defining privacy

Quinn defines privacy as **a social arrangement that gives individuals some control over who can access their physical selves and their personal information.** It's often described as a **zone of inaccessibility** around a person.

Privacy is about **access and control**, not total secrecy. You share medical details with your doctor but not your employer; the violation happens when information moves outside the context you intended.

You can lose privacy in three ways:
- Someone **observes** you (surveillance).
- Someone **learns** information about you (disclosure).
- Someone **intrudes** on your space or decisions.

### Benefits and harms of privacy

| Benefits | Harms |
|---|---|
| **Individual growth**: room to make mistakes and develop | Can be a **cover for illegal or immoral acts** (abuse, fraud) |
| **Individual responsibility**: you own your choices | Puts the **burden of care on the family**, which may not be able to carry it |
| **Freedom to be yourself** without constant judgment | Can **hide dysfunctional families** from people who could help |
| **Intellectual and spiritual growth** (time alone to think) | People on the **margins can be ignored** because no one sees them |
| Makes **intimate relationships** possible: closeness depends on sharing things you share with no one else | |

Most privacy in history wasn't chosen: it came from distance, cities and anonymity. Modern technology has removed much of that "accidental" privacy.

### Privacy and trust

In a small village everyone knows everyone, so there's little privacy but trust is easy. Modern life is the reverse: we live among strangers, which gives us more privacy, but we still have to **trust** strangers (pilots, doctors, online sellers, drivers).

So we replace personal knowledge with **reputation** and **credentials**: licenses, background checks, credit scores, online ratings. That requires disclosing information. **Privacy and trust pull against each other**: trust needs some information to flow, privacy limits the flow.

### Anonymity

**Anonymity** means acting without your identity being known. It's related to privacy but different: privacy controls *what* is known about you; anonymity separates actions from *who* did them.

| Anonymity helps | Anonymity harms |
|---|---|
| Whistleblowers, dissidents, abuse victims seeking help | Harassment, trolling and threats without accountability |
| Free speech and honest feedback | Fraud and crime |
| Protects people from retaliation | Undermines **trust** and **reputation** systems |

Online, true anonymity is harder than it looks: IP addresses, device fingerprints and writing style can **re-identify** people.

---

## 2. Is Privacy a Natural Right?

### Arguments that it is

- **Property rights origin:** laws against eavesdropping and "peeping toms" go back centuries ("a man's home is his castle"). Privacy grows out of the right to control your property and body.
- **Warren and Brandeis, "The Right to Privacy" (1890, *Harvard Law Review*):** written in response to newspaper gossip and the new portable (Kodak) camera. They argued for a **right "to be let alone"**: a right to control the publication of facts about your private life, separate from property rights.
- Privacy is needed for **autonomy and dignity**, which suggests it's inherent to being a person.

### Arguments that it isn't

- **Judith Jarvis Thomson:** every privacy violation is also a violation of **some other right** (property, bodily security, a promise of confidentiality). Privacy isn't a distinct right; it's a **cluster** of other rights. So it can't be a fundamental natural right on its own.
- Privacy **varies greatly between cultures** and eras, which is hard to square with something that is natural and universal.
- Privacy must be **balanced** against other goods (security, public health, a free press), which suggests it's limited, not absolute.

### Quinn's conclusion: a prudential right

Privacy is best seen as a **prudential right**: rational people would agree to give one another some privacy because the **benefits outweigh the harms** (a [[Social Contract Theory|social contract]] argument). It's important, but it can be limited when it conflicts with other legitimate interests.

> [!tip] Same move as Chapter 4
> In Chapter 4, Quinn concluded that intellectual property is a **limited prudential right**, not a natural right. He reaches the same conclusion about privacy.

---

## 3. Secret Monitoring: Applying the Theories

Quinn's case is a family that hides a camera to watch their babysitter. The same reasoning applies to an employer secretly installing monitoring software (keystroke logging, screen capture, hidden cameras).

| Theory | Analysis | Verdict on secret monitoring |
|---|---|---|
| **[[Kantianism]]** | Monitoring in secret treats the person **merely as a means**: they can't consent to something they don't know about. The universalized maxim ("monitor people secretly when it suits you") would destroy trust and the reasonable expectations that employment rests on | **Wrong** |
| **[[Act Utilitarianism\|Act utilitarianism]]** | Weigh actual consequences. Benefits: may catch theft or misconduct, peace of mind. Harms: if discovered, loss of trust, morale, resignations, lawsuits. If never discovered and nothing bad is found, the harm seems small | Could be **justified** in a specific case, which is a known weakness of act utilitarianism |
| **[[Rule Utilitarianism\|Rule utilitarianism]]** | If secret monitoring were the general rule, everyone would assume they're watched: less trust, more stress, less creativity, worse relationships at work | **Wrong** |
| **[[Social Contract Theory\|Social contract]]** | Rational people would agree to *announced*, reasonable monitoring (logged work accounts) but not to hidden surveillance. Employees reasonably expect some privacy | **Wrong** |
| **[[Virtue Ethics]]** | Secret monitoring shows **distrust** and **dishonesty**; a good employer is honest, fair and respectful. Disclosed monitoring with a clear purpose is more consistent with good character | **Wrong** |

**Takeaway:** almost every theory condemns *secret* monitoring. The alternative most theories accept is **transparent** monitoring: tell people what is monitored, why, and how the data is used.

---

## 4. Information Disclosure

### Public records

Information collected by government and open to the public: **birth, marriage, divorce and death records; property ownership and value; court and arrest records; voter rolls; professional licenses; campaign contributions.**

They were always "public," but used to require a trip to the courthouse (**practical obscurity**). Once digitized and searchable online, they're easy to collect at scale. **Data brokers** and people-search sites combine them into dossiers.

### Information held by private organizations

| Source | What it reveals |
|---|---|
| **Social media** | Posts, photos, friends, check-ins, tags by *other people*, and things you didn't post but can be inferred (likes predict personality, orientation, politics) |
| **Loyalty / rewards cards** | Every purchase linked to your identity, in exchange for discounts |
| **Enhanced 911** | Cell phones must report their location to emergency services, so the location data exists |
| **Body scanners** | Airport millimeter-wave and backscatter scanners produced revealing images (now replaced by generic outlines); retail scanners measure your body for clothing fit |
| **RFID tags** | Small chips that broadcast an ID to any nearby reader, often without the person knowing; in products, passports, transit and ID cards, pets, even implanted in people |
| **Cars** | Event data recorders ("black boxes"), telematics (OnStar), and connected-car data shared with insurers and brokers |
| **Medical records** | Increasingly electronic, shared among providers, insurers and apps |
| **Cookies** | Small files a website stores in your browser to recognize you; **third-party cookies** let ad networks track you across sites |
| **Flash cookies** | Stored by Adobe Flash outside the browser, so clearing cookies didn't remove them; used to **"respawn"** deleted cookies. Flash ended in 2020, but successors include **supercookies** and **browser fingerprinting** |
| **Mobile apps** | Location, contacts, photos, microphone and usage data, often shared with third parties and **data brokers** |
| **Facial recognition** | Matches faces in photos or video to identities; companies like **Clearview AI** scraped billions of images; misidentifications have led to wrongful arrests |

### Why these technologies challenge traditional expectations

- **Invisible:** RFID, cookies and app tracking happen without a visible signal.
- **Persistent:** data is stored indefinitely and resurfaces later.
- **Linkable:** a unique ID ties scattered facts into one profile.
- **Collected by default:** opting out takes effort, if it's possible at all.
- **Collected about you by others:** friends tag you, upload your contacts, or post your photo.
- **Public spaces stop being anonymous:** facial recognition and license-plate readers end "being lost in a crowd."

Traditional privacy assumed you knew when you were being observed. These technologies remove that assumption.

---

## 5. Data Mining

### What it is

**Data mining** is searching large datasets for patterns, often to predict behavior. It powers recommendations, fraud detection, credit scoring, ad targeting and political campaigns.

### Key concepts

| Term | Meaning |
|---|---|
| **Secondary use** | Using information for a purpose other than the one it was collected for (your pharmacy purchases used to target ads or set insurance prices) |
| **Collaborative filtering** | Predicting your preferences from people similar to you ("customers who bought this also bought…") |
| **Profiling** | Building a model of a person, or sorting people into categories, from their data |
| **Targeted advertising** | Showing ads based on your profile |
| **Microtargeting** | Very narrow targeting of small groups or individuals, especially with tailored political messages |
| **Social network analysis** | Using who you're connected to, to infer things about you (and to reach your friends) |
| **Data brokers** | Companies (Acxiom, Experian, LexisNexis) that buy, combine and sell personal data, usually without the people involved knowing |
| **Information ownership** | Who owns data about a transaction: you, the business, or both? Both parties took part, which is why the question is hard |

### The mosaic effect

**Individually harmless pieces of information can be combined to reveal something sensitive** that none of them reveals alone, like tiles forming a picture.

- Your ZIP code, birth date and sex are each harmless. Together they identify about **87%** of Americans (Latanya Sweeney's research). Sweeney used them to find the Massachusetts governor's medical record in an "anonymized" dataset.
- The ACM Code warns about this directly: **merging data collections can compromise privacy** protections the original collections had.

### Re-identification

Linking supposedly anonymous data back to real people.
- **AOL (2006)** released "anonymized" search logs; reporters identified user No. 4417749 by name from her searches.
- **Netflix Prize (2006–2009)**: researchers re-identified users by matching anonymous movie ratings to public IMDb reviews. A planned second contest was cancelled after a lawsuit.

### Beneficial vs. harmful outcomes

| | Beneficial | Harmful |
|---|---|---|
| **Business** | Fraud detection; useful recommendations; better inventory and pricing; medical research | **Target** predicted a teenager's pregnancy from her purchases and sent baby coupons before her family knew; price discrimination; credit or insurance denials from opaque profiles; discrimination by proxy (ZIP code standing in for race) |
| **Politics** | Get-out-the-vote efforts reaching unengaged citizens; more efficient campaigns | **Cambridge Analytica**; manipulative psychographic ads; different voters shown contradictory messages; echo chambers and polarization; voter suppression targeting |

The same technique can serve or exploit people. What matters is **consent, purpose, transparency and fairness**.

---

## 6. Consent: Opt-In vs. Opt-Out

| | **Opt-in** | **Opt-out** |
|---|---|---|
| Default | **No** sharing unless you agree | Sharing **happens** unless you object |
| Who has to act | The company has to persuade you | You have to find the setting and refuse |
| Who prefers it | Privacy advocates | Most businesses (default sharing yields far more data) |
| Effect of inertia | Protects people who never read the policy | Most people never change defaults, so most data gets shared |

**Which is more ethical? Opt-in.**
- It respects **autonomy** and makes consent **real**: silence isn't agreement.
- **Kantian:** opt-out relies on inertia and inattention, treating people as means.
- **Social contract:** a rational person wouldn't agree to share data they don't know is being shared.
- **Utilitarian:** opt-in may reduce some benefits (personalization, free services), but it prevents harm and preserves trust.

**Informed consent** means the person understands **what** is collected, **why**, **with whom** it's shared and the **risks**, and agrees freely. **Digital consent** is often not informed in practice: long policies, "I agree" checkboxes, and **dark patterns** that steer you toward sharing.

---

## 7. Surveillance Capitalism (Shoshana Zuboff)

From Zuboff's *The Age of Surveillance Capitalism* (2019).

**Core idea:** surveillance capitalism claims **human experience as free raw material** to be turned into behavioral data.

| Term | Meaning |
|---|---|
| **Behavioral surplus** | Data beyond what's needed to improve the service, collected and used for prediction |
| **Prediction products** | Models forecasting what you'll do, feel or buy |
| **Behavioral futures markets** | Advertisers and others buy those predictions |
| **Instrumentarian power** | Power that comes from **modifying behavior** (nudges, notifications, game mechanics) to make predictions come true |

**History:** Google discovered after 2000 that search data could target ads, then Facebook and others adopted the model. Zuboff's example of behavior modification: **Pokémon Go** steering players to sponsored locations.

**Ethical and social implications:**
- **Autonomy:** behavior is manipulated, not just predicted.
- **Consent:** extraction happens without meaningful knowledge or agreement.
- **Asymmetry of knowledge and power:** companies know everything about users; users know almost nothing about the companies.
- **Democracy:** the same tools can manipulate voters (Cambridge Analytica).
- **"You are not the customer":** users are the raw material; advertisers are the customers.
- **Inequality:** wealth and power concentrate in a few firms.

**Critiques:** some argue the effect of targeted ads is overstated; users receive free services in exchange; and the problem may be specific practices, not capitalism itself.

---

## 8. Consumer Backlash Cases

| Case | What happened | Lesson |
|---|---|---|
| **Lotus MarketPlace: Households** (1990) | Planned CD with names, addresses and estimated income of ~120 million Americans | ~30,000 complaints killed it before release. Organized public objection works |
| **Facebook Beacon** (2007) | Purchases on partner sites (Blockbuster, Fandango, Overstock) were broadcast to friends' News Feeds; **opt-out**. Spoiled gifts, such as an engagement ring | Opt-out sharing of private activity violates expectations. Class action settled for $9.5M; Beacon shut down in 2009 |
| **Netflix Prize** (2006–2009) | "Anonymous" ratings re-identified | Anonymization is weaker than it seems |
| **Target pregnancy prediction** (reported 2012) | Purchases predicted pregnancy | Inferences can reveal what people never disclosed |
| **Cambridge Analytica** (exposed 2018) | Aleksandr Kogan's personality-quiz app was installed by ~270,000 users, but harvested data on **up to 87 million** of their Facebook friends. Cambridge Analytica used it for political **psychographic profiling** and microtargeting. Exposed by whistleblower Christopher Wylie | Friends can't consent for you; third-party access needs strict limits; data mining threatens democracy. **FTC fined Facebook $5 billion** (2019); Cambridge Analytica shut down |
| **Strava heatmap** (2018) | Public fitness data revealed locations of secret military bases | Aggregated data has a mosaic effect, even when each user shares "harmless" runs |

**Lessons:**
1. **Default to opt-in** for anything that broadcasts or shares personal activity.
2. **Respect context**: data shared for one purpose shouldn't be used for another.
3. **Consent can't be given on behalf of others** (friends' data).
4. **Anonymization isn't a guarantee.**
5. **Transparency up front** prevents backlash later; trust, once lost, is expensive.
6. **Public pressure works**: backlash killed MarketPlace, Beacon and others.

---

## 9. Regulations and Professional Codes

### GDPR (General Data Protection Regulation)

EU law, in effect since **May 25, 2018**. Applies to **any organization handling EU residents' data**, wherever the organization is located.

**Principles:**
1. Lawfulness, fairness and **transparency**
2. **Purpose limitation** (no secondary use without a legal basis)
3. **Data minimization**
4. Accuracy
5. **Storage limitation**
6. Integrity and confidentiality (security)
7. **Accountability**

**Rights of individuals:** access their data; correct it; **erasure ("right to be forgotten")**; restrict processing; **data portability**; object to processing; not be subject to purely automated decisions with significant effects.

**Consent** must be **freely given, specific, informed and unambiguous**: effectively **opt-in** (no pre-checked boxes).

**Enforcement:** breaches must be reported within **72 hours**; fines up to **€20 million or 4% of global annual revenue**, whichever is higher (e.g., Meta's €1.2 billion fine in 2023 over EU-to-US data transfers).

### ACM Code of Ethics

**Principle 1.6: Respect privacy.** Computing professionals should:
- Use personal information only for **legitimate ends**, without violating individuals' rights.
- Take precautions against **re-identification** of anonymized data and unauthorized collection.
- Ensure data is **accurate**, know where it came from, and **protect it** from unauthorized access.
- Establish **transparent policies** so people understand what is collected and why, give **informed consent**, and can **review, correct and delete** their data.
- Collect **only the minimum** necessary.
- Define and communicate **retention and disposal** periods.
- **Not use data for other purposes** without consent (no unconsented secondary use).
- Take special care when **merging data collections** (the mosaic effect).

Related: **1.7 Honor confidentiality**; **2.9 Design and implement systems that are robustly and usably secure**; **1.2 Avoid harm**.

**How they compare:** GDPR is **law** with enforcement and fines. The ACM Code is **professional ethics**: it guides individual engineers' choices and goes beyond what law requires. They share the same core ideas: consent, purpose limitation, minimization, transparency, accountability.

---

## 10. Corporate Responsibility, Transparency and Individual Responsibility

### What companies owe users

- **Collect only what's needed** (minimization) and **keep it only as long as needed.**
- **Get informed, opt-in consent**, especially for sensitive data and secondary use.
- **Be transparent**: plain-language policies, notice of changes.
- **Secure the data** (encryption, access control) and **notify promptly** after breaches.
- **Don't sell or share** without consent; **vet third parties** (the Cambridge Analytica lesson).
- **Give users control**: access, correction, deletion, portability.
- **Prevent re-identification** before releasing "anonymized" data.
- **Be accountable**: audits, privacy-by-design, someone responsible.

### Transparency and trust

**Transparency** means people can see what data is collected, how it's used and who gets it. **Accountability** means someone answers for misuse. Together they build **trust**, and trust becomes a company's **reputation**.

- Transparency makes **informed consent possible**: you can't consent to what you can't see.
- It lets users, regulators and journalists **check** company behavior.
- Companies that are transparent up front avoid backlash; hidden practices that come to light (Beacon, Cambridge Analytica) destroy trust quickly.
- Limitation: transparency alone isn't enough if policies are unreadable or users have no real alternative.

### How much is the individual's responsibility?

| Individuals should | But individual responsibility is limited because |
|---|---|
| Use privacy settings, strong passwords, 2FA | Policies are long and deliberately confusing; no one can read them all |
| Think before posting; limit app permissions | Data is collected **about** you by others (tags, contacts, data brokers) |
| Use privacy tools (blockers, encrypted messaging) | Opting out of major platforms can mean opting out of work, school and social life |
| Opt out of data brokers where possible | Power and knowledge are heavily one-sided (surveillance capitalism) |
| | Invisible collection (RFID, fingerprinting) can't be avoided by being careful |

**Balanced view:** individuals have a duty of reasonable care, but **most of the responsibility belongs with those who collect and profit from the data**, backed by regulation. Putting all the burden on individuals is like blaming pedestrians for unsafe cars.

---

## 11. Private Citizens vs. Public Figures

| | Private citizen | Public figure |
|---|---|---|
| Expectation of privacy | High | Lower, for matters related to their **public role** |
| Why | Didn't seek attention | Chose public life; public has a legitimate interest in how power is used |
| Legal standard (defamation) | Show negligence | Must show **actual malice** (*New York Times v. Sullivan*, 1964) |
| What stays private | Nearly everything | Medical matters, family and children, and things unrelated to their public role (unless relevant to fitness for office) |

Gray areas:
- **Limited-purpose public figures**: public only for one issue or event.
- **Involuntary public figures**: people who go **viral**. They didn't choose fame, yet face mass attention and **doxxing**.
- **Children of public figures** didn't choose public life at all.

Test: is the information **newsworthy** and **related to the person's public role**, or just curiosity?

---

## 12. AirTags and Banning Tools

### How Apple AirTags can be abused

AirTags (2021) are coin-sized trackers that report their location through the **Find My network** of nearby Apple devices worldwide. Intended for keys and luggage.

**Abuse:**
- **Stalking**: slipped into a victim's bag, coat or car to track them in real time.
- **Car theft**: hidden on cars to follow them home and steal them later.
- Cheap, tiny, long battery life, and they work almost anywhere people carry iPhones.

**Responses:**
- Apple added **unwanted-tracker alerts** on iPhones and a **sound** when an AirTag is away from its owner.
- Released a **Tracker Detect** app for Android (2021).
- Apple and Google created a **cross-platform standard** so both iOS and Android alert users to unknown trackers from any manufacturer (rolled out in 2024).
- Victims filed a **class action lawsuit** arguing Apple's safeguards were inadequate.

**Ethical lesson:** designers must anticipate **misuse**, not only intended use (ACM 1.2, avoid harm). Safety features were largely added **after** the harm appeared.

### Why banning tools usually fails

1. **Dual use**: most tools have legitimate and harmful uses (trackers for luggage or stalking; monitoring apps for parents or abusers; encryption for privacy or crime). A ban hurts legitimate users.
2. **Software is easy to copy and rewrite**: once code exists, it spreads, and anyone with skill can rebuild it.
3. **Jurisdiction**: a ban in one country doesn't stop development or downloads elsewhere.
4. **Enforcement is hard**: it drives the tools **underground**, out of sight of regulators.
5. **Defining the tool is hard**: bans are either too broad (catching legitimate software) or easily evaded with a small change.
6. **Code has been treated as speech** in U.S. courts (*Bernstein v. U.S. Department of Justice*), which limits bans.
7. **History**: encryption export controls (the "crypto wars") and attempts to ban DVD-decryption software (DeCSS) didn't stop the spread.

**Better approaches:** regulate the **conduct** (stalking and unauthorized-surveillance laws); require **safety-by-design** (tracker alerts); hold sellers accountable for **marketing** misuse (the FTC **banned SpyFone** from the surveillance business in 2021); educate potential victims.

---

## Key Terms Glossary

| Term | Definition |
|---|---|
| **Privacy** | Control over who can access your physical self and personal information |
| **Privacy zones** | A "zone of inaccessibility" around a person; areas of life (home, body, intimate relationships) where people reasonably expect not to be observed |
| **Anonymity** | Acting without your identity being known |
| **Warren and Brandeis** | 1890 article; privacy as "the right to be let alone" |
| **Public records** | Government records open to the public (property, courts, births, marriages) |
| **Information disclosure** | Revealing personal information, voluntarily or not |
| **Data brokers** | Companies that collect, combine and sell personal data |
| **RFID tags** | Chips that broadcast an ID to nearby readers, often unnoticed |
| **Cookies** | Files websites store in your browser to recognize you |
| **Flash cookies** | Flash-stored cookies that survived browser clearing and could respawn deleted cookies |
| **Body scanners** | Airport or retail scanners that image the body |
| **Facial recognition** | Identifying people from images of their faces |
| **Data mining** | Searching large datasets for patterns |
| **Secondary use** | Using data for a purpose other than the original one |
| **Collaborative filtering** | Predicting preferences from similar users |
| **Profiling** | Building a model of a person from their data |
| **Targeted advertising** | Ads based on your profile |
| **Microtargeting** | Tailored messages to very narrow groups, especially in politics |
| **Social network analysis** | Inferring things about people from their connections |
| **Information ownership** | Who owns data about a transaction |
| **Opt-in** | No sharing unless you agree |
| **Opt-out** | Sharing unless you object |
| **Informed consent** | Agreement based on understanding what, why, with whom and the risks |
| **Digital consent** | Consent given online, often by click-through, often not truly informed |
| **Re-identification** | Linking "anonymous" data back to real people |
| **Mosaic effect** | Combining harmless facts reveals sensitive information |
| **Surveillance capitalism** | Zuboff: turning human experience into behavioral data for prediction and profit |
| **GDPR** | EU data protection law (2018): opt-in consent, user rights, large fines |
| **Transparency** | People can see what is collected and how it's used |
| **Accountability** | Someone answers for misuse |
| **Trust** | Willingness to rely on others; requires some information |
| **Reputation** | Accumulated trust (or distrust) from past behavior |
| **Cambridge Analytica** | Harvested up to 87M Facebook users' data for political profiling (2018) |
| **Facebook Beacon** | Opt-out broadcasting of purchases to friends (2007) |
| **Shoshana Zuboff** | Author of *The Age of Surveillance Capitalism* (2019) |

---

## One-Page Summary

| Topic | Remember |
|---|---|
| Privacy | Control over access to yourself and your information; zone of inaccessibility |
| Benefits / harms | Growth, freedom, intimacy · cover for wrongdoing, hidden dysfunction, burden on family |
| Natural right? | For: property roots, Warren & Brandeis "let alone." Against: Thomson (cluster of other rights), cultural variation. Quinn: **prudential right** |
| Privacy & trust | Strangers → need reputation and credentials → need disclosure |
| Secret monitoring | Kant, rule util, social contract, virtue: wrong. Act util: maybe. Answer: transparency |
| Disclosure sources | Public records, social media, loyalty cards, E911, RFID, cookies, flash cookies, apps, cars, scanners, facial recognition |
| Data mining | Secondary use, collaborative filtering, profiling, microtargeting, social network analysis |
| Mosaic effect | Harmless pieces → sensitive whole (ZIP + DOB + sex ≈ 87%) |
| Re-identification | AOL search logs, Netflix Prize |
| Opt-in vs. opt-out | Opt-in is more ethical: real consent, no exploitation of inertia |
| Zuboff | Behavioral surplus → prediction products → behavioral futures markets; instrumentarian power |
| Backlash cases | MarketPlace, Beacon, Netflix, Target, Cambridge Analytica ($5B FTC), Strava |
| GDPR | 7 principles; rights incl. erasure and portability; opt-in consent; 72-hour breach notice; 4% fines |
| ACM 1.6 | Legitimate ends, minimization, consent, transparency, no secondary use, care when merging data |
| Responsibility | Individuals: reasonable care. Collectors: most of the burden |
| Public figures | Lower expectation for public-role matters; actual malice; private zones remain |
| AirTags | Stalking and car theft; alerts and cross-platform standard added afterward |
| Banning tools | Dual use, easy to copy, jurisdiction, underground, code as speech → regulate conduct instead |
