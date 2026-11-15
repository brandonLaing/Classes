---
course: CS304
chapter: 5
topic: Information Privacy
source: Chapter 5 Review Questions (instructor handout)
tags: [CS304, ethics, privacy, exam-prep]
---

# CS304 Ch5 Prep: Information Privacy

**Covers:** Quinn Chapter 5 (Information Privacy)
**Source:** Chapter 5 Review Questions (instructor handout), all 18 questions in the handout's order, plus a key-term drill
**Read first:** [[CS304 Ch5 Review]] explains everything referenced here.

> [!tip] How to use this note
> Every answer is hidden in a collapsed callout. Answer out loud or on paper **before** you expand it. For ethics essay questions, a strong answer has three parts: **define** the concept, **give an example or case**, and **evaluate** it with at least one ethical theory ([[Kantianism]], [[Act Utilitarianism|utilitarianism]], [[Social Contract Theory|social contract]], [[Virtue Ethics|virtue ethics]]). Tag anything you miss with `#review`.

---

## Foundations

**Q1.** How does modern information technology both enhance and threaten personal privacy?
> [!check]- Answer
> **Enhances:**
> - **Encryption** (end-to-end messaging, HTTPS) protects communication.
> - **Anonymity tools** (Tor, VPNs) protect dissidents and whistleblowers.
> - Online services let people seek **sensitive help** (health, counseling) without being seen in person.
> - Privacy settings, password managers and 2FA give users more control.
>
> **Threatens:**
> - **Collection at enormous scale**, mostly invisible: cookies, apps, RFID, cameras, facial recognition.
> - **Permanent storage**: data never fades.
> - **Data mining** combines facts into profiles (**mosaic effect**) and can **re-identify** anonymous data.
> - **Public records** are digitized and searchable, ending practical obscurity.
> - **Business incentive**: surveillance capitalism profits from collecting more.
> - Others share data **about you** (tags, contacts).
>
> **Net:** technology gives individuals new protections, but gives collectors far more power, so the balance has shifted against privacy.

**Q2.** What are the main arguments for and against considering privacy a natural right?
> [!check]- Answer
> **For:**
> - **Property roots**: laws against eavesdropping and peeping toms; "a man's home is his castle."
> - **Warren and Brandeis** (1890): a **right "to be let alone,"** distinct from property, prompted by tabloids and portable cameras.
> - Privacy is necessary for **autonomy and dignity**, so it seems inherent to personhood.
>
> **Against:**
> - **Judith Jarvis Thomson**: every privacy violation also violates **another right** (property, bodily security, confidentiality). Privacy is a **cluster** of other rights, not a distinct natural one.
> - Privacy norms **vary across cultures and eras**.
> - Privacy routinely has to be **balanced** with security, public health and free press.
>
> **Quinn's conclusion:** privacy is a **prudential right**. Rational people would agree to grant one another some privacy because its **benefits** (growth, freedom, intimacy) outweigh its **harms** (cover for wrongdoing). This is a social contract argument.

**Q3.** How do concepts like anonymity and trust interact with privacy in digital environments?
> [!check]- Answer
> - **Privacy** controls what others know about you. **Anonymity** separates your actions from your identity. **Trust** is the willingness to rely on others.
> - **Trust needs information**: in a world of strangers, we rely on **reputation** and credentials (seller ratings, verified accounts, background checks). That requires giving up some privacy.
> - **Anonymity protects** whistleblowers, dissidents and victims, but it **undermines accountability**, enabling harassment, fraud and fake reviews, which weakens trust.
> - **Platforms that betray users** (Cambridge Analytica) lose trust; transparent ones gain it.
> - Online anonymity is often **illusory**: IP addresses, fingerprinting and writing style can re-identify people.
>
> **Tension:** more privacy and anonymity means less information for trust; more information for trust means less privacy. Good systems give **enough** information to establish trust without collecting **more** than needed (e.g., verifying age without revealing identity).

**Q4.** Evaluate the ethical implications of secret employee monitoring using various ethical theories (e.g., Kantian, Utilitarian, Virtue Ethics).
> [!check]- Answer
> **Scenario:** an employer secretly installs keystroke logging, screen capture or hidden cameras.
>
> - **Kantian: wrong.** Employees can't consent to what they don't know about, so they're treated **merely as means**. Universalizing "monitor secretly when convenient" would destroy the trust employment depends on.
> - **Act utilitarian: possibly justified** in a specific case (catches theft, never discovered). This shows the weakness of act utilitarianism: it can excuse deception.
> - **Rule utilitarian: wrong.** If secret monitoring were the general rule, everyone would assume they're watched: lower trust, morale, creativity and retention; more stress.
> - **Social contract: wrong.** Rational people would agree to **announced**, reasonable monitoring of work systems, not hidden surveillance. Employees have a reasonable expectation of some privacy.
> - **Virtue ethics: wrong.** It reflects **distrust and dishonesty**; a good employer is honest, fair and respectful.
>
> **Conclusion:** nearly every theory condemns *secret* monitoring. The ethical alternative is **transparent** monitoring with a clear policy, a legitimate purpose, limited scope and protected data. (Quinn's parallel case: parents secretly filming a babysitter.)

**Q5.** In what ways can public records, social media, and data-mining technologies reveal more than individuals intend to disclose?
> [!check]- Answer
> - **Public records** (property, court, marriage, voter rolls) were once hard to reach. Digitized, they're compiled by **data brokers** into dossiers with your address, relatives, income estimates and history.
> - **Social media**: posts, photos (location metadata), check-ins, **tags by others**, and friend lists. **Likes** can predict personality, sexual orientation and politics.
> - **Data mining** finds patterns you never disclosed: **Target** predicted a pregnancy from purchases.
> - **The mosaic effect**: harmless facts combine into sensitive ones. ZIP code + birth date + sex identifies about 87% of Americans.
> - **Re-identification**: AOL search logs and Netflix ratings were traced back to real people.
> - **Social network analysis**: your friends' data reveals things about you (Cambridge Analytica).
> - **Aggregation**: Strava's public heatmap revealed secret military bases.
>
> **Key point:** each disclosure seemed harmless, but combined and analyzed, they reveal far more than intended.

**Q6.** Explain the difference between opt-in and opt-out privacy policies. Which is more ethical? Why?
> [!check]- Answer
> - **Opt-in:** data isn't collected or shared **unless you agree**. The company has to ask.
> - **Opt-out:** data **is** collected or shared **unless you object**. You have to find the setting.
>
> **Opt-in is more ethical:**
> - It makes consent **real and informed**: silence isn't agreement.
> - Opt-out exploits **inertia**: most people never change defaults, so it produces "consent" no one actually gave.
> - **Kantian:** opt-out treats people as means by relying on inattention.
> - **Social contract:** rational people wouldn't agree to sharing they don't know about.
> - **Utilitarian:** opt-in may reduce some benefits (personalization), but it prevents harm and preserves trust.
> - **Facebook Beacon** (opt-out) is the classic failure. **GDPR** effectively requires opt-in.
>
> **Counterpoint:** businesses argue opt-out funds free services and that opt-in causes "consent fatigue." Opt-in still better respects autonomy.

---

## Regulation and the Data Economy

**Q7.** How do regulations such as the General Data Protection Regulation (GDPR) and the ACM Code of Ethics protect personal privacy?
> [!check]- Answer
> **GDPR** (EU, effective May 25, 2018; applies to anyone handling EU residents' data):
> - **Principles:** lawfulness, fairness and transparency; **purpose limitation**; **data minimization**; accuracy; **storage limitation**; security; **accountability**.
> - **Rights:** access, correction, **erasure ("right to be forgotten")**, restriction, **portability**, objection, and protection from purely automated decisions.
> - **Consent:** freely given, specific, informed, unambiguous (effectively **opt-in**).
> - **Enforcement:** breach notice within **72 hours**; fines up to **€20M or 4% of global revenue** (Meta, €1.2B in 2023).
>
> **ACM Code, Principle 1.6 Respect privacy:**
> - Use personal data only for **legitimate ends**.
> - Prevent **re-identification**; ensure accuracy; protect data from unauthorized access.
> - **Transparent policies**; **informed consent**; let people review, correct and delete data.
> - Collect the **minimum** necessary; define **retention** periods.
> - **No secondary use** without consent; take care when **merging datasets**.
> - Also **1.7** (confidentiality) and **2.9** (secure systems).
>
> **Difference:** GDPR is **law** enforced with fines; the ACM Code is **professional ethics** guiding engineers, often beyond what law requires.

**Q8.** Discuss the ethical and social implications of surveillance capitalism as described by Shoshana Zuboff.
> [!check]- Answer
> **Definition** (*The Age of Surveillance Capitalism*, 2019): an economic system that claims **human experience as free raw material**, turned into behavioral data.
> - **Behavioral surplus:** data beyond what's needed to improve a service.
> - **Prediction products** sold in **behavioral futures markets** (to advertisers).
> - **Instrumentarian power:** **modifying behavior** (nudges, notifications, Pokémon Go sending players to sponsored stores) to make predictions come true.
> - Pioneered by **Google**, then Facebook and others.
>
> **Ethical implications:**
> - **Autonomy:** people are manipulated, not just predicted.
> - **Consent:** extraction without meaningful knowledge.
> - **Kantian:** users treated as raw material and means, not ends.
>
> **Social implications:**
> - **Asymmetry of knowledge and power** between companies and users.
> - **Threat to democracy**: manipulation of voters (Cambridge Analytica).
> - **Concentration of wealth and power** in a few firms.
> - **"You are the product."**
>
> **Critiques:** ad effectiveness may be overstated; users get free services; the issue may be specific practices rather than the whole economic system.

**Q9.** What is the mosaic effect?
> [!check]- Answer
> **Individually harmless pieces of information, when combined, reveal sensitive information** that no single piece reveals, like tiles forming a picture.
>
> **Examples:**
> - ZIP code + birth date + sex identifies about **87%** of Americans (Latanya Sweeney, who used it to find the Massachusetts governor's medical records in "anonymized" data).
> - Strava's public running data revealed secret military bases.
> - Netflix ratings + public IMDb reviews re-identified users.
>
> **Why it matters:** releasing or merging datasets can violate privacy even when each dataset seems safe. The **ACM Code (1.6)** warns that merged data collections can compromise privacy protections in the originals.

**Q10.** What are the ethical responsibilities of companies that collect, store, and process user data?
> [!check]- Answer
> - **Minimize:** collect only what's needed; keep it only as long as needed.
> - **Consent:** informed and **opt-in**, especially for sensitive data and secondary use.
> - **Transparency:** plain-language policies; notify users of changes.
> - **Security:** encryption, access control; **prompt breach notification**.
> - **No unconsented secondary use or sale**; vet and limit **third parties** (Cambridge Analytica).
> - **User control:** access, correction, deletion, portability.
> - **Prevent re-identification** before releasing "anonymous" data.
> - **Accountability:** audits, privacy-by-design, a responsible officer.
> - **Fairness:** avoid discriminatory profiling.
>
> **Justification:** Kantian respect for persons, the social contract (users would only agree to these terms), utilitarian harm prevention, and **ACM 1.6**.

**Q11.** How do technologies like RFID tags, cookies, and mobile apps challenge traditional expectations of privacy?
> [!check]- Answer
> Traditionally you knew when you were observed, and in public you were anonymous in a crowd. These technologies remove both assumptions.
>
> - **RFID tags:** broadcast an ID to any nearby reader **without your knowledge**, in products, passports, ID cards and even implants. Products could be tracked after purchase.
> - **Cookies:** let websites recognize you; **third-party cookies** track you across sites. **Flash cookies** survived browser clearing and **respawned** deleted cookies; today, **fingerprinting** works without any stored file.
> - **Mobile apps:** collect location, contacts, photos and microphone access, often sharing with **data brokers**; precise location reveals home, work, clinic visits and religion.
>
> **Common challenges:** **invisible**, **persistent**, **linkable** (unique IDs join scattered facts), **on by default**, and they produce data for **secondary use** never intended by the user.

**Q12.** To what extent should individuals be responsible for protecting their own data in an era of ubiquitous data collection?
> [!check]- Answer
> **Individuals have some responsibility:** use privacy settings, strong passwords and 2FA; think before posting; limit app permissions; use privacy tools; opt out of data brokers.
>
> **But it's limited:**
> - Privacy policies are long, vague and written to be skipped; reading them all would take weeks per year.
> - Others collect data **about you** (tags, contacts, data brokers).
> - **Invisible** collection (RFID, fingerprinting) can't be avoided by being careful.
> - Opting out of major platforms can mean opting out of school, work and social life.
> - The **power and knowledge asymmetry** (surveillance capitalism) makes it an unequal contest.
>
> **Balanced conclusion:** individuals owe **reasonable care**, but **most responsibility rests with those who collect and profit from the data**, backed by law (GDPR, opt-in rules). Placing the whole burden on individuals shifts responsibility from the powerful to the powerless.

---

## Cases, Data Mining and Public Life

**Q13.** What lessons can be learned from cases such as Cambridge Analytica, Facebook Beacon, and other consumer backlash events?
> [!check]- Answer
> **Facebook Beacon (2007):** broadcast users' purchases on partner sites to friends' News Feeds, **opt-out**. Spoiled surprises (an engagement ring). Class action settled for $9.5M; shut down in 2009.
>
> **Cambridge Analytica (exposed 2018):** Aleksandr Kogan's quiz app was used by ~270,000 people but harvested data on **up to 87 million** of their Facebook friends. Used for political psychographic profiling and microtargeting. Exposed by whistleblower Christopher Wylie. **FTC fined Facebook $5B** (2019); Cambridge Analytica shut down.
>
> **Others:** Lotus MarketPlace (1990, killed by ~30,000 complaints), Netflix Prize (re-identification), Target pregnancy prediction, Strava heatmap.
>
> **Lessons:**
> 1. **Opt-in** for anything that shares personal activity.
> 2. **Respect context**: no secondary use without consent.
> 3. **No one can consent on behalf of friends.**
> 4. **Vet and limit third-party access** to data.
> 5. **Anonymization isn't guaranteed.**
> 6. **Transparency up front**; lost trust is costly.
> 7. **Public pressure works**: backlash killed MarketPlace and Beacon, and led to regulation.

**Q14.** How can data mining lead to both beneficial and harmful outcomes in business and politics?
> [!check]- Answer
> **Business:**
> - *Beneficial:* fraud detection, useful recommendations (collaborative filtering), better inventory, medical research.
> - *Harmful:* invasive inferences (Target's pregnancy prediction), price discrimination, opaque credit or insurance denials, **discrimination by proxy** (ZIP code standing in for race), unconsented secondary use.
>
> **Politics:**
> - *Beneficial:* reaching disengaged voters, efficient get-out-the-vote efforts, understanding constituents' concerns.
> - *Harmful:* **Cambridge Analytica**; **microtargeting** with manipulative or contradictory messages to different groups; voter suppression targeting; echo chambers and polarization.
>
> **What separates them:** consent, purpose, transparency, accuracy and fairness. A **utilitarian** weighs the benefits against harms; a **Kantian** asks whether people are being manipulated or treated merely as means.

**Q15.** In what ways might privacy concerns differ between private citizens and public figures?
> [!check]- Answer
> - **Public figures** chose public life, and the public has a legitimate interest in how they use power, so they have a **lower expectation of privacy** for matters related to their **public role** (votes, finances, conduct in office).
> - **Legal:** public figures must prove **actual malice** to win defamation suits (*New York Times v. Sullivan*, 1964).
> - **Still private:** medical matters, family and **children**, and things unrelated to their role, unless relevant to **fitness for office**.
> - **Private citizens** didn't seek attention and keep a **high** expectation of privacy.
> - **Gray areas:** **limited-purpose public figures** (public only on one issue); **involuntary public figures** (people who go viral) face mass attention and **doxxing** without having chosen it.
>
> **Test:** is the information **newsworthy and related to the public role**, or just curiosity?

**Q16.** What role does transparency play in building ethical data practices and digital trust?
> [!check]- Answer
> - **Makes informed consent possible**: people can't agree to what they can't see.
> - **Enables accountability**: users, regulators and journalists can check company behavior.
> - **Builds trust and reputation**: honest disclosure up front earns trust; hidden practices exposed later (Beacon, Cambridge Analytica) destroy it.
> - **Required by GDPR** (transparency principle) and **ACM 1.6** (transparent policies).
> - **Virtue ethics:** honesty is a core virtue. **Kantian:** being transparent respects people as rational agents.
>
> **Limit:** transparency alone isn't enough if policies are unreadable or users have no real choice. It has to be **meaningful** (plain language, timely notice) and paired with real control and accountability.

---

## AirTags and Banning Tools

**Q17.** How can Apple AirTags be abused (see Fall '24 update)?
> [!check]- Answer
> AirTags (2021) are small, cheap trackers that report their location through Apple's **Find My network** of nearby iPhones worldwide.
>
> **Abuse:**
> - **Stalking**: hidden in a victim's bag, coat or car to track them in real time (domestic abusers, strangers).
> - **Car theft**: hidden on cars to follow them home and steal them later.
> - Their size, price, long battery life and near-global coverage make them ideal for covert tracking.
>
> **Responses:**
> - **Unwanted-tracker alerts** on iPhones; an AirTag **plays a sound** when away from its owner.
> - **Tracker Detect** app for Android (2021).
> - An **Apple–Google cross-platform standard** (2024) so both iOS and Android alert users to unknown trackers from any maker.
> - A **class action** by stalking victims argued Apple's safeguards were inadequate.
>
> **Ethical lesson:** designers must anticipate **misuse**, not only intended use (**ACM 1.2 Avoid harm**). Most safeguards came **after** harm was reported.
>
> *Check your class notes for the specific "Fall '24 update" the instructor covered.*

**Q18.** Why is simply prohibiting the use of certain software tools, declaring the tools themselves illegal, unlikely to be successful?
> [!check]- Answer
> 1. **Dual use**: most tools have legitimate and harmful uses (trackers, monitoring apps, encryption, network scanners). A ban punishes legitimate users.
> 2. **Software is easy to copy, share and rewrite**: once it exists, it spreads, and skilled people can rebuild it.
> 3. **Jurisdiction**: a ban in one country doesn't stop development or downloads elsewhere.
> 4. **Drives it underground**, out of sight of regulators, often making it more dangerous.
> 5. **Hard to define**: bans are too broad (catching legitimate tools) or easily evaded by small changes.
> 6. **Code has been treated as protected speech** in U.S. courts (*Bernstein v. U.S. Department of Justice*).
> 7. **History**: encryption export controls (the "crypto wars") and bans on DVD-decryption code (DeCSS) didn't stop either from spreading.
>
> **Better approaches:** outlaw the **harmful conduct** (stalking, unauthorized surveillance); require **safety-by-design** (anti-tracking alerts); hold sellers accountable for **marketing** misuse (the FTC banned **SpyFone** from the surveillance business in 2021); educate potential victims.

---

## Key Terms Drill

Cover the right column and define each term.

| Term | Definition |
|---|---|
| Warren and Brandeis | 1890: privacy as "the right to be let alone" |
| Prudential right (privacy) | Granted because rational people agree its benefits outweigh its harms |
| Anonymity | Acting without your identity being known |
| Data brokers | Companies that compile and sell personal data |
| Secondary use | Using data for a purpose other than the original one |
| Collaborative filtering | Predictions from similar users |
| Microtargeting | Tailored messages to narrow groups, especially in politics |
| Social network analysis | Inferences from your connections |
| Flash cookies | Survived browser clearing; respawned deleted cookies |
| RFID tag | Chip that broadcasts an ID to nearby readers |
| Re-identification | Linking anonymous data back to real people |
| Mosaic effect | Harmless pieces combine into sensitive information |
| Opt-in vs. opt-out | Ask first vs. share unless refused |
| Informed consent | Understanding what, why, with whom and the risks |
| Surveillance capitalism | Zuboff: human experience as raw material for prediction |
| Privacy zones | Zones of inaccessibility (home, body, intimate life) |

---

## Exam Traps

> [!warning] Mistakes that cost points
> - **Quinn's conclusion: privacy is a prudential right**, not a natural one, the same move as IP in Chapter 4.
> - **Thomson's argument** is that privacy is a *cluster* of other rights, not that privacy doesn't matter.
> - **Privacy ≠ anonymity.** Privacy controls what's known; anonymity hides who acted.
> - **Act utilitarianism** is the one theory that might allow secret monitoring. Don't say "every theory says no."
> - **Opt-in = default off.** Opt-out = default on. Don't mix them up.
> - **Beacon was opt-out**; that's why it failed.
> - **Cambridge Analytica**: ~270K app users, **up to 87M** profiles via friends.
> - **Mosaic effect** = combining data. **Re-identification** = linking anonymous data to people. Related but not identical.
> - **GDPR** applies to anyone handling EU residents' data, not just EU companies.
> - **ACM 1.6** is the privacy principle (1.5 was IP in Chapter 4).
> - **Banning tools fails because of dual use.** Regulate conduct instead.

---

## Self-Test

Answer from memory, then check against the answers above.

1. Give Quinn's definition of privacy and two benefits and two harms.
2. Summarize the Warren and Brandeis argument and Thomson's objection.
3. Analyze secret employee monitoring with Kantianism and rule utilitarianism.
4. Define opt-in and opt-out, and explain which is more ethical.
5. Define the mosaic effect and give an example.
6. Name Zuboff's four key terms.
7. Explain what happened in Cambridge Analytica and give two lessons.
8. List four GDPR rights and three items in ACM 1.6.
9. How do privacy expectations differ for public figures, and what stays private?
10. Give three reasons banning software tools fails, and one better approach.
