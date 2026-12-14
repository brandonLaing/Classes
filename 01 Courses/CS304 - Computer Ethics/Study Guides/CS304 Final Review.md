---
course: CS304
type: study-guide
topic: Final Exam Review (cumulative, Chapters 1–10)
tags: [CS304, ethics, final-exam, review]
---

# CS304 Final Review: Computer Ethics (Chapters 1–10)

*Ethics for the Information Age* (Quinn, 9th ed.) · Fall 2026 · [[CS304 - Computer Ethics]]

This is one cumulative review for the final. **Part 1** is a refresher you can read straight through: everything from your lecture notes and chapter reviews, in chapter order. **Part 2** holds every question from the instructor's ten review sheets, with answers hidden in collapsed callouts so you can test yourself (or load this file into another chat and ask to be quizzed).

> [!info] Where the material came from
> - **Ch1–Ch2:** your lecture notes, plus added detail for review-sheet items the notes didn't cover.
> - **Ch4–Ch8, Ch10:** your existing chapter Review notes (Part 1) and Prep notes (Part 2), included in full.
> - **Ch3 and Ch9:** you had **no notes** for these, so they were written from the textbook and standard sources, organized around the review sheets. Anything marked **(check slides)** is worth comparing against the lecture slides.
> - Ch10's review was also written without the slides; its own warnings are kept in place.

> [!tip] How to answer essay-style questions
> **Define** the concept → give a **case or example** → **evaluate** it with at least one ethical theory (Kantianism, act/rule utilitarianism, social contract, virtue ethics), and cite the **ACM Code** section when a professional is involved.

## Contents
**Part 1: Refresher**
- [[#Course-Wide Toolkit]]
- [[#Chapter 1: Catalysts for Change]]
- [[#Chapter 2: Ethical Systems]]
- [[#Chapter 3: Networked Communications]]
- [[#Chapter 4: Intellectual Property]]
- [[#Chapter 5: Information Privacy]]
- [[#Chapter 6: Privacy and the Government]]
- [[#Chapter 7: Computer and Network Security]]
- [[#Chapter 8: Computer Reliability]]
- [[#Chapter 9: Professional Ethics]]
- [[#Chapter 10: Work, Wealth, and AI (plus Generative AI and Bias in Machine Learning)|Chapter 10: Work, Wealth, and AI]]

**Part 2: Practice Questions**
- [[#Chapter 1 Questions: Catalysts for Change|Ch1]] · [[#Chapter 2 Questions: Ethical Systems|Ch2]] · [[#Chapter 3 Questions: Networked Communications|Ch3]] · [[#Chapter 4 Questions: Intellectual Property|Ch4]] · [[#Chapter 5 Questions: Information Privacy|Ch5]] · [[#Chapter 6 Questions: Privacy and the Government|Ch6]] · [[#Chapter 7 Questions: Computer and Network Security|Ch7]] · [[#Chapter 8 Questions: Computer Reliability|Ch8]] · [[#Chapter 9 Questions: Professional Ethics|Ch9]] · [[#Chapter 10 Questions: Work, Wealth, and AI (plus Generative AI and Bias in Machine Learning)|Ch10]]

---

# Part 1: Refresher

## Course-Wide Toolkit

These ideas come up in every chapter. Know them cold.

### The five workable theories at a glance
| Theory | Motivation | Test for a right act | Main weakness |
|---|---|---|---|
| **Kantianism** | Duty | A rule you could will as universal law, with no contradiction; treat people as ends, never merely as means | Conflicting perfect duties; no exceptions |
| **Act utilitarianism** | Doing good | Net increase in total happiness from **this act** | Moral luck; ignores rights and our sense of duty |
| **Rule utilitarianism** | Doing good | A rule that makes everyone better off if everyone follows it | Ignores how happiness is distributed |
| **Social contract** | Rights | A rule rational people accept for mutual benefit, if others do too | Hypothetical contract; conflicting rights |
| **Virtue ethics** | Character | What a virtuous person would do | Can't guide policy; disagreement about flourishing |

**Unworkable:** subjective relativism, cultural relativism, divine command theory, ethical egoism.

### How to analyze any case
1. State the action precisely (who does what to whom).
2. **Kant:** state the maxim; universalize it; does it contradict itself? Is anyone used merely as a means?
3. **Act utilitarian:** list stakeholders, benefits and harms; sum them.
4. **Rule utilitarian:** what if everyone followed this rule?
5. **Social contract:** whose rights are involved? Would rational people accept the rule?
6. **Virtue ethics:** which virtues and vices are in play? What would a person of good character do?
7. Compare verdicts and explain where and why they disagree.

### Recurring course themes
- **Neutrality thesis vs. value-laden technology** (Ch1) shows up in every later chapter: DRM, surveillance tools, malware courses, AI.
- **Natural vs. prudential rights** (Ch4 IP, Ch5 privacy): both are best defended as **prudential** rights that society grants because they benefit society.
- **Opt-in vs. opt-out / informed consent** (Ch3 spam, Ch5 privacy, Ch9 dark patterns).
- **Security vs. liberty** (Ch3 censorship, Ch6 government surveillance, Ch7 encryption backdoors).
- **Moral responsibility** (Ch8 Therac-25 and Boeing, Ch9 Hyatt Regency, Challenger, whistle-blowing).
- **Bias and fairness** (Ch8 algorithmic bias, Ch9 diversity, Ch10 bias in ML).
- **The ACM Code** is cited in nearly every chapter. The full section-by-section table is in [[#3. The ACM Code of Ethics and Professional Conduct (2018)|Chapter 9]].

### ACM Code quick map (most-cited sections)
| Section | Short version | Chapters where it shows up |
|---|---|---|
| 1.1 | Contribute to society and human well-being; priority to the less advantaged | 3, 8, 10 |
| 1.2 | Avoid harm; mitigate it | 3, 7, 8, 10 |
| 1.3 | Honest and trustworthy; disclose conflicts | 4, 9 |
| 1.4 | Be fair; don't discriminate | 8, 9, 10 |
| 1.5 | Respect the work behind new ideas (IP) | 4 |
| 1.6 | Respect privacy | 5, 6 |
| 1.7 | Honor confidentiality | 5, 9 |
| 2.5 | Thorough evaluations incl. risks (ML systems) | 8, 10 |
| 2.8 | Access only when authorized | 7, 9 |
| 2.9 | Build robustly secure systems | 7 |
| 3.1 | Public good is central | 8, 9, 10 |

---

## Chapter 1: Catalysts for Change
*Source: your Ch1 lecture notes, plus extra detail for the review sheet.*

### 1.1 Introduction — The Information Age

The [[Information Age]] is the modern era of unprecedented access to information. Two catalysts made it possible:
- **Low-cost computers**
- **High-speed communication networks**

Examples: smartphones, streaming, voice assistants, cheap drones, self-driving cars.

**COVID-19 showed both the power and importance of IT**
- *Power* — lockdowns made people dependent on devices; IT let people work and attend school from home.
- *Importance* — exposed the [[Digital Divide]]: students without up-to-date computers and broadband fell behind.

#### Our relationship with technology
- People create and adopt technology → once adopted, technology changes society.
- Technology changes *people* too (teen social-media use and brain development; dopamine from information-seeking; phone dependency).
- Technologies solve problems but create new ones:

| Technology | Solves | Creates |
|---|---|---|
| Automobile | Mobility | Traffic jams |
| Web | Information retrieval | Kids exposed to inappropriate content |
| Cheap global communication | Worldwide news & entertainment | Jobs outsourced |

> [!important] Theme of the chapter — the [[Social-Technological Cycle]]
> Social conditions lead to new information technologies; adopting those technologies changes social conditions.

---

### 1.2 Milestones in Computing

| Era | Milestone | Social angle |
|---|---|---|
| Ancient → 19th c. | Tablets, abacus, mathematical tables | Aids to manual calculation |
| 17th c. | Pascal & Leibniz calculators | Whole numbers only, unreliable |
| 19th c. | Arithmometer (de Colmar); Babbage's difference engine; Scheutz printing calculator | Babbage never finished — later built with period tools and it worked |
| Gilded Age | Big corporations need reliable information → market for calculators | **Social change → technology** |
| Late 1800s | Calculators "deskill" and "feminize" bookkeeping; wages drop | **Technology → social change** |
| Late 1800s | Cash register — itemized receipts, transaction log, bell on drawer | Solves record-keeping and embezzlement |
| 1880s–1890 | Punched-card tabulation (idea from Jacquard loom); US Census | Birth of **data-processing systems** (input → calculation → output) |
| 1930s–40s | IBM's German subsidiary; Nazi censuses used IBM machines | Technology is not morally neutral → [[Neutrality Thesis]] |
| 1940s | Harvard Mark I, Atanasoff-Berry, ENIAC (first six programmers were women), EDVAC (stored program) | "Computer" originally meant a *person* who computed |
| 1951 | UNIVAC (Remington-Rand) → Census Bureau; predicted 1952 election | IBM wins mainframe market via sales & R&D |
| 1950s | Assembly → FORTRAN (science) → COBOL (business, DoD standard) | |
| 1960s | Time-sharing + BASIC (Dartmouth) | Many more people get access — see [[CPU Scheduling]] in CS431 |
| 1948 / 1958 | Transistor (Bell Labs); integrated circuit | Faster, cheaper, more reliable |
| 1964 | IBM System/360 — one compatible family | Upgrade without rewriting programs |
| 1970 | Microprocessor (Intel) | Makes PCs practical |
| 1970s | Whole Earth Catalog, People's Computer Company, Homebrew Computer Club | Counter-culture roots of the PC |
| 1975+ | Altair 8800; Gates & Allen BASIC (pirated at Homebrew); Apple II, TRS-80, Commodore 64; VisiCalc "killer app"; IBM PC | Clash: software as shared hobby vs. business |

> [!question] Discussion
> The Altair BASIC story pits "software should be freely shared" against "software is an entrepreneurial product." Modern examples: open source vs. proprietary, model weights (open vs. closed LLMs — see [[Foundation Model]]).

---

### 1.3 Milestones in Networking

- **Semaphore telegraph** (1794, Paris–Lille) — optical networking.
- **Electricity & electromagnetism** — Volta's battery, Oersted, Sturgeon's electromagnet, Henry (1830).
- **Telegraph** — Morse, Washington–Baltimore (1843–44, government-funded); 200,000 miles by 1877; put the Pony Express out of work.
- **Telephone** (Bell) — blurred public/private life, eroded social hierarchies, reduced privacy, first "online" communities.
- **Typewriter & teletype** — news and stock transactions over wire.
- **Radio** (Hertz, Marconi; Sarnoff's entertainment idea) and **television** (1950s) — worldwide audiences; race to be first → errors (2000 election).
- **Remote computing** — Stibitz's Complex Number Calculator over teletype.
- **ARPANET** — DoD/ARPA, Licklider's "Galactic Network", decentralized for survivability, **packet switching** replaced circuit switching.
- **Email** — Tomlinson (BBN), Roberts.
- **Internet** — Kahn's open architecture; Cerf & Kahn's **TCP/IP** (TCP = delivery, IP = addressing). A network of networks. Links to CS361's networking layers ([[CS361 2026-08-25]]).
- **NSFNET** → commercial backbone; **broadband**; **wireless** (1973 cell phone at 2.5 lb; Wi-Fi hotspots).
- **Cloud computing** — enabled by fast networks, cheap CPUs, and **virtualization**; SaaS (Office 365) vs. IaaS (AWS, Azure, GCP).

---

### 1.4 Milestones in Information Storage and Retrieval

| Milestone | Why it mattered |
|---|---|
| Greek alphabet (8th c. BC) | First true alphabet → oral culture becomes written culture |
| Codex & paper | Random access to passages vs. scrolls |
| Gutenberg's press | Mass communication; fueled the Reformation (Protestants out-published Catholics 10:1) |
| Newspapers | Free expression → licensing & censorship; unified the American colonies |
| Hypertext — Bush's Memex, Nelson's Xanadu, Engelbart's NLS ("mother of all demos", 1968) | Links between documents — the idea behind this vault |
| GUI — Xerox PARC Alto → Macintosh (1984) → Windows (1990) | |
| HyperCard (1987), Guide (1982) | Single-computer hypertext |
| World Wide Web — Berners-Lee at CERN (1990) | Networked hypertext on TCP/IP |
| Browser wars → US v. Microsoft (1998–2002) | Antitrust; IE reached 95% share |
| Search engines — Google's **PageRank** | Rank pages by number and quality of inbound links → see [[Search & Retrieval]] |
| Cloud storage (Dropbox, Drive, iCloud…) | Multi-device access, sharing, backups |

> [!question] Discussion
> Does consumer cloud storage abandon the "power to the people" vision of the PC revolution?

---

### 1.5 Information Technology Issues

**Information technology** = devices used to create, store, manipulate, exchange and disseminate data (text, sound, images). Adoption keeps growing because costs fall while capabilities rise.

| Issue | Tension |
|---|---|
| Piracy | Perfect digital copies + fast distribution |
| Cloud storage | Convenience vs. security from hackers |
| Credit cards | Convenience vs. identity theft; who owns transaction data? |
| Loan applications | Credit history instead of interviews — lower rates, less flexibility |
| Embedded computers | When they fail and hurt someone, who is liable? |
| Remote work | Post-COVID resistance to returning to the office |
| Global networks | Worldwide markets vs. offshoring; factory conditions abroad |
| Social media | Conduit for democracy or tool for totalitarian control? |

---

### 1.6 Views of Technology

**Technology** = application of engineering knowledge to solve practical problems (tools, machines, software). How you approach IT issues depends on your view of technology → [[Views of Technology]].

| View | Core claim |
|---|---|
| **Instrumentalism** | Devices are instruments to achieve ends set by society; technology expands human capability. Holds the [[Neutrality Thesis]] ("guns don't kill people…") |
| **Pragmatism** | Technology solves problems but is *not* value-neutral; its value depends on social context (steam heating: good in 1880s, bad in 2020s) |
| **[[Technological Determinism]]** | Technological advancement is the main driver of social change — "you can't stop progress" |
| **Cultural approach** | Technology expresses human culture and is value-laden; makes some goals easier, others harder (telephone → privacy concerns) |
| **Decolonial technical design** | Coloniality is internalized by both sides; overcome it through collaborative design with affected communities |

**Argument against neutrality:** well-built devices efficiently achieve their *design goals* and are worse at other goals, so the moral value of the goal "rubs off" on the device — and every technology is produced within a particular economic, social and political environment.

---

### Summary
- The Information Age has a long history; today's devices are the result of centuries of incremental progress.
- Social conditions give rise to new technologies, and adopting technologies changes society.
- Computing professionals are responsible for thinking about the future they help build.

### Extra detail the Ch1 review sheet asks about

These items appear on the instructor's Chapter 1 review sheet but weren't spelled out in the lecture notes above. They are filled in from Quinn and standard history-of-computing sources.

#### Calculators, deskilling and feminization
- Before mechanical calculators, bookkeeping was a skilled, well-paid, mostly **male** clerical career.
- Calculators (arithmometer, Comptometer, later adding machines) let less-trained workers do the arithmetic. Bookkeeping was **deskilled**: the expertise moved into the machine.
- Companies hired **women** to run the machines at lower wages. Bookkeeping became "women's work," and its pay and status fell (**feminization**).
- **Has it happened elsewhere?** Yes: typists and telephone operators, cashiers with scanners, bank tellers with ATMs, and arguably today with AI tools that let less-experienced workers produce code, art or legal drafts. Each is technology → social change.

#### Relays → vacuum tubes → transistors: the trend
| Step | Faster? | Other characteristics |
|---|---|---|
| Mechanical **relays** (Harvard Mark I) | Baseline; physical switches clicking open and shut | Slow, noisy, wear out |
| **Vacuum tubes** (ENIAC, about 18,000 tubes) | About **1,000× faster** than relays (no moving parts) | Hot, power-hungry, large, **burn out** frequently |
| **Transistors** (Bell Labs, 1948) | Faster still | **Smaller, cooler, far more reliable, cheaper, less power** |
| **Integrated circuits / microprocessors** | Faster again | Many transistors on one chip; mass-produced cheaply |

**General trend:** each generation is **smaller, faster, cheaper, more reliable and uses less power**, which is what eventually made personal computers possible (the same idea Moore's law describes).

#### The U.S. Census Bureau's role
- The **1880 census** took about **8 years** to tabulate by hand; the Bureau feared the 1890 count wouldn't finish before 1900.
- **Herman Hollerith** built a **punched-card tabulator** (idea borrowed from the Jacquard loom). The 1890 count finished in a fraction of the time.
- Hollerith's company became part of what was renamed **IBM** in 1924.
- The Census Bureau was also the **first customer for UNIVAC** (1951). Government demand repeatedly paid for new computing technology.

#### ENIAC, von Neumann architecture and programming
- **ENIAC** (1946, Penn) was programmed by **plugboard programming**: rewiring cables and setting switches by hand for each new problem. Its first six programmers were women.
- **Von Neumann architecture** (from the EDVAC report): the **program is stored in memory alongside the data**, so you change the program by loading new instructions, not by rewiring. Nearly every computer since uses it.
- Programming languages then raised the level of abstraction: **FORTRAN** (1957, scientific), **COBOL** (1959, business, DoD-backed), **BASIC** (1964, Dartmouth, for students on time-sharing).

#### IBM's business practices during World War II
- IBM's German subsidiary, **Dehomag**, leased and serviced Hollerith punched-card equipment that the Nazi government used in its **1933 and 1939 censuses**, which helped identify Jews and other targeted groups. Machines were also used to run concentration-camp logistics and railways.
- IBM's New York headquarters kept profiting through its subsidiaries well into the war (documented in Edwin Black's *IBM and the Holocaust*, 2001).
- **Ethical point:** this is the textbook argument against the **neutrality thesis**. IBM didn't just sell a neutral tool; it customized, leased, serviced and profited from a system designed for a specific purpose.

#### Social impacts of the telegraph, telephone and television
| Technology | Social impact |
|---|---|
| **Telegraph** (1844) | Near-instant long-distance communication; transformed news (wire services), railroads, financial markets; ended the Pony Express; helped governments and armies coordinate |
| **Telephone** (1876) | Brought communication **into the home**; blurred public and private life; eroded social hierarchies (anyone could call anyone); reduced privacy (party lines, eavesdropping operators); created the first "online" social communities |
| **Television** (1950s) | Mass shared culture and simultaneous national audiences; changed politics (image matters: Kennedy–Nixon debate); advertising; the rush to be first leads to errors (networks calling the 2000 election wrong) |

#### The printing press, the Reformation and revolutions
- **Gutenberg's** movable-type press (about 1450) made books cheap and fast to copy.
- **Martin Luther's** 95 Theses (1517) and pamphlets spread across Germany in weeks; Protestants **out-published Catholics roughly 10 to 1**. The press made it impossible for the Church to contain dissent.
- Printing spread literacy and ideas that fed later revolutions (pamphlets such as Thomas Paine's *Common Sense* in the American Revolution; Enlightenment writing before the French Revolution).

#### Newspapers in early America
- Newspapers spread news and political argument among the **colonies** and helped **unify** them against Britain.
- Governments responded with **licensing and censorship**; the **John Peter Zenger** trial (1735) established that printing the **truth** about officials was a defense against libel, an early step toward a free press.
- These struggles are part of the background of the **First Amendment** (see Ch3).

#### Vannevar Bush's Memex
- Described in **"As We May Think"** (1945).
- A hypothetical desk-sized device storing a person's books, records and notes on microfilm, with the ability to create **associative trails** (links) between documents.
- It's the conceptual ancestor of **hypertext** and the World Wide Web.

#### Douglas Engelbart's "Mother of All Demos" (1968)
- At a San Francisco conference, Engelbart demonstrated **NLS**: the **mouse**, **hypertext links**, windows, **real-time collaborative editing**, and **video conferencing**, all in one 90-minute demo.
- **Criticism:** many in the computing establishment thought his goal of "augmenting human intellect" was impractical. The system was complex and hard to learn, it required expensive time-shared hardware few could afford, and some saw spending ARPA research money on it as frivolous. His ideas were adopted later at Xerox PARC and in the Macintosh.

#### Why Japan dominated home electronics (1950s–60s)
- U.S. firms focused on **military and government** electronics, which paid well during the Cold War.
- Japanese firms (Sony and others) **licensed the transistor** from Bell Labs/Western Electric and applied it to **consumer products** (the pocket transistor radio, then TVs and VCRs).
- **Lower labor costs**, government industrial policy (MITI), and a focus on **quality and miniaturization** let them win the consumer market.

#### Hobbyist roots of the personal computer
- The **MIT Tech Model Railroad Club** (late 1950s) gave us the original, positive meaning of "**hacker**": someone who builds clever solutions and explores systems. Its members moved on to the TX-0 and PDP-1 and wrote *Spacewar!*.
- The **Homebrew Computer Club** (Menlo Park, 1975) gathered hobbyists around the **Altair 8800**; Steve Wozniak showed the Apple I there. Its culture valued **free sharing** of designs and software, which is why Bill Gates's "Open Letter to Hobbyists" (1976), complaining about pirated Altair BASIC, was controversial.
- Both groups carried a counter-culture idea: **computing power for individuals**, not just corporations and governments.

#### What made home computing affordable
- The **transistor** and **integrated circuit**, then the **microprocessor** (Intel 4004 in 1971, 8080 in 1974), put a whole CPU on one cheap chip.
- **Cheap semiconductor memory** (DRAM) replaced expensive core memory.
- **Mass production** drove prices down; cheap storage (cassette tape, floppy disks); **BASIC interpreters** made machines usable by non-experts; and a **killer app** (**VisiCalc**, 1979, the first spreadsheet) gave businesses a reason to buy.

#### Cloud storage, piracy and identity theft
| Issue | Ethical and social questions |
|---|---|
| **Cloud storage** | Who controls your data? Security breaches; government access; service shutdowns; loss of the "power to the people" PC vision (your files live on a corporation's servers) |
| **Digital piracy** | Perfect, free copies; harm to creators vs. access to culture; enforcement vs. privacy (see Ch4) |
| **Identity theft** | Convenience of credit cards and online accounts creates new crimes; who is responsible for securing data, the user or the company? (see Ch5 and Ch7) |

Other IT issues named in the key terms: **embedded devices** (who is liable when they fail?), **outsourcing** (global networks move jobs offshore), **social media** (democratizing or a tool of control).

#### Comparing the views of technology
| | Is technology value-neutral? | Who drives change? | Can we steer it? |
|---|---|---|---|
| **Instrumentalism** | **Yes** (neutrality thesis: tools are good or bad only in how people use them) | People, who choose ends | Yes, by choosing how to use tools |
| **Pragmatism** | No; value depends on **context** | People and context together | Yes, case by case |
| **Technological determinism** | Effectively irrelevant: technology follows its own logic | **Technology** drives society | **No** ("you can't stop progress") |
| **Cultural approach** | **No**; technology **embodies cultural values** and makes some goals easier and others harder | Mutual shaping | Partly |
| **Decolonial technical design** | No; technology can carry colonial power relations | Whoever designs it, so design must include affected communities | Yes, through **collaborative design** with the people affected |

**Similarities:** pragmatism, cultural approaches and decolonial design all **reject the neutrality thesis**. Instrumentalism and pragmatism both see technology as a problem-solving tool. **Difference:** determinism denies meaningful human control, while the others all leave room for human choice.

**Decolonial technical design** challenges the assumption that technology developed in wealthy Western countries is universal and should simply be exported. It says that "coloniality" (assumptions about whose knowledge and needs count) is built into designs and is internalized by both developers and users, and it calls for designing **with** communities rather than **for** them.

**The social-technological cycle** explains the interplay: social needs (big Gilded Age corporations needing reliable numbers) create demand for technology (calculators), and adopting the technology changes society (deskilled, feminized bookkeeping), which creates new needs, and so on. It is a two-way loop, which is why neither pure determinism nor pure instrumentalism fully works.

---

## Chapter 2: Ethical Systems
*Source: your Ch2 lecture notes, plus extra detail for the review sheet.*

### Key Terms

- **Society** — an association of people organized under a system of rules designed to advance the good of its members over time.
- **Morality** — a society's rules of conduct, whether codified in laws or informal norms. Durkheim: what is moral is whatever is a source of solidarity and forces people to regulate their actions by something other than egoism.
- **[[Ethics]]** — the *rational, systematic* study of moral systems and of conduct that can benefit or harm others. It asks **why** something is moral, based on facts and reasoning. ("I'm right because I'm bigger" is not an argument.)

#### Why live in communities?
| Benefits | Costs |
|---|---|
| Security against external danger | Some actions are prohibited |
| Easier exchange of goods & services | Some actions are required |
| Higher living standard from specialization | Nonconformance is punished |
| Fulfilling relationships | |

Communities exist because the benefits outweigh the costs.

#### Core values
Most people want **life, happiness, and agency** (ability to accomplish goals).
- *Selfish point of view* — consider only your own core values.
- *Ethical point of view* — consider others' core values as well as your own.

#### What morality is for
Every society must get selfish individuals to cooperate, solve the **free-rider problem**, stop members from preying on each other, and establish legitimate authority without tyranny. Haidt: moral systems are interlocking values, virtues, norms, institutions and evolved psychology that *suppress or regulate self-interest and make cooperative societies possible.*

#### What ethics covers — and excludes
- Only **voluntary** moral choices. An accident isn't an ethics question — unless it followed from a voluntary choice (driving drunk).
- Excludes **taste** ("I don't like chocolate"), **prudence** ("delaying maintenance costs more"), and **fashion**.

#### Rationalization
*Concept note: [[Rationalization]]*
An excuse that justifies an immoral act to protect our self-image — it short-circuits ethical thinking. Common forms: *everyone does it · I'm protecting my people · my boss ordered it · they'll just replace me · the goal is too important · no time to analyze · it'll work out · nobody gets hurt much · they deserve it · more good than harm · others are worse · think of all the good I do.*

---

### Evaluating Ethical Theories (Meta-ethics)

A useful theory lets us examine moral problems, reach conclusions, and **defend them to a skeptical audience** ("Why do you think that's right?"). Questions to ask:
- Do moral rules apply everywhere and always, or are some situational?
- Which forms of moral reasoning are valid?
- Can moral rules be ranked?
- How do we avoid concluding that the right thing "just happens" to be the most convenient?

No model is perfect. The course goal is vocabulary and tools for analysis.

---

### Unworkable Theories

#### Subjective Relativism
*Concept note: [[Subjective Relativism]]*
**Claim:** no universal moral code; each individual decides what is right. ("What's right for you may not be right for me.")
- **For:** reasonable people disagree; morality isn't "real" like trees; respect autonomy; debates are pointless.
- **Against:** blurs "doing what's right" and "doing what I want"; makes the Dalai Lama and Hitler morally equal; is *not* the same as tolerance (tolerance is a universal norm, which relativism denies); allows decisions based on anything (tea leaves); can never persuade anyone.

#### Cultural Relativism
*Concept note: [[Cultural Relativism]]*
**Claim:** right and wrong rest with a society's guidelines, which vary by place and time.
- *Descriptive* — people's moral opinions vary. *Normative* — moral truths themselves vary.
- **For:** arrogant to judge other societies; behavior reveals true morality.
- **Against:** different views ≠ *ought* to differ (aqueducts vs. human sacrifice for drought); how do you even determine a society's guidelines?; can't explain moral progress (civil-rights activists would have been wrong at the time); no way to resolve conflicts between cultures; not every cultural rule is acceptable; societies actually share core values; based on tradition, not reason.
- Haidt's **[[Moral Foundations Theory]]** — six themes found across cultures: Care/Harm, Liberty/Oppression, Fairness/Cheating, Authority/Subversion, Loyalty/Betrayal, Sanctity/Degradation. Different emphasis explains much political variation.

#### Divine Command Theory
*Concept note: [[Divine Command Theory]]*
**Claim:** good = aligned with God's will; bad = contrary to it.
- **For:** we owe obedience to our Creator; God is all-good and all-knowing; God is the ultimate authority.
- **Against:** holy books disagree and are interpreted differently; a multicultural society won't adopt religious morality; scripture is silent on modern problems (wiretapping) → reasoning by analogy; the **Euthyphro dilemma** — is it good because God commands it, or does God command it because it's good?; based on obedience, not reason.

#### Ethical Egoism
*Concept note: [[Ethical Egoism]]*
**Claim:** each person has a duty to act in their own long-term self-interest (Ayn Rand).
- **For:** one life, make the best of it; we can't know what's best for others; charity breeds dependence; successful people create jobs; other theories are secretly self-interested too.
- **Against:** easy ≠ best; we *do* know a lot about what's good for others; charity rarely creates dependency; leads to blatantly immoral acts; helping others makes people happier.

---

### Overarching Frameworks — Shweder's Three Ethics (via Haidt)

| Ethic | People are first… | Leads to |
|---|---|---|
| **Autonomy** | Individuals with their own goals | Harm, rights, liberty, justice — dominant in the West |
| **Community** | Members of larger groups | Duty, loyalty, hierarchy, respect, patriotism |
| **Divinity** | Vessels of a divine soul | Sanctity, sin, purity, degradation |

**WEIRD** societies (Western, Educated, Industrialized, Rich, Democratic) are global outliers, leaning almost entirely on autonomy — and college-educated Americans are outliers even among Americans.

---

### Workable Theories

#### Kantianism — Immanuel Kant (1724–1804)
*Concept note: [[Kantianism]]*
- Moral laws are **universal** and grounded in **reason**. The only thing good without qualification is a **good will**. Focus on what we *ought* to do — duty — not what we want.
- **Categorical Imperative, 1st formulation:** act only from rules you could will to be universal laws. *False promise* → if everyone did it, promises would be meaningless → the rule contradicts itself → wrong.
- **2nd formulation:** treat yourself and others always as **ends in themselves**, never merely as means.
- **Perfect duty** — no exceptions (tell the truth). **Imperfect duty** — in general, not always (help those in need).
- **For:** rational; universal; treats everyone as moral equals.
- **Against:** one rule may not capture an action (stealing bread for starving kids); no way to resolve conflicts between perfect duties; no exceptions (hideous haircut); easy to rationalize.
- **Verdict:** workable.

#### Act Utilitarianism — Jeremy Bentham (1748–1832)
*Concept note: [[Act Utilitarianism]]*
- **Principle of Utility:** an act is right to the extent it increases total happiness of all affected parties. Sum the changes; positive = moral.
- **Consequentialist** — ignores motive entirely (the opposite of Kant).
- Who counts? Bentham: any being that can feel pleasure and pain.
- Weigh experiences by **intensity, duration, certainty, propinquity, fecundity, purity, extent**.
- **For:** focuses on happiness; down-to-earth; comprehensive.
- **Against:** where to draw the line; too much work per decision; apples-to-oranges costs; ignores our sense of right (break a promise for 101 vs. 100 units); **moral luck** — two equally drunk drivers judged differently by outcome.
- **Verdict:** workable.

#### Rule Utilitarianism
*Concept note: [[Rule Utilitarianism]]*
- Adopt the **rules** that, if everyone followed them, would produce the greatest total happiness.
- Kant asks "if everyone did it, would it be a *contradiction*?"; the rule utilitarian asks "would we be *better off*?"
- **For:** simpler calculus; exceptions don't overturn rules; solves moral luck (drunk driving is wrong even if you made it home); widely accepted.
- **Against (both utilitarianisms):** incommensurable goods; ignores **distribution** (10 units to each of 100 vs. 1001 to one person).
- **Verdict:** workable.

#### Social Contract Theory
*Concept note: [[Social Contract Theory]]*
- **Hobbes (1603–1679):** without enforced rules, life in the *state of nature* is "solitary, poore, nasty, brutish, and short." Rational people agree to rules plus a government to enforce them.
- **Rousseau (1712–1778):** legitimate authority rests on agreement, not force; no one is above the rules.
- **Definition:** morality is the set of rules governing how people treat each other that rational people will accept for mutual benefit, *on condition that others do too*.
- Needs **sanctions** for violations (the tax-cheat problem).
- **Rights ↔ duties** — **negative rights** (non-interference: free speech ≠ freedom from criticism) vs. **positive rights** (require action: public defender, schools); **absolute** vs. **limited** rights.
- **[[Rawls's Theory of Justice]]** — equal basic liberties for all; inequalities acceptable only if positions are open to all with fair opportunity *and* they benefit the least advantaged (**difference principle**).
- **For:** framed in rights; explains self-interest vs. the common good (tragedy of the commons); justifies civil disobedience against unjust laws (MLK's *Letter from Birmingham Jail*).
- **Against:** "I never signed it" (the contract is hypothetical); actions can be characterized multiple ways; poor at resolving conflicting rights; unfair to those unable to keep their side.
- **Verdict:** workable.

#### Virtue Ethics — Aristotle
*Concept note: [[Virtue Ethics]]*
- **Virtues** are habits of character formed by practice (diligence, honesty) that also bring emotional satisfaction.
- Each virtue is a **mean between two vices** (courage: between cowardice and rashness).
- A right action is what a **virtuous person** would do in the circumstances; virtues are the traits humans need to **flourish**.
- Considers the person, the action, *and* the results.
- **For:** focus on character; allows partiality to family; moral growth is a process; every dilemma is resolvable with enough wisdom; recognizes emotion.
- **Against:** disagreement about flourishing; can't guide policy; undermines accountability ("affluenza"); hard to know which virtue applies; circular definition.
- **Verdict:** workable.

---

### Comparing the Workable Theories

| Theory | Starting motivation | What makes an act right |
|---|---|---|
| Kantianism | Duty | A universal rule that doesn't lead to contradiction |
| Act utilitarianism | Doing good | Net increase in total happiness from *this act* |
| Rule utilitarianism | Doing good | A universal rule that leaves everyone better off |
| Social contract | Individual rights | A universal rule rational people accept if others do |
| Virtue ethics | Character | What a virtuous person would do |

All of them treat morality as **objective** and discoverable through **reason**.

### Extra detail the Ch2 review sheet asks about

#### Ethics vs. morality, in one line
**Morality** is a society's actual rules of conduct (what people do and expect). **Ethics** is the rational, systematic *study* of those rules: asking **why** something is right, with arguments a skeptic could accept.

#### Taste, prudence and fashion vs. ethics
Ethical questions involve **voluntary** choices that can **help or harm others**. "Pineapple on pizza is gross" (taste), "skipping oil changes will cost me more later" (prudence), and "cargo shorts are out" (fashion) don't. Keeping these separate stops us from treating every preference as a moral claim, and from dismissing real moral claims as "just opinion."

#### Rationalization example
An engineer ships code they know has a security hole because "everyone ships with some bugs" and "if I don't, they'll just replace me." The excuse protects the engineer's self-image and stops them from asking whether users will be harmed. Rationalizations are dangerous because they **short-circuit** ethical reasoning: the conclusion comes first and the reasons are invented afterward.

#### Why Kant ignores consequences
- Consequences aren't fully **in our control** (moral luck), but our **will** and our **reasons** are. Kant judges what is in our control.
- The only thing good **without qualification** is a **good will**: acting **from duty**, because it is right. Intelligence, courage or happiness can all serve bad ends.
- Moral rules must be **universal and certain**, and we can never be certain what consequences an act will have.

#### Perfect vs. imperfect duties
| | Perfect duty | Imperfect duty |
|---|---|---|
| Rule | Must **always** be done (or never violated) | Must be done **in general**, but you have latitude about when and how |
| Test | Universalizing the opposite produces a **logical contradiction** | Universalizing the opposite is possible but no rational person could **will** it |
| Examples | Don't lie; don't make false promises; don't commit suicide (Kant) | Help others in need; develop your talents |

#### Utility calculus factors (Bentham)
**Intensity** (how strong), **duration** (how long), **certainty** (how likely), **propinquity** (how soon), **fecundity** (likely to lead to more pleasure), **purity** (not followed by pain), **extent** (how many people affected).

#### Kant vs. rule utilitarianism: both use universal rules
| | Kant | Rule utilitarianism |
|---|---|---|
| Question asked of a rule | If everyone followed it, would it **contradict itself** (or treat people merely as means)? | If everyone followed it, would people be **better off** overall? |
| Basis | **Reason and duty**; consequences don't count | **Consequences** (total happiness) |
| Exceptions | None; perfect duties are absolute | A rule stands because it usually maximizes happiness |
| Example: lying | Wrong because a universal lying rule destroys trust and the point of speaking | Wrong because a society that permits lying is worse off |

They often reach the same answer, for **different reasons**.

#### Moral luck across the theories
**Moral luck** = factors outside a person's control affect how we judge them morally. Two equally drunk drivers: one gets home, the other hits a child.
- **Kant:** no problem. Both acted on the same maxim with the same will, so both acted equally wrongly.
- **Act utilitarianism:** a **serious problem**. Only consequences count, so the driver who got home did nothing wrong (or even did right), which seems absurd.
- **Rule utilitarianism:** largely solved. The rule "don't drive drunk" maximizes happiness, so both broke it.
- **Social contract:** largely solved. Both violated a rule rational people agree to (and both are punished under the law, though the law punishes the outcome more).
- **Virtue ethics:** mostly solved. Both showed the same vice (recklessness), though outcomes can affect what a virtuous person feels afterward.

#### Social contract: why rules, where they come from, what government does
- **Why rules:** without them we're in Hobbes's **state of nature**, a "war of all against all" where life is "solitary, poore, nasty, brutish, and short." No one can cooperate, trade or plan.
- **Where they come from:** rational people **agree** to them for mutual benefit, on condition everyone else follows them too.
- **Government's role:** to **enforce** the rules (sanctions), so that people can trust others will comply. Rousseau adds that legitimate government rests on the agreement of the governed, not force.

#### Martin Luther King Jr. on just and unjust laws
In *Letter from Birmingham Jail* (1963):
- A **just law** squares with the moral law; it **uplifts human personality**, and a majority applies it equally to itself.
- An **unjust law** degrades human personality; it's a code a **majority imposes on a minority but doesn't apply to itself**, or one the minority had **no part in creating** (they were denied the vote).
- One has a moral duty to disobey unjust laws, **openly, lovingly and accepting the penalty**. This is the social contract theory's justification of civil disobedience: the contract was broken for those excluded from it.

#### Rawls's difference principle
Behind a **veil of ignorance** (not knowing your place in society), rational people would choose:
1. Each person has an equal right to the most extensive set of **basic liberties** compatible with the same for everyone.
2. Social and economic inequalities are acceptable only if (a) they're attached to positions **open to all** under fair equality of opportunity, and (b) they are to the **greatest benefit of the least advantaged** (the **difference principle**).

Example: higher pay for doctors is just *if* it attracts people to medicine in ways that also benefit the poorest.

#### Rights: negative vs. positive, absolute vs. limited
| | Meaning | Example |
|---|---|---|
| **Negative right** | Others must **leave you alone** | Free speech; freedom of religion; privacy |
| **Positive right** | Others must **provide** something | Public education; a public defender |
| **Absolute right** | Guaranteed without exception | Right to life (in the strongest view) |
| **Limited right** | Can be restricted when it conflicts with others | Free speech doesn't cover true threats; right to education may be limited by budget |

Negative rights are usually treated as **more absolute**, positive rights as **more limited**.

#### Virtue ethics in more depth
- **Habituation:** you become honest by **practicing** honesty until it's part of your character. Virtue is learned like a skill.
- **The golden mean:** each virtue sits between a vice of **deficiency** and a vice of **excess**.
  - **Courage** is between cowardice (too little) and rashness (too much).
  - **Prudence/practical wisdom** (phronesis) is the master virtue that finds the mean in each situation.
  - Generosity is between stinginess and prodigality.
- **Eudaimonia (flourishing):** the goal of life is living well as a human being. Virtues are the traits that let humans flourish.
- **Intellectual virtues** (learned by teaching) vs. **moral virtues** (learned by habit).
- **Why better for personal decisions than policy:** it asks "what would a good person do?" and allows emotion, relationships and partiality, which fits personal life. Public policy needs **clear, impartial, enforceable rules** that people from different traditions can agree on, and people disagree about what flourishing means.

#### Core idea of each of the five workable models (one sentence each)
- **Kantianism:** act only on rules you could will everyone to follow, and never treat a person merely as a means.
- **Act utilitarianism:** do whatever act produces the greatest net happiness for everyone affected.
- **Rule utilitarianism:** follow the rules that would produce the greatest happiness if everyone followed them.
- **Social contract theory:** follow the rules that rational people would agree to for mutual benefit, provided others do too; rights and duties come from that agreement.
- **Virtue ethics:** do what a person of good character would do; build virtues through habit.

#### Which is most practical for technology problems?
There's no official answer, but a common position: **social contract theory** and **rule utilitarianism** work best for **policy** (laws, platform rules, codes of ethics) because they produce public, defensible rules; **Kantianism** is strong for questions of **consent, deception and using people as means** (dark patterns, data collection); **act utilitarianism** is good for weighing **trade-offs** but is risky with rights; **virtue ethics** guides an individual engineer's **professional character** (the ACM Code reads partly like a list of virtues). The best answers apply several and compare.

---

## Chapter 3: Networked Communications

> [!warning] Written from the textbook, not your notes
> Your vault had no Ch3 lecture notes or prep files, so this section was written from Quinn's *Ethics for the Information Age* (Ch3, "Networked Communications") and standard sources, organized around the instructor's Ch3 review sheet. Details marked **(check slides)** are the ones most likely to be framed differently in class.

### The Big Picture
1. **Email made communication nearly free, so spam exploded.** Botnets made it worse. It's the chapter's showcase for applying the five ethical theories (Anh the Acme Accountant).
2. **The internet changed how we live:** the web, apps, e-commerce, **cryptocurrencies**.
3. **Social media changed politics**: Arab Spring, George Floyd protests, January 6, plus misinformation and echo chambers.
4. **Censorship vs. freedom of expression:** Kant and Mill argue against censorship; the First Amendment protects speech, but not absolutely (FCC v. Pacifica). **Section 230** shields platforms.
5. **Children and inappropriate content:** filters and **CIPA**; sexting; police stings.
6. **Breaking trust online:** identity theft, fake reviews, **cyberbullying** (Megan Meier), **nonconsensual pornography**, and the power of **payment processors**.
7. **Internet addiction** and how governments (South Korea, China) and platforms respond.

### 1. Spam

#### What spam is
**Spam** is **unsolicited bulk email** (or messages): the same message sent to huge numbers of people who didn't ask for it, usually commercial.

#### The spam tsunami
- Spam was about **8% of all email in 2001** and rose to about **90% by 2009**.
- It was profitable because email is **nearly free to send**: spam costs roughly 1/100 of postal junk mail, so it pays even if only **1 in 100,000** recipients buys.
- **Effects:** clogged inboxes, wasted time and bandwidth, ISPs forced to buy filtering, legitimate mail lost to false positives, users less willing to trust email, and spam used to deliver **phishing** and **malware**.
- **Response:** the **CAN-SPAM Act (2003)** (requires a valid return address and an opt-out mechanism; bans deceptive headers), blacklists, and machine-learning filters. Spam is now mostly caught before it reaches you, but the arms race continues.

#### How spammers collect addresses
- **Harvesting**: bots scrape addresses from web pages, forums, newsgroups and social media.
- **Dictionary attacks**: generating likely addresses (john@, jsmith@…) at a domain and seeing which don't bounce.
- **Buying lists** from other spammers or data brokers.
- **Contests, sign-ups and "opt-out" links**: replying or clicking "unsubscribe" confirms the address is live.
- **Malware** that steals address books from infected machines.

#### Botnets
- A **bot** is a computer infected with malware that lets an outsider control it. A **botnet** is a network of thousands to millions of them, controlled by a **bot herder** through a command-and-control server.
- Botnets send most spam: the mail comes from innocent victims' machines, so blocking one sender's IP does nothing and the real spammer stays hidden. Examples: Rustock and Grum each sent billions of spam messages a day before being shut down (2011–2012).
- Botnets are also used for DDoS attacks (see Ch7, Mirai).

#### The need for social-technical solutions
New technologies create new social situations. Communication used to be **two-way and roughly fair** (sending cost the sender as much as the receiver). Email made **one-way, near-free** communication possible, so the cost of spam falls mostly on recipients. The fix has to be both **technical** (filters, authentication like SPF/DKIM) and **social** (laws, norms, policies).

#### Case study: Anh the Acme Accountant (check slides)
**Scenario (Quinn's "Ann the Acme Accountant"):** Anh is an accountant at Acme Corporation. Her daughter is selling Girl Scout cookies, and Anh sends one email to everyone in the company (well over a hundred employees) advertising them. Acme **allows** limited personal use of its email system. Is Anh's action wrong?

| Theory | Typical analysis | Typical conclusion |
|---|---|---|
| **Kantian** | Anh's motive (help her daughter) isn't the problem. Universalize "use the company email to advertise to everyone whenever you have something to sell": if everyone did it, inboxes would fill with ads and email would stop being useful for work. She also treats coworkers as a **means** to sales without their consent. | **Wrong** |
| **Act utilitarian** | Benefits: some coworkers want cookies and are glad to know; the troop raises money; Anh is happy. Harms: each recipient loses a few seconds deleting it. If net benefits exceed the small time costs, it's fine. | **Not wrong (permissible)** |
| **Rule utilitarian** | Rule: "employees may send company-wide ads." If everyone followed it, the flood of messages would waste huge amounts of time and bury important email. | **Wrong** |
| **Social contract** | Acme's policy permits personal email, and no one's **rights** are violated: coworkers can delete it, nothing is coercive. Rational employees would accept occasional personal messages. | **Not wrong** |
| **Virtue ethics** | Anh is a good parent and a helpful coworker, but a virtuous person also shows **consideration** for others' time and judgment about the setting. A virtuous person might use a voluntary channel instead. | **Mixed; leans toward a better way** |

**Lesson:** the theories don't always agree. A common resolution is that Anh should use an **opt-in** method (a bulletin board, a "for sale" channel, or a sign-up list), which gets the benefits without imposing on anyone.

### 2. Internet Interactions

- **World Wide Web:** networked hypertext (URLs, links) running on the internet. Uses: shopping (e-commerce), banking, education, entertainment, government services, health information, social networking.
- **Mobile apps** have largely replaced the browser for many tasks.
- **Crowdsourcing:** getting work or ideas from large groups online (Wikipedia, citizen science, Kickstarter).
- **The darknet / dark web:** sites reachable only through tools like **Tor**; used by dissidents and journalists as well as for illegal markets (Silk Road).
- **Anonymity:** valuable for whistle-blowers, abuse victims and political dissidents; also lets harassers, trolls and criminals avoid accountability.

#### Cryptocurrencies
**Main features of cryptocurrencies like Bitcoin:**
- **Digital money** with no physical form, created by Satoshi Nakamoto (pseudonym) in 2008–2009.
- **Decentralized:** no central bank or company controls it.
- **Blockchain:** a public, append-only **distributed ledger** of every transaction. Each block contains a cryptographic hash of the previous one, so altering history would require redoing all later blocks.
- **Pseudonymous** (not fully anonymous): transactions are public, identities are hidden behind addresses.
- **Limited supply** (Bitcoin is capped at 21 million coins).
- **Irreversible** transactions; **volatile** prices; used for investment/speculation, cross-border payments, and also ransomware and illicit markets.

**Consensus protocols:** how a decentralized network agrees on which transactions are valid.

| | Proof of work (PoW) | Proof of stake (PoS) |
|---|---|---|
| How a block gets added | **Miners** compete to solve a hard computational puzzle (finding a hash below a target); the winner adds the block and earns new coins | **Validators** are chosen (partly at random) in proportion to the coins they **stake** as collateral; dishonest validators lose their stake ("slashing") |
| Security comes from | The cost of electricity and hardware (to cheat you'd need over 50% of the computing power) | The economic value at risk (you'd need a majority of staked coins) |
| Energy use | **Enormous** | Tiny (Ethereum cut its energy use by about 99.9% when it switched in the 2022 "Merge") |
| Criticism | Environmental cost | Favors those who already hold the most coins ("rich get richer"); newer, less battle-tested |
| Example | Bitcoin | Ethereum (since 2022) |

**Environmental concerns of mining:**
- Bitcoin's electricity use is comparable to that of a **mid-sized country** (on the order of 100+ TWh per year).
- Much of it comes from **fossil fuels**, producing large **carbon emissions**.
- **Electronic waste** from specialized mining hardware (ASICs) that becomes obsolete in a few years.
- Strain on local power grids, noise, and water use for cooling; some miners revived old coal and gas plants.

### 3. Text Messaging and the Political Impact of Social Media

- **Text messaging** transformed developing economies: **M-PESA** (Kenya, 2007) let people send money by text, bringing banking to millions without banks. Twitter began as a text-message-based service.

#### The Arab Spring (2010–2012)
- Began in **Tunisia** after street vendor **Mohamed Bouazizi** set himself on fire (December 2010); videos spread on Facebook and YouTube.
- In **Egypt**, the Facebook page "**We Are All Khaled Said**" (about a man beaten to death by police) helped organize the January 25, 2011 protests in Tahrir Square. The Mubarak government **shut down the internet** for about five days. Mubarak resigned in February 2011.
- **Role of social media:** spreading information past state-controlled media, organizing protests, showing the world what was happening. **Debate:** was it the cause, or just a tool (people had protested before Facebook)? Governments later learned to use the same tools for surveillance and propaganda.

#### The George Floyd protests (2020)
- Teenager **Darnella Frazier's** cellphone video of Minneapolis police officer Derek Chauvin kneeling on George Floyd's neck spread worldwide.
- **#BlackLivesMatter** posts organized protests in hundreds of cities, shared bail funds, livestreamed police actions, and documented abuses.
- Social media also spread **misinformation** and performative activism (#BlackoutTuesday flooded the hashtag that activists needed for information).

#### January 6, 2021
- Supporters of President Trump stormed the U.S. Capitol to stop certification of the 2020 election.
- The "**Stop the Steal**" movement and false claims of a stolen election spread on **Facebook, Twitter, YouTube**, and fringe sites like **Parler** and **TheDonald.win**, where people openly planned the event; participants livestreamed and posted from inside the building, which later helped the FBI identify them.
- **Aftermath:** Twitter and Facebook **banned President Trump**; Apple and Google removed Parler from their app stores and **Amazon Web Services** stopped hosting it. This raised questions about private companies' power over speech (and whether that's "censorship").

#### Misinformation and echo chambers
- **Misinformation** (false, spread without intent) vs. **disinformation** (false, spread deliberately). Russia's **Internet Research Agency** ran fake accounts to inflame divisions during the 2016 U.S. election.
- **Echo chambers / filter bubbles:** algorithms show people what they already agree with and what keeps them engaged, so groups polarize.
- **Fake reviews:** paid or bot-written reviews distort e-commerce. The **FTC's 2024 rule** banned buying, selling or writing fake reviews.

### 4. Censorship

**Censorship** is an attempt to suppress or regulate public access to material considered offensive or harmful.

- **Direct censorship:** (1) **government monopolization** of media (Soviet Union), (2) **prepublication review** (governments approving material before release; used for national security secrets), (3) **licensing and registration** (e.g., broadcast licenses).
- **Self-censorship:** the most common kind; publishers and platforms avoid offending advertisers, governments or audiences. **Ratings systems** (movies, games) are a form of it.

**Challenges the internet poses to censorship:**
- **Many-to-many** communication (anyone can publish, not just a few broadcasters).
- **Dynamic** connections and constantly changing content.
- **Huge** number of computers and users.
- **Global**: content crosses borders.
- Hard to tell **minors from adults** online.

**Government filtering varies:** North Korea (almost no access), China's "**Great Firewall**," Saudi Arabia's centralized filtering, Germany banning neo-Nazi sites, the U.S. restricting minors' access to pornography.

#### Ethical perspectives on censorship
- **Kant** (Enlightenment): "*Sapere aude*: Have the courage to use your own reason." People must be free to think and publish their reasoning. Censorship keeps people in **immaturity**, denying them the use of their reason. It treats them as children, not rational ends in themselves.
- **John Stuart Mill** (*On Liberty*, 1859): censorship is wrong because:
  1. The censored opinion **may be true**, and we aren't infallible.
  2. Even a false opinion usually contains **part of the truth**.
  3. Even if the received opinion is wholly true, unless it's **challenged** it becomes a "dead dogma" that people hold without understanding.
  4. Truth is strengthened by debate.
- **Mill's Principle of Harm:** "The only ground on which power can be rightfully exercised over any member of a civilized community, against his will, is to **prevent harm to others**." His own good is not enough reason. Applied to expression: speech should be free unless it **harms others** (incitement, threats, defamation, fraud); offending people is not the same as harming them. It is the main philosophical basis for broad free speech.

### 5. Freedom of Expression

- **History:** England required licenses to print until 1695; **seditious libel** made criticizing the government a crime. Colonial struggles (the Zenger trial, 1735) led to the **First Amendment** (1791): "Congress shall make no law ... abridging the freedom of speech, or of the press..."
- **Not absolute.** It protects against **government** restriction, not private companies. Categories with less or no protection: **libel and slander** (defamation), **true threats**, **incitement** to imminent lawless action, **fighting words**, **obscenity**, child sexual abuse material, false advertising. **Political speech** gets the strongest protection.
- Freedom of expression is a **negative right**, and a **limited** one: it must be balanced against harm to others.

#### FCC v. Pacifica Foundation (1978)
- A Pacifica radio station in New York aired **George Carlin's "Filthy Words"** monologue in the **early afternoon**; a father driving with his young son complained.
- The Supreme Court ruled **the FCC can restrict "indecent" (not just obscene) content on broadcast radio and TV** during hours when children are likely to be listening.
- Reasoning: broadcast media are **uniquely pervasive** (they come into the home uninvited) and **uniquely accessible to children**.
- **Significance:** broadcast media get the **most limited First Amendment protection** of any medium. Indecent content is restricted to late-night "safe harbor" hours (10 p.m.–6 a.m.). Later, the Court refused to extend this to the internet (*Reno v. ACLU*, 1997), because the internet isn't as invasive.

#### Section 230 of the Communications Decency Act (1996)
- The **Communications Decency Act** tried to criminalize "indecent" online material that minors could see. *Reno v. ACLU* (1997) struck those parts down, but **Section 230 survived**.
- **What it protects:**
  1. **230(c)(1):** "No provider or user of an interactive computer service shall be treated as the **publisher or speaker** of any information provided by another." Platforms aren't legally liable for what their **users post** (defamation, etc.).
  2. **230(c)(2), the "Good Samaritan" clause:** platforms aren't liable for **good-faith moderation**, removing content they find objectionable, even constitutionally protected content.
- **Exceptions:** federal criminal law, intellectual property (the DMCA handles that; see Ch4), and sex trafficking (**FOSTA-SESTA**, 2018).
- **Why it matters:** often called "the 26 words that created the internet." Without it, YouTube, Facebook, Reddit, review sites and comment sections would face lawsuits over every post, so they'd either censor heavily or not moderate at all.
- **Debate:** critics on the left say it lets platforms profit from misinformation and harassment without responsibility; critics on the right say it lets platforms censor conservative speech. Defenders say repealing it would mean either over-removal or a moderation-free cesspool, and would entrench big companies that can afford lawyers. *Gonzalez v. Google* (2023): the Supreme Court declined to narrow it.

### 6. Children and Inappropriate Content

- **Web filters:** software that blocks sites using **blacklists** (lists of banned sites) or **content analysis** (keywords, image recognition). Problems: **overblocking** (blocking breast-cancer or sex-education sites), **underblocking**, and a false sense of security.

#### The Children's Internet Protection Act (CIPA, 2000)
- **Libraries and schools** that receive federal technology funding (the **E-rate** program and certain grants) must install **filters** blocking obscene images, child pornography, and material "harmful to minors" on all computers.
- **Adults** can ask librarians to **disable** the filter for "bona fide research or other lawful purposes."
- **Supreme Court:** *United States v. American Library Association* (**2003**, 6–3) **upheld** CIPA. Congress may attach conditions to funding; libraries aren't forced to filter, they can decline the money; and adults can have filters turned off.
- Earlier, broader laws failed: the CDA's indecency provisions (*Reno v. ACLU*, 1997) and the Child Online Protection Act (COPA, 1998; struck down by 2009).

#### Ethical evaluations of CIPA (check slides)
| Theory | Analysis |
|---|---|
| **Kantian** | The goal (protecting children) is good, but the policy uses **imperfect filters** that block legitimate information and inconvenience adults, who must ask permission to read lawful material. It treats library patrons as suspects and limits their reasoning. Quinn's Kantian analysis treats CIPA as **wrong** because it inevitably restricts access to legitimate information for the sake of an end. |
| **Act utilitarian** | Weigh benefits (children shielded from harmful content, parents reassured) against harms (overblocking blocks health and educational information; poorer patrons who rely on libraries lose access; filters can be bypassed, so the benefit is uncertain; cost). Conclusion **depends on the numbers**, but filters' errors make the outcome doubtful. |
| **Social contract** | Freedom of expression and access to information are rights rational people would insist on, and limits are acceptable only when they prevent clear **harm**. Blocking adults' lawful information violates that; allowing adults to disable filters partly fixes it. Quinn's social contract analysis treats CIPA as **wrong** (or at best weakly justified) because it limits access to information in a free society. |

#### Sexting among minors
- **Sexting:** sending sexually explicit photos or messages by phone.
- **Risks:** images get forwarded or posted, leading to humiliation, bullying, sextortion, and in some cases suicide (e.g., Jessica Logan, 2008).
- **Legal issue:** a sexual image of anyone under 18 is legally **child pornography**, even if the minor took it of themselves. Teens have been charged with **producing or distributing child pornography** and some have had to **register as sex offenders** (e.g., Phillip Alpert, 18, in Florida). Many states have since passed laws treating teen sexting as a lesser offense.

#### Police sting operations targeting online predators
- Police (and groups like **Perverted Justice**, featured on NBC's ***To Catch a Predator***) pose online as minors, and arrest adults who arrange to meet them for sex.
- **For:** catches predators before they harm a real child; the adult showed real intent.
- **Against:** possible **entrapment** (police create a crime that wouldn't otherwise occur); punishes thought or intention rather than harm to a real victim; TV turned justice into entertainment (the 2006 suicide of a Texas prosecutor, Louis Conradt, during a televised sting raised alarm); evidence chain problems.
- **Ethical analysis:** a utilitarian may support stings if they prevent real abuse; a Kantian may object that deceiving people to create a crime uses them as means; others argue that the suspect's free choice to pursue a "child" shows a real wrong.

### 7. Breaking Trust

#### Identity theft and false information
- **Identity theft:** misusing someone's identity (SSN, credit cards) for fraud, often through **phishing** or data breaches.
- **False information:** online content is easy to publish and hard to verify; health misinformation, fake news, deepfakes.

#### Cyberbullying: the Megan Meier case
- **Megan Meier**, a **13-year-old** in Missouri, was befriended on **MySpace** in 2006 by "**Josh Evans**," a fake 16-year-old boy. The account was created by **Lori Drew** (the mother of a former friend), her daughter and an employee.
- "Josh" turned on Megan, telling her "the world would be a better place without you." Megan died by **suicide** that day.
- No Missouri law covered it. Federal prosecutors charged Drew under the **Computer Fraud and Abuse Act** for violating MySpace's terms of service (using a fake profile); she was convicted of misdemeanors in 2008, but the judge **overturned** the conviction in 2009 (violating a site's terms can't be a federal crime, or millions of people would be criminals).
- **Legislation:** Missouri updated its harassment law (2008) to cover **electronic communication** and cyberbullying; many other states did too. The proposed federal **Megan Meier Cyberbullying Prevention Act** did not pass.

#### Nonconsensual pornography ("revenge porn")
- **Definition:** sexually explicit images or videos distributed **without the consent** of the person shown, often by an ex-partner, sometimes from hacking, and increasingly as AI-generated **deepfakes**.
- **Government response:** nearly every U.S. state (48 states plus D.C.) now criminalizes it. Hunter Moore, who ran the site IsAnyoneUp.com, was sentenced to prison (2015). The federal **TAKE IT DOWN Act (2025)** made it a federal crime to publish nonconsensual intimate images, including AI deepfakes, and requires platforms to remove them **within 48 hours** of a valid request.
- **Platform response:** Google and Bing remove such images from search on request; Facebook/Meta uses **hashing** (StopNCII.org) so a known image can't be re-uploaded; Reddit and Twitter banned it.

#### Payment processors as censors
- **Pornhub (2020):** a *New York Times* column by Nicholas Kristof ("The Children of Pornhub," December 2020) documented rape videos and child sexual abuse material on the site. **Visa and Mastercard** stopped processing payments for Pornhub. Within days Pornhub **removed millions of unverified videos** (roughly 10 million, most of its library), banned downloads, and allowed uploads only from **verified** users. Payment processors accomplished what years of complaints and lawsuits hadn't.
- **Steam and itch.io (2025):** after pressure from an advocacy group (Collective Shout) on payment processors, **Valve** changed Steam's rules in July 2025 to ban content that might violate processors' standards and removed many adult-themed games; **itch.io** de-indexed adult games. Streaming platforms such as **Twitch** have likewise adjusted content policies around what payment and advertising partners will accept. (check slides for the Twitch example used in class)
- **The ethical issue:** a handful of financial companies, which no one elected and which aren't bound by the First Amendment, can effectively decide what **legal** content exists online.
  - **Payment processors:** should they act only on illegal content, apply transparent standards, and offer appeals?
  - **Game platforms:** should they set and enforce their own clear policies rather than letting processors dictate?
  - **Developers:** create responsibly, follow platform rules, and avoid harmful content, while having a right to fair notice.
- **Heckler's veto:** when speech is suppressed because of the **hostile reaction** (or threatened reaction) of opponents, so a small, loud group can effectively decide what everyone else may see. Here, a pressure campaign aimed at processors removed content many adults legally wanted.

#### Frances Haugen's testimony (2021)
- A former **Facebook** product manager who leaked tens of thousands of internal documents ("**The Facebook Files**," *Wall Street Journal*) and testified to the **U.S. Senate in October 2021**.
- Facebook's own research showed **Instagram worsened body-image issues for about 1 in 3 teen girls**, and teens linked it to anxiety, depression and suicidal thoughts.
- She testified that the company **knew** its products harmed children and fueled division and misinformation, but repeatedly chose **profit and engagement over safety**, and she called for Congress to regulate it.

### 8. Internet Addiction

- Some psychiatrists argue excessive internet use can be an addiction, with **excessive use** (losing track of time), **withdrawal** (anger, tension when unable to go online), **tolerance** (needing more), and **negative consequences** (lying, fatigue, isolation, poor achievement).
- **Jerald Block** (*American Journal of Psychiatry*, 2008) identified **three main variants**:
  1. **Excessive gaming**
  2. **Sexual preoccupations** (online pornography)
  3. **Email / text messaging**
- The WHO added **gaming disorder** to the ICD-11 (2019); the DSM-5 lists "internet gaming disorder" as a condition for further study. Many experts still debate whether it's a true addiction or a symptom of other problems (depression, ADHD, social anxiety).
- **Contributing factors:** social (peer culture), personality, and **design**: variable rewards, infinite scroll, loot boxes, and engagement-maximizing algorithms.

**Government responses:**
- **South Korea:** the "**Shutdown Law**" (also called the Cinderella Law, 2011) banned children **under 16** from playing online games between **midnight and 6 a.m.** (repealed in 2021); government-funded **counseling and treatment camps** for internet addiction.
- **China:** limits on minors since 2019; in **2021** regulations restricted minors to **one hour of online gaming** (8–9 p.m.) on **Fridays, weekends and holidays**, enforced with real-name registration and facial recognition; treatment camps (some notorious for harsh methods).

**Ethical question: who is responsible?**
- **Individual responsibility:** adults (and to some degree teens) make choices about their time; addiction may diminish but doesn't erase responsibility.
- **Society/parents:** set limits for children; provide treatment.
- **Developers:** may bear responsibility when they deliberately design for compulsion (variable reward schedules, loot boxes targeted at minors). The ACM Code (1.1, 1.2) asks designers to consider well-being and avoid harm.

### 9. Ch3 Key Terms Glossary
| Term | Meaning |
|---|---|
| Spam | Unsolicited bulk email |
| Botnet / bot herder | Network of malware-controlled computers / the person controlling them |
| Cryptocurrency | Decentralized digital money (Bitcoin) |
| Blockchain | Public, append-only distributed ledger linked by hashes |
| Proof of work | Consensus by solving costly puzzles (energy-intensive) |
| Proof of stake | Consensus by validators staking coins |
| Anonymity | Acting without revealing identity; protects dissidents and enables abuse |
| Decentralization | No central authority controls the system |
| Internet censorship | Suppressing online material (direct or self-censorship) |
| Freedom of expression | First Amendment negative right; not absolute |
| Principle of Harm | Mill: restrict liberty only to prevent harm to others |
| Section 230 | Platforms not treated as publisher of user content; Good Samaritan moderation |
| FCC v. Pacifica | Broadcast indecency can be restricted; broadcast has least protection |
| CIPA | Filters required in federally funded schools/libraries; upheld 2003 |
| Misinformation / disinformation | False info spread unintentionally / deliberately |
| Echo chamber | Environment reinforcing existing beliefs |
| Fake reviews | Paid or bot reviews; banned by FTC rule (2024) |
| Cyberbullying | Harassment using electronic communication (Megan Meier) |
| "Revenge" porn | Nonconsensual intimate imagery |
| Heckler's veto | Suppressing speech because of opponents' hostile reaction |
| Internet addiction | Compulsive use; Block's three variants: gaming, sex, email/texting |
| ACM Code of Ethics | Professional duties (1.1 well-being, 1.2 avoid harm, etc.; see Ch9) |

### 10. Ch3 One-Page Summary
- Spam thrived because email is nearly free; botnets hide spammers. Anh's case shows theories disagreeing; **opt-in** is the ethical fix.
- Crypto: blockchain, decentralization; **PoW** (energy-hungry) vs. **PoS**.
- Social media: organizing tool (Arab Spring, George Floyd) and a misinformation and coordination tool (Jan 6, IRA).
- **Kant** (use your own reason) and **Mill** (truth needs debate; **Principle of Harm**) oppose censorship.
- First Amendment isn't absolute; **Pacifica** gives broadcast the least protection; **Section 230** protects platforms.
- **CIPA** upheld (2003); filters overblock; sexting by minors can be prosecuted as child pornography; stings raise entrapment concerns.
- **Megan Meier** → state cyberbullying laws; nonconsensual porn now criminal nearly everywhere (TAKE IT DOWN Act 2025).
- **Payment processors** can force content changes (Pornhub, Steam), raising the **heckler's veto** problem.
- **Haugen:** Facebook knew Instagram harmed teens. **Block's** three addiction variants; South Korea and China limit kids' gaming.

---

## Chapter 4: Intellectual Property
*Source: your [[CS304 Ch4 Review]] note.*

> [!summary] If you only have 10 minutes
> Read **The Big Picture**, the **four protections table**, the **fair use four factors**, and the **DMCA** section. Those four ideas sit under almost every review question.

---

### The Big Picture

The chapter tells one story:

1. **Why should anyone own an idea?** Locke's natural-rights theory works well for land and poorly for ideas. The better justification is that IP rights are **prudential rights**: society grants them because doing so produces more creativity.
2. **How does the law protect ideas?** Four tools: **copyright, patent, trademark, trade secret.** Each one is a deal: limited exclusive control now, the **public domain** later.
3. **Fair use** is the pressure valve that keeps the deal fair to the public.
4. **Digital technology broke the old balance.** Copies became perfect and free. Industry answered with **DRM**, lawsuits against **P2P**, and the **DMCA**. Platforms got **safe harbor**.
5. **Software** is an awkward fit for all four protections, which produced **open source**, **clean room** design, and **patent trolls**.
6. **AI** is the newest stress test: is training on copyrighted works fair use, and can a machine be an author?

```
Justification (Locke vs. prudential rights)
        ↓
Protections (copyright · patent · trademark · trade secret)  ⇄  limits (fair use, public domain)
        ↓
Digital pressure (P2P, DRM, DMCA, Content ID)
        ↓
Software (licenses, open source, clean room, patents)  →  AI (training, authorship)
```

---

### 1. Why Protect Intellectual Property?

#### What intellectual property is

**Intellectual property** is any unique product of the human intellect that has commercial value: books, songs, software, inventions, logos, formulas. The law protects the **expression** or **application** of an idea, not the bare idea itself.

The ethical problem is that intellectual objects are **non-rivalrous**. If I take your bike, you no longer have it. If I copy your song, you still have it. That's why arguments built for physical property don't transfer cleanly.

#### John Locke's natural-rights theory

From the *Second Treatise of Government* (1690):

1. People have a natural right to their own body and their own **labor**.
2. When you **mix your labor** with something from the commons, it becomes yours.
3. Two limits (the **Lockean provisos**): you must leave **"enough and as good"** for others, and you may not take more than you can use before it **spoils**.

Applied to IP: if I labor to write a novel, the novel is mine, just as the field I clear and plant is mine.

#### Why Locke struggles with ideas (and especially digital ideas)

| Problem | Why it matters |
|---|---|
| **Independent creation** | Two people can independently produce the same idea or work. Under labor-mixing, both labored, so who owns it? Land can't be "independently" cleared twice. |
| **Copying isn't taking** | Locke's theory explains why taking your property wrongs you: you lose it. Copying an idea leaves you with it. The harm, if any, is lost *profit*, not lost *property*. |
| **Ideas build on ideas** | Every work draws on earlier works. It's hard to say whose labor is in what. |
| **The provisos** | Owning an idea forever can fail to leave "enough and as good" for others. Ideas don't spoil, so the spoilage limit never applies. |
| **Digital contexts** | Perfect copies cost nothing, so the "loss" from copying is even harder to pin down; remixes and mashups blur whose labor is whose. |

#### Natural rights vs. prudential rights

| | Natural right | Prudential right |
|---|---|---|
| Source | Exists by nature, before and apart from any law | Granted by society |
| Justification | Inherent in being human (Locke) | Granting it makes society better off (consequentialist) |
| Limits | Hard to justify limiting it | Limited by design to whatever maximizes the benefit |
| Fit for IP | Poor (see the problems above) | **Quinn's preferred view** |

Quinn's conclusion: IP rights are best seen as **limited prudential rights**. Society gives creators temporary control *because* that encourages creation, and only for as long as it serves that purpose.

#### The U.S. Constitution

Article I, Section 8, Clause 8 gives Congress the power:

> "To promote the Progress of Science and useful Arts, by securing for limited Times to Authors and Inventors the exclusive Right to their respective Writings and Discoveries."

Three things to notice:
- The **goal** is the *public* good ("promote the Progress"), not the creator's reward. The reward is a means.
- The right is for **limited times**. Ending in the public domain is part of the design.
- This is a **prudential / utilitarian** justification, and a kind of **social contract**: the creator gets a temporary monopoly, the public eventually gets the work.

> [!tip] Connecting to Ch2 theories
> - **[[Act Utilitarianism|Utilitarian]]:** IP law is justified if it produces more creative works overall than it costs in restricted access. This is the Constitution's logic.
> - **[[Social Contract Theory|Social contract]]:** rational people would agree to temporary monopolies so creators keep creating, as long as everyone else respects them too.
> - **[[Kantianism|Kantian]]:** pirating treats the creator merely as a means; a universal maxim of "copy whatever you like" would undermine the creative work you're copying.
> - **[[Virtue Ethics]]:** honesty and fairness, giving credit where it's due.

---

### 2. The Four Legal Protections

| | **Copyright** | **Patent** | **Trademark** | **Trade secret** |
|---|---|---|---|---|
| Protects | Original **expression** fixed in a tangible form (text, code, music, art) | An **invention**: a novel, useful, non-obvious process or thing | A word, symbol, logo or design that identifies a **source** of goods | Confidential business information that gives a competitive edge |
| How you get it | Automatic on creation (registration helps in court) | Apply to the USPTO; examined and granted | Use in commerce (registration strengthens it) | Keep it secret (NDAs, access control) |
| Duration | Life of author **+ 70 years**; works for hire **95** years from publication (or 120 from creation, whichever ends first) | **20 years** from filing | **Indefinite**, as long as it's used and stays distinctive | **Indefinite**, as long as it stays secret |
| Disclosure | Work is public | **Must publicly disclose** how it works | Public | None, that's the point |
| Weakness | Doesn't protect ideas; fair use exceptions | Expensive; has to survive challenges | **Genericide** (aspirin, escalator, thermos) | **No protection** against independent discovery or reverse engineering, or once it leaks |
| Classic example | A novel, a program's source code | A drug compound, an engine design | Nike swoosh, "Coca-Cola" | The Coca-Cola formula, KFC's recipe |

**Ethical implications in one line each:**
- **Copyright:** rewards expression without locking up ideas, but very long terms shrink the public domain.
- **Patent:** a trade, a monopoly in exchange for teaching the public how it works. Abused when patents are too broad or used only to sue.
- **Trademark:** protects *consumers* from confusion as much as owners. Low ethical controversy.
- **Trade secret:** gives nothing back to the public and depends on employee confidentiality, which raises fairness questions about non-competes and job mobility.

#### Moral rights

Separate from economic rights. Recognized strongly in Europe (Berne Convention), weakly in the U.S. (the Visual Artists Rights Act of 1990 covers only visual art).
- **Attribution:** the right to be credited as the author.
- **Integrity:** the right to object to distortion or mutilation of the work.

---

### 3. Copying, Plagiarism and Fair Use

These three are often confused. They answer different questions.

| | Question it answers | Wrong against whom | Legal or ethical? |
|---|---|---|---|
| **Copying (infringement)** | Did you reproduce a protected work without permission? | The **copyright holder** (economic harm) | Legal |
| **Plagiarism** | Did you present someone else's work or ideas as your own? | The **author and your audience** (deception) | Ethical / academic |
| **Fair use** | Is this unlicensed use allowed anyway? | No one, if it qualifies | Legal defense |

They're independent:
- You can **plagiarize without infringing**: passing off a public-domain Shakespeare passage as your own.
- You can **infringe without plagiarizing**: uploading a whole movie with full credit to the studio.
- **Citation fixes plagiarism, not infringement.** Permission or fair use fixes infringement.

#### The fair use test (17 U.S.C. §107)

Courts weigh **four factors**. No single one decides.

1. **Purpose and character of the use.** Commercial or nonprofit/educational? **Transformative** (new meaning or purpose) or just a substitute?
2. **Nature of the copyrighted work.** Factual works get less protection than highly creative ones; unpublished works get more.
3. **Amount and substantiality used.** How much was taken, and was it the "heart" of the work?
4. **Effect on the market** for the original. Does the use substitute for it or cut into licensing? Often the most important factor.

Typical fair uses: criticism, commentary, news reporting, teaching, scholarship, research, parody.

#### Landmark cases

| Case | Holding | Lesson |
|---|---|---|
| **Sony v. Universal** (1984, "Betamax") | Recording TV to watch later (**time-shifting**) is fair use; a device with **substantial non-infringing uses** isn't illegal just because it *can* infringe | Technology isn't guilty for how some people use it |
| **Campbell v. Acuff-Rose** (1994) | 2 Live Crew's parody of "Oh, Pretty Woman" could be fair use even though commercial | Transformative use matters more than commercial status |
| **Kelly v. Arriba Soft** (2003), **Perfect 10 v. Amazon** (2007) | Search-engine thumbnails are fair use | New purpose (finding images) = transformative |
| **Authors Guild v. Google** (2015) | Scanning millions of books to make them searchable, showing snippets, is fair use | Mass copying can be fair if the output doesn't substitute for the book |
| **Google v. Oracle** (2021) | Google's reuse of Java API declarations in Android was fair use | Interfaces that let programmers reuse skills get breathing room |
| **Warhol Foundation v. Goldsmith** (2023) | Licensing a Warhol print of Prince to a magazine was *not* fair use | "Transformative" has limits when the use competes with the original's market |

#### Thinking about fair use ethically

The creator's interest (fair compensation, control) and the public's interest (access to knowledge, criticism, education) are both legitimate. Fair use is the place where IP law admits that **the public's interest is the reason the right exists at all**. A use is ethically strongest when it adds something new, takes no more than needed, and doesn't replace the original in its market.

---

### 4. The Public Domain, Term Extension and Orphan Works

#### The public domain

Works no one owns: expired copyrights, works dedicated to the public, and things that can't be copyrighted (facts, government works). Anyone can copy, adapt or sell them.

**Why it matters for creativity:** new work is built from old work. Disney's *Snow White*, *Pinocchio*, *Cinderella* and *The Jungle Book* were built on public-domain stories. Shakespeare borrowed plots freely.

#### Copyright term extension

| Year | Term |
|---|---|
| 1790 | 14 years + one 14-year renewal |
| 1976 | Life + 50 years |
| 1998 (**Sonny Bono Copyright Term Extension Act**, the "Mickey Mouse Protection Act") | Life + 70; corporate works 95 years |

- **Eldred v. Ashcroft** (2003): the Supreme Court upheld the extension. Congress can set any "limited" term, even a very long one.
- The 1998 extension **froze the public domain for 20 years**: almost nothing new entered it from 1999 to 2018.
- *Steamboat Willie* (1928) finally entered the public domain on January 1, **2024**. Works from 1930 entered on January 1, 2026.

**The ethical critique:** extending terms for works **already created** can't encourage their creation. It transfers value from the public to current owners, which contradicts the Constitution's own prudential justification.

#### Orphan works

A work still under copyright whose **owner can't be found or contacted** (dead author, defunct publisher, no records). Nobody can get permission, so nobody uses it, and old films, photographs and books decay unused, even though the owner probably wouldn't object.

Reform ideas:
- **Diligent-search safe harbor:** if you searched in good faith, you owe only reasonable compensation if the owner later appears (proposed in the U.S. Shawn Bentley Orphan Works Act, 2008, which passed the Senate but died in the House).
- **The EU Orphan Works Directive** (2012) lets libraries and archives digitize orphan works after a diligent search.
- **Registration or renewal formalities** so ownership stays traceable.
- **Shorter terms** or **extended collective licensing**.

#### Creative Commons

Founded in 2001 by **Lawrence Lessig**. Lets creators keep copyright but grant permissions in advance with standard licenses, mixing these elements:
- **BY** (credit me) · **SA** (share-alike: derivatives must use the same license) · **NC** (non-commercial) · **ND** (no derivatives)
- **CC0** puts a work as close to the public domain as the law allows.

It's a middle path between "all rights reserved" and "no rights reserved."

---

### 5. Digital Reproduction and the Industry's Response

#### Why digital changed everything

- **Perfect copies:** no quality loss, unlike tape.
- **Near-zero cost** to copy and distribute.
- **Global reach** through the internet.
- **Separation of content from medium:** the "book" or "CD" (the thing you owned) disappears; you have a file, or just access.

Traditional ownership was tied to a physical copy you could lend, resell (the **first-sale doctrine**) or keep. Digital copies are usually *licensed*, not sold, so those rights can vanish.

#### Peer-to-peer networks

| | Napster (1999) | BitTorrent (2001) |
|---|---|---|
| Creator | Shawn Fanning | Bram Cohen |
| Architecture | **Central index server**; files moved peer to peer | **No central index**. Files split into pieces; you download from a **swarm** and upload at the same time. Trackers or magnet links find peers |
| Legal fate | *A&M Records v. Napster* (2001): liable for contributory infringement because it ran the index. Shut down in 2001 | The protocol itself is legal and used for Linux ISOs and game updates. Sites indexing infringing torrents (The Pirate Bay) were prosecuted |
| Successors | Kazaa, Grokster: *MGM v. Grokster* (2005) held that a company that **induces** infringement is liable | |

The RIAA also sued **tens of thousands of individual file sharers** (2003–2008), which was a public-relations disaster.

**How P2P changed attitudes:**
- A generation came to treat music as something that should be free and instantly available.
- Sharing felt social, not like theft, because nothing was "taken."
- The industry eventually adapted: iTunes (2003) sold single tracks, then **streaming** (Spotify, Netflix) won by being *more convenient than piracy*.
- The model shifted from **ownership to access**: most people now rent a library they never own.

#### Digital Rights Management (DRM)

Technology that controls how digital content can be used: copy limits, device limits, expiration, region locks. Examples: CSS on DVDs, Apple's FairPlay, e-book DRM, game activation.

| Benefits | Drawbacks |
|---|---|
| Deters casual copying | **Blocks fair use** (you can't clip a film for a class or criticism) |
| Lets creators offer new models (rentals, subscriptions) | **Punishes paying customers**; pirates get a DRM-free copy |
| Gives rights holders confidence to release digitally | Content can **vanish** if the store or license server shuts down |
| | Can **harm security**: the 2005 **Sony BMG rootkit** hid itself on PCs and opened security holes |
| | Is eventually cracked anyway (DeCSS broke DVD encryption in 1999) |
| | Undermines the **first-sale doctrine** and **public domain** (DRM doesn't expire when copyright does) |

Apple sold DRM-free music on iTunes starting in 2009. Music largely abandoned DRM on downloads; video, e-books and games mostly kept it.

#### The Secure Digital Music Initiative (SDMI)

- Formed in **1998** by the recording industry and about 200 technology companies.
- Goal: a **digital watermarking** standard so compliant players would refuse to play unauthorized copies.
- In 2000 it ran a public **"Hack SDMI" challenge**. A Princeton team led by **Edward Felten** defeated the watermarks. When they tried to publish, SDMI and the RIAA threatened them under the DMCA, which caused a backlash.
- SDMI was effectively abandoned in **2001**.

**Why it failed:**
1. **The technology was weak**: the watermarks could be removed without noticeably degrading the audio.
2. **Billions of unprotected CDs** already existed, and MP3 was already the standard, so the protected format had nothing to offer.
3. **Consumers had no reason** to buy players that did *less*.
4. **Members' interests conflicted**: record labels wanted restrictions; hardware makers wanted to sell devices people liked.

#### The Digital Millennium Copyright Act (DMCA, 1998)

**Anti-circumvention (Title I):**
- It's illegal to **circumvent** a technological protection measure (DRM), or to make and distribute tools for doing so, *even when your use would otherwise be legal*.
- This is the main criticism: it lets DRM override fair use.
- The Librarian of Congress grants exemptions every three years (phone unlocking, vehicle repair, security research, accessibility).

**Safe Harbor / takedown provisions (Title II, §512):**

An online service provider is **not liable** for users' infringement if it:
- doesn't know about the infringing material and doesn't profit directly from it,
- removes it **expeditiously** after a valid **takedown notice**,
- has a policy to terminate **repeat infringers**.

The user can file a **counter-notice**, and the material goes back up unless the owner sues.

**Common carrier**: the older idea (from telephone companies and railroads) that a neutral carrier isn't responsible for what passes through it. Safe Harbor gives ISPs and platforms a *conditional* version of that status: neutral as long as they respond to notices.

**Did Safe Harbor strike the right balance?**

| Worked | Failed |
|---|---|
| Made YouTube, social media, web hosting legally possible (*Viacom v. YouTube* upheld it) | **Over-removal:** platforms take down first and ask later, so lawful content (fair use, criticism) disappears |
| Gives creators a fast remedy without suing | **Abusive notices** used to silence critics; weak penalties for false claims (*Lenz v. Universal*, 2015, the "dancing baby" case: owners must consider fair use before sending a notice) |
| Protects ISPs from liability for things they can't monitor | **Whack-a-mole** for creators: content is re-uploaded instantly |
| | Small creators lack resources; large companies use automation |

#### Content ID, YouTube monetization and freebooting

- **Content ID** (YouTube, 2007): rights holders upload reference files; YouTube automatically scans every upload for matches. The owner chooses to **block** the video, **track** it, or **monetize** it (run ads and take the revenue).
- It goes beyond what the DMCA requires and is far more common than formal takedowns.
- **Problems:** false matches (public-domain classical music, bird song, white noise), fair-use videos losing their revenue to whoever claims them, and bad actors claiming content they don't own.
- **Freebooting:** re-uploading someone else's video (often to Facebook or another platform) to collect the views and ad money. The original creator loses both income and credit, so it's infringement *and* plagiarism.

---

### 6. Software and Intellectual Property

#### How software is protected

| Protection | Applied to software |
|---|---|
| Trade secret | Source code kept secret; employees sign NDAs. Lost if the code leaks or is reverse engineered |
| Copyright | Source and object code are "literary works." Protects the code, not the algorithm or idea |
| Patent | Protects a novel, non-obvious process. Controversial (see below) |
| Trademark | Product names and logos (Windows, Photoshop) |

#### Software licensing

When you "buy" software, you usually buy a **license** under an **end-user license agreement (EULA)**. The EULA can forbid copying, reverse engineering, resale or use on more than one machine. It lets the vendor keep more control than copyright alone would give.

#### Clean room development

A method for building **compatible** software without copying a competitor's protected code.

1. **Team A** (the "dirty" team) studies the original product and writes a **functional specification** describing *what* it does, with no code.
2. A reviewer checks that the spec contains nothing copied.
3. **Team B** (the "clean" team), who have **never seen** the original code, implement it from the spec only.
4. Everything is **documented** to prove independent creation.

Classic example: **Phoenix Technologies** clean-room-built an **IBM PC-compatible BIOS** in the 1980s, which made the PC clone industry possible (Compaq did a similar thing).

**Why it's ethical and legal:**
- **Copyright protects expression, not function.** Since independent creation is a defense to copyright, the clean team can't have copied code it never saw.
- It avoids **trade secret misappropriation**, since nothing confidential was used.
- It respects the original creator's work while keeping competition and **interoperability** open.
- It's honest, transparent and documented, consistent with ACM principle 1.5.

> [!warning] Limit
> Clean room design does **not** protect against **patents**. A patent covers the invention itself, so even a truly independent implementation can infringe.

#### Proprietary vs. open-source software

| | Proprietary | Open source / free software |
|---|---|---|
| Source code | Secret | Public |
| Rights | Use only, under a restrictive EULA | Use, study, modify and share |
| Revenue | Selling licenses or subscriptions | Support, services, hosting, sponsorship, dual licensing |
| Underlying value | Creators deserve control and profit; profit funds development | Knowledge should be shared; users should control their own tools; collaboration produces better software |
| Ethical framing | Rewarding labor (Locke) and incentive (utilitarian) | Community and freedom (social contract, virtue of generosity) |
| Examples | Windows, macOS, Photoshop | Linux, Firefox, Python, Apache |

**Richard Stallman and GNU:**
- 1983: Stallman launches the **GNU Project** ("GNU's Not Unix") to build a completely free Unix-like OS.
- 1985: founds the **Free Software Foundation**.
- Writes the **GNU General Public License (GPL)**, which uses **copyleft**: anyone may modify and redistribute, but derivatives must stay under the GPL. Copyright law is used to guarantee sharing.
- **"Free as in speech, not as in beer"**: the four freedoms to run, study, modify and redistribute.
- Stallman argues proprietary software is *unethical* because it keeps users from helping their neighbors.

**Linux:** Linus Torvalds released the **Linux kernel** in 1991 under the GPL. Combined with GNU tools it formed a complete free OS (Stallman insists on "GNU/Linux"). The term **"open source"** was coined in 1998 to market the same idea to businesses, stressing practical benefits over moral freedom.

**Benefits of open source:** many eyes find bugs; users can fix and adapt it; no vendor lock-in; it survives even if a company dies.
**Critiques:** no single party is responsible for quality; projects can fragment ("fork"); small projects may stall; maintainers are often unpaid (and companies profit from their work).

#### Software patents and patent trolls

**The problem with software patents:**
- Software is built from **abstract ideas and math**, which aren't supposed to be patentable.
- The USPTO granted many **vague, overly broad** patents ("a method of buying with one click") for things that are obvious to programmers.
- **Prior art** in software is poorly documented, so examiners miss it.
- A single program can touch **thousands** of patents, so no developer can check them all.
- *Alice Corp. v. CLS Bank* (2014): an abstract idea doesn't become patentable just because it's run on a computer. This invalidated many software patents.

**Patent trolls (non-practicing entities):** companies that **make nothing**. They buy broad patents and sue, or threaten to sue, companies that do make things, counting on the fact that settling is cheaper than litigation.
- **NTP v. RIM**: BlackBerry paid **$612.5 million** in 2006 to avoid a shutdown, even though the patents were being re-examined and later largely rejected.
- Ethical issues: rent-seeking that produces nothing; a **tax on innovation**; small companies are bullied out of the market; the patent's bargain (disclosure in return for protection) turned into extortion.

**Defensive patenting:**
- Companies amass patents not to license or use but as a deterrent: "if you sue me, I'll sue you back" (**mutually assured destruction**).
- 2011: a consortium including Apple and Microsoft paid **$4.5 billion** for Nortel's patents. In 2012 Google bought Motorola Mobility for **$12.5 billion**, largely for its patents.
- **Does it subvert the purpose of patents?** Largely yes. Patents exist to promote progress by rewarding *disclosure* of inventions in exchange for a monopoly. Defensive patents are acquired to fight, not to teach or build. The cost (billions in legal fees and acquisitions) is money not spent on innovation, and it raises barriers for small companies that can't afford their own arsenal. The counterargument: in a system full of bad patents and trolls, defensive portfolios are a rational form of self-protection, and pools like the **Open Invention Network** use them to protect the commons (e.g., Linux).

---

### 7. AI and Intellectual Property

#### Training AI on copyrighted works

Large models are trained on huge datasets scraped from the web, books and code, mostly without permission or payment.

**The case for fair use:**
- Training is **transformative**: the model learns statistical patterns, it doesn't republish the works.
- The output typically doesn't substitute for any particular work.
- Analogous to people learning by reading, and to *Authors Guild v. Google*.
- Licensing everything would be impossible and would let only the largest companies build AI.

**The case against:**
- Entire works are copied (factor 3).
- The models **compete with the very creators** they learned from, flooding the market with substitutes (factor 4, "market dilution").
- Models can sometimes **regurgitate** training text or images.
- Creators weren't asked, credited or paid. Some data came from **pirated** sources.
- Commercial use at enormous scale.

**Where the law stood in 2025–2026 (still unsettled):**

| Case | Result |
|---|---|
| *Thomson Reuters v. Ross Intelligence* (D. Del., Feb 2025) | **Not fair use**: Ross copied Westlaw headnotes to build a competing (non-generative) legal-research tool |
| *Bartz v. Anthropic* (N.D. Cal., June 2025) | Training on **lawfully acquired** books was fair use ("exceedingly transformative"), but building a library from **pirated** copies wasn't. Settled for **$1.5 billion** |
| *Kadrey v. Meta* (N.D. Cal., June 2025) | Meta won on that record, but the judge warned market-dilution arguments could win in other cases |
| *New York Times v. OpenAI & Microsoft* | Pending |

**Ethical issues regardless of the legal result:** consent, credit, compensation, transparency about training data, displacement of creative workers, and concentration of power in a few companies.

#### Should AI-generated works get copyright?

**Current U.S. position:** **no human author, no copyright.**
- *Thaler v. Perlmutter* (D.C. Cir., 2025): a work generated autonomously by an AI isn't copyrightable.
- The Copyright Office's *Zarya of the Dawn* decision (2023): the human-written text and arrangement of a comic were protected, the Midjourney images weren't.
- Copyright Office guidance (2025): prompts alone generally aren't enough; a human's creative **selection, arrangement or modification** of AI output can be protected.

**Arguments for protection:** encourages investment in AI creative tools; human effort goes into prompting and curating.
**Arguments against:** copyright's purpose is to give *humans* an incentive, and a machine needs none; it would let companies flood and fence off the creative commons; authorship implies responsibility and intent.

#### Consumer-generated data

Companies train AI and target marketing on users' posts, photos, reviews, voice and behavior, often based on broad **terms of service** few people read. Backlash examples: Zoom's 2023 terms change and Adobe's 2024 terms change, both of which users read as permitting training on their content and which the companies then clarified or walked back.

**Responsibilities:** clear, specific **informed consent** (opt-in rather than buried opt-out); transparency about what's used and how; real **opt-outs**; data minimization; not using private content without permission; sharing value with contributors. A Kantian would say burying consent in fine print treats users merely as means.

---

### 8. The ACM Code of Ethics on Intellectual Property

The 2018 ACM Code of Ethics and Professional Conduct.

**Principle 1.5: "Respect the work required to produce new ideas, inventions, creative works, and computing artifacts."**
- New ideas create value for society, and **those who create them should expect to gain value** from their work.
- **Credit the creators** of ideas, inventions, work and artifacts.
- **Respect copyrights, patents, trade secrets, license agreements** and other protections.
- Custom and law recognize that some **exceptions** to a creator's control are needed for the public good, so professionals **should not unduly oppose reasonable uses** of their own work.
- Contributing to **free and open-source software** and the **public domain** is a positive expression of this principle.
- Professionals **should not claim private ownership** of work that they or others have shared as public resources.

Related principles:
- **1.3 Be honest and trustworthy**: no plagiarism, no misrepresenting authorship.
- **1.7 Honor confidentiality**: protect employers' and clients' trade secrets.
- **2.3 Know and respect existing rules pertaining to professional work**: follow licenses and IP law (and challenge unjust rules through proper channels).

**Professional-responsibility lessons:**
- Follow licenses, including open-source ones (GPL obligations are real).
- Don't bring a former employer's code or secrets to a new job.
- Credit the libraries, code and ideas you use.
- Respect the commons: don't patent or enclose what was shared freely.
- Be generous with your own work where you can.

---

### Key Terms Glossary

| Term | Definition |
|---|---|
| **Intellectual property** | A unique product of the human intellect with commercial value |
| **Natural rights** | Rights that exist by nature, independent of law (Locke) |
| **Prudential rights** | Rights society grants because they benefit society |
| **John Locke** | 17th-century philosopher; labor-mixing theory of property and its provisos |
| **Social contract** | IP as a deal: temporary monopoly in exchange for eventual public access |
| **Copyright** | Protects original expression; life + 70 |
| **Patent** | Protects inventions; 20 years; requires disclosure |
| **Trademark** | Protects source identifiers; indefinite while used |
| **Trade secret** | Confidential information; indefinite while secret; no protection against reverse engineering |
| **Fair use** | Legal defense for unlicensed use, judged on four factors |
| **Fair use test** | Purpose/character · nature of work · amount used · market effect |
| **Public domain** | Works free for anyone to use |
| **Moral rights** | Attribution and integrity rights, separate from economic rights |
| **DRM** | Technology controlling use of digital content |
| **Peer-to-peer networks** | Users share files directly with each other |
| **Napster** | 1999 P2P music service with a central index; shut down 2001 |
| **BitTorrent** | Decentralized protocol; download pieces from a swarm |
| **DMCA** | 1998 law: anti-circumvention + Safe Harbor |
| **Safe Harbor (takedown) provisions** | §512: platforms not liable if they remove infringing content when notified |
| **Common carrier** | A neutral carrier not liable for what it carries |
| **Content ID** | YouTube's automated matching system: block, track or monetize |
| **YouTube monetization** | Ad revenue; with Content ID, it can go to the rights holder instead of the uploader |
| **Freebooting** | Re-uploading someone else's video to take the views and revenue |
| **Software licensing** | You buy a license (EULA), not the software |
| **Open source software** | Source code public; free to use, modify, share |
| **Proprietary software** | Source secret; use restricted by license |
| **Richard Stallman** | Founder of GNU and the FSF; author of the GPL and copyleft |
| **GNU** | Stallman's project for a free Unix-like OS (1983) |
| **Linux** | Free OS kernel by Linus Torvalds (1991), GPL-licensed |
| **Clean room development** | Separate spec writers from implementers to prove independent creation |
| **Software patents** | Patents on software methods; often too broad |
| **Patent trolls** | Non-practicing entities that profit by suing |
| **Copyright extension** | Lengthening terms, e.g., the 1998 Sonny Bono Act |
| **Orphan works** | Copyrighted works whose owner can't be found |
| **Creative Commons** | Standard licenses granting permissions in advance |

---

### One-Page Summary

| Topic | Remember |
|---|---|
| Locke | Labor-mixing; provisos (enough and as good, no spoilage). Fails for ideas: independent creation, copying isn't taking |
| Natural vs. prudential | Inherent vs. granted for society's benefit. Quinn: IP = limited prudential right |
| Constitution | "Promote the Progress … for limited Times." Public benefit is the goal |
| Four protections | Copyright (expression, life+70) · patent (invention, 20 yrs, disclosure) · trademark (source, indefinite) · trade secret (secret, indefinite, no reverse-engineering protection) |
| Copying vs. plagiarism vs. fair use | Legal harm to owner · ethical deception · legal defense |
| Fair use factors | Purpose · nature · amount · market effect |
| Public domain | Fuel for new creativity; 1998 extension froze it 20 years; Eldred upheld |
| Orphan works | Owner unknown → no one can use it; diligent-search reforms |
| P2P | Napster (central index, shut down) → BitTorrent (swarm); ownership → access |
| DRM | Deters copying but blocks fair use, punishes buyers, gets cracked |
| SDMI | Watermarking; Felten broke it; weak tech, unprotected CDs, no consumer incentive, conflicting members |
| DMCA | Anti-circumvention (overrides fair use) + Safe Harbor (notice and takedown; counter-notice) |
| Content ID | Automated: block / track / monetize; false claims |
| Clean room | Spec team + clean implementation team; defeats copyright and trade secret claims, **not** patents |
| Open source vs. proprietary | Sharing and freedom (Stallman, GPL, copyleft) vs. control and profit |
| Patent trolls | Make nothing, sue; NTP v. RIM $612.5M |
| Defensive patents | Deterrence arsenals; subvert the disclosure bargain |
| AI training | Transformative vs. market substitution; Bartz (lawful = fair, pirated = not), Ross (not fair) |
| AI authorship | No human author → no copyright (Thaler) |
| ACM 1.5 | Credit creators, respect IP, don't unduly oppose reasonable uses, support open source and the public domain |

---

## Chapter 5: Information Privacy
*Source: your [[CS304 Ch5 Review]] note.*

> [!summary] If you only have 10 minutes
> Read **The Big Picture**, the **natural vs. prudential right** section, the **opt-in vs. opt-out** table, the **mosaic effect**, and the **backlash cases** (Cambridge Analytica and Beacon). Those sit under almost every review question.

---

### The Big Picture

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

### 1. Perspectives on Privacy

#### Defining privacy

Quinn defines privacy as **a social arrangement that gives individuals some control over who can access their physical selves and their personal information.** It's often described as a **zone of inaccessibility** around a person.

Privacy is about **access and control**, not total secrecy. You share medical details with your doctor but not your employer; the violation happens when information moves outside the context you intended.

You can lose privacy in three ways:
- Someone **observes** you (surveillance).
- Someone **learns** information about you (disclosure).
- Someone **intrudes** on your space or decisions.

#### Benefits and harms of privacy

| Benefits | Harms |
|---|---|
| **Individual growth**: room to make mistakes and develop | Can be a **cover for illegal or immoral acts** (abuse, fraud) |
| **Individual responsibility**: you own your choices | Puts the **burden of care on the family**, which may not be able to carry it |
| **Freedom to be yourself** without constant judgment | Can **hide dysfunctional families** from people who could help |
| **Intellectual and spiritual growth** (time alone to think) | People on the **margins can be ignored** because no one sees them |
| Makes **intimate relationships** possible: closeness depends on sharing things you share with no one else | |

Most privacy in history wasn't chosen: it came from distance, cities and anonymity. Modern technology has removed much of that "accidental" privacy.

#### Privacy and trust

In a small village everyone knows everyone, so there's little privacy but trust is easy. Modern life is the reverse: we live among strangers, which gives us more privacy, but we still have to **trust** strangers (pilots, doctors, online sellers, drivers).

So we replace personal knowledge with **reputation** and **credentials**: licenses, background checks, credit scores, online ratings. That requires disclosing information. **Privacy and trust pull against each other**: trust needs some information to flow, privacy limits the flow.

#### Anonymity

**Anonymity** means acting without your identity being known. It's related to privacy but different: privacy controls *what* is known about you; anonymity separates actions from *who* did them.

| Anonymity helps | Anonymity harms |
|---|---|
| Whistleblowers, dissidents, abuse victims seeking help | Harassment, trolling and threats without accountability |
| Free speech and honest feedback | Fraud and crime |
| Protects people from retaliation | Undermines **trust** and **reputation** systems |

Online, true anonymity is harder than it looks: IP addresses, device fingerprints and writing style can **re-identify** people.

---

### 2. Is Privacy a Natural Right?

#### Arguments that it is

- **Property rights origin:** laws against eavesdropping and "peeping toms" go back centuries ("a man's home is his castle"). Privacy grows out of the right to control your property and body.
- **Warren and Brandeis, "The Right to Privacy" (1890, *Harvard Law Review*):** written in response to newspaper gossip and the new portable (Kodak) camera. They argued for a **right "to be let alone"**: a right to control the publication of facts about your private life, separate from property rights.
- Privacy is needed for **autonomy and dignity**, which suggests it's inherent to being a person.

#### Arguments that it isn't

- **Judith Jarvis Thomson:** every privacy violation is also a violation of **some other right** (property, bodily security, a promise of confidentiality). Privacy isn't a distinct right; it's a **cluster** of other rights. So it can't be a fundamental natural right on its own.
- Privacy **varies greatly between cultures** and eras, which is hard to square with something that is natural and universal.
- Privacy must be **balanced** against other goods (security, public health, a free press), which suggests it's limited, not absolute.

#### Quinn's conclusion: a prudential right

Privacy is best seen as a **prudential right**: rational people would agree to give one another some privacy because the **benefits outweigh the harms** (a [[Social Contract Theory|social contract]] argument). It's important, but it can be limited when it conflicts with other legitimate interests.

> [!tip] Same move as Chapter 4
> In Chapter 4, Quinn concluded that intellectual property is a **limited prudential right**, not a natural right. He reaches the same conclusion about privacy.

---

### 3. Secret Monitoring: Applying the Theories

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

### 4. Information Disclosure

#### Public records

Information collected by government and open to the public: **birth, marriage, divorce and death records; property ownership and value; court and arrest records; voter rolls; professional licenses; campaign contributions.**

They were always "public," but used to require a trip to the courthouse (**practical obscurity**). Once digitized and searchable online, they're easy to collect at scale. **Data brokers** and people-search sites combine them into dossiers.

#### Information held by private organizations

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

#### Why these technologies challenge traditional expectations

- **Invisible:** RFID, cookies and app tracking happen without a visible signal.
- **Persistent:** data is stored indefinitely and resurfaces later.
- **Linkable:** a unique ID ties scattered facts into one profile.
- **Collected by default:** opting out takes effort, if it's possible at all.
- **Collected about you by others:** friends tag you, upload your contacts, or post your photo.
- **Public spaces stop being anonymous:** facial recognition and license-plate readers end "being lost in a crowd."

Traditional privacy assumed you knew when you were being observed. These technologies remove that assumption.

---

### 5. Data Mining

#### What it is

**Data mining** is searching large datasets for patterns, often to predict behavior. It powers recommendations, fraud detection, credit scoring, ad targeting and political campaigns.

#### Key concepts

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

#### The mosaic effect

**Individually harmless pieces of information can be combined to reveal something sensitive** that none of them reveals alone, like tiles forming a picture.

- Your ZIP code, birth date and sex are each harmless. Together they identify about **87%** of Americans (Latanya Sweeney's research). Sweeney used them to find the Massachusetts governor's medical record in an "anonymized" dataset.
- The ACM Code warns about this directly: **merging data collections can compromise privacy** protections the original collections had.

#### Re-identification

Linking supposedly anonymous data back to real people.
- **AOL (2006)** released "anonymized" search logs; reporters identified user No. 4417749 by name from her searches.
- **Netflix Prize (2006–2009)**: researchers re-identified users by matching anonymous movie ratings to public IMDb reviews. A planned second contest was cancelled after a lawsuit.

#### Beneficial vs. harmful outcomes

| | Beneficial | Harmful |
|---|---|---|
| **Business** | Fraud detection; useful recommendations; better inventory and pricing; medical research | **Target** predicted a teenager's pregnancy from her purchases and sent baby coupons before her family knew; price discrimination; credit or insurance denials from opaque profiles; discrimination by proxy (ZIP code standing in for race) |
| **Politics** | Get-out-the-vote efforts reaching unengaged citizens; more efficient campaigns | **Cambridge Analytica**; manipulative psychographic ads; different voters shown contradictory messages; echo chambers and polarization; voter suppression targeting |

The same technique can serve or exploit people. What matters is **consent, purpose, transparency and fairness**.

---

### 6. Consent: Opt-In vs. Opt-Out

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

### 7. Surveillance Capitalism (Shoshana Zuboff)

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

### 8. Consumer Backlash Cases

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

### 9. Regulations and Professional Codes

#### GDPR (General Data Protection Regulation)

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

#### ACM Code of Ethics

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

### 10. Corporate Responsibility, Transparency and Individual Responsibility

#### What companies owe users

- **Collect only what's needed** (minimization) and **keep it only as long as needed.**
- **Get informed, opt-in consent**, especially for sensitive data and secondary use.
- **Be transparent**: plain-language policies, notice of changes.
- **Secure the data** (encryption, access control) and **notify promptly** after breaches.
- **Don't sell or share** without consent; **vet third parties** (the Cambridge Analytica lesson).
- **Give users control**: access, correction, deletion, portability.
- **Prevent re-identification** before releasing "anonymized" data.
- **Be accountable**: audits, privacy-by-design, someone responsible.

#### Transparency and trust

**Transparency** means people can see what data is collected, how it's used and who gets it. **Accountability** means someone answers for misuse. Together they build **trust**, and trust becomes a company's **reputation**.

- Transparency makes **informed consent possible**: you can't consent to what you can't see.
- It lets users, regulators and journalists **check** company behavior.
- Companies that are transparent up front avoid backlash; hidden practices that come to light (Beacon, Cambridge Analytica) destroy trust quickly.
- Limitation: transparency alone isn't enough if policies are unreadable or users have no real alternative.

#### How much is the individual's responsibility?

| Individuals should | But individual responsibility is limited because |
|---|---|
| Use privacy settings, strong passwords, 2FA | Policies are long and deliberately confusing; no one can read them all |
| Think before posting; limit app permissions | Data is collected **about** you by others (tags, contacts, data brokers) |
| Use privacy tools (blockers, encrypted messaging) | Opting out of major platforms can mean opting out of work, school and social life |
| Opt out of data brokers where possible | Power and knowledge are heavily one-sided (surveillance capitalism) |
| | Invisible collection (RFID, fingerprinting) can't be avoided by being careful |

**Balanced view:** individuals have a duty of reasonable care, but **most of the responsibility belongs with those who collect and profit from the data**, backed by regulation. Putting all the burden on individuals is like blaming pedestrians for unsafe cars.

---

### 11. Private Citizens vs. Public Figures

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

### 12. AirTags and Banning Tools

#### How Apple AirTags can be abused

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

#### Why banning tools usually fails

1. **Dual use**: most tools have legitimate and harmful uses (trackers for luggage or stalking; monitoring apps for parents or abusers; encryption for privacy or crime). A ban hurts legitimate users.
2. **Software is easy to copy and rewrite**: once code exists, it spreads, and anyone with skill can rebuild it.
3. **Jurisdiction**: a ban in one country doesn't stop development or downloads elsewhere.
4. **Enforcement is hard**: it drives the tools **underground**, out of sight of regulators.
5. **Defining the tool is hard**: bans are either too broad (catching legitimate software) or easily evaded with a small change.
6. **Code has been treated as speech** in U.S. courts (*Bernstein v. U.S. Department of Justice*), which limits bans.
7. **History**: encryption export controls (the "crypto wars") and attempts to ban DVD-decryption software (DeCSS) didn't stop the spread.

**Better approaches:** regulate the **conduct** (stalking and unauthorized-surveillance laws); require **safety-by-design** (tracker alerts); hold sellers accountable for **marketing** misuse (the FTC **banned SpyFone** from the surveillance business in 2021); educate potential victims.

---

### Key Terms Glossary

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

### One-Page Summary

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

---

## Chapter 6: Privacy and the Government
*Source: your [[CS304 Ch6 Review]] note.*

> [!summary] If you only have 10 minutes
> Read **The Big Picture**, **Solove's taxonomy**, the **Fourth Amendment timeline** (Olmstead → Katz → Carpenter), the **PATRIOT Act → Snowden → USA FREEDOM** story, and the **laws table**. Most questions build on those.

---

### The Big Picture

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

### 1. Solove's Taxonomy of Privacy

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

### 2. Laws Restricting Information Collection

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

#### Do Not Call Registry and the CALM Act

Quinn lists these as laws limiting **intrusive** activities (Solove's *intrusion*):
- **National Do Not Call Registry (2003):** FTC list; telemarketers can't call registered numbers. Exempts charities, political calls, surveys and companies you already do business with. Now undermined by illegal **robocalls** from overseas.
- **CALM Act** (Commercial Advertisement Loudness Mitigation Act, 2010): TV commercials can't be louder on average than the programs around them; FCC enforces (since 2012).

> [!warning] Don't confuse
> **CALM Act** = loud TV ads. **CALEA** (Communications Assistance for Law Enforcement Act, 1994) = phone networks must be built so they can be wiretapped. Different laws, similar names.

---

### 3. Information Collection by the Government

#### The Census

The Constitution requires a census every 10 years (since 1790). Answers are supposed to be confidential (today, by Title 13, records are sealed for **72 years**). But history shows confidentiality wasn't absolute:

- **World War I:** the Census Bureau gave the Justice Department names and ages of young men to help find **draft evaders**.
- **World War II:** the Second War Powers Act (1942) suspended confidentiality. The Bureau gave the Army data showing **where Japanese Americans lived** (by neighborhood) to help carry out the **internment** of about 120,000 people, and in 1943 gave the Secret Service **names and addresses** of Japanese Americans in the Washington, D.C. area. The Bureau denied this for decades; researchers confirmed it in 2007.
- **2018–2019:** the plan to add a **citizenship question** to the 2020 census raised fears the data would be used for immigration enforcement and would depress responses; the Supreme Court blocked it (*Department of Commerce v. New York*, 2019).

#### The IRS

The IRS holds detailed financial information on nearly every adult, which makes it a tempting tool.

- **Nixon** tried to use IRS audits against people on his **"enemies list"**; misuse of the IRS was part of the 1974 articles of impeachment.
- **1990s:** hundreds of IRS employees were found **"browsing"** the tax returns of celebrities, neighbors and relatives out of curiosity, leading to the **Taxpayer Browsing Protection Act** (1997).
- **2013:** the IRS was found to have given extra scrutiny to tax-exemption applications from conservative ("Tea Party") groups (later reviews found progressive groups had also been flagged).
- **2025–2026:** the IRS signed an April 2025 agreement to let **ICE** check names and addresses against tax records for immigration enforcement. A federal judge blocked it in November 2025, ruled in February 2026 that the IRS had broken the law about 42,695 times by sharing addresses, and a D.C. Circuit panel affirmed in September 2026.

**Pattern:** data collected for **one purpose** (counting people, collecting taxes) gets used for **another** (finding draftees, internment, political targeting, deportation). That is **secondary use**, and it erodes trust: people answer the Census honestly and file taxes only if they believe the data won't be turned against them.

#### Other government collection

| System | What it does | Concern |
|---|---|---|
| **FBI National Crime Information Center (NCIC)** (1967) | Database of warrants, stolen property, missing persons, criminal records, available to police nationwide | Errors lead to wrongful stops and arrests; expanded to non-criminal records |
| **Closed-circuit TV (CCTV)** | Cameras in public spaces (London is the classic example) | Mass recording of innocent people; little evidence it prevents crime (it helps solve some) |
| **License-plate readers** | Cameras scan every passing plate, record time and location | Builds a **location history** of everyone, not just suspects |
| **Police drones** | Aerial surveillance | Can look into backyards; cheap enough for constant use |
| **Syndromic surveillance** | Public-health systems that monitor ER visits, 911 calls and pharmacy sales to spot **disease outbreaks or bioterrorism** early | Mostly aggregated and beneficial, but involves health data; risk of function creep |
| **Advanced imaging (body) scanners** | Airport scanners (see §9) | Dignity, consent, effectiveness |

---

### 4. The Fourth Amendment

> "The right of the people to be secure in their persons, houses, papers, and effects, against **unreasonable searches and seizures**, shall not be violated, and no **Warrants** shall issue, but upon **probable cause**, supported by Oath or affirmation, and **particularly describing** the place to be searched, and the persons or things to be seized."

**Main provisions:**
1. Protection against **unreasonable** searches and seizures (not all searches).
2. **Warrants** require **probable cause**, sworn by oath.
3. Warrants must **particularly describe** what is searched and seized (no "general warrants," which the colonists hated).
4. Evidence obtained illegally can be excluded at trial (the **exclusionary rule**, from court decisions).

#### How courts applied it to technology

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

#### Modern digital surveillance and the Fourth Amendment

- **Third-party doctrine vs. the cloud:** nearly all digital data (email, location, search history) is held by companies. Read literally, *Smith* and *Miller* would leave it all unprotected. *Carpenter* started to limit that.
- **Bulk vs. targeted:** the Amendment assumes searches of **particular** people and places; bulk collection of everyone's records is the modern "general warrant."
- **Open questions:** real-time tracking, **geofence warrants** (all phones near a crime scene; courts are split), **tower dumps**, **purchasing data from brokers** (agencies buying what they'd need a warrant to demand), facial recognition in public, and foreign-intelligence collection that sweeps in Americans.

---

### 5. Covert Government Surveillance

#### Operation Shamrock (1945–1975)

- After WWII, the major telegraph companies (**Western Union, RCA Global, ITT World Communications**) secretly gave the Army, and later the **NSA**, copies of **essentially all international telegrams** entering or leaving the U.S.
- No warrants, no law authorizing it; at its peak the NSA analyzed about **150,000 messages a month**.
- Exposed in **1975** by the **Church Committee** (Senate investigation of intelligence abuses), along with related programs that watched **antiwar activists and civil rights leaders** (Operation Minaret).
- **Influence:** directly led to **FISA (1978)** and the **FISA court**, the idea that foreign-intelligence surveillance needs **judicial oversight**, and permanent congressional intelligence committees.

#### Carnivore (late 1990s–early 2000s)

- An **FBI packet sniffer** installed at **internet service providers** to capture a suspect's email and internet traffic under a court order.
- **Controversy:** it ran inside the ISP, so it had access to **all customers' traffic**; the FBI said it filtered only the target, but the public had to trust the FBI's software; ISPs objected.
- Renamed **DCS1000**, then **abandoned** (around 2005) in favor of commercial tools and ISP cooperation.
- **Influence:** first big public debate about **internet surveillance**; raised the question of whether you can trust a system that **sees everything but promises to look at only some**. The same argument returned with PRISM and bulk collection.

#### After 9/11

- **NSA warrantless wiretapping** (the "Terrorist Surveillance Program"): authorized by President Bush after 9/11 without FISA court approval; revealed by the *New York Times* in **2005**.
- **AT&T Room 641A:** whistleblower Mark Klein (2006) revealed an NSA room in an AT&T building in San Francisco copying internet traffic.
- **Total Information Awareness** (DARPA, 2002): a plan to mine all available data to find terrorists; Congress **defunded** it in 2003 after public outcry (parts reportedly moved to other agencies).
- **FISA Amendments Act (2008):** added **Section 702**, legalizing warrantless collection of foreigners' communications from U.S. companies. This became the basis for **PRISM**.

---

### 6. The USA PATRIOT Act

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

### 7. PRISM and Edward Snowden

#### PRISM

- An **NSA program under FISA Section 702** (started 2007) that collected stored communications (email, chats, photos, files) from major U.S. tech companies: **Microsoft, Yahoo, Google, Facebook, YouTube, Skype, AOL, Apple** and others.
- Targets were supposed to be **foreigners abroad**, but communications with Americans were collected "incidentally," and the FBI could later **search that data for Americans** without a warrant ("backdoor searches").

#### Snowden's disclosures (June 2013)

- **Edward Snowden**, an NSA contractor (Booz Allen Hamilton), gave journalists (Glenn Greenwald at *The Guardian*, Barton Gellman at *The Washington Post*, Laura Poitras) thousands of classified documents.
- Revealed **PRISM**, the **Section 215 bulk phone-metadata program** (a secret court order requiring Verizon to hand over all call records daily), **upstream** collection tapping internet backbone cables, spying on allied leaders, and efforts to weaken encryption.
- Charged under the **Espionage Act**; fled to Hong Kong, then Russia, which granted him citizenship in 2022.

#### How it changed perception and oversight

| Area | Effect |
|---|---|
| **Public awareness** | Most Americans hadn't known the scale of surveillance; polls showed a sharp rise in concern. People were split on whether Snowden was a whistleblower or a traitor |
| **Law** | **USA FREEDOM Act (2015)** ended bulk phone collection, required FISA court to consider outside experts (amici), and declassification of significant opinions |
| **Courts** | *ACLU v. Clapper* (2nd Cir., 2015): bulk collection exceeded Section 215. *U.S. v. Moalin* (9th Cir., 2020): the program was likely illegal and possibly unconstitutional |
| **Tech industry** | Default **encryption** (iPhone 2014, end-to-end messaging); transparency reports; legal fights over government demands |
| **International** | EU court struck down the EU–U.S. **Safe Harbor** data-transfer deal (*Schrems I*, 2015) and its successor **Privacy Shield** (*Schrems II*, 2020) because of U.S. surveillance |
| **Behavior** | Documented **chilling effects**: fewer searches for sensitive terms, self-censorship |
| **Oversight** | Exposed the weakness of a secret court hearing only the government's side and of congressional oversight based on misleading testimony |

#### Section 702 today

Section 702 was renewed in 2012, 2018 and 2024 (for two years). Congress couldn't agree on reforms (especially a **warrant requirement for searching Americans' data**), and **Section 702 lapsed on June 12, 2026** for the first time. Collection continues under existing court certifications, reported to run until about **March 2027**, and as of late October 2026 Congress had not reauthorized it.

---

### 8. Fair Information Practices, the Privacy Act, and Data Mining

#### Code of Fair Information Practices (1973)

From a U.S. **Department of Health, Education, and Welfare** report (*Records, Computers and the Rights of Citizens*). Five principles:

1. **No secret** personal-data record-keeping systems.
2. People must be able to **find out what information** about them is in a record and how it's used.
3. People must be able to **prevent information collected for one purpose from being used for another** without consent.
4. People must be able to **correct or amend** records about them.
5. Organizations must ensure data is **reliable** for its intended use and **prevent misuse**.

#### Privacy Act of 1974

Put a version of the FIPs into law for **federal agencies**:
- Agencies must publish notice of record systems, let people see and correct their records, and not disclose records without consent (with exceptions).

**Limitations (Quinn):**
- Applies **only to federal government** records, not states (mostly) and **not private companies**.
- Covers only "systems of records" **retrieved by a person's name or identifier**, so data organized another way escapes it.
- **No agency enforces it**; agencies largely police themselves, and people must sue.
- The **"routine use" exception** lets agencies share records for purposes "compatible" with the original, which became a loophole for **computer matching** (e.g., comparing federal employees against welfare rolls). The Computer Matching and Privacy Protection Act (1988) added some procedural limits.

#### Legal effect in the U.S. vs. Europe

| | United States | Europe |
|---|---|---|
| What followed the FIPs | Privacy Act (government only), then **sector-by-sector** laws (FERPA, HIPAA, VPPA, COPPA, GINA) | **OECD Privacy Guidelines (1980)**, Council of Europe Convention 108 (1981), **EU Data Protection Directive (1995)**, **GDPR (2018)** |
| Coverage | Patchwork; most private-sector data unregulated | **Comprehensive**: government **and** private sector |
| Enforcement | Lawsuits, the FTC for unfair or deceptive practices | Independent **data protection authorities**, large fines |
| View of privacy | Mostly a consumer or market issue | A **fundamental right** (EU Charter) |

The FIPs were an American idea that Europe adopted much more fully.

#### Government data mining and profiling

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

### 9. National ID, Real ID, and Airport Scanners

#### A national identification card

The U.S. has no national ID card, but the **Social Security number** functions as a de facto national identifier (though it was never designed for that, and it's easy to steal).

| For | Against |
|---|---|
| Many democracies have one (most of Europe) | **No evidence** it prevents terrorism; the 9/11 hijackers had valid IDs |
| Harder to forge than current documents; reduces **identity theft** | Becomes a **universal identifier** that makes it easy to link every database (aggregation, mosaic effect) |
| Helps enforce **immigration** and employment law | **Function creep**: needed for more and more ("papers, please") |
| Simplifies verification for **voting, travel, benefits** | **Errors** could lock people out of jobs, travel or benefits; a central database is a **hacking target** |
| Could replace the overused SSN | **Cost**; **historical abuse**: Rwanda's ethnic ID cards were used to identify victims in the 1994 genocide |

**Ethical principles at stake:** **liberty** and **privacy** vs. **security** and **efficiency**; **equality** (burdens on people who lack documents: the poor, elderly, minorities); **trust** in government; **proportionality** (are the benefits proven enough to justify the risks?).

#### The Real ID Act (2005)

- Passed after the 9/11 Commission noted hijackers obtained state IDs.
- Sets **federal minimum standards** for state driver's licenses and ID cards: proof of identity, birth date, **Social Security number**, and **lawful status**; a digital photo; machine-readable technology; states keep copies of documents and **share databases**.
- Without a compliant ID (or a passport), you **can't board domestic flights or enter some federal facilities**. After nearly 20 years of delays, enforcement began on **May 7, 2025**.
- **How it changed identity verification:** the state driver's license became a **federally standardized** ID linked through shared databases, so critics call it a **de facto national ID**.
- **Concerns:** state databases of scanned birth certificates and SSNs become targets; burden on people who struggle to get documents; states' rights (many states initially refused to comply); limited security benefit.
- **Trade-off:** defenders say it makes fraudulent IDs harder and the burden is a one-time trip; critics say it creates the national-ID infrastructure Congress never openly approved. A reasonable view is that standardization is defensible, but the **linked databases and document storage** are where the privacy risk is, and they need strong limits.

#### Advanced imaging technology (AIT) scanners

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

### 10. Laws Restricting Information Dissemination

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

### 11. Facial Recognition and the Brandon Mayfield Case

#### Police use of facial recognition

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

#### The Brandon Mayfield case (2004)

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

### 12. Responsibilities and the Security–Privacy Tension

#### Should public-sector computer professionals have special responsibilities?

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

#### The national security vs. privacy tension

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

### Key Terms Glossary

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

### One-Page Summary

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

### Sources for recent developments

- IRS–ICE data sharing: [Appeals Court Upholds Block on IRS-ICE Taxpayer Data Sharing Agreement (CPA Practice Advisor, Sept 2026)](https://www.cpapracticeadvisor.com/2026/09/09/appeals-court-upholds-block-on-irs-ice-taxpayer-data-sharing-deal/189889/)
- Section 702 lapse: [Strauss Center, FISA's Section 702: What's Next After Lapse?](https://www.strausscenter.org/?p=43323) · [Brennan Center, Section 702 2026 Resource Page](https://www.brennancenter.org/our-work/research-reports/section-702-foreign-intelligence-surveillance-act-fisa-2026-resource-page) · [Washington Times, May 7, 2026](https://www.washingtontimes.com/news/2026/may/7/fisa-spy-law-snagged-nearly-two-decade-fight-feds-snooping-americans/)

---

## Chapter 7: Computer and Network Security
*Source: your [[CS304 Ch7 Review]] note.*

> [!summary] If you only have 10 minutes
> Read **The Big Picture**, the **virus / worm / Trojan table**, **DoS vs. DDoS**, the **CFAA**, and the **case table** (Firesheep, Morris, Stuxnet, Mirai, FBI–Apple). Nearly every review question uses one of those.

---

### The Big Picture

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

### 1. Hacking

#### Then and now

- **Original meaning (1950s–60s, MIT):** a **hacker** was a skilled, curious programmer who explored systems and found clever solutions. The **"hacker ethic"** (Steven Levy): access to computers should be unlimited, information should be free, mistrust authority, judge people by their hacking, computers can make art and improve life.
- **Modern meaning:** someone who gains **unauthorized access** to computers or networks. Some distinguish **white hat** (authorized, defensive), **black hat** (criminal) and **gray hat** (unauthorized but not malicious).

#### How attackers gain access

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

#### Multifactor authentication (MFA)

Requires **two or more different kinds** of evidence:
- Something you **know** (password, PIN)
- Something you **have** (phone, security key, authenticator app)
- Something you **are** (fingerprint, face)

**Why it's effective:** most account takeovers rely on **stolen or guessed passwords** (phishing, data-breach reuse, brute force). With MFA, a stolen password alone isn't enough; the attacker also needs your physical device or body. Microsoft has reported MFA blocks **over 99.9%** of automated account-compromise attacks.

**Limits:** SMS codes can be intercepted (SIM swapping); "MFA fatigue" attacks spam push requests until someone approves; real-time phishing proxies can steal codes. **Hardware security keys** and passkeys resist phishing best.

---

### 2. Malware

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

#### Online attacks

| Attack | What it does |
|---|---|
| **Cross-site scripting (XSS)** | Injects malicious script into a trusted website so it runs in other visitors' browsers (stealing cookies, sessions) |
| **SQL injection** | Inserts SQL commands into input fields so the database runs them (e.g., `' OR 1=1 --` to bypass login or dump tables) |
| **Drive-by download** | Malware installs just from visiting a compromised or malicious page, exploiting browser or plug-in flaws |
| **Phishing / spear-phishing** | See above |

#### Denial-of-service

| | **DoS** | **DDoS** |
|---|---|---|
| Source | **One** attacking machine or connection | **Many** machines at once, usually a **botnet** |
| Method | Flood the target or exploit a flaw so it can't serve legitimate users | Same goal, overwhelming volume from thousands of sources |
| Defense | Block the one source address | Hard: traffic comes from everywhere and looks like normal users; needs filtering services, rate limiting, CDN absorption |
| Example | A single host flooding a server | Mirai on Dyn (2016); Estonia (2007) |

---

### 3. Cyber Crime, Hacktivism and Cyber Warfare

- **Cyber crime:** crimes for money: identity theft, fraud, ransomware, selling stolen data.
- **Cyber attack:** an attempt to damage, disrupt or gain unauthorized access, by any actor.
- **Hacktivism:** politically motivated hacking. **Anonymous** is a loose collective known for DDoS attacks and leaks against targets like the Church of Scientology (2008), and companies that cut off WikiLeaks (Operation Payback, 2010).
- **Cyber warfare:** nation-states attacking each other's infrastructure or military: **Estonia** (2007 DDoS amid a dispute with Russia), **Georgia** (2008), **Stuxnet** (2010), attacks on Ukraine's power grid (2015–2016).

#### SCADA systems

**Supervisory Control and Data Acquisition** systems run physical infrastructure: power grids, water treatment, pipelines, factories. Often old, designed before the internet, hard to patch and assumed to be isolated, so they're attractive targets.

#### Stuxnet

- A sophisticated **worm** discovered in **2010**, widely attributed to the **U.S. and Israel** (reported code name "Olympic Games").
- Targeted Siemens industrial controllers at Iran's **Natanz** uranium enrichment plant; spread via USB drives across the air gap.
- Changed **centrifuge speeds** to damage them while showing operators **normal readings**. Reportedly destroyed around 1,000 centrifuges.
- **Escaped** onto computers worldwide; its techniques were studied and reused by others.
- First widely known cyber weapon to cause **physical destruction**.

---

### 4. Law

#### Computer Fraud and Abuse Act (CFAA, 1986)

The main U.S. federal anti-hacking law. Criminalizes:
- **Accessing a computer without authorization**, or **exceeding authorized access**, to obtain information (especially government, financial or "protected" computers, which now means almost any internet-connected computer).
- **Transmitting code** (viruses, worms) that intentionally **causes damage**.
- Accessing a computer to **commit fraud**.
- **Trafficking in passwords**.
- **Extortion** by threatening to damage a computer.
- Accessing classified information.

**Criticism:** vague terms let prosecutors stretch it (the 2013 prosecution of Aaron Swartz for mass-downloading academic articles). ***Van Buren v. U.S.* (2021)** narrowed "exceeds authorized access": misusing data you're allowed to access isn't a CFAA crime; entering areas you're not allowed to is.

**First conviction:** Robert Tappan Morris (1990).

#### Electronic Communications Privacy Act (ECPA, 1986)

Prohibits intercepting communications (wiretapping) and unauthorized access to stored communications (the Stored Communications Act); extends wiretap protections to electronic communications. Relevant to sidejacking: capturing others' traffic can be illegal interception.

---

### 5. Key Cases

#### Firesheep and sidejacking (2010)

- **Sidejacking:** stealing a user's **session cookie** on an unencrypted network (e.g., coffee-shop Wi-Fi) to take over their logged-in session without the password.
- **Firesheep** was a Firefox extension released by **Eric Butler** in October 2010 that made sidejacking point-and-click for Facebook, Twitter and other sites that encrypted only the login page. Downloaded hundreds of thousands of times within days.
- **Butler's goal:** expose the problem so websites would adopt **HTTPS everywhere**. It worked: Facebook, Twitter and others moved to full HTTPS soon after.

| For releasing it | Against releasing it |
|---|---|
| The vulnerability was **already known and exploited** by skilled attackers; Firesheep only made it visible | It gave **anyone** a tool to break into accounts, enabling real harm |
| Websites had **ignored** private warnings for years | People had their accounts accessed before sites fixed it |
| Public pressure **forced fixes** that protected millions (utilitarian) | **Kantian:** users were treated as means to pressure companies |
| Educated users about open Wi-Fi risk | **Social contract / rule:** "release attack tools to make a point" is a dangerous rule |

#### The Morris worm (1988)

- **Robert Tappan Morris**, a Cornell graduate student, released a worm on **November 2, 1988**, reportedly to measure the size of the internet.
- It exploited flaws in **sendmail**, **finger**, and weak passwords. A **bug** in its replication logic made it reinfect machines repeatedly, crashing them.
- Infected about **6,000** computers (roughly 10% of the internet then).
- First person convicted under the **CFAA** (1990): 3 years' probation, 400 hours community service, a $10,050 fine. Later became an MIT professor and co-founded Y Combinator.
- **Kantian view:** wrong. He used thousands of system owners as means to his experiment without consent; the maxim "release self-replicating code onto others' computers to learn something" can't be universalized. Good intentions don't excuse it, since Kant judges the will and the maxim, and he willed unauthorized use of others' machines.
- **Virtue ethics view:** curiosity and technical brilliance aren't vices, but releasing it showed **recklessness** and **lack of prudence** and **respect** for others. Afterward he cooperated, which shows some responsibility. A virtuous professional would have tested in a closed environment or sought permission.

#### University of Calgary virus course (2003)

- Professor **John Aycock** taught students to **write viruses and malware** in a **closed, isolated lab** with no internet access; code couldn't leave the lab.
- Antivirus companies objected that it would produce more virus writers.
- **For:** you can't defend against what you don't understand (like studying diseases in medicine); controlled environment; trains defenders; the techniques are already public.
- **Against:** may legitimize virus writing; knowledge can be misused; graduates could release malware.
- **Ethical analysis:** teaching is **dual use**. With strict containment, screening and an ethics component, it's generally defensible (utilitarian: better defenders outweigh small risk; virtue: educating for good ends). Today, security programs routinely teach offensive techniques.

#### Mirai botnet attack on Dyn (2016)

- **Mirai** scanned the internet for **IoT devices** (cameras, DVRs, routers) still using **factory-default usernames and passwords**, logged in via Telnet using a list of about 60 common credential pairs, and enslaved them.
- Grew to hundreds of thousands of devices.
- **October 21, 2016:** massive DDoS on **Dyn**, a major **DNS** provider, made Twitter, Netflix, Reddit, GitHub and many others unreachable for much of the U.S. East Coast.
- Created by three young Americans originally to attack Minecraft servers; they pleaded guilty in 2017. The **source code was published**, so copycats followed.
- **Password lesson:** devices shipped with **identical default passwords** that users never changed, and many had no way to change them or receive updates.
- **Fixes:** **unique default passwords per device** (now required by California law since 2020 and the UK since 2024); force a password change on setup; disable unneeded services like Telnet; automatic **security updates**; **secure-by-design** standards and labeling (the U.S. Cyber Trust Mark); ISPs filtering attack traffic.

#### FBI vs. Apple (2016)

- After the **San Bernardino** shooting (December 2015), the FBI recovered shooter Syed Farook's **iPhone 5C**, which would erase itself after 10 wrong passcodes.
- A court ordered Apple (under the 1789 **All Writs Act**) to write a special version of iOS that disabled the erase feature and delays so the FBI could brute-force the passcode.
- Apple (Tim Cook) **refused**, calling it a **backdoor** that would endanger all users and set a precedent.
- The FBI **dropped the case** in March 2016 after an outside firm unlocked the phone; nothing significant was found.

| | FBI side | Apple side |
|---|---|---|
| **Utilitarian** | Possible evidence of accomplices or plots could save lives; one phone, one case | A backdoor tool could leak or be demanded by other governments, endangering hundreds of millions of users; weakens trust and security overall |
| **Kantian** | Duty to justice and to victims; law should apply to everyone, including companies | Forcing engineers to build a tool against their will treats them as mere means; a universal rule "companies must weaken security on demand" would undermine everyone's security |

#### Encryption backdoors

A **backdoor** is a deliberate way to bypass encryption for authorized parties (police, intelligence).
- **Benefits claimed:** access to criminals' and terrorists' communications ("going dark" problem); child exploitation investigations.
- **Harms:** **there's no backdoor only good guys can use**: keys can be stolen or leaked (the NSA's own hacking tools leaked in 2017, leading to WannaCry); authoritarian governments would demand the same access; weakens security for banks, hospitals, infrastructure; criminals switch to non-backdoored tools; erodes trust and privacy.
- Most security experts oppose mandated backdoors.

---

### 6. Vulnerability Disclosure

| Option | Description | Pros | Cons |
|---|---|---|---|
| **Keep it secret** | Tell no one (or sell/stockpile it) | No immediate attacker uses it via you | Others may find it; users stay exposed; governments stockpiling exploits (EternalBlue → WannaCry) |
| **Full public disclosure** | Publish immediately | Pressure to fix; users can protect themselves | Attackers get it before a patch |
| **Private report to vendor only** | Report and wait | Gives time to patch | Vendor may ignore it indefinitely |
| **Coordinated (responsible) disclosure** | Report privately, publish after a fix or a deadline (e.g., 90 days, Google Project Zero) | Balances fixing with accountability | Requires vendor cooperation |

**Bug bounty programs** pay researchers to report vulnerabilities to the vendor. Coordinated disclosure is the professional norm and fits ACM principles 1.2 (avoid harm) and 2.9 (robust security).

---

### 7. IoT, BYOD and Wi-Fi

#### Why IoT devices are especially vulnerable

- **Default or hard-coded passwords** that users don't change.
- **No update mechanism**, or manufacturers stop supporting them.
- **Cheap, low-margin**: security is a cost manufacturers skip.
- **Limited computing power** for encryption or security software.
- **Long lifespans** (a thermostat lasts 10+ years) and **huge numbers**.
- **Always on, always connected**; often exposed directly to the internet.
- **Invisible**: users don't think of a camera or fridge as a computer.
- Connect to the **physical world** (locks, cars, medical devices).

#### Bring Your Own Device (BYOD)

Employees use personal phones and laptops for work.

| Issues | Mitigations |
|---|---|
| **Security:** lost or stolen devices; malware from personal apps; unpatched OS; insecure home networks | **Mobile device management (MDM)**, required screen lock and encryption, remote wipe of work data |
| **Data leakage:** corporate data mixed with personal | **Containerization** (separate work profile), VPN, access controls |
| **Employee privacy:** company monitoring or wiping personal content | Clear written policy; monitor and wipe **only the work container** |
| **Fairness:** employees pay for devices and data | Stipends or reimbursement |
| **Legal:** e-discovery reaching personal devices; departing employees | Agreements signed upfront; offboarding procedures |

#### Using a neighbor's unsecured Wi-Fi

- **Utilitarian:** if your use is light, the neighbor bears little cost and you gain; but it could slow their connection, violate their ISP terms, or make them liable for your activity. Act utilitarian might allow occasional use; rule utilitarian ("people may use any open network without asking") leads to more locked networks and misuse.
- **Kantian:** using someone's property without consent treats them as a means; the maxim "use others' resources when they fail to lock them" isn't universalizable (no one would leave anything unlocked). **Wrong without permission.**
- **Social contract:** rational people agree not to use others' property without permission; an unlocked door isn't an invitation. Asking permission solves the problem.
- **Legal note:** unauthorized access can fall under the CFAA or state laws.
- **Conclusion:** ask first. With permission it's fine.

---

### 8. Responsibility and Technological Determinism

**Technological determinism** is the view that technology drives social change on its own and people have to adapt. Applied to security: "attacks are inevitable." The counterview is that design choices, laws and behavior shape outcomes (see [[Technological Determinism]]).

**Shared responsibility:**

| Party | Responsibilities |
|---|---|
| **Users** | Strong, unique passwords; MFA; updates; caution with links and attachments; backups |
| **Corporations** | Secure-by-design products; patches for the product's life; no default passwords; protect customer data; disclose breaches; train employees |
| **Governments** | Laws and standards (IoT rules, breach notification); prosecute crime; protect infrastructure; share threat intelligence; **don't weaken** security (backdoors, stockpiled exploits) |

**Balance:** users can't defend against flaws they can't see, so most responsibility belongs with those who **design and sell** systems and those who **regulate** them; users are responsible for reasonable care.

---

### Key Terms Glossary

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

### One-Page Summary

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

---

## Chapter 8: Computer Reliability
*Source: your [[CS304 Ch8 Review]] note.*

> [!summary] If you only have 10 minutes
> Read **The Big Picture**, **Therac-25** (race condition and responsibility), **Boeing 737 MAX / Tesla / Uber**, the **three types of bias**, and the **fairness metrics** table. Most questions build on those.

---

### The Big Picture

1. **Errors come from data, software and systems.** Bad data entry, bad retrieval, buggy code and badly designed systems all cause harm.
2. **Famous failures** (Therac-25, Ariane 5, Patriot, AT&T, Denver) show recurring causes: reused code in a new context, missing hardware safeguards, overconfidence, poor testing, schedule pressure.
3. **Moral responsibility** requires a **causal** link and a **mental** condition (intent or negligence), and it can be shared.
4. **Automation in vehicles and aircraft** (Tesla, Uber, Boeing) adds the question of how humans and machines share control.
5. **Algorithmic bias** is a reliability failure too: systems that work worse, or unfairly, for some groups. Fairness has competing definitions that can't all be satisfied at once.
6. The **ACM Code** requires professionals to avoid harm, evaluate risks thoroughly, and take extra care with ML systems.

---

### 1. Reliable Software and Everyday Errors

#### What reliable software is

**Reliable software** does what it's supposed to do, consistently, under expected and unexpected conditions. Characteristics:

| Reliable | Unreliable |
|---|---|
| Correct output for valid input | Wrong results, crashes |
| **Robust**: handles bad input and unusual conditions without failing | Breaks on unexpected input |
| Consistent over time and load | Intermittent failures (race conditions, memory leaks) |
| **Fails safely** | Fails silently or dangerously |
| Tested, documented, maintainable | Untested edge cases, poor error messages |

**"Die gracefully":** when software does fail, it should fail in a way that **minimizes harm**: move to a **safe state** (fail-safe), **save data** and avoid corruption, **tell the user clearly** what happened, and allow recovery. Example: a radiation machine that refuses to fire when uncertain, rather than firing at full power.

#### Data-entry and data-retrieval errors

- **Data-entry errors:** wrong information typed or loaded into a system.
- **Data-retrieval errors:** correct data retrieved for the wrong person or misinterpreted.
- **Examples:**
  - **Florida 2000** felon-purge list wrongly flagged thousands of eligible voters (many Black) because of loose name matching: **disenfranchised voters**.
  - **NCIC** errors leading to **false arrests**: Terry Dean Rogan was arrested repeatedly after an impostor used his identity and the records weren't corrected.
  - Mistaken identity from shared names.

#### Software and billing errors

Bugs that send wrong bills, payments or notices: utility bills for millions of dollars, benefit systems wrongly cutting off payments, government systems issuing false fraud accusations (Michigan's MiDAS unemployment system, ~93% error rate in fraud findings; the UK Post Office Horizon scandal, where faulty accounting software led to hundreds of wrongful prosecutions of subpostmasters).

---

### 2. Notable System Failures

| Failure | What happened | Root cause |
|---|---|---|
| **Therac-25** (1985–1987) | Radiation therapy machine gave massive overdoses: six known accidents, at least three deaths | **Race condition** and counter overflow; **hardware interlocks removed**; reused code; poor error messages; no independent review; manufacturer denial (details below) |
| **AT&T long-distance network** (Jan 15, 1990) | About half of long-distance calls failed for ~9 hours | A bug in a new switch software update (a misplaced `break` in C) caused switches to reset each other in a **cascade** |
| **Patriot missile, Dhahran** (Feb 25, 1991) | Failed to intercept a Scud; **28 U.S. soldiers killed** | **Clock drift**: time stored with rounding error grew to ~0.34 seconds after 100 hours of continuous operation, so the tracking window was off. The system was designed for short runs; a fix arrived the day after |
| **Ariane 5, Flight 501** (June 4, 1996) | Rocket self-destructed 37 seconds after launch | **Reused Ariane 4 code** converted a 64-bit floating-point value (horizontal velocity) into a 16-bit integer; Ariane 5 was faster, so it **overflowed**; the backup computer ran the same code and failed the same way |
| **Denver International Airport baggage system** (1990s) | Automated system mangled and misrouted bags; airport opened **16 months late**; system later abandoned (2005) | Overambitious scope, changing requirements, unrealistic schedule, insufficient testing |
| **Direct-recording electronic (DRE) voting machines** | Lost or miscounted votes (e.g., 2004, Carteret County, NC lost ~4,400 votes when a machine's memory filled) | **No paper trail** to audit; software errors; security vulnerabilities; trust problems |
| **Mars Climate Orbiter** (1999) | Lost in Mars's atmosphere | **Unit mismatch** (pound-seconds vs. newton-seconds) between teams |

**Common threads:** code reused in a new context; overflow and timing bugs; no hardware backup for software failure; inadequate testing; schedule pressure; overconfidence in software.

---

### 3. Therac-25

#### Background

- Built by **Atomic Energy of Canada Limited (AECL)**; successor to the Therac-6 and Therac-20.
- Could deliver a **low-power electron beam** or a **high-power X-ray beam** (which needed a metal target and flattener in the beam path).
- Earlier models had **hardware interlocks** that physically prevented dangerous configurations. The Therac-25 **removed them** and relied entirely on **software**.

#### The race condition

A **race condition** happens when a system's behavior depends on the **timing** of concurrent tasks, so an unlucky ordering produces a wrong result.

**In the Therac-25 (Tyler, Texas, 1986):**
1. The operator typed **"X"** (X-ray mode), then quickly noticed the mistake and edited it to **"E"** (electron mode).
2. If the edit was done **within about 8 seconds**, the data-entry task recorded the change, but the task that sets the **magnets** had already started using the old values and **didn't notice** the edit.
3. Result: the machine delivered the **high-power beam without the target in place**, an enormous overdose.
4. The screen showed a cryptic **"Malfunction 54"**, and operators, used to frequent harmless error messages, pressed **P** to proceed.

Only **fast, experienced operators** triggered it, which made it hard to reproduce. A second bug (**Yakima**, 1987): a one-byte counter incremented on each pass and **rolled over to zero** every 256th time, skipping a safety check.

#### Causes: software design and management

**Software design:**
- **No hardware interlocks**: single point of failure.
- **Race conditions** in concurrent code; shared variables without proper synchronization.
- **Code reused** from earlier models whose hardware interlocks had been masking the same bugs.
- **Cryptic error messages** and an interface that let operators override them easily.
- **No independent code review**; one programmer wrote most of it; little documentation.
- **Inadequate testing** of combinations and timing.

**Management:**
- **Overconfidence:** AECL insisted the machine couldn't overdose and blamed hardware or operators.
- **Slow response** to early reports; fixes addressed symptoms rather than root causes.
- **Weak incident reporting** between hospitals and the manufacturer.
- **Weak regulation:** the FDA didn't review software before approval at the time.

#### Moral responsibility

Quinn's criteria for moral responsibility:
- **Causal condition:** the person's action (or failure to act) was a **cause** of the harm.
- **Mental condition:** the person **intended** or **willed** the harm, or caused it through **negligence or carelessness** (failing to take reasonable care).

| Party | Causal | Mental (negligence) | Responsible? |
|---|---|---|---|
| **AECL (management)** | Removed interlocks; shipped without independent review; slow response | Overconfident; dismissed reports | **Most responsible** |
| **Programmer(s)** | Wrote code with race conditions | Didn't follow good practice, but worked within the company's process | **Partly** |
| **Hospitals / physicists** | Kept using machines after early incidents | Relied on manufacturer's assurances | **Some**, less |
| **Operators** | Typed the sequence and proceeded | Followed normal practice; error messages were routine | **Little** |
| **FDA** | Approved without software review | Process didn't require it | **Some** (system-level) |

**Key idea:** moral responsibility **isn't divided like a pie**; several parties can each be fully responsible for their own part. Collective failures shouldn't let everyone off the hook.

---

### 4. Automation: Tesla, Uber and Boeing

#### SAE levels of driving automation

| Level | Name | Human role |
|---|---|---|
| 0 | No automation | Drives |
| 1 | Driver assistance (adaptive cruise *or* lane keeping) | Drives, monitors |
| 2 | Partial automation (both together; Tesla Autopilot) | **Must monitor constantly** and be ready instantly |
| 3 | Conditional automation | Doesn't need to monitor, but **must take over when asked** |
| 4 | High automation (within a defined area) | Not needed in that area |
| 5 | Full automation | Not needed anywhere |

**The hand-off problem:** humans are bad at supervising automation. When the system handles most driving, attention drifts (automation complacency), and when it suddenly hands control back, the driver may need several seconds to regain awareness, which may be too late. Level 3 depends on exactly this handoff.

#### Tesla Autopilot

- A **Level 2** system: drivers must keep hands on the wheel and watch the road. Marketing names "**Autopilot**" and "**Full Self-Driving**" suggest more.
- **Fatal crashes:** Joshua Brown (2016, Florida: car drove under a tractor-trailer the system didn't recognize); Walter Huang (2018, California: hit a highway barrier).
- **Ethical issues:**
  - **Misleading marketing** encourages overreliance.
  - **Weak driver monitoring** (originally steering-wheel torque only); NHTSA forced a recall of ~2 million vehicles in late 2023 to strengthen it.
  - **Beta testing on public roads** with other drivers and pedestrians who didn't consent.
  - **Data practices:** Tesla quickly published selected crash-log details that emphasized driver fault; the NTSB removed Tesla from the Huang investigation (2018) for releasing information prematurely. In a 2025 Florida trial over a 2019 crash, a jury found Tesla partly liable after plaintiffs showed crash data existed that Tesla had said it couldn't find.
- **Transparency and accountability** require complete, timely data sharing with investigators, honest marketing and acknowledgment of system limits.

#### Uber self-driving test vehicle (2018)

- **March 18, 2018, Tempe, Arizona:** an Uber test vehicle killed **Elaine Herzberg**, walking a bicycle across the road. First pedestrian killed by a self-driving car.
- The system **detected her about 6 seconds** before impact but repeatedly **misclassified** her (vehicle, bicycle, other) and didn't predict her path.
- Uber had **disabled the Volvo's built-in automatic emergency braking** in autonomous mode, and its own system **suppressed emergency braking** (about a 1-second delay) to avoid **false positives** (erratic braking for harmless objects). It relied on the **safety driver** to intervene, but didn't alert her.
- Uber had reduced to **one safety driver** instead of two; she was watching video on her phone.
- **NTSB (2019):** cited Uber's inadequate safety culture and oversight, the driver's distraction, and Arizona's lax regulation. The driver later pleaded guilty to endangerment; Uber wasn't criminally charged and sold its self-driving unit in 2020.

#### Boeing 737 MAX

- **Crashes:** Lion Air 610 (October 2018, 189 killed) and Ethiopian Airlines 302 (March 2019, 157 killed): **346 deaths**. Fleet grounded worldwide from March 2019 to late 2020.
- **Why MCAS existed:** larger, more fuel-efficient engines were mounted farther forward, making the nose tend to pitch up. Instead of redesigning the airframe, Boeing added software: the **Maneuvering Characteristics Augmentation System (MCAS)**, which automatically pushes the nose down.
- **Design flaws:**
  - Relied on a **single angle-of-attack (AoA) sensor**: one faulty sensor could trigger it.
  - Could activate **repeatedly**, overpowering pilots.
  - Its authority was **increased late** in development without full re-evaluation.
  - An "AoA disagree" alert was effectively an **optional extra**.
- **Rollout flaws:**
  - MCAS was **left out of pilot manuals**; pilots didn't know it existed.
  - Boeing pushed to **avoid simulator training** so airlines could switch from older 737s cheaply (a selling point against Airbus's A320neo).
  - The **FAA delegated** much certification to Boeing's own employees.
  - Internal messages showed employees mocking regulators and concerns being dismissed.
- **Aftermath:** a $2.5 billion deferred-prosecution agreement with the DOJ (2021); further legal fights continued, and the 2024 Alaska Airlines door-plug blowout renewed scrutiny of Boeing's safety culture.

#### Common factors across Tesla, Uber and Boeing

- **Competitive and schedule pressure** shaping safety decisions.
- **Overconfidence in software**, removing or weakening backups (single sensor, disabled braking, hardware interlocks in Therac-25).
- **Humans as the last line of defense**, set up to fail (unaware of MCAS, distracted safety driver, overtrusting Autopilot drivers).
- **Poor transparency** with users, regulators and investigators.
- **Weak or captured regulation.**
- **Lessons:** redundancy; design for real human behavior; honest communication; independent oversight; engineers speaking up.

---

### 5. Algorithmic Bias

#### How it arises: Friedman and Nissenbaum's three types

| Type | Source | Example |
|---|---|---|
| **Preexisting bias** | Comes from **society**: prejudices in people, institutions or historical data | A hiring model trained on past (mostly male) hires learns to prefer men |
| **Technical bias** | Comes from **technical constraints or design choices** | Ranking results alphabetically or by a proxy variable; cameras calibrated for lighter skin |
| **Emergent bias** | Arises **later**, when the system is used in a new context or with new users | A system designed for one population deployed on another; a chatbot learning from hostile users |

#### COMPAS and predictive policing

- **COMPAS** predicts a defendant's risk of reoffending; used in sentencing and bail decisions.
- **ProPublica (2016)** found Black defendants who didn't reoffend were nearly **twice as likely** to be labeled high risk as white defendants (false positives), while white defendants who did reoffend were more often labeled low risk.
- The vendor (Northpointe) replied that scores were equally **accurate (calibrated)** for both groups. Both were true, which led to the fairness-impossibility results.
- **Predictive policing** sends officers where past arrests occurred; more police there produce more recorded crime, which "confirms" the prediction: a **feedback loop** that over-polices minority neighborhoods.

#### Fairness metrics

| Metric | Requires | Intuition |
|---|---|---|
| **Demographic parity** | Same **rate of positive predictions** for each group | Equal outcomes |
| **Equality of opportunity** | Same **true positive rate** for each group (qualified people are equally likely to be approved) | Equal chance for the deserving |
| **Equalized odds** | Same **true positive rate and false positive rate** for each group | Equal error rates both ways |

**Can a system satisfy all three?** Generally **no**. When the **base rates** (actual rates of the outcome) differ between groups, it's mathematically impossible to satisfy demographic parity together with equalized odds, or equalized odds together with calibration, except with a perfect classifier. Designers must **choose** which fairness matters most for the context, which is an ethical choice, not just a technical one.

#### Mitigation

- **Technical:** audit training data for representation; remove or examine **proxy variables** (ZIP code for race); fairness constraints in training; test error rates by group; continuous monitoring after deployment.
- **Ethical/organizational:** diverse teams; stakeholder input; transparency about how decisions are made; human review and appeal; independent audits; not deploying when harms can't be controlled.

---

### 6. Professional Responsibility and the ACM Code

Relevant principles for safety-critical systems and AI:
- **1.1** Contribute to society and human well-being.
- **1.2 Avoid harm**; when harm is unintended, **undo or mitigate it** as much as possible.
- **1.3** Be honest about the system's capabilities and limits.
- **1.4** Be fair; don't discriminate.
- **2.1** Strive for high quality.
- **2.5 Give comprehensive and thorough evaluations of computer systems and their impacts, including analysis of possible risks.** Extraordinary care with **machine learning** systems; if future risks can't be reliably predicted, reassess frequently or **don't deploy**.
- **2.9** Design robustly and usably secure systems.
- **3.1** Ensure the public good is the central concern.
- **3.7** Recognize and take special care of systems that become integrated into the infrastructure of society.
- **Whistleblowing:** when leaders don't act on serious risks, professionals should take steps to reduce them (1.2).

---

### 7. Utilitarianism and "Fine-Tuning" Wrongdoing

**The criticism:** utilitarianism seems to let a company do something harmful but profitable as long as total good outweighs total harm. Classic example: Ford's Pinto cost-benefit memo comparing the cost of a fuel-tank fix with the cost of expected deaths and injuries.

**Critique using Chapter 2:**
- The criticism **applies most to act utilitarianism**, which judges each act by its consequences and has no built-in rights or justice. That's a recognized weakness.
- But most corporate "cost-benefit" analyses **aren't real utilitarianism**:
  - They count **company profit**, not the happiness of **everyone affected** (closer to **ethical egoism**).
  - They **undercount victims' suffering**, families, and lost trust.
  - They ignore long-term effects: reputation, regulation, precedent.
- **Rule utilitarianism** would reject it: a general rule "harm people when profitable" produces far worse outcomes (no one could trust products).
- Utilitarianism also struggles with **measurement** (putting a dollar value on lives) and the **problem of unfair distribution** (concentrating harm on a few for benefits to many).
- **Kantian and social contract** views block the move entirely: people can't be treated merely as means, and rational people would never agree to a rule allowing known lethal defects for profit.

---

### Key Terms Glossary

| Term | Definition |
|---|---|
| **Reliable software** | Correct, robust, consistent, fails safely |
| **Data-entry error** | Wrong information put into a system |
| **Data-retrieval error** | Correct data retrieved for the wrong person or misinterpreted |
| **Software and billing errors** | Bugs producing wrong bills, payments or decisions |
| **Race condition** | Outcome depends on timing of concurrent tasks |
| **Therac-25** | Radiation machine overdoses, 1985–87 |
| **Ariane 5** | 1996 rocket loss from reused-code integer overflow |
| **Patriot Missile** | 1991 failure from clock drift; 28 killed |
| **AT&T network failure** | 1990 cascade from a switch software bug |
| **Denver International Airport baggage system** | Overambitious automated system; 16-month delay |
| **Direct-recording electronic voting machines** | Electronic voting without paper trails |
| **Tesla Autopilot** | Level 2 driver-assistance system |
| **Uber self-driving accident** | 2018 Tempe pedestrian death |
| **Boeing 737 MAX** | 2018–19 crashes, 346 killed |
| **MCAS** | 737 MAX software pushing the nose down from one AoA sensor |
| **Moral responsibility** | Requires causal and mental conditions |
| **Causal condition** | Action or omission caused the harm |
| **Mental condition** | Intent, or negligence/carelessness |
| **Algorithmic bias** | Systematic unfairness in algorithmic outcomes |
| **Preexisting / technical / emergent bias** | From society / from design constraints / from new contexts of use |
| **Predictive policing** | Forecasting crime locations or people; feedback loops |
| **COMPAS** | Recidivism risk tool; ProPublica bias findings |
| **Fairness** | Competing definitions of equal treatment |
| **Demographic parity** | Equal positive-prediction rates |
| **Equality of opportunity** | Equal true positive rates |
| **Equalized odds** | Equal true positive and false positive rates |
| **Autonomous systems** | Systems acting without direct human control |
| **Transparency** | Openness about how systems work and fail |
| **Ethical design** | Building values (safety, fairness) into design |
| **Bias mitigation** | Techniques and practices to reduce bias |

---

### One-Page Summary

| Topic | Remember |
|---|---|
| Reliable software | Correct, robust, consistent; "die gracefully" = fail safe, save data, inform user |
| Failures | Therac-25 (race condition), AT&T (cascade), Patriot (clock drift), Ariane 5 (overflow), Denver (scope) |
| Therac-25 causes | No hardware interlocks, race condition, reused code, cryptic errors, no review, AECL denial |
| Responsibility | Causal + mental (intent or negligence); not a pie; AECL most |
| Tesla | Level 2 marketed as more; weak monitoring; selective data release |
| Uber | Detected but misclassified; emergency braking disabled; distracted single safety driver |
| Boeing | MCAS on one sensor; hidden from pilots; no sim training; delegated certification |
| Common factors | Pressure, overconfidence, weak backups, humans set up to fail, opacity |
| SAE Level 3 | Hand-off problem |
| Bias types | Preexisting, technical, emergent |
| COMPAS | Unequal false positives vs. calibration |
| Fairness | Parity / equal TPR / equal TPR+FPR; can't satisfy all when base rates differ |
| ACM | 1.2 avoid harm, 2.5 thorough evaluation (ML care), 1.4 fairness, 3.1 public good |
| Utilitarian critique | Applies to act util; corporate cost-benefit isn't true utilitarianism |

---

## Chapter 9: Professional Ethics

> [!warning] Written from the textbook, not your notes
> Your vault had no Ch9 notes, so this section was written from Quinn's *Ethics for the Information Age* (Ch9, "Professional Ethics") and the published ACM and Software Engineering codes, organized around the instructor's Ch9 review sheet. Case details marked **(check slides)** may be framed differently in class.

### The Big Picture
1. **Is computing a profession?** It has some marks of a mature profession (education, societies, codes) but lacks **mandatory licensing**.
2. **Codes of ethics** spell out professionals' duties: the **Software Engineering Code** (8 principles) and the **ACM Code** (2018).
3. **Case studies** apply the codes: software recommendation, child pornography, anti-worm, dark UX patterns, Hyatt Regency.
4. **Whistle-blowing** (Challenger, Hughes Aircraft): when is it permitted or required? (**DeGeorge's conditions**.) Teams carry responsibility too (**McFarland**).
5. **Diversity and inclusion:** why it matters, bias, inclusive language, best practices.

### 1. Are Computer Experts Professionals?

#### Characteristics of a mature profession
Quinn (after Steve McConnell's model) lists the infrastructure of a mature profession:
1. **Initial professional education** (an accredited degree)
2. **Accreditation** of those degree programs
3. **Skills development** (internships, residencies, apprenticeships)
4. **Certification** (voluntary credential showing competence)
5. **Licensing** (legal permission to practice, granted by the state)
6. **Professional development** (continuing education)
7. **Code of ethics**
8. **Professional society** (ACM, IEEE Computer Society)

Doctors, lawyers and civil engineers have all eight. **Computing** has degrees, accreditation (ABET), societies and codes, but **anyone can work as a programmer** without a degree or license. So computing is **not a fully mature profession**.

#### Personal responsibility
Professionals have **special knowledge** that the public relies on but can't check. Computing systems now control medical devices, cars, aircraft, elections and finance (see Ch8). Because software is invisible to its users and can affect millions at once, **individual programmers** must take personal responsibility for quality and safety; no one else may catch the problem.

#### Licensing
- **How licensure protects professionals:** a licensed engineer can lose their license for approving unsafe work, so they can tell a manager "I **can't** sign off on this; it would cost me my license." The license gives them **leverage** to refuse unethical orders, and the employer knows the engineer is legally accountable.
- **Why software engineers aren't licensed (now):**
  - Texas began licensing software engineers in **1998**, and the NCEES offered a Principles and Practice of Engineering (PE) **software exam from 2013**, but so few people took it that it was **discontinued in 2019**.
  - There's **no agreed body of knowledge**: software engineering is broad and changes rapidly, so it's hard to define what a licensing exam should test.
  - The **ACM opposed licensing** (2000), arguing the field wasn't mature enough and that a license wouldn't guarantee safe software.
  - Most software isn't safety-critical; there's a huge, global workforce; no legal requirement drives it.

### 2. The Software Engineering Code of Ethics and Professional Practice

Adopted by the **ACM and IEEE Computer Society** (1999). It has a short version and a long version with specific clauses, organized around **eight principles**, with **the public interest first**:

| # | Principle | Meaning |
|---|---|---|
| 1 | **Public** | Act consistently with the **public interest** |
| 2 | **Client and Employer** | Act in the best interests of client and employer, **consistent with the public interest** |
| 3 | **Product** | Ensure products meet the **highest professional standards** possible |
| 4 | **Judgment** | Maintain **integrity and independence** in professional judgment |
| 5 | **Management** | Managers promote an ethical approach to managing software development and maintenance |
| 6 | **Profession** | Advance the integrity and reputation of the profession consistent with the public interest |
| 7 | **Colleagues** | Be fair to and supportive of colleagues |
| 8 | **Self** | Participate in **lifelong learning** and promote an ethical approach to the practice |

**"Acting consistently with the public interest" (Principle 1)** in practice: accept full responsibility for your work; approve software only if you believe it's safe, meets specs, passes tests, and doesn't diminish quality of life, privacy or the environment; **disclose** dangers to the public or authorities; be fair and avoid deception in statements about software; consider issues of disability, access and economic disadvantage. When client or employer interests conflict with public safety, **the public comes first**.

Other notable clauses: don't knowingly use illegally obtained or unlicensed software (2.02); keep confidential information private (2.05); identify, document and report significant issues (2.06, 3.x); **disclose conflicts of interest** (4.05); don't take bribes or accept payment from more than one party for the same work without disclosure (4.04).

### 3. The ACM Code of Ethics and Professional Conduct (2018)

Four sections:

**1. General ethical principles**
| Section | Principle |
|---|---|
| 1.1 | Contribute to society and to **human well-being**, acknowledging that all people are stakeholders. When interests conflict, give **increased priority to the needs of those less advantaged** |
| 1.2 | **Avoid harm**. Mitigate unintended harm as much as possible; report risks |
| 1.3 | Be **honest and trustworthy**. Don't make false claims; **disclose conflicts of interest** |
| 1.4 | Be **fair** and take action **not to discriminate** (prohibits prejudicial discrimination) |
| 1.5 | Respect the work required to produce new ideas, inventions, creative works and computing artifacts (**intellectual property**; see Ch4) |
| 1.6 | **Respect privacy** (see Ch5–6) |
| 1.7 | Honor **confidentiality** |

**2. Professional responsibilities**
| Section | Principle |
|---|---|
| 2.1 | Strive for **high quality** in both the processes and products of work |
| 2.2 | Maintain high standards of **professional competence**, conduct and ethical practice |
| 2.3 | Know and respect existing **rules** pertaining to professional work |
| 2.4 | Accept and provide appropriate **professional review** |
| 2.5 | Give **comprehensive and thorough evaluations** of computer systems and their impacts, **including analysis of possible risks** (special care with **machine-learning** systems, whose behavior can change) |
| 2.6 | Perform work only in areas of **competence** |
| 2.7 | Foster **public awareness** and understanding of computing |
| 2.8 | Access computing and communication resources **only when authorized** or compelled by the public good |
| 2.9 | Design and implement systems that are robustly and usably **secure** |

**3. Professional leadership principles**
| Section | Principle |
|---|---|
| 3.1 | Ensure that the **public good** is the central concern during all professional computing work |
| 3.2 | Articulate, encourage acceptance of, and evaluate fulfillment of **social responsibilities** by members of the organization |
| 3.3 | Manage personnel and resources to **enhance the quality of working life** |
| 3.4 | Articulate, apply and support **policies** that reflect the Code |
| 3.5 | Create opportunities for members to **grow as professionals** |
| 3.6 | Use care when **modifying or retiring** systems |
| 3.7 | Recognize and take special care of systems that become **integrated into the infrastructure of society** |

**4. Compliance with the Code:** uphold, promote and respect the Code; treat violations as inconsistent with ACM membership.

**Honesty, fairness and privacy in the ACM Code:** honesty is **1.3** (no false or misleading claims, disclose limitations and conflicts of interest), fairness is **1.4** (equality, tolerance, no discrimination on race, sex, religion, age, disability, national origin, etc.; also harassment is a form of discrimination), privacy is **1.6** (collect only the minimum data needed, use it only for its stated purpose, get informed consent, protect it).

#### How the two codes differ
| | Software Engineering Code | ACM Code |
|---|---|---|
| Audience | **Software engineers** specifically | **All computing professionals** (researchers, managers, admins, students) |
| Organization | **Eight principles** by relationship (public, client, product...) with detailed, concrete clauses | **General principles → professional responsibilities → leadership → compliance** |
| Emphasis | The **software development lifecycle**: requirements, testing, maintenance, management | Broad **ethical principles** applicable to any computing role; newer issues (ML, security, infrastructure) |
| Date | 1999 | 2018 (revision of 1992 code) |

Both put the **public good first**.

#### Quinn's fundamental principles (summary of both codes)
1. Be **impartial**.
2. **Disclose** information that others ought to have.
3. Respect the **rights** of others.
4. Treat others **justly**.
5. Take **responsibility** for your actions and inactions.
6. Take responsibility for the actions of those you **supervise**.
7. Maintain your **integrity**.
8. Continually **improve your abilities**.
9. **Share** your knowledge, expertise and values.

**Why avoid deception and disclose conflicts of interest?** Clients and the public **rely** on professionals' judgments because they can't verify them. A hidden financial interest or a misleading claim betrays that trust, harms the people relying on the advice, and damages the profession's reputation (SE 4.05; ACM 1.3). Disclosure lets others weigh your advice knowing your interests.

### 4. Case Studies (check slides for the exact characters)

| Case | Situation | Principles at stake | What should be done |
|---|---|---|---|
| **Software Recommendation** | A professional (Quinn: Sam, a consultant/help-desk expert) is asked to recommend software and has a **financial interest** in one option, or a friend's company, without telling the person asking | Conflict of interest; honesty (ACM 1.3; SE 4.05, Principle 2) | **Disclose** the conflict, and give an impartial recommendation (or recuse). Recommending honestly is fine; hiding the interest isn't |
| **Child Pornography** | A system administrator, doing routine maintenance, finds **child sexual abuse images** on an employee's (or executive's) computer | **Privacy** (1.6) and confidentiality (1.7) vs. **the law and preventing harm** to children (1.2) and the public good | Don't keep searching on your own or confront the person; follow company policy and **report to management and/or law enforcement** (possession is a crime; children are being harmed). Privacy doesn't protect evidence of serious crimes, and the code says avoid harm and respect the law |
| **Anti-Worm** | **Jamila** writes a "good" worm that exploits the same vulnerability as a malicious worm in order to **patch** infected machines without the owners' permission (like the real Welchia/Nachi worm, 2003) | **Unauthorized access** (ACM **2.8**), respect for others' property and autonomy, avoiding harm (1.2), competence | Good intentions don't justify it. Unauthorized access is illegal; the worm can cause **unpredictable harm** (Welchia flooded networks and crashed systems); owners didn't consent. Instead: report the vulnerability, publish patches, notify administrators. Possible justification only in extreme cases where harm is imminent, no authorized option exists, and the action is minimal, which is rarely true |
| **Dark UX Patterns** | **Stewart's** manager asks him to implement deceptive design: hidden fees, pre-checked opt-ins, a hard-to-find cancel button ("roach motel"), confirmshaming | **Honesty** (1.3), **informed consent** and **user autonomy**, avoiding harm (1.2), SE Principle 1 (public) | Raise concerns with the manager, explain the legal risks (FTC enforcement, e.g., the 2023 Amazon Prime "Iliad" case) and reputational costs, and propose honest alternatives that still meet business goals; escalate internally if needed. Avoidable by designing for clear consent from the start |
| **Hyatt Regency skywalk collapse (1981, Kansas City)** | Two suspended walkways collapsed during a dance, killing **114** people. The original design had **continuous rods** holding both walkways; a change (proposed by the steel fabricator to simplify construction) used **two offset rods**, which **doubled the load** on the fourth-floor beam connection | Engineering responsibility; checking changes | The **structural engineer of record** (Jack Gillum and his firm) held **ultimate responsibility** because they **stamped/approved the shop drawings** without checking the changed connection. Their engineering licenses were **revoked**. The engineer's seal means personal accountability, which is the point of licensing |

### 5. Whistle-Blowing

A **whistle-blower** is someone inside an organization who **reports wrongdoing** (dangerous, illegal or unethical practices) to people who can act on it, usually **outside** the normal chain of command (regulators, press, public) after internal efforts fail.

#### Hughes Aircraft (1980s)
- Employees **Margaret Goodearl** and **Ruth Ibarra** discovered that **test results** on microchips for military weapons (fighter jets, missiles) were being **falsified** and chips that failed were being shipped.
- When they reported it, their managers **retaliated**; Goodearl was eventually fired. They filed a lawsuit under the **False Claims Act**; Hughes was convicted (1993) and fined, and they received a share of the settlement, but only after years of harassment, unemployment and personal stress.
- **Culture changes that might have prevented it:** leadership that valued safety over schedules; anonymous reporting channels; independent quality assurance; real protection against retaliation; rewarding people who raise problems.

#### The Challenger disaster (January 28, 1986)
- The **Space Shuttle Challenger** broke apart 73 seconds after launch, killing all seven crew, including teacher Christa McAuliffe.
- Cause: **O-rings** in the solid rocket boosters (made by **Morton Thiokol**) lost resiliency in the **unusually cold** weather (about 36°F), letting hot gas escape.
- The night before, Thiokol engineers led by **Roger Boisjoly** recommended **not launching** below 53°F. NASA managers pushed back ("My God, Thiokol, when do you want me to launch, next April?"). A Thiokol executive told the engineering VP to "**take off your engineering hat and put on your management hat**." Thiokol management reversed the recommendation.
- After the disaster Boisjoly testified to the Rogers Commission and was **ostracized** at work.
- **Ethical dilemmas:** schedule and political pressure vs. safety; managers overriding engineers; the burden of proof shifted to engineers proving it was unsafe rather than managers proving it was safe; **groupthink**; the engineers raised concerns internally but didn't go public before the launch.
- **Did the engineers meet DeGeorge's conditions?** They met conditions 1–3 (serious harm, reported, internal channels within the night's time), and arguably had evidence (condition 4, though their data was incomplete). Whether going public would have prevented the launch (condition 5) is doubtful given time, so under DeGeorge whistle-blowing was **permissible but probably not required** beforehand; many argue they did fulfill their duty internally, and **NASA and Thiokol management** failed theirs. Violated principles: putting the **public (crew) safety first** (SE 1, ACM 1.2 / 3.1), integrity of judgment.

#### DeGeorge's conditions
Richard DeGeorge: whistle-blowing is **morally permissible** if:
1. The organization's product or practice will do **serious and considerable harm** to the public.
2. The employee has **reported it to their immediate supervisor** and made their moral concern known.
3. The employee has **exhausted all internal channels** (up the chain of command) without result.

It is **morally required** if, in addition:
4. The employee has **documented evidence** that would convince a reasonable, impartial observer.
5. The employee has **good reason to believe** that going public will **prevent** the harm (and the risk to the whistle-blower is worth it).

**Critique:** the conditions can set too high a bar (whistle-blowers who don't meet them may still be right), focus on harm to the public and not other wrongs (fraud), and assume internal channels are safe to use.

#### Morality of whistle-blowing
- **Whistle-blower as hero:** acts on duty to the public (Kantian duty; utilitarian harm prevention).
- **Whistle-blower as disloyal:** violates duties to employer and coworkers. But loyalty to an organization doing serious wrong isn't a virtue.
- **Psychological and social costs:** **retaliation** (firing, demotion, blacklisting), **ostracism** by colleagues, long legal battles, financial hardship, stress, depression, damage to family life and health. Many say they would do it again but wouldn't recommend it.
- **Legal protection** exists in some areas (False Claims Act, Sarbanes-Oxley, Whistleblower Protection Act for federal employees), but it is patchy.

#### How organizations can reduce the need for whistle-blowing
- An **open-door policy** and a culture where raising problems is rewarded, not punished.
- **Anonymous** hotlines; an independent **ombudsperson** or ethics office reporting to the board.
- Clear procedures with timelines for investigating concerns, and feedback to the person who raised them.
- **Protection** against retaliation, enforced.
- Ethics training; leaders who model it; giving engineers authority over safety decisions.

#### McFarland: teams and moral responsibility
**Michael McFarland** argues that a **team (or organization) should be held to a higher level of moral responsibility than any of its members** because a group has **more knowledge, resources and power** than any individual: it can see more of the consequences and has more ability to act. Each member has a duty to help the group reason ethically, raise concerns and resist **groupthink**, rather than hiding behind "I was just doing my part." This counters the "**problem of many hands**," where everyone contributes a little and no one feels responsible.

#### Kinds of responsibility (used throughout Ch8–9)
| Kind | Meaning |
|---|---|
| **Causal** | Your action was a cause of the outcome |
| **Legal** | The law holds you liable |
| **Role** | Your job assigned you that duty (the engineer of record) |
| **Moral** | You deserve praise or blame: you caused it (or failed to prevent it) **and** acted with knowledge and intent or negligence (the **mental condition**) |
| **Team** | The group's collective responsibility (McFarland) |

### 6. Diversity and Inclusion in Computing

#### Why diversity matters
- **Better products:** teams that reflect users catch problems homogeneous teams miss (facial recognition failing on darker skin; crash-test dummies built on male bodies; voice assistants handling some accents poorly).
- **Fairness:** equal opportunity in a high-paying, influential field (ACM 1.4).
- **Talent:** excluding groups wastes talent and worsens labor shortages.
- **Legitimacy:** technology shapes everyone's lives, so everyone should have a voice in building it.

#### Women in computing
- Women earned about **37% of U.S. computer science bachelor's degrees in 1984**; the share fell to under 20% and is around **20–25%** today. Women hold roughly a **quarter** of computing jobs.
- Early programming (ENIAC's programmers; Grace Hopper) was heavily female; the field became male-coded in the 1980s, partly through marketing of PCs to boys.
- **Unconscious bias** affects participation and advancement: identical résumés with male names get rated higher; women's recommendation letters use weaker language; women are interrupted more and get less credit; "culture fit" hiring favors people like the existing team; stereotype threat; harassment and hostile cultures push women out mid-career (the "leaky pipeline").

#### Language
- Words like **master/slave** (for primary/replica), **whitelist/blacklist** (allowlist/denylist), "**sanity check**," "**dummy value**," and defaulting to "he" or "guys" can signal who belongs. Many projects (GitHub's "main" branch default, Linux kernel, Python) have switched terms.
- Inclusive language costs little and signals welcome; critics call it superficial, but the field's codes favor respect (ACM 1.4).
- **Multicultural teams:** use plain language and avoid idioms and slang ("hit it out of the park"), avoid jargon and sarcasm in writing, use gender-neutral terms, write documentation for non-native speakers.

#### Best practices for inclusion
- **Structured interviews** with consistent questions and rubrics; diverse interview panels; anonymized résumé review.
- **Mentorship and sponsorship**; employee resource groups.
- **Pay-equity audits**; transparent promotion criteria.
- Enforced **codes of conduct** against harassment; flexible work and parental leave.
- Measure outcomes; leadership accountability.
- **Accessibility:** design for people with disabilities (WCAG standards); include them in testing.

### 7. Ch9 Key Terms Glossary
| Term | Meaning |
|---|---|
| Profession | Occupation needing specialized knowledge, with education, licensing, codes, and societies |
| Certification vs. licensing | Voluntary credential vs. **legal requirement** to practice |
| Software Engineering Code | ACM/IEEE-CS, 1999; eight principles, public first |
| ACM Code | 2018; general, professional, leadership, compliance |
| Public interest | The paramount duty in both codes |
| Whistle-blowing | Reporting organizational wrongdoing, usually outside the chain of command |
| DeGeorge's conditions | 1–3 permissible (serious harm, told supervisor, exhausted channels); 4–5 required (evidence, will prevent harm) |
| Groupthink | Group pressure for agreement suppresses dissent and critical thinking |
| Team responsibility | McFarland: team held to higher responsibility than its members |
| Dark UX patterns | Interfaces designed to trick users against their interests |
| Informed consent / user autonomy | Users understand and freely choose |
| Inclusive language | Terminology that doesn't exclude or stereotype groups |
| Algorithmic fairness | Systems shouldn't produce unjust disparate outcomes (see Ch8) |

### 8. Ch9 One-Page Summary
- Computing has education, societies and codes, but **no required licensing**, so it isn't a fully mature profession. Licensing gives engineers **leverage** to refuse unsafe orders.
- **SE Code:** 8 principles, **Public first**. **ACM Code:** general principles (1.1–1.7), professional responsibilities (2.1–2.9), leadership (3.1–3.7).
- **Disclose conflicts**, don't deceive, access only what you're authorized to access, put public safety ahead of employer pressure.
- **Hyatt Regency:** the engineer who stamped the drawings was responsible. **Challenger:** management overrode engineers.
- **DeGeorge:** 3 conditions make whistle-blowing **permissible**, 5 make it **required**. Whistle-blowers face retaliation and ostracism; organizations should build internal channels.
- **McFarland:** teams carry higher responsibility than individuals; resist groupthink.
- **Diversity** improves products and fairness; address unconscious bias and use inclusive language and practices.

---

## Chapter 10: Work, Wealth, and AI (plus Generative AI and Bias in Machine Learning)
*Source: your [[CS304 Ch10 Review]] note.*

> [!warning] Written without the slides
> The review sheet asks about specific slides (the MU System policy, the "proposed U.S. federal AI regulations," the exact studies). This note gives the best-known version of each, and marks the places to **check against the slides**.

> [!summary] If you only have 10 minutes
> Read **The Big Picture**, the **bias case table** (Tay, Facebook ads, the healthcare algorithm, Google image search, resume screening), **productivity vs. wages**, **UBI vs. UBS**, the **two diffusion models**, **net neutrality**, and the **ACM Code** table. The recall questions draw heavily on these.

---

### The Big Picture

1. **Generative AI** can create text, images and video, but raises problems with **copyright, deepfakes, hallucinations, privacy leaks, cognitive effects, misinformation, environmental cost** and **alignment**.
2. **Bias in machine learning** comes from training data, proxy variables and feedback loops; the slide deck's cases show how.
3. **Automation** raises productivity, but since the 1970s wages haven't kept up, and AI now reaches **white-collar** work.
4. **The workplace** is changing: telework, the gig economy, monitoring, globalization.
5. **Wealth concentrates** through winner-take-all markets; proposed responses include **UBI** and **UBS**.
6. **Access is unequal** (the digital divide), and **net neutrality** shapes who gets a fair internet.
7. The **ACM Code** gives professionals duties on well-being, harm, fairness, quality, risk evaluation and leadership.

---

### 1. Generative AI

#### How text-to-image generators work

Most use **diffusion models**:
1. **Training:** the model sees **billions of image–caption pairs** scraped from the internet (e.g., the LAION datasets). Noise is gradually added to each image, and the model learns to **reverse** the process: predict and remove the noise, **guided by the caption** (encoded by a text model such as CLIP).
2. **Generation:** start from **pure random noise**; step by step, the model removes noise in the direction that matches the **text prompt**, until an image emerges.

The model doesn't store images like a database, but it learns patterns from them so closely that it can **imitate styles** and sometimes **reproduce** near-copies of training images.

#### Copyright and consent

Two major concerns (see [[CS304 Ch4 Review]] for the fair-use details):
1. **Training without consent or compensation:** artists', photographers' and writers' copyrighted work was scraped to train commercial models (lawsuits: *Andersen v. Stability AI*, *Getty v. Stability AI*, authors' suits against AI companies).
2. **Outputs that compete with or copy creators:** models generate work "in the style of" living artists, flooding their market, and can **memorize and reproduce** training images or text.

Also: **who owns AI output** (U.S. law requires a human author), and no way to **opt out** of datasets already collected.

#### Deepfakes

AI-generated or altered video, images or audio that realistically show people doing or saying things they never did.

**Problems:**
- **Nonconsensual intimate imagery**: the most common misuse, overwhelmingly targeting women (the U.S. **Take It Down Act**, 2025, criminalized publishing it and requires platforms to remove it quickly).
- **Fraud**: voice-clone scams; a 2024 case where a Hong Kong employee of the firm Arup paid out about $25 million after a video call with deepfaked executives.
- **Political disinformation**: e.g., a deepfaked Biden robocall telling New Hampshire voters not to vote (January 2024).
- **The "liar's dividend"**: real evidence can be dismissed as fake.
- Harassment, reputational damage, erosion of trust in all video.

#### LLM hallucinations

LLMs produce **confident but false** statements (fake citations, invented facts).

**Technical origins:**
- LLMs are trained on **next-token prediction**: they learn what text is **plausible**, not what's **true**.
- No built-in connection to facts or sources (unless grounded with retrieval, see RAG).
- Training data contains **errors and gaps**; rare facts are learned poorly.
- Sampling adds randomness; fine-tuning can reward **confident-sounding** answers over admitting uncertainty.

**Ethical implications:** lawyers filed briefs with **fabricated case citations** (*Mata v. Avianca*, 2023, sanctions); medical, legal and financial advice risks; **automation bias** (people trust fluent text). Professionals must **verify** output and remain responsible (ACM 1.3, 2.1).

#### Why LLMs leak user information

- **Training on user inputs:** conversations may be used to train future models, and models can **memorize** and later reproduce them (e.g., Samsung engineers pasted confidential source code into ChatGPT in 2023, prompting a company ban).
- **Memorization of training data**: researchers extracted personal information verbatim from models.
- **Prompt injection**: hidden instructions in documents or webpages make AI agents reveal data.
- **Bugs and sharing features**: a 2023 ChatGPT bug showed users other people's chat titles; shared-chat links were later found indexed by search engines.

#### Cognitive effects

Frequent AI use has been **correlated** with:
- **Cognitive offloading**: letting the tool do thinking and remembering.
- **Reduced critical thinking** (surveys of students and knowledge workers in 2025 found heavier AI users reported or showed weaker critical-thinking engagement).
- **Weaker memory** of one's own work and less sense of ownership.
- **Overreliance** and reduced effort.

**MIT EEG study ("Your Brain on ChatGPT," 2025):** participants wrote essays in three conditions: **LLM**, **search engine**, or **brain only**.
- **Brain-only** showed the **strongest, most widespread neural connectivity**; search was in between; the **LLM** group was weakest.
- The **LLM group** reported the **lowest sense of ownership** of their essays and often couldn't quote what they'd just written.
- Caveat: small sample, not yet peer-reviewed when released; shows correlation in one task.

#### Regulation and policy

- **Proposed U.S. federal AI rules (check slides):** the 2023–2024 federal guidance for agencies (OMB's AI memo, March 2024) required agencies using "rights-impacting" AI to **notify affected people and give them an explanation** of AI-influenced decisions, along with a way to seek **human review or remedy**. (That guidance was replaced in 2025 with a narrower version.)
- **MU System policy (check slides):** the University of Missouri System treats unauthorized use of generative AI on coursework as **academic dishonesty** under its standard of conduct; individual **instructors set** what's allowed in each course. Confirm the exact policy name in the slides.

#### Alignment

The **alignment problem**: making sure AI systems pursue the **goals and values their designers intend**, rather than literal or proxy goals that lead to harmful behavior. Examples: a system optimizing engagement that promotes outrage; a model that "games" its reward. At the extreme: superintelligent systems whose goals don't match humanity's (**existential risk**).

#### Environmental concerns

- **Energy use** and **carbon emissions** from training and running models in data centers.
- **Water** used to cool data centers.
- **Hardware**: mining of minerals for chips; **e-waste**.
- Strain on local **power grids**.

#### Misinformation at scale

AI tools have already scaled misinformation in:
- **Elections and politics** (deepfake robocalls, fake candidate videos, bot networks).
- **Fake news websites** generated en masse.
- **Social media bots and fake reviews**.
- **Health misinformation**; **scams and fraud**.

**Platform self-regulation** (content moderation, labeling, watermarking) is criticized because platforms profit from engagement, rules are inconsistent and opaque, and enforcement is weak. Defenders say government regulation of speech is risky. A middle path: transparency requirements and independent audits.

---

### 2. Bias in Machine Learning (slide deck cases)

| Case | What happened | Why |
|---|---|---|
| **Microsoft Tay** (2016) | Twitter chatbot posted racist, sexist and pro-Nazi tweets **within about 24 hours**; Microsoft shut it down | Learned from users; trolls coordinated to teach it (**emergent bias**) |
| **Facebook ad categories** (2017) | Algorithm auto-generated targeting categories like **"Jew haters"** from users' profile entries (ProPublica); earlier, advertisers could exclude users by "ethnic affinity" from housing ads | Categories generated automatically from user data with no human review |
| **Healthcare risk algorithm** (Optum / UnitedHealth, 2019 study in *Science*) | Black patients had to be **much sicker** than white patients to get the same risk score for extra care programs | Used **past healthcare costs** as a proxy for health need; less money had historically been spent on Black patients with the same needs |
| **Fix to the healthcare algorithm** | Predicting **actual health measures** (e.g., number of active chronic conditions) instead of cost removed about **84–85%** of the bias | The **label/proxy** choice was the problem |
| **Google image search** (2016) | **"Three black teenagers"** returned **mugshots**; **"three white teenagers"** (or just "three teenagers") returned smiling stock photos | Search reflects biased labeling and linking across the web |
| **Resume screening** (widely reported as **Amazon's**, 2014–2017) | Downgraded resumes containing "women's" (e.g., "women's chess club") and graduates of women's colleges, even after explicit gender terms were removed | Trained on 10 years of past hires, **mostly men**; learned **proxies** for gender; scrapped |
| **Image generators sexualizing women** | Prompts for women produce revealing clothing or sexualized poses far more than for men (e.g., Lensa avatars, 2022) | Training data scraped from the web **overrepresents sexualized images of women**; captions encode stereotypes |
| **Predictive policing** | More police sent to past high-arrest areas → more arrests recorded there → the model sends even more police | **Feedback loop** (the output becomes the next training data) |

#### Sources of bias in large internet image datasets

- **Who posts online**: overrepresents Western, English-speaking, wealthier, male perspectives.
- **Stereotyped captions / alt-text** written by people.
- **Sexualized and pornographic content** scraped in.
- **Geographic and cultural imbalance** (a "wedding" looks Western).
- **Filtering choices** (removing NSFW content can also remove some groups disproportionately).
- **Labelers' biases.**

#### Mitigation

Audit and rebalance data; choose labels carefully (the healthcare fix); test outcomes by group; remove or examine proxies; human review; diverse teams; monitor after deployment; transparency and appeal. **Technical fixes alone aren't enough**: what counts as fair is a social choice, and the data reflect real-world inequality.

---

### 3. Automation and Employment

#### Blue-collar

Since **1970**, U.S. **manufacturing output** has grown substantially (roughly doubled), while **manufacturing employment has fallen** (from a peak of about 19.5 million in 1979 to roughly 12–13 million). Automation and globalization let fewer workers produce more.

#### White-collar

Software and AI have reduced work in: **tax preparation** (TurboTax), **bookkeeping**, **travel agents**, **legal document review** (e-discovery), **customer service** (chatbots), **translation**, **bank tellers** (ATMs, online banking), and increasingly entry-level **writing** and **programming**.

#### Is AI-driven job loss different?

**Different:** affects **cognitive** and white-collar work, not just manual; spreads **faster** (software deploys instantly); **general-purpose**, so it hits many industries at once; fewer obvious new job categories to move into; productivity gains go mostly to capital owners.

**Not different:** every wave (Luddites, 1960s automation fears) produced predictions of mass unemployment that didn't come true; new jobs emerged; technology often automates **tasks**, not whole jobs.

#### Productivity and wages

**Classical economics:** workers are paid roughly their **marginal productivity**, so **when productivity rises, wages rise**.

**What happened:** from the end of WWII to the early 1970s, productivity and typical wages rose together. **Since about 1973**, productivity has grown far faster than typical worker pay (the **productivity–pay gap**).

**Why productivity gains don't reach workers:**
- Gains go to **owners of capital** (shareholders) and top earners.
- **Declining union** membership and bargaining power.
- **Globalization** and offshoring.
- **Winner-take-all** markets.
- **Automation** replacing middle-skill jobs (**job polarization**: growth at the high and low ends).
- Policy: minimum wage not keeping up, tax changes.

Result: rising **economic inequality**.

---

### 4. The Changing Workplace

#### Telework

| Advantages | Disadvantages |
|---|---|
| No commute (time, money, emissions) | **Isolation**, loneliness |
| **Flexibility**; work–life balance | **Blurred boundaries**; overwork |
| Employers hire from anywhere; lower office costs | Less **mentoring** and informal learning |
| Access for people with disabilities or caregiving duties | **Career visibility** suffers ("out of sight, out of mind") |
| Fewer distractions for some | Home distractions; unequal home setups; **monitoring** |

#### The gig economy

Work done as **independent contractors**, paid **per task**, matched through **apps or platforms** (Uber, DoorDash, Instacart, TaskRabbit).

**What distinguishes it from traditional employment:** no **employment contract**; no **benefits** (health insurance, retirement, paid leave); no guaranteed **minimum wage** or overtime; no **unemployment insurance**; workers supply their own tools (car); managed by **algorithms** (ratings, automated deactivation); flexible hours.

**Ethical issues:**
- **Fairness:** companies shift costs and risks to workers; pay can fall below minimum wage after expenses.
- **Autonomy:** "be your own boss," but algorithms set prices, assign jobs and deactivate workers with little explanation.
- **Economic stability:** unpredictable income; no safety net.
- **Classification fights:** California's AB5 (2019) vs. Proposition 22 (2020), which kept app drivers as contractors.

#### Workplace monitoring

**Forms:** keystroke logging and screen capture; **productivity scores**; email and chat monitoring; GPS tracking of drivers; warehouse **rate tracking** (Amazon "time off task"); webcam monitoring of remote workers; AI analysis of tone or attention.

**Documented effects:** increased **stress and anxiety**; lower **morale and trust**; reduced job satisfaction; workers **gaming metrics** ("productivity theater"); in warehouses, pressure linked to **injury rates**. Some legitimate uses (security, safety, compliance).

**ACM Code evaluation:** can be justified only when **transparent**, **proportionate** to a legitimate purpose and respectful of privacy: **1.6** (respect privacy, minimum data), **1.2** (avoid harm), **3.3** (manage personnel to **enhance the quality of working life**). Secret, invasive monitoring fails these.

#### Globalization

**Benefits claimed by supporters:** **lower prices** for consumers; **larger markets** for exports; **economic growth and poverty reduction** in developing countries; specialization and efficiency; spread of technology.

**Concerns raised by critics:** **job losses** and wage pressure in wealthy countries (the "China shock" in U.S. manufacturing); **exploitation** of low-wage workers (sweatshops, poor safety); **environmental** damage and weak regulation; companies playing countries against each other; loss of local control.

**H-1B visa:** lets U.S. companies hire **foreign workers in specialty occupations** (common in tech) when qualified Americans aren't available. Critics say it's sometimes used to replace U.S. workers with cheaper labor.

**ACM evaluation:** global gains align with **1.1** (well-being of all people as stakeholders), but uneven costs on displaced workers and exploited laborers conflict with fairness (**1.4**) and the priority on the **less advantaged** (1.1).

---

### 5. Wealth and Inequality

#### Winner-take-all markets

Markets where **very small differences in performance lead to very large differences in reward** (Robert Frank and Philip Cook, *The Winner-Take-All Society*, 1995). Digital technology amplifies them: one top app, song or platform can serve the whole world at near-zero extra cost.

**Effects:**
- **Income inequality** (superstar pay).
- **Wasteful competition**: many people pour effort into long-shot careers.
- **Cultural homogenization**: everyone consumes the same few hits.
- **Monopoly power** of dominant platforms; less innovation from smaller competitors.
- Regional inequality (wealth concentrates in a few tech hubs).

#### Universal Basic Income (UBI)

A **regular cash payment to every individual**, **unconditionally**, regardless of work or need.

**Stockton experiment (SEED, 2019–2021):** $500 a month to 125 residents of Stockton, California.
- **Less than 1%** of tracked spending went to **alcohol and tobacco**; most went to food, utilities and goods.
- Full-time employment among recipients **rose** more than in the control group; recipients reported less anxiety and depression.

**Funding proposals:** a **value-added tax (VAT)**; higher taxes on wealth or top incomes; **carbon taxes** returned as dividends; a **"robot" / automation tax**; a **sovereign wealth fund** (like Alaska's Permanent Fund dividend); replacing some existing welfare programs.

#### Universal Basic Services (UBS)

Instead of cash, provide **essential services free** to everyone: health care, education, housing, public transport, food, internet access (proposed by University College London's Institute for Global Prosperity, 2017).

| | UBI | UBS |
|---|---|---|
| Form | Cash | Services |
| Autonomy | High: people choose | Less choice |
| Efficiency | Simple to administer | Bulk provision can be cheaper |
| Risk | Rents and prices may absorb it | Quality depends on government delivery |
| Cost | Very expensive at meaningful levels | Varies; may be cheaper for same outcomes |

**Ethical comparison:** **UBI** respects **autonomy and dignity** (libertarian and Kantian appeal); **UBS** guarantees **needs are actually met** and fits **Rawlsian** justice (priority to the least advantaged). Many argue for a **combination**.

---

### 6. The Digital Divide and Net Neutrality

#### Digital divide

The gap between people who have **access to information technology** (devices, broadband, skills) and those who don't. It exists **within countries** (income, rural/urban, age, race, disability) and **between countries**. See [[Digital Divide]].

#### Two diffusion models

| | **Normalization model** | **Stratification model** |
|---|---|---|
| Prediction | Wealthy adopt first, but as prices fall, everyone catches up; the gap **closes** | Lower groups adopt, but the wealthy keep moving to newer technology; the gap **persists** |
| Example | Televisions, cell phones | Broadband speed, newest devices, AI tools, digital skills |
| Inequality | **Temporary** | **Permanent** |

**Which explains today better?** Basic access (smartphones) looks like **normalization**; quality of access (home broadband, computers, high-speed service, premium AI tools, skills) looks like **stratification**. Many argue stratification fits better now: the gap has shifted from *having access* to *what you can do with it*.

#### Critique: symptom, not cause

Critics (e.g., Mark Warschauer; Kentaro Toyama's "technology amplifies" argument) say lack of access is a **symptom** of deeper problems (**poverty, education, social inequality**), not the root cause. Handing out devices alone doesn't close the gap; technology **amplifies** existing capacities, so it can widen inequality without investment in education and institutions.

#### Net neutrality

Requires internet service providers to **treat all internet traffic equally**: no **blocking**, no **throttling** (slowing), and no **paid prioritization** ("fast lanes") based on content, source or payment.

**U.S. history:**
- **2015:** the **Obama administration's** FCC adopted net neutrality rules (Open Internet Order, classifying broadband under Title II).
- **2017:** the **Trump administration's** FCC (Chair Ajit Pai) **repealed** them (effective 2018).
- 2024: the FCC restored them; a federal appeals court struck them down in January 2025. Some states (e.g., California) have their own laws.

**For mandated neutrality:** prevents ISPs (often local monopolies) from picking winners; protects free expression and small competitors; equal access (**utilitarian**, **justice**).
**Against:** lets ISPs manage networks and price differently to fund investment; light regulation encourages innovation; competition should handle it (**libertarian**, market-based arguments).

---

### 7. Existential Risk and Superintelligence

**Ethical questions raised by autonomous or superintelligent systems:** Who is responsible when an autonomous system causes harm? Can we keep control of systems smarter than us? Should machines make life-and-death decisions (autonomous weapons)? Could a misaligned AI threaten humanity? Do such systems deserve moral consideration?

**Low-probability, high-impact risk:** even a small probability of catastrophe has a large **expected cost** (probability × magnitude). Arguments:
- **Precautionary principle**: don't proceed until risks are understood and controllable.
- **Utilitarian expected value**: when the downside is extinction, even small probabilities dominate.
- **Counterarguments**: risks are speculative and distract from present harms (bias, labor, misinformation); stopping development is impractical, and bad actors would continue.
- **Reasonable position**: invest heavily in **safety and alignment research**, testing, oversight and international coordination; accept only risks that are **understood, monitored and reversible**.

---

### 8. ACM Code Sections Referenced

| Section | Content |
|---|---|
| **1.1** Contribute to society and human well-being | All people are stakeholders; when interests conflict, the **needs of the less advantaged** get increased attention and priority |
| **1.2** Avoid harm | When harm is unintended, those responsible must **undo or mitigate it as much as possible** |
| **1.4** Be fair and take action not to discriminate | **Prejudicial discrimination** (age, color, disability, ethnicity, gender, religion, etc.) is a clear violation |
| **2.1** Strive to achieve high quality | High quality in **both the processes and the products** of professional work |
| **2.5** Give comprehensive and thorough evaluations of systems and risks | **Extraordinary care with machine-learning systems**; if future risks can't be reliably predicted, reassess frequently or **don't deploy** |
| **3.1** Ensure the public good is the central concern | Leaders must ensure the **public good** is central in all professional computing work |
| **3.3** Manage personnel and resources to enhance the quality of working life | Leaders must consider **workers' well-being**: dignity, growth, safe working conditions |
| **3.5** Create opportunities for members to grow as professionals | Leaders should support **ongoing education and professional development** |

**Applied to AI (examples):**
- **1.4 → hiring algorithms** (the resume-screening case).
- **2.5 → healthcare risk algorithms** (the cost-as-proxy case) and **predictive policing**.
- **1.2 → deepfake tools** (mitigate misuse) and **LLM hallucinations** in professional use.
- **1.6 → LLMs leaking user data**.
- **3.3 → AI workplace monitoring**.

---

### Key Terms Glossary

| Term | Definition |
|---|---|
| **Generative AI** | AI that creates new text, images, audio or video |
| **Deepfakes** | Realistic AI-fabricated media of real people |
| **LLM hallucinations** | Confident but false model output |
| **Copyright and AI training** | Disputes over training on copyrighted work without consent and outputs that copy or compete |
| **Cognitive offloading** | Relying on a tool for thinking or remembering |
| **Algorithmic bias** | Systematic unfairness in algorithmic outcomes |
| **Feedback loops** | Model outputs shape future training data, reinforcing bias |
| **Predictive policing** | Forecasting crime to allocate police |
| **Automation and employment** | Technology replacing tasks and jobs |
| **Gig economy** | Per-task contractor work through platforms |
| **Workplace monitoring** | Tracking employee activity and productivity |
| **Globalization** | Integration of markets, labor and production across countries |
| **Digital divide** | Gap in access to and use of IT |
| **Normalization model** | Tech gap closes as prices fall |
| **Stratification model** | Tech gap persists as the wealthy keep upgrading |
| **Net neutrality** | ISPs must treat all traffic equally |
| **Universal basic income** | Unconditional cash to everyone |
| **Universal basic services** | Free essential services for everyone |
| **Winner-take-all markets** | Tiny performance differences → huge reward differences |
| **Disinformation** | Deliberately false information spread to mislead |
| **Data privacy** | Control over personal data |
| **Existential AI risk** | Risk that advanced AI could cause human extinction or permanent catastrophe |

---

### One-Page Summary

| Topic | Remember |
|---|---|
| Text-to-image | Diffusion: learn to denoise image–caption pairs; generate from noise guided by prompt |
| Copyright | Trained without consent/pay; outputs imitate or copy |
| Deepfakes | Nonconsensual imagery, fraud, political disinfo, liar's dividend |
| Hallucinations | Next-token prediction = plausible, not true |
| Leaks | Training on user data, memorization, prompt injection, bugs |
| MIT EEG | Brain-only strongest connectivity; LLM group lowest ownership |
| Alignment | AI pursuing intended goals and values |
| Environment | Energy/carbon, water, minerals, e-waste |
| Bias cases | Tay (24 hrs), Facebook "Jew haters," healthcare cost proxy (fix removed ~84–85%), "three black teenagers," resume "women's," sexualized images, policing feedback loop |
| Manufacturing | Output up, jobs down since 1970s |
| Classical claim | Productivity ↑ → wages ↑; broke after ~1973 |
| Gig | Contractors, no benefits, algorithmic management |
| Monitoring | Stress, low morale, gaming; ACM 1.6, 3.3 |
| Globalization | Cheaper goods, growth abroad vs. job loss, exploitation; H-1B |
| Winner-take-all | Small edge → huge reward; inequality, homogenization |
| UBI / UBS | Cash / services; Stockton: <1% on alcohol/tobacco |
| Diffusion | Normalization (closes) vs. stratification (permanent) |
| Net neutrality | Equal treatment; adopted 2015 (Obama), repealed 2017 (Trump) |
| ACM | 1.1 less advantaged · 1.2 mitigate harm · 1.4 no discrimination · 2.1 quality · 2.5 ML care · 3.1 public good · 3.3 quality of working life · 3.5 growth |

---

# Part 2: Practice Questions

Every answer is hidden in a collapsed callout. Click the arrow to reveal it. Questions come from the instructor's review sheet for each chapter, in the sheet's order.

---

## Chapter 1 Questions: Catalysts for Change
*Answers written for this review from your Ch1 notes and the textbook.*

### Review Questions

**Q1.** What factors define the beginning of the "Information Age"?
> [!check]- Answer
> Two catalysts: **low-cost computers** and **high-speed communication networks**. Together they gave ordinary people unprecedented access to information (smartphones, streaming, the web). It's the product of centuries of incremental progress in computing, networking, and information storage.

**Q2.** How did the COVID-19 pandemic highlight both the importance of IT and the digital divide?
> [!check]- Answer
> - **Power/importance:** lockdowns made work, school, shopping, medicine and socializing depend on IT; it kept society running.
> - **Digital divide:** students and workers without up-to-date computers or **broadband** couldn't participate and fell behind, exposing unequal access along income, rural/urban and racial lines.

**Q3.** In what ways do new technologies both solve problems and create new ones? Give examples.
> [!check]- Answer
> Every technology solves some problems and creates others: the **automobile** gave mobility and created traffic jams and pollution; the **web** made information retrieval easy and exposed children to inappropriate content; **cheap global communication** brought worldwide news and entertainment and enabled outsourcing of jobs; smartphones connect us and create distraction and dependency. This is the **social-technological cycle** in action.

**Q4.** How did mechanical calculators contribute to the "deskilling" and "feminization" of bookkeeping? Has this happened in other areas?
> [!check]- Answer
> Calculators moved the arithmetic skill into the machine, so less-trained workers could do bookkeeping (**deskilling**). Firms hired **women** at lower wages to run the machines, and bookkeeping's pay and status fell (**feminization**). Similar patterns: typists, telephone operators, cashiers with barcode scanners, bank tellers with ATMs, and possibly today's AI tools in coding, writing and art.

**Q5.** Contrast the performance characteristics of vacuum tubes with mechanical relays, and of transistors with vacuum tubes. What is the general trend?
> [!check]- Answer
> - **Tubes vs. relays:** tubes have no moving parts and are roughly **1,000× faster**, but run hot, use lots of power and burn out often.
> - **Transistors vs. tubes:** **smaller, faster, cooler, far more reliable, cheaper, less power**.
> - **Trend:** each generation is smaller, faster, cheaper and more reliable (continuing to integrated circuits and microprocessors).

**Q6.** Why was the IBM System/360 a significant milestone in computing history?
> [!check]- Answer
> Introduced in **1964** as a **family of compatible computers** across a range of sizes and prices. Before it, upgrading to a bigger computer meant rewriting your programs. With System/360, customers could **upgrade without rewriting software**, which protected their investment and established the idea of a compatible architecture. It cemented IBM's dominance of the mainframe market.

**Q7.** What role did the U.S. Census Bureau play in advancing computing technology?
> [!check]- Answer
> The 1880 census took about 8 years by hand. For **1890** the Bureau adopted **Herman Hollerith's punched-card tabulator**, finishing far faster and launching data processing (Hollerith's firm became part of **IBM**). The Bureau was also the **first customer of UNIVAC** (1951). Government demand repeatedly funded new computing technology.

**Q8.** How did ARPANET differ from traditional circuit-switched networks such as the phone network?
> [!check]- Answer
> The phone network uses **circuit switching**: a dedicated connection is reserved for the whole call, through central switches, so destroying a switch cuts service. **ARPANET** used **packet switching**: messages are broken into packets that travel independently by whatever route is available and are reassembled at the destination. It was **decentralized**, used lines more efficiently, and could **survive the loss of nodes**.

**Q9.** Briefly summarize IBM's business practices during World War II.
> [!check]- Answer
> IBM's German subsidiary **Dehomag** leased, customized and serviced Hollerith punched-card machines that the Nazi government used for its **1933 and 1939 censuses**, helping identify Jews and other targeted groups, and for camp and railway logistics. IBM continued to profit through its subsidiaries. It's the standard example against the **neutrality thesis**: IBM knowingly supported a system built for a specific purpose.

**Q10.** What were the social impacts of the telegraph, telephone, and television?
> [!check]- Answer
> - **Telegraph:** near-instant long-distance communication; transformed news, railroads, markets; ended the Pony Express.
> - **Telephone:** brought communication into the home, blurred public/private life, eroded social hierarchies, reduced privacy, created the first "online" communities.
> - **Television:** shared mass culture and national audiences; changed politics and advertising; the race to be first led to errors (2000 election calls).

**Q11.** How did the printing press influence the Reformation and later revolutions?
> [!check]- Answer
> Gutenberg's press (c. 1450) made copying cheap and fast. **Luther's** writings spread across Europe in weeks; Protestants out-published Catholics about 10 to 1, so the Church couldn't contain dissent. Printing spread literacy and political ideas, feeding later revolutions through pamphlets (e.g., Paine's *Common Sense* in the American Revolution).

**Q12.** What role did newspapers play in early American history?
> [!check]- Answer
> They spread news and political arguments among the colonies, helped **unify** them against Britain, and fueled the Revolution. Attempts at **licensing and censorship** (and the **Zenger** trial, 1735, establishing truth as a defense against libel) shaped the idea of a free press, leading to the **First Amendment**.

**Q13.** What was the significance of Vannevar Bush's Memex?
> [!check]- Answer
> Described in "**As We May Think**" (1945): a hypothetical desk that stored a person's documents on microfilm and let them create **associative trails** (links) between them. It was the conceptual ancestor of **hypertext** and the **World Wide Web**.

**Q14.** What was Douglas Engelbart's "Mother of All Demos"? Why was he criticized for it?
> [!check]- Answer
> A **1968** demonstration of his NLS system showing the **mouse**, **hypertext**, windows, **real-time collaborative editing** and **video conferencing**. Critics thought his "augmenting human intellect" vision was **impractical**: the system was complex and hard to learn, depended on expensive time-shared computers few could afford, and some saw the ARPA money spent on it as wasteful. His ideas were later adopted at Xerox PARC and in the Macintosh.

**Q15.** Why did Japan come to dominate the home electronics market in the 1950s and 1960s?
> [!check]- Answer
> U.S. companies concentrated on lucrative **military** electronics. Japanese firms like Sony **licensed the transistor** and applied it to **consumer products** (transistor radios, TVs), helped by **lower labor costs**, government industrial policy, and a focus on quality and miniaturization.

**Q16.** How did the rise of personal computers connect to groups like the Homebrew Computer Club or the MIT Model Railroad Club?
> [!check]- Answer
> The **MIT Tech Model Railroad Club** created the original "hacker" culture of clever, playful exploration of systems (PDP-1, *Spacewar!*). The **Homebrew Computer Club** (1975) brought hobbyists together around the **Altair 8800**, shared designs and software freely, and launched companies like **Apple** (Wozniak showed the Apple I there). Both spread the idea of **computing power for individuals**. Homebrew's free sharing also clashed with Gates's view of software as a product (pirated Altair BASIC).

**Q17.** What technological advances were necessary before home computing became affordable?
> [!check]- Answer
> The **transistor**, the **integrated circuit**, and especially the **microprocessor** (a CPU on one chip, Intel 1971); **cheap semiconductor memory**; mass production; cheap storage (cassette, floppy); **high-level languages** like BASIC for non-experts; and a **killer app** (VisiCalc) to justify buying one.

**Q18.** What social and ethical issues are raised by cloud storage, digital piracy, and identity theft?
> [!check]- Answer
> - **Cloud storage:** convenience vs. security breaches; who controls and can access your data (companies, governments); service shutdowns; centralizes power instead of empowering individuals.
> - **Piracy:** perfect, free copies; creators' compensation vs. public access; enforcement vs. privacy.
> - **Identity theft:** convenience of credit cards and online accounts creates new fraud; who is responsible for securing personal data?

**Q19.** Explain each of: technological determinism, instrumentalism, pragmatism, and cultural approaches to technology, including the similarities and differences between them.
> [!check]- Answer
> - **Instrumentalism:** tools are **neutral** instruments to achieve human ends (the **neutrality thesis**: "guns don't kill people").
> - **Pragmatism:** technology solves problems, but its value **depends on context**; it isn't neutral.
> - **Technological determinism:** technology is the **main driver** of social change and develops by its own logic; "you can't stop progress."
> - **Cultural approach:** technology **expresses cultural values** and makes some goals easier, others harder.
> - **Similarities:** pragmatism and cultural views both reject neutrality; instrumentalism and pragmatism both see technology as problem-solving. **Differences:** determinism denies human control; instrumentalism puts all moral weight on users; the cultural view says values are built into the technology.

**Q20.** What is meant by "decolonial technical design," and how does it challenge traditional assumptions about technology development?
> [!check]- Answer
> It holds that **coloniality** (assumptions about whose knowledge and needs matter) is built into technologies and internalized by both designers and users. It challenges the assumption that technology developed in wealthy Western countries is **universal and neutral** and can simply be exported. Instead it calls for **collaborative design with affected communities**, respecting local knowledge and needs.

**Q21.** How can the "social-technological cycle" help explain the interplay between technology and society?
> [!check]- Answer
> Social conditions create demand for new technologies, and adopting those technologies changes social conditions, which creates new demands. Example: Gilded Age corporations needed reliable numbers → calculators → bookkeeping deskilled and feminized. It shows influence runs **both ways**, so neither pure determinism nor pure instrumentalism is right.

### Key Terms Drill

**Q22.** Define and explain the significance of: abacus, step reckoner, Babbage difference engine, Hollerith tabulator, punched cards.
> [!check]- Answer
> - **Abacus:** ancient bead-frame calculating aid.
> - **Step reckoner:** Leibniz's 17th-century mechanical calculator (could multiply; unreliable).
> - **Babbage difference engine:** 19th-century design to compute and print mathematical tables; never finished, but a version built in modern times with period tools worked.
> - **Hollerith tabulator / punched cards:** 1890 census; data stored as holes in cards (idea from the Jacquard loom); start of data processing and IBM.

**Q23.** Define: ENIAC, UNIVAC, von Neumann architecture, plugboard programming.
> [!check]- Answer
> - **ENIAC** (1946): early general-purpose electronic computer, about 18,000 vacuum tubes; first six programmers were women.
> - **UNIVAC** (1951): first commercial computer in the U.S., sold to the Census Bureau; predicted the 1952 election.
> - **Von Neumann architecture:** program stored in memory with data.
> - **Plugboard programming:** programming by physically rewiring cables (ENIAC).

**Q24.** Define: FORTRAN, COBOL, BASIC, transistor, integrated circuit, microprocessor.
> [!check]- Answer
> **FORTRAN** (1957, science/engineering), **COBOL** (1959, business, DoD standard), **BASIC** (1964, Dartmouth, beginners on time-sharing). **Transistor** (1948, Bell Labs): solid-state switch replacing tubes. **Integrated circuit** (1958): many transistors on one chip. **Microprocessor** (1971, Intel): an entire CPU on one chip.

**Q25.** Define: Altair 8800, Apple, VisiCalc, killer app.
> [!check]- Answer
> **Altair 8800** (1975): first popular hobbyist microcomputer kit. **Apple** (Jobs and Wozniak): Apple II (1977) made PCs consumer products. **VisiCalc** (1979): first spreadsheet. **Killer app:** software so useful it makes people buy the hardware to run it (VisiCalc for the Apple II).

**Q26.** Define: packet switching, TCP/IP, email, broadband, Wi-Fi, cloud computing.
> [!check]- Answer
> **Packet switching:** data split into packets routed independently. **TCP/IP** (Cerf and Kahn): TCP handles reliable delivery, IP handles addressing; lets different networks interconnect. **Email:** Ray Tomlinson (1971, BBN). **Broadband:** high-speed always-on access. **Wi-Fi:** wireless local networking. **Cloud computing:** computing services delivered over the internet (SaaS, IaaS), enabled by fast networks, cheap CPUs and virtualization.

**Q27.** Define: codex, Gutenberg printing press, hypertext, GUI, World Wide Web, PageRank.
> [!check]- Answer
> **Codex:** bound pages instead of scrolls, allowing random access. **Gutenberg press:** movable type, c. 1450, mass communication. **Hypertext:** documents linked to other documents (Bush, Nelson, Engelbart). **GUI:** windows, icons, mouse (Xerox PARC → Macintosh 1984 → Windows). **World Wide Web:** Berners-Lee, CERN, 1990; networked hypertext. **PageRank:** Google ranks pages by the number and quality of inbound links.

**Q28.** Define: embedded devices, outsourcing, social media, neutrality thesis.
> [!check]- Answer
> **Embedded devices:** computers built into other products (cars, appliances, medical devices); raises liability when they fail. **Outsourcing:** moving jobs to other companies or countries, enabled by global networks. **Social media:** user-generated content platforms; democratizing tool or tool of control. **Neutrality thesis:** technology is neither good nor bad; only its use is (held by instrumentalists).
>

---

## Chapter 2 Questions: Ethical Systems
*Answers written for this review from your Ch2 notes and the textbook.*

### General Foundations

**Q1.** What is the difference between morality and ethics?
> [!check]- Answer
> **Morality** is a society's actual rules of conduct (laws and informal norms). **Ethics** is the **rational, systematic study** of moral systems: examining *why* something is right or wrong using facts and logical argument that could persuade a skeptic.

**Q2.** Why do people choose to live in communities despite the costs?
> [!check]- Answer
> Benefits outweigh costs. Benefits: **security** against outside danger, easier **exchange** of goods and services, higher living standards through **specialization**, fulfilling **relationships**. Costs: some actions are prohibited, some required, and nonconformance is punished.

**Q3.** What are some core values most people share, and how do they shape ethical reasoning?
> [!check]- Answer
> **Life, happiness, and agency** (the ability to accomplish one's goals). Taking the **ethical point of view** means considering other people's core values as well as your own, rather than only your own (the selfish point of view). Shared core values also undercut cultural relativism.

**Q4.** Why is it important to distinguish between matters of taste, prudence, or fashion and genuine ethical concerns?
> [!check]- Answer
> Ethics concerns **voluntary** choices that **benefit or harm others**. Taste ("I hate chocolate"), prudence ("skipping maintenance costs more") and fashion don't. Keeping them separate prevents treating mere preferences as moral claims, and prevents dismissing genuine moral questions as "just opinion."

**Q5.** What are rationalizations, and why are they dangerous for ethical reasoning? Can you give an example?
> [!check]- Answer
> An excuse that justifies an immoral act in order to **protect our self-image**. Dangerous because it **short-circuits** ethical thinking: we decide first and invent reasons after. Examples: "everyone does it," "my boss ordered it," "they'll just replace me," "nobody really gets hurt," "they deserve it." E.g., pirating software because "the company is rich and won't miss it."

### Unworkable Theories

**Q6.** What is subjective relativism? Why does it fail as a basis for moral reasoning?
> [!check]- Answer
> **Claim:** no universal morality; each person decides right and wrong for themselves. **Fails because:** it blurs "doing what's right" with "doing what I want"; makes everyone's choices equally good (the Dalai Lama and Hitler); isn't actually tolerance (tolerance is a universal norm it denies); lets decisions rest on anything (reading tea leaves); and can't persuade or resolve disagreements.

**Q7.** How is cultural relativism different from subjective relativism, and what are the main objections to it?
> [!check]- Answer
> Cultural relativism puts moral authority in the **society's** guidelines instead of the **individual's**. (*Descriptive*: moral opinions vary; *normative*: moral truths vary.) **Objections:** that views differ doesn't mean they *ought* to; it's hard to determine a society's guidelines; it can't explain **moral progress** (reformers would always be wrong); no way to resolve conflicts between cultures; not every cultural rule is acceptable; societies actually share **core values** (Haidt's moral foundations); it rests on tradition, not reason.

**Q8.** What is the divine command theory? How does the Euthyphro dilemma challenge it?
> [!check]- Answer
> **Claim:** good actions align with God's will, bad actions oppose it. **Euthyphro dilemma:** is something good *because* God commands it (then morality is arbitrary: God could command cruelty), or does God command it *because* it's good (then goodness exists independently of God, and we can reason about it directly)? Either way, the theory doesn't ground morality. Other objections: holy books disagree; a multicultural society won't adopt one religion's rules; scripture is silent on modern issues; based on obedience, not reason.

**Q9.** What does ethical egoism claim, and why is it problematic?
> [!check]- Answer
> **Claim:** each person should act in their own **long-term self-interest** (Ayn Rand). **Problems:** what's easy isn't what's best; we do know much about what's good for others; charity rarely creates dependency; it can justify **blatantly immoral acts** as long as they benefit the actor; and helping others actually makes people happier.

### Workable Theories

**Q10.** What is Kant's categorical imperative? What are the two formulations? Give an example of how universalization works.
> [!check]- Answer
> A moral rule that applies **unconditionally**, regardless of one's desires.
> - **1st formulation:** act only from rules (maxims) that you could will to be **universal laws**.
> - **2nd formulation:** treat yourself and others always as **ends in themselves**, never **merely as means**.
> - **Example:** "I may make a false promise to get a loan." Universalized, everyone makes false promises when convenient, so no one would believe promises and the practice of promising would collapse. The maxim **contradicts itself**, so it's wrong.

**Q11.** Why does Kant not allow examination of consequences?
> [!check]- Answer
> Consequences are **outside our control** (and uncertain), but our **will** and reasons are within it. The only thing good without qualification is a **good will**, acting from duty. Moral law must be universal and certain, and consequences can't provide that. Judging by outcomes would make morality a matter of luck.

**Q12.** How does Kant distinguish between perfect duties and imperfect duties?
> [!check]- Answer
> **Perfect duties** must always be fulfilled, with no exceptions (don't lie, don't break promises); violating their maxim produces a logical **contradiction** when universalized. **Imperfect duties** must be fulfilled in general, with latitude about when and how (help others, develop your talents); a world without them is conceivable but no rational person could will it.

**Q13.** What is the principle of utility in act utilitarianism? How is it different from Kantian ethics?
> [!check]- Answer
> **Principle of utility (Bentham, Mill):** an action is right to the extent it **increases the total happiness** of all affected parties (and wrong to the extent it decreases it). Differences from Kant: it's **consequentialist** (only outcomes count, motives don't), while Kant judges only the **will and rule**, never consequences; utilitarianism allows exceptions whenever outcomes are better; Kant allows none for perfect duties.

**Q14.** Why can act utilitarianism be difficult to apply in practice?
> [!check]- Answer
> Where do you **draw the line** on who counts and how far into the future? It's **too much work** to calculate every act; costs and benefits are **apples to oranges** (how do you weigh a life vs. money?); it **ignores our sense of duty** (break a promise if it yields 101 vs. 100 units); and it's subject to **moral luck** (outcomes outside your control decide whether you did right).

**Q15.** How does rule utilitarianism solve some problems with act utilitarianism?
> [!check]- Answer
> It evaluates **rules**, not individual acts: follow the rules that would produce the most happiness if everyone followed them. **Simpler** (no per-act calculation), **exceptions don't overturn rules** (no breaking promises for slight gains), solves **moral luck** (drunk driving is wrong even if you got home), and it's widely accepted. It still ignores how happiness is **distributed** and has problems weighing incommensurable goods.

**Q16.** Kant and rule utilitarianism both apply universal rules. How do they differ?
> [!check]- Answer
> Kant asks whether a universal rule would be **self-contradictory** (or use people as means), judged by **reason and duty** alone. The rule utilitarian asks whether a universal rule would make people **better off**, judged by **consequences**. Kant's perfect duties are absolute; the rule utilitarian adopts rules because they generally maximize happiness. They often agree (don't lie) for different reasons.

**Q17.** What is moral luck? How much of a problem is it for Kant? For act utilitarianism? Rule utilitarianism? Social contract?
> [!check]- Answer
> **Moral luck:** factors beyond a person's control affect our moral judgment of them (two equally drunk drivers, one kills a child, one gets home).
> - **Kant:** no problem; only the will counts, so both acted equally wrongly.
> - **Act utilitarianism:** a **major problem**; the lucky driver did nothing wrong by its standard.
> - **Rule utilitarianism:** solved; both broke a happiness-maximizing rule.
> - **Social contract:** mostly solved; both broke a rule rational people agreed to (though legal punishment often follows outcomes).

**Q18.** According to social contract theory, why do people need rules? Where do those rules originate? What role does government play?
> [!check]- Answer
> Without rules we'd be in the **state of nature**, where no one can trust anyone and life is miserable. Rules originate in an (implicit) **agreement among rational people** to accept rules for mutual benefit, provided others do too. **Government enforces** the rules with sanctions so people can trust others will comply (Hobbes); its legitimacy rests on the consent of the governed (Rousseau).

**Q19.** What is Hobbes' state of nature?
> [!check]- Answer
> Life without government or enforced rules: a "**war of all against all**," with no industry, agriculture, trade or arts because no one can trust anyone, and life is "**solitary, poore, nasty, brutish, and short**." Rational people escape it by agreeing to rules and a government to enforce them.

**Q20.** How did Martin Luther King distinguish between just and unjust laws?
> [!check]- Answer
> In *Letter from Birmingham Jail* (1963): a **just law** squares with the moral law and **uplifts human personality**; it applies equally to the majority that made it. An **unjust law** degrades human personality, is imposed by a majority on a minority that it doesn't bind itself, or was made without the minority's participation (they couldn't vote). One may break unjust laws **openly, lovingly, and accepting the penalty** (civil disobedience).

**Q21.** How does Rawls's difference principle define justice?
> [!check]- Answer
> Social and economic **inequalities are just only if** (a) they're attached to positions **open to all** under fair equality of opportunity, and (b) they **benefit the least advantaged** members of society. Chosen from behind a **veil of ignorance** (not knowing your own place). It comes after the first principle: equal basic liberties for everyone.

**Q22.** How do negative rights differ from positive rights? Provide an example of each.
> [!check]- Answer
> **Negative right:** a right to be **left alone**; others must not interfere (freedom of speech, freedom of religion, privacy). **Positive right:** a right to **receive something**, requiring others to act (free public education, a public defender, health care). Negative rights tend to be more absolute; positive rights more limited.

**Q23.** What is virtue ethics, and how does it differ from rule-based ethical systems?
> [!check]- Answer
> Virtue ethics (Aristotle) asks **what a virtuous person would do**, and focuses on **character** (habits like honesty and courage) and **flourishing**, rather than on rules or consequences. Rule-based systems (Kant, rule utilitarianism, social contract) judge **acts** by whether they follow the right rule. Virtue ethics considers the agent, the act and the results, allows emotion and partiality, and sees morality as lifelong growth.

**Q24.** How does Aristotle's "golden mean" explain virtues like courage or prudence?
> [!check]- Answer
> Each virtue is a **mean between two vices**, one of **deficiency** and one of **excess**. **Courage** lies between **cowardice** and **rashness**. **Prudence** (practical wisdom) is the ability to find the right mean in each situation, so it governs all the other virtues. The mean isn't a mathematical midpoint; it's what's right for the situation.

**Q25.** Why might virtue ethics be more useful in personal decision-making than in public policy?
> [!check]- Answer
> It allows **partiality** (to family and friends), **emotion**, and context, which fit personal life. Public policy needs **clear, impartial, enforceable rules** that people with different ideas of flourishing can agree on; virtue ethics gives no rule to legislate, people disagree about which virtues apply, and it can undermine accountability.

**Q26.** Compare and contrast Kantianism, utilitarianism, social contract theory, and virtue ethics. Which seems most practical for evaluating ethical problems in technology?
> [!check]- Answer
> | | Motivation | Right act |
> |---|---|---|
> | Kantianism | Duty | Universalizable rule; people as ends |
> | Act utilitarianism | Doing good | Net increase in happiness from the act |
> | Rule utilitarianism | Doing good | Rule that maximizes happiness if universal |
> | Social contract | Rights | Rule rational people accept if others do |
> | Virtue ethics | Character | What a virtuous person would do |
> All are objective and grounded in reason. **Practical choice (your argument):** social contract and rule utilitarianism give public, defensible rules for **policy** (privacy laws, platform rules); Kant is strong on **consent and deception**; virtue ethics shapes **professional character**. A good answer picks one and defends it, while noting others' strengths.

**Q27.** Pick a problem with moral dimensions (e.g., parents monitoring a nanny, or whether Batman should kill the Joker). Argue for or against using each model.
> [!check]- Answer
> **Example: parents secretly install a camera to watch the nanny.**
> - **Kant:** secret surveillance treats the nanny merely as a means and deceives her; a universal rule "secretly record employees whenever you worry" undermines trust. **Wrong** (disclosed monitoring would be acceptable).
> - **Act utilitarian:** benefits (child safety, peace of mind) vs. harms (nanny's privacy, damage to trust if discovered). Likely **permissible** if the risk is real.
> - **Rule utilitarian:** a rule permitting secret recording of employees makes everyone suspicious and worse off; a rule of disclosed monitoring works better. **Wrong as secret**.
> - **Social contract:** the nanny has a reasonable right to privacy and to know conditions of employment; rational people would accept monitoring only if disclosed. **Wrong as secret**.
> - **Virtue ethics:** a caring parent protects their child, but an honest, trusting employer communicates openly. Leans toward **disclosed** monitoring.
> (**Batman/Joker**: Kant says killing is wrong and Batman isn't entitled to punish; act utilitarian says kill him, saving many future lives; rule utilitarian says vigilante killing as a rule is harmful; social contract says punishment belongs to legitimate government; virtue ethics weighs justice and mercy and asks what killing would make Batman.)

**Q28.** What is the core idea of each of the 5 workable models?
> [!check]- Answer
> - **Kantianism:** act only on rules you could will to be universal, and treat people as ends, never merely means.
> - **Act utilitarianism:** do the act that maximizes total happiness.
> - **Rule utilitarianism:** follow rules that maximize total happiness if everyone follows them.
> - **Social contract:** follow rules rational people agree to for mutual benefit, if others do too; rights and duties.
> - **Virtue ethics:** do what a virtuous person would do; develop good character through habit.

### Key Terms Drill

**Q29.** Define: habituation, flourishing (eudaimonia), absolute vs. limited rights, descriptive vs. normative relativism.
> [!check]- Answer
> - **Habituation:** acquiring virtues by repeated practice.
> - **Eudaimonia:** human flourishing, living well; the goal of virtue.
> - **Absolute right:** guaranteed without exception. **Limited right:** may be restricted when it conflicts with other rights or interests.
> - **Descriptive relativism:** moral beliefs differ among cultures (a fact). **Normative relativism:** what is actually right differs among cultures (a moral claim).

**Q30.** Who are Hobbes, Rousseau, Rawls, Bentham, Mill, Kant, Aristotle, Haidt?
> [!check]- Answer
> **Hobbes:** state of nature; social contract. **Rousseau:** legitimacy by agreement. **Rawls:** justice as fairness, difference principle. **Bentham:** act utilitarianism, utility calculus. **Mill:** utilitarianism (and *On Liberty*, harm principle). **Kant:** categorical imperative. **Aristotle:** virtue ethics, golden mean. **Haidt:** moral foundations theory (care, liberty, fairness, authority, loyalty, sanctity); WEIRD societies.
>

---

## Chapter 3 Questions: Networked Communications
*Answers written for this review from the textbook (no Ch3 notes existed).*

### Review Questions

**Q1.** Define spam. How did the "spam tsunami" affect email communication in the early 2000s?
> [!check]- Answer
> **Spam** is unsolicited bulk email. It rose from about **8% of email in 2001 to about 90% by 2009** because sending is nearly free (profitable even if 1 in 100,000 recipients buys). Effects: clogged inboxes, wasted time and bandwidth, ISP filtering costs, legitimate mail lost to false positives, phishing and malware delivery, and less trust in email. Responses: CAN-SPAM Act (2003), blacklists and machine-learning filters.

**Q2.** What methods do spammers use to collect email addresses?
> [!check]- Answer
> **Harvesting** addresses from web pages, forums and social media with bots; **dictionary attacks** (guessing common names at a domain); **buying lists**; contests and sign-up forms; "unsubscribe" links that confirm live addresses; and malware that steals address books.

**Q3.** Explain the concept of a botnet and how it relates to spam distribution.
> [!check]- Answer
> A **botnet** is a network of computers infected with malware and controlled remotely by a **bot herder**. Spammers send mail through the bots, so spam comes from millions of innocent machines: it's cheap, massive in volume, hard to block by IP, and hides the real sender. (Rustock and Grum sent billions of messages a day.)

**Q4.** Summarize the case study of Anh the Acme Accountant. What conclusions did each of the models reach, and why?
> [!check]- Answer
> Anh sends one email to the whole company advertising her daughter's Girl Scout cookies; Acme allows personal email. (Check slides for class's exact verdicts.)
> - **Kantian:** **wrong**. Universalized, everyone advertising company-wide would make email useless; coworkers used as means without consent.
> - **Act utilitarian:** **permissible**. Benefits to buyers, the troop and Anh outweigh seconds spent deleting.
> - **Rule utilitarian:** **wrong**. If everyone did it, the flood would waste time and bury important mail.
> - **Social contract:** **permissible**. Policy allows it; no one's rights violated; recipients can delete.
> - **Virtue ethics:** mixed; helpful and loving, but a considerate person would use a voluntary channel.
> Lesson: an **opt-in** channel (bulletin board) gets the benefits without imposing.

**Q5.** What are the main features of cryptocurrencies such as Bitcoin?
> [!check]- Answer
> Digital, **decentralized** (no central bank), recorded on a public **blockchain** ledger, **pseudonymous**, transactions **irreversible**, **limited supply** (21 million bitcoin), secured by cryptography and a **consensus protocol**; volatile; used for speculation, payments, and also ransomware and illicit markets.

**Q6.** Compare proof of work and proof of stake as consensus protocols in blockchain technology.
> [!check]- Answer
> **Proof of work:** miners compete to solve costly hash puzzles; winner adds the block and gets coins; security comes from the cost of computation; **huge energy use** (Bitcoin). **Proof of stake:** validators chosen in proportion to coins they **stake**; cheaters lose their stake; **~99.9% less energy** (Ethereum since 2022); criticized for favoring the already-rich.

**Q7.** What environmental concerns are associated with cryptocurrency mining?
> [!check]- Answer
> Electricity use comparable to a **mid-sized country**, much of it from **fossil fuels** (carbon emissions); **e-waste** from short-lived mining hardware; strain on local power grids; noise and water use; revival of old coal and gas plants.

**Q8.** What role did social media play in the Arab Spring uprisings?
> [!check]- Answer
> Spread information beyond state-controlled media (videos of Bouazizi's self-immolation in Tunisia), **organized protests** (Egypt's "We Are All Khaled Said" Facebook page and the Jan. 25, 2011 Tahrir Square protests), and showed the world events as they happened. Egypt **shut down the internet** in response. Debate: a tool versus a cause; governments later used the same platforms for surveillance and propaganda.

**Q9.** Summarize how social media was used during the George Floyd protests in 2020.
> [!check]- Answer
> Darnella Frazier's video of Floyd's murder went viral; **#BlackLivesMatter** organized protests in hundreds of cities, raised bail funds, livestreamed and documented police actions, and spread information. It also spread misinformation, and performative posts (#BlackoutTuesday) drowned out useful information.

**Q10.** What role did online platforms play in the events of January 6, 2021, at the U.S. Capitol?
> [!check]- Answer
> False "**Stop the Steal**" election claims spread on Facebook, Twitter and YouTube; the event was openly **planned** on platforms like Parler and TheDonald.win; participants livestreamed from inside (later helping prosecutions). Afterward, Twitter and Facebook **banned Trump**, and Apple, Google and AWS cut off **Parler**, raising debates about private platforms' power over speech.

**Q11.** What protections does Section 230 of the Communications Decency Act provide to online platforms?
> [!check]- Answer
> (1) Platforms are **not treated as the publisher or speaker** of content their users post, so they aren't liable for it; (2) the **Good Samaritan** clause protects **good-faith moderation** decisions. Exceptions: federal criminal law, intellectual property, sex trafficking (FOSTA-SESTA 2018). It allowed user-generated platforms to exist.

**Q12.** What ethical arguments did Kant and Mill make against censorship?
> [!check]- Answer
> - **Kant:** "Have courage to use your own reason" (*sapere aude*). People must be free to reason publicly; censorship keeps them immature and fails to respect them as rational beings.
> - **Mill:** the silenced opinion **may be true**; even a false opinion often contains **part of the truth**; and even true beliefs become "dead dogma" unless challenged. Free debate is how truth is found and kept alive.

**Q13.** Summarize Mill's Principle of Harm and explain how it applies to freedom of expression.
> [!check]- Answer
> "The only purpose for which power can be rightfully exercised over any member of a civilized community, against his will, is to **prevent harm to others**." A person's own good isn't sufficient reason. Applied to expression: speech should be free **unless it harms others** (threats, incitement, defamation, fraud); merely **offensive** speech shouldn't be censored.

**Q14.** What did the U.S. Supreme Court decide in FCC v. Pacifica Foundation regarding broadcast media?
> [!check]- Answer
> (1978) After a radio station aired George Carlin's "Filthy Words" in the afternoon, the Court held the **FCC can restrict indecent (not only obscene) broadcasts** when children may be listening, because broadcast is **uniquely pervasive** (enters the home) and **uniquely accessible to children**. So broadcast media have the **most limited First Amendment protection**.

**Q15.** What is the Children's Internet Protection Act (CIPA), and how did the Supreme Court rule on it?
> [!check]- Answer
> **CIPA (2000):** schools and libraries receiving federal technology funds (E-rate) must install **filters** blocking obscene material, child pornography and content harmful to minors; adults may ask to have filters **disabled**. The Supreme Court **upheld** it in *U.S. v. American Library Association* (**2003**, 6–3): Congress may attach conditions to funding, and adults can have filters turned off.

**Q16.** Summarize the ethical evaluations of CIPA using Kantianism, utilitarianism, and social contract theory.
> [!check]- Answer
> - **Kantian:** good goal, but imperfect filters block legitimate information and treat adult patrons as suspects who must ask permission to read lawful material; **wrong**.
> - **Act utilitarian:** depends on consequences: protecting children vs. overblocking health and educational content, harm to people who rely on library computers, filters' unreliability. Outcome **uncertain**.
> - **Social contract:** free access to information is a right rational people would insist on; restricting adults' lawful access isn't justified by harm; **wrong** (the disable option helps).
> (Check slides for class verdicts.)

**Q17.** What are the risks associated with sexting among minors, and why is it a legal issue?
> [!check]- Answer
> **Risks:** images forwarded or posted, humiliation, bullying, **sextortion**, and in some cases suicide. **Legal issue:** an explicit image of anyone under 18 is legally **child pornography**, even self-taken, so teens have been charged with production or distribution and some required to **register as sex offenders**. Many states now treat teen sexting as a lesser offense.

**Q18.** Summarize the ethical controversy surrounding police sting operations targeting online predators.
> [!check]- Answer
> Police or groups (Perverted Justice, *To Catch a Predator*) pose as minors and arrest adults who arrange to meet them. **For:** catches predators before a real child is harmed; the suspect freely acted. **Against:** possible **entrapment**; deception; punishes intent where no real victim exists; televised stings turned justice into entertainment (a suspect, Louis Conradt, killed himself during a 2006 televised raid).

**Q19.** What happened in the Megan Meier cyberbullying case, and what legislation resulted from it?
> [!check]- Answer
> 13-year-old **Megan Meier** was befriended and then cruelly rejected on **MySpace** by "Josh Evans," a fake profile created by neighbor **Lori Drew** and others; Megan died by suicide (2006). Drew was convicted of misdemeanors under the **Computer Fraud and Abuse Act**, but the conviction was **overturned** (2009). **Missouri** updated its harassment law to cover **electronic communications** (2008), and many states passed cyberbullying laws; the federal Megan Meier Cyberbullying Prevention Act didn't pass.

**Q20.** Define nonconsensual pornography (revenge porn). How have governments and platforms responded?
> [!check]- Answer
> Sexually explicit images or video distributed **without the subject's consent** (often by an ex-partner; now also AI deepfakes). **Governments:** 48 states plus D.C. criminalize it; the federal **TAKE IT DOWN Act (2025)** makes publishing it a federal crime and requires platforms to remove it within **48 hours**. **Platforms:** removal from search on request (Google), **hash-matching** to block re-uploads (Meta/StopNCII), bans on Reddit and others.

**Q21.** How did payment processors such as Visa and Mastercard force Pornhub to address nonconsensual content?
> [!check]- Answer
> After Nicholas Kristof's *NYT* column "The Children of Pornhub" (Dec. 2020) documented abuse videos, **Visa and Mastercard stopped processing payments**. Within days Pornhub **removed millions of unverified videos** (most of its library), banned downloads, and allowed uploads only from **verified users**. Financial pressure did what years of complaints hadn't.

**Q22.** How did the removal of material from Steam and Twitch demonstrate the power of payment processors? What are the responsibilities of payment processors, game platforms, and developers? What is a "heckler's veto"?
> [!check]- Answer
> In 2025, after an advocacy campaign pressured payment processors, **Steam** changed its rules and removed many adult-themed games (itch.io de-indexed adult games); streaming platforms like **Twitch** likewise shape content rules around payment and advertising partners (check slides for the Twitch specifics). Legal content disappeared because a few unelected financial companies objected.
> - **Processors:** act transparently, target illegal content, provide appeal.
> - **Platforms:** set and enforce their own clear, consistent policies rather than letting processors dictate.
> - **Developers:** create responsibly within the rules; are owed fair notice.
> **Heckler's veto:** suppressing speech because of the **hostile reaction** of opponents, letting a loud minority decide what everyone may see.

**Q23.** What testimony did Frances Haugen give regarding social media's effects on teenagers?
> [!check]- Answer
> The former Facebook employee leaked internal research ("The Facebook Files") and told the **Senate (Oct. 2021)** that Facebook **knew** Instagram harmed teens: it worsened **body-image issues for about 1 in 3 teen girls**, and teens linked it to anxiety, depression and suicidal thoughts. She said the company repeatedly put **profit and engagement over safety** and urged Congress to regulate it.

**Q24.** What are the three main variants of Internet addiction identified by psychiatrist Jerald Block?
> [!check]- Answer
> (1) **Excessive gaming**, (2) **sexual preoccupations**, (3) **email/text messaging**. Shared components: excessive use, withdrawal, tolerance, negative repercussions.

**Q25.** What measures have South Korea and China implemented to limit gaming among children and teens?
> [!check]- Answer
> **South Korea:** the **Shutdown (Cinderella) Law** (2011) barred under-16s from online games from **midnight to 6 a.m.** (repealed 2021); government counseling and treatment camps. **China:** since 2021, minors may play online games only **one hour (8–9 p.m.) on Fridays, weekends and holidays**, enforced with real-name registration and facial recognition; treatment camps.

### Challenge Questions (answer outlines)

**Q26.** A co-worker sends an email to the entire company advertising their side business. Analyze using Kantian ethics, utilitarianism, and virtue ethics. Would your conclusion differ by framework?
> [!check]- Answer
> Same structure as Anh's case. **Kant:** universalizing company-wide ads makes email useless; uses coworkers as means; wrong. **Act utilitarian:** small time cost per person vs. benefit to interested buyers; possibly OK once, but a **business** (recurring, profit) adds more costs and fewer benefits than a one-time cookie sale. **Rule utilitarian:** wrong. **Virtue:** consideration and judgment say use an opt-in channel. **Yes, conclusions differ**: consequence-based act analysis may permit it; rule-based ones don't.

**Q27.** Should a university ban students from using ChatGPT or other AI chatbots to prevent academic dishonesty? Evaluate using the ACM Code of Ethics.
> [!check]- Answer
> **For a ban:** 1.3 honesty (submitting AI work as yours is deceptive); 2.2 competence (students must actually learn skills); 1.2 avoid harm (degrees lose meaning). **Against a blanket ban:** 1.1 well-being and 2.7 public awareness (students need to learn to use AI responsibly); 1.4 fairness (bans are hard to enforce and AI detectors produce false accusations, disproportionately against non-native English writers); professionals will use these tools. **Balanced view:** clear course-by-course policies, disclosure requirements, and assessments designed around learning.

**Q28.** A government proposes mandatory age verification for all adult websites using facial recognition. What are the ethical trade-offs?
> [!check]- Answer
> **Protect children:** reduce minors' exposure (utilitarian benefit; duty to protect vulnerable). **Costs:** adults' **privacy** (biometric data tied to sensitive browsing, a huge breach target), chilling effect on lawful **expression and access**, facial-age estimation errors and bias, circumvention via VPNs, and mission creep. Mill: restricting adults' lawful activity requires harm to others. Less invasive options: device-level parental controls, privacy-preserving verification.

**Q29.** During a political crisis, a transit authority shuts down cell service to prevent protesters from coordinating. Justified, or a violation of democratic freedoms?
> [!check]- Answer
> (Real case: BART, San Francisco, 2011.) **Justified if** there's an imminent, specific threat to safety (crowding on platforms), it's narrow and brief (utilitarian, harm principle). **Violation because** it cuts everyone off (including emergency calls), suppresses political assembly and speech (prior restraint), is a tool authoritarian governments use (Egypt 2011), and alternatives exist (more police, crowd control). Most ethical analyses (social contract, Kant) conclude it's **not justified** absent a clear, imminent danger.

**Q30.** Should governments restrict or regulate crypto mining to reduce carbon emissions, even if it limits financial freedom and innovation?
> [!check]- Answer
> **For:** large externalities (emissions, grid strain) fall on everyone; utilitarian harm outweighs speculative benefits; social contract permits limiting liberty to prevent harm to others (Mill's harm principle). **Against:** financial freedom, innovation, regulation may push mining to dirtier jurisdictions. **Middle path:** carbon pricing or taxes, clean-energy requirements, encouraging proof of stake (Ethereum showed 99.9% savings are possible).

**Q31.** A teenager becomes heavily addicted to online gaming, neglecting school and health. How responsible is the individual vs. society or game developers?
> [!check]- Answer
> **Individual:** some responsibility, but teens have less developed self-control and addiction weakens it. **Parents/society:** supervise, set limits, provide treatment (South Korea/China show government approaches, with liberty costs). **Developers:** responsible when they deliberately design for compulsion (variable rewards, loot boxes, endless loops), especially targeting minors; ACM 1.1 and 1.2 require considering well-being and avoiding harm. Shared responsibility.

**Q32.** If social media algorithms amplify sensational or polarizing content for profit, are the companies morally responsible for increased polarization? Apply all 5 workable models.
> [!check]- Answer
> - **Kant:** using users' attention merely as a means to ad revenue, manipulating them; the maxim "amplify whatever enrages people for profit" can't be willed universally; **responsible**.
> - **Act utilitarian:** profits and engagement vs. polarization, misinformation, harm to democracy and mental health; harms likely outweigh; **responsible**.
> - **Rule utilitarian:** a rule letting all platforms optimize for outrage would degrade public discourse; **responsible**.
> - **Social contract:** citizens have rights to accurate information and a functioning democracy; companies benefit from society and must not undermine it; **responsible** (and Section 230 doesn't change moral responsibility).
> - **Virtue ethics:** greed over honesty and care; virtuous companies wouldn't do it; **responsible**.
> Counterpoint: users choose what to click and share; causation is debated.

**Q33.** Fake reviews distort consumer trust. Should companies be legally required to verify review authenticity, or is consumer skepticism enough?
> [!check]- Answer
> **Skepticism isn't enough:** fake reviews are hard to detect (AI-written), consumers rely on reviews, honest businesses are harmed (utilitarian and fairness). The **FTC's 2024 rule** bans buying/selling fake reviews. Requiring platforms to make **reasonable efforts** (verified purchase labels, detection, penalties) is proportionate; requiring perfect verification may be infeasible and burden small sites.

**Q34.** A school requires students to use filtered devices that block potentially harmful content. Does this balance safety and freedom of information?
> [!check]- Answer
> Like CIPA: protects children (schools have a duty of care; minors' rights are more limited) but **overblocking** can cut off health, LGBTQ, sex-education and research content, and filters give a false sense of security. Balanced if filters are narrowly tuned, transparent, and teachers can unblock legitimate content quickly; paired with digital-literacy education.

**Q35.** Does Section 230 still serve the public good in its current form, given misinformation and harmful content?
> [!check]- Answer
> **Yes:** enabled user-generated platforms and free expression; repeal would cause over-removal or no moderation; would entrench big companies that can afford lawsuits. **No:** platforms profit from algorithmically **amplifying** harmful content with no accountability; victims of harassment have little recourse. **Reform ideas:** remove immunity for algorithmic amplification or paid ads, require transparency and notice-and-takedown for clearly illegal content, keep protection for good-faith moderation. Take a position and defend it with a framework.
>

---

## Chapter 4 Questions: Intellectual Property
*Source: your [[CS304 Ch4 Prep]] note.*

---

### Foundations

**Q1.** How does John Locke's theory of property apply to intellectual property, and what limitations does this theory face in digital contexts?
> [!check]- Answer
> **Locke's theory:** you own your body and your labor; when you **mix your labor** with something from the commons, it becomes yours, as long as you leave **"enough and as good"** for others and don't let it **spoil**.
>
> **Applied to IP:** a writer or programmer labors to create a work, so the work belongs to them.
>
> **Limitations:**
> - **Independent creation:** two people can create the same idea separately. Both mixed labor, so ownership is ambiguous.
> - **Copying isn't taking:** Locke explains why taking property wrongs you (you lose it). Copying leaves the original intact, so the harm is lost *profit*, not lost property.
> - **Ideas build on ideas:** it's hard to separate one person's labor from everything they drew on.
> - **Provisos fail:** owning an idea indefinitely doesn't leave "enough and as good"; ideas never spoil.
>
> **Digital contexts make it worse:** perfect, free, instant copies make the "loss" from copying even harder to identify; remixes, mashups and AI training blur whose labor is in a work; content isn't tied to a physical object at all.

**Q2.** What are the key differences between natural rights and prudential rights as they relate to intellectual property?
> [!check]- Answer
> | | Natural right | Prudential right |
> |---|---|---|
> | Source | Exists by nature, before any law (Locke) | Granted by society |
> | Justification | Inherent: you made it, so it's yours | Granting it benefits society (consequentialist) |
> | Limits | Hard to justify limiting; suggests permanent ownership | Limited to whatever maximizes the benefit |
>
> Quinn's conclusion: IP is best understood as a **limited prudential right**. Society grants creators temporary exclusive control because it **encourages creativity**, and only as long as that serves the public. This explains why copyrights and patents expire and why fair use exists, which a natural-rights view can't easily explain.

**Q3.** How does the U.S. Constitution justify intellectual property rights, and what ethical purpose does this justification serve?
> [!check]- Answer
> Article I, Section 8: Congress may "**promote the Progress of Science and useful Arts**, by securing for **limited Times** to Authors and Inventors the exclusive Right to their respective Writings and Discoveries."
>
> - The justification is **prudential/utilitarian**: rights exist to benefit the public, not as a reward the creator is owed.
> - The ethical purpose is a **balance** (a social contract): creators get a temporary monopoly as an incentive; the public gets more works and, eventually, the **public domain**.
> - "Limited times" builds in the end of protection, so knowledge returns to everyone.

---

### Copying, Fair Use and Clean Rooms

**Q4.** Discuss the ethical distinctions between copying, plagiarism, and fair use in creative and digital media.
> [!check]- Answer
> - **Copying (infringement):** reproducing a protected work without permission. A **legal** wrong against the **copyright holder** (economic harm).
> - **Plagiarism:** presenting someone else's work or ideas as your own. An **ethical** wrong of **deception** against the author and the audience. It can happen even with public-domain material.
> - **Fair use:** a **legal defense** that allows certain unlicensed uses (criticism, commentary, teaching, parody) judged by four factors.
>
> They're independent: you can plagiarize without infringing (passing off Shakespeare as yours), or infringe without plagiarizing (uploading a full movie with credit). **Citation cures plagiarism, not infringement.**
>
> **Digital examples:** a YouTube review using short clips (likely fair use); freebooting someone's video (infringement *and* plagiarism); copying Stack Overflow code without attribution (possible license violation plus plagiarism).

**Q5.** How does using a "clean room" development approach avoid certain ethical issues?
> [!check]- Answer
> **Process:** one team studies the original product and writes a **functional spec** (what it does, no code). A second team that has **never seen** the original implements it only from the spec. Everything is documented.
>
> **Ethical issues avoided:**
> - **Copying protected expression**: the implementers couldn't have copied code they never saw, so the new code is an **independent creation**.
> - **Trade secret misappropriation**: no confidential information crosses over.
> - **Dishonesty**: documentation shows the work is genuinely original.
>
> It respects the creator's expression while preserving **competition and interoperability**. Example: Phoenix Technologies' clean-room IBM PC BIOS enabled the PC clone market.
>
> **Limit:** it does not protect against **patent** infringement.

**Q6.** Should training AI systems using copyrighted works be recognized as fair use? Why or why not?
> [!check]- Answer
> This is a contested question; take a position and support it with the four factors.
>
> **For fair use:**
> - **Factor 1:** training is **transformative**; the model learns patterns rather than republishing works.
> - **Factor 4:** outputs usually don't substitute for any specific work.
> - Analogous to *Authors Guild v. Google* (mass copying to build a search tool was fair use) and to humans learning by reading.
> - Requiring licenses for everything would favor only the largest companies.
>
> **Against fair use:**
> - **Factor 3:** entire works are copied.
> - **Factor 4:** models **compete with the creators** they learned from (market dilution).
> - Models can **regurgitate** training data.
> - Commercial use at massive scale, often without consent, credit or payment; some datasets came from **pirated** sources.
>
> **Courts so far:** *Bartz v. Anthropic* (2025): training on lawfully bought books was fair use, pirated copies weren't ($1.5B settlement). *Thomson Reuters v. Ross* (2025): not fair use for a competing tool. *Kadrey v. Meta*: Meta won, but the judge flagged market dilution. Still unsettled.
>
> **Possible middle ground:** fair use for lawfully acquired data, plus opt-outs, transparency and compensation or licensing for creators.

---

### The Four Protections and Digital Reproduction

**Q7.** How do patents, copyrights, trademarks, and trade secrets differ in their ethical implications and legal protections?
> [!check]- Answer
> | | Protects | Duration | Ethical implication |
> |---|---|---|---|
> | **Copyright** | Original expression | Life + 70 | Rewards expression without owning ideas; long terms shrink the public domain |
> | **Patent** | Novel, useful, non-obvious invention | 20 years from filing | A bargain: monopoly in exchange for **public disclosure**. Abused by overly broad patents and trolls |
> | **Trademark** | Brand identifiers | Indefinite while used | Protects **consumers** from confusion; least controversial. Can be lost to genericide |
> | **Trade secret** | Confidential information | Indefinite while secret | Gives the public **nothing back**; no protection against reverse engineering; raises employee-mobility issues |

**Q8.** What challenges does digital reproduction pose to traditional concepts of intellectual property ownership?
> [!check]- Answer
> - **Perfect copies** at **near-zero cost**, distributed **globally** in seconds.
> - **Content is separated from the medium**: ownership used to mean owning a physical copy (book, CD) you could lend or resell (**first-sale doctrine**). Digital files are usually **licensed**, so those rights can disappear.
> - **Enforcement is hard**: millions of anonymous users across jurisdictions.
> - **Copying isn't taking**: it's harder to persuade people that copying is theft.
> - **Remix culture** blurs authorship.
> - **Ownership shifts to access**: streaming means you rent a library you'll never own, and purchases can vanish when a store closes.

**Q9.** Evaluate the benefits and drawbacks of Digital Rights Management (DRM) systems in protecting IP versus enabling fair use.
> [!check]- Answer
> **Benefits:** deters casual copying; gives rights holders confidence to release digitally; enables rentals and subscriptions.
>
> **Drawbacks:**
> - **Blocks fair use**: you can't clip a film for a class or a review, and the **DMCA makes circumventing it illegal** even for lawful uses.
> - **Punishes paying customers** while pirates get DRM-free copies.
> - **Content vanishes** if a license server shuts down.
> - **Security harm**: the 2005 Sony BMG rootkit.
> - **Gets cracked anyway** (DeCSS, 1999).
> - **Never expires**, even after the copyright does, so it threatens the **public domain**.
>
> **Evaluation:** DRM shifts the balance heavily toward rights holders. Music largely dropped DRM (iTunes went DRM-free in 2009); convenience proved better at reducing piracy than locks did.

**Q10.** Why did the Secure Digital Music Initiative fail?
> [!check]- Answer
> SDMI (1998) was a recording industry and tech company effort to create a **digital watermark** standard so compliant players would refuse unauthorized music.
>
> It failed because:
> 1. **The technology was weak**: in the 2000 "Hack SDMI" challenge, **Edward Felten's** Princeton team removed the watermarks. SDMI and the RIAA then threatened them under the DMCA, which caused a backlash.
> 2. **Billions of unprotected CDs and MP3s** already existed, so the format offered nothing new.
> 3. **Consumers had no reason** to buy players that did *less*.
> 4. **Members had conflicting interests**: labels wanted restrictions, hardware makers wanted appealing devices.
>
> It was abandoned in 2001.

**Q11.** How have peer-to-peer networks and torrenting altered public attitudes toward ownership and sharing of creative works?
> [!check]- Answer
> - **Napster** (1999, central index, shut down 2001) and then **BitTorrent** (decentralized swarms) made nearly all music and film instantly available for free.
> - A generation came to see sharing as **normal and social**, not theft, partly because copying doesn't take anything away.
> - **The RIAA sued tens of thousands of individuals**, which hurt the industry's public image more than it reduced piracy.
> - The industry adapted: **iTunes** (2003), then **streaming**, which won by being more convenient than piracy.
> - **Ownership became access**: people now expect a subscription to everything rather than owning copies.
> - Expectations of **free, instant, everywhere** content persist, and creators' share of revenue has become a major issue.

**Q12.** What is the relationship between the public domain and creativity? How does copyright term extension impact this relationship?
> [!check]- Answer
> **Relationship:** creativity builds on existing work. The public domain is the shared raw material. Disney's *Snow White*, *Pinocchio* and *Cinderella* came from public-domain stories; Shakespeare reused plots.
>
> **Term extension:** the **1998 Sonny Bono Act** extended terms to life + 70 (95 years for corporate works). *Eldred v. Ashcroft* (2003) upheld it.
> - It **froze the public domain for 20 years** (1999–2018).
> - Extending protection on works **already created can't incentivize their creation**, so it contradicts the Constitution's own justification. It transfers value from the public to current owners.
> - *Steamboat Willie* only entered the public domain in 2024.
>
> Result: fewer works available to build on, more **orphan works**, and more cultural history locked away.

**Q13.** In what ways have the DMCA's Safe Harbor provisions balanced or failed to balance the rights of creators and ISPs?
> [!check]- Answer
> **How it works (§512):** a platform isn't liable for users' infringement if it doesn't know about it, doesn't directly profit, removes it **promptly after a takedown notice**, and has a **repeat-infringer** policy. Users can file a **counter-notice**. This is a conditional version of **common carrier** status.
>
> **Balanced:**
> - Made YouTube, social media and hosting legally possible (*Viacom v. YouTube*).
> - Gives creators a fast remedy without a lawsuit.
> - Doesn't make ISPs police everything.
>
> **Failed:**
> - **Over-removal**: platforms take down first, so fair use and criticism disappear.
> - **Abuse**: false notices used to silence critics, with weak penalties (*Lenz v. Universal*, the "dancing baby" case).
> - **Whack-a-mole** for creators: content is re-uploaded instantly.
> - Platforms went further with **Content ID**, which produces false matches and can redirect ad revenue to claimants.
> - Large companies can automate; small creators can't.

---

### AI, Clean Rooms and Software Models

**Q14.** What ethical issues arise from training artificial intelligence models on copyrighted or unlicensed materials?
> [!check]- Answer
> - **Consent:** creators weren't asked.
> - **Credit:** no attribution for the works that shaped the model.
> - **Compensation:** companies profit; creators get nothing.
> - **Market harm:** models compete with and can displace the creators they learned from.
> - **Regurgitation:** models can reproduce training data nearly verbatim.
> - **Pirated sources:** some datasets came from shadow libraries.
> - **Transparency:** companies often don't disclose training data.
> - **Power concentration:** a few large firms capture the value of the commons.
>
> **Theories:** a **Kantian** objection is that creators are used merely as means. A **utilitarian** weighs AI's benefits to society against harm to creative livelihoods and future incentives. **Social contract:** would rational creators agree to this arrangement? Probably only with opt-outs and compensation.

**Q15.** Should AI-generated works be eligible for copyright protection? Why or why not?
> [!check]- Answer
> **Current U.S. law: no human author, no copyright.** *Thaler v. Perlmutter* (2025); *Zarya of the Dawn* (2023): human text and arrangement protected, AI images not. A human's creative selection, arrangement or modification of AI output *can* be protected; prompts alone usually aren't enough.
>
> **For protection:** encourages investment in AI creative tools; humans contribute effort in prompting and curating.
>
> **Against:**
> - Copyright is a **prudential right** that exists to give **humans** an incentive; a machine needs none.
> - It would let companies generate and lock up vast amounts of content, **shrinking the commons**.
> - Authorship implies intent and responsibility.
>
> **Strong answer:** protect the human creative contribution, not the machine output.

**Q16.** Discuss how the concept of "clean room development" upholds ethical and legal standards in software engineering.
> [!check]- Answer
> (Related to Q5; focus here on standards.)
>
> **Legal standards:**
> - **Copyright** protects expression, not function or ideas. Independent creation is a defense, and a clean room proves it.
> - Avoids **trade secret** misappropriation.
> - Supports **interoperability**, which courts have favored (see *Google v. Oracle*, 2021, on reusing interfaces).
>
> **Ethical standards:**
> - **Honesty and transparency**: documented separation proves originality.
> - **Respect for others' work** (ACM 1.5): you don't take their expression.
> - **Fair competition**: the market stays open to compatible alternatives (PC clones via Phoenix's BIOS).
>
> **Caveat:** it doesn't defend against patents, so engineers must still check patents.

**Q17.** How do proprietary and open-source software models reflect differing ethical values about creativity, sharing, and profit?
> [!check]- Answer
> | | Proprietary | Open source / free software |
> |---|---|---|
> | Creativity | Protected by secrecy and licenses so creators can profit | Shared so others can build on it |
> | Sharing | Restricted by EULA | Encouraged; GPL **copyleft** requires derivatives to stay free |
> | Profit | Selling licenses funds development | Support, services, hosting, sponsorship |
> | Values | Reward for labor (Locke), incentives (utilitarian) | Freedom, community, cooperation (Stallman's four freedoms) |
>
> **Stallman** (GNU, 1983; FSF; GPL) argues proprietary software is unethical because it stops users from helping each other: "free as in speech, not beer." **Linux** (Torvalds, 1991) showed the model can produce world-class software. "Open source" (1998) reframed it for business around practical benefits.
>
> Both are defensible: proprietary emphasizes **fair reward**, open source emphasizes **shared knowledge and user freedom**.

---

### Fair Use, the ACM Code and Corporate Responsibility

**Q18.** How can fair use be interpreted ethically when balancing the creator's rights and the public's interest in access to knowledge?
> [!check]- Answer
> Use the **four factors** as an ethical lens:
> 1. **Purpose:** does the use add something new (commentary, teaching, parody), or just substitute?
> 2. **Nature:** factual works should flow more freely than highly creative ones.
> 3. **Amount:** take only what's needed; avoid the "heart" of the work.
> 4. **Market effect:** don't replace the original or harm its market.
>
> **Ethical reading:** because IP is a prudential right that exists to benefit the public, fair use isn't a loophole; it's where the law recognizes the **public interest that justified the right**. A use is ethically strongest when it's transformative, proportionate, credited and non-substituting.
>
> **Theories:** utilitarian (knowledge benefits many, small harm to one); social contract (rational creators would accept criticism and teaching exceptions); Kantian (respect the creator by crediting and not undermining their livelihood).

**Q19.** What lessons about professional responsibility can be drawn from the ACM Code of Ethics concerning intellectual property?
> [!check]- Answer
> - **Respect others' work** (1.5): follow copyrights, patents, trade secrets and licenses, including open-source licenses like the GPL.
> - **Give credit** for code, libraries and ideas you use (1.3 honesty; avoid plagiarism).
> - **Protect confidential information** (1.7): don't take a former employer's code or secrets to a new job.
> - **Know the rules** (2.3) that apply to your work.
> - **Don't unduly oppose reasonable uses** of your own work; be generous.
> - **Contribute to the commons**: open source and public-domain work are encouraged.
> - **Don't claim ownership** of shared public resources.

**Q20.** What is the ethical responsibility of companies using consumer-generated data for training AI systems or marketing?
> [!check]- Answer
> - **Informed consent:** clear, specific, preferably **opt-in**, not buried in terms of service.
> - **Transparency:** say what data is used, for what, and by whom.
> - **Real opt-outs** that work.
> - **Data minimization:** collect and keep only what's necessary.
> - **Privacy:** don't train on private content (messages, private files) without explicit permission.
> - **Fair value:** consider sharing benefits with contributors.
>
> **Examples:** Zoom (2023) and Adobe (2024) faced backlash when users read changed terms as allowing AI training on their content; both clarified or walked back the terms.
>
> **Kantian:** fine-print consent treats users merely as means. **Utilitarian:** loss of trust harms the company and society. **Social contract:** users would only agree to fair, transparent terms.

**Q21.** What are the major ethical challenges associated with patent trolling and overly broad software patents?
> [!check]- Answer
> **Overly broad software patents:**
> - Patent **abstract ideas** or obvious techniques; prior art is poorly documented.
> - One program can touch thousands of patents, so developers can't avoid them.
> - *Alice v. CLS Bank* (2014) invalidated many: an abstract idea on a computer isn't patentable.
>
> **Patent trolls** (non-practicing entities) buy patents only to sue or threaten, counting on settlement being cheaper than litigation.
> - **NTP v. RIM:** BlackBerry paid **$612.5M** (2006) on patents that were later largely rejected on re-examination.
>
> **Ethical challenges:**
> - **Rent-seeking**: profit without producing anything.
> - **A tax on innovation**; money goes to lawyers instead of R&D.
> - **Bullies small companies** that can't afford to fight.
> - **Subverts the patent bargain**: disclosure in exchange for protection becomes extortion.
> - **Utilitarian:** clear net harm. **Kantian:** using the legal system to coerce payment treats targets merely as means.

**Q22.** Many software companies aggressively patent any algorithm or innovation they can, not to license to others but to use defensively if they are ever sued for patent infringement. Does this distort or subvert the intention behind patents?
> [!check]- Answer
> **Yes, largely.**
> - Patents exist to **promote progress** by rewarding inventors for **disclosing** inventions. Defensive patents are acquired to **deter lawsuits** ("mutually assured destruction"), not to teach, build or license.
> - Billions go to arsenals instead of innovation: a consortium including Apple and Microsoft paid **$4.5B** for Nortel's patents (2011); Google paid **$12.5B** for Motorola Mobility (2012), largely for patents.
> - It **raises barriers** for startups that can't afford their own arsenal.
> - It floods the system with more broad patents.
>
> **Counterpoint:** in a system full of bad patents and trolls, defensive portfolios are a **rational response**, and some protect the commons (the **Open Invention Network** shields Linux). That's a symptom of a broken system rather than proof the system works.
>
> **Conclusion:** individually rational, collectively harmful. It distorts the patent's purpose, and the fix is patent reform (tighter standards for software, review of broad patents).

**Q23.** What are the main provisions of the ACM Code of Ethics regarding intellectual property?
> [!check]- Answer
> **Principle 1.5: "Respect the work required to produce new ideas, inventions, creative works, and computing artifacts."**
> - Creators of new ideas should **expect to gain value** from their work.
> - **Credit** the creators of ideas, inventions, work and artifacts.
> - **Respect** copyrights, patents, trade secrets, license agreements and other protections.
> - Some **exceptions** are needed for the public good; **don't unduly oppose reasonable uses** of your work.
> - **Free and open-source software** and **public-domain** contributions are positive examples.
> - **Don't claim private ownership** of work shared as a public resource.
>
> **Supporting:** 1.3 (honesty, no plagiarism), 1.7 (confidentiality, trade secrets), 2.3 (know and respect the rules of professional work).

**Q24.** How might copyright laws be reformed to address orphan works and adapt to the realities of digital content sharing?
> [!check]- Answer
> **Orphan works:** copyrighted works whose owner can't be found, so no one can get permission and the works go unused.
>
> **Reforms for orphan works:**
> - **Diligent-search safe harbor:** after a good-faith search, a user owes only reasonable compensation if the owner appears, with no statutory damages (the 2008 Shawn Bentley Orphan Works Act passed the Senate but died in the House).
> - **The EU model** (2012 Orphan Works Directive): libraries and archives can digitize after a diligent search.
> - **Registration or renewal requirements** so owners stay findable.
> - **Extended collective licensing.**
>
> **Broader digital reforms:**
> - **Shorter terms**, or renewal after an initial term.
> - **Explicit fair use protection** for non-commercial remixing and personal format-shifting.
> - **DMCA reform:** allow circumvention for lawful purposes; real penalties for false takedowns.
> - **Encourage Creative Commons** licensing.
> - **Clarify AI rules:** training, opt-outs, compensation and human authorship.

---

### Key Terms Drill

Cover the right column and define each term.

| Term | Definition |
|---|---|
| Prudential right | A right granted by society because it benefits society |
| Social contract (IP) | Temporary monopoly for creators in exchange for eventual public access |
| Moral rights | Attribution and integrity rights, separate from economic rights |
| Common carrier | A neutral carrier not responsible for what passes through it |
| Safe Harbor | DMCA §512: platform not liable if it removes content after notice |
| Content ID | YouTube's automated matching: block, track or monetize |
| Freebooting | Re-uploading someone else's video to take the views and ad money |
| Napster vs. BitTorrent | Central index (shut down) vs. decentralized swarm |
| Copyleft | GPL rule: derivatives must stay under the same free license |
| Patent troll | A company that makes nothing and profits by suing |
| Orphan work | A copyrighted work whose owner can't be found |
| Creative Commons | Standard licenses (BY, SA, NC, ND, CC0) granting permissions in advance |
| Fair use test | Purpose · nature · amount · market effect |

---

### Exam Traps

> [!warning] Mistakes that cost points
> - **Plagiarism ≠ infringement.** Citation fixes plagiarism, not infringement.
> - **Copyright protects expression, not ideas.** Algorithms and ideas aren't copyrightable.
> - **Clean room protects against copyright and trade secret claims, not patents.**
> - **Trade secrets don't protect against reverse engineering** or independent discovery.
> - **Patents require public disclosure**; trade secrets require secrecy.
> - **Patent = 20 years; copyright = life + 70; trademarks and trade secrets can last forever.**
> - **The DMCA has two halves**: anti-circumvention (restricts users) and Safe Harbor (protects platforms). Know which a question means.
> - **The Constitution's justification is utilitarian/prudential**, not natural rights.
> - **Term extension can't incentivize works already created**; that's the core critique.
> - **AI authorship:** U.S. law requires a human author.
> - **ACM principle 1.5** is the IP principle; also mention 1.3, 1.7 and 2.3.

---

### Self-Test

Answer from memory, then check against the answers above.

1. Explain Locke's labor theory and give two reasons it fits ideas poorly.
2. Natural vs. prudential rights: which does Quinn favor for IP, and why?
3. Fill in a table of the four protections: what each protects and how long it lasts.
4. List the four fair use factors and one landmark case.
5. Describe the clean room process in three steps and name its one big limitation.
6. Why did SDMI fail? Give three reasons.
7. Name the two halves of the DMCA and one criticism of each.
8. Take a position on AI training as fair use and defend it with two factors.
9. Explain why defensive patenting subverts the purpose of patents.
10. Summarize ACM principle 1.5 in two sentences.

---

## Chapter 5 Questions: Information Privacy
*Source: your [[CS304 Ch5 Prep]] note.*

---

### Foundations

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

### Regulation and the Data Economy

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

### Cases, Data Mining and Public Life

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

### AirTags and Banning Tools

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

### Key Terms Drill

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

### Exam Traps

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

### Self-Test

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

---

## Chapter 6 Questions: Privacy and the Government
*Source: your [[CS304 Ch6 Prep]] note.*

---

### Frameworks and Laws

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

### Cases and Specific Laws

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

### Responsibility and the Big Tension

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

### Key Terms Drill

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

### Exam Traps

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

### Self-Test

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

---

## Chapter 7 Questions: Computer and Network Security
*Source: your [[CS304 Ch7 Prep]] note.*

---

### Attacks and Defenses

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

### Ethical Cases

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

### Key Terms Drill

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

### Exam Traps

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

### Self-Test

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

---

## Chapter 8 Questions: Computer Reliability
*Source: your [[CS304 Ch8 Prep]] note.*

---

### Reliability and Classic Failures

**Q1.** Define "reliable software." What characteristics distinguish reliable software from unreliable software? What is meant that software should "die gracefully"?
> [!check]- Answer
> **Reliable software** does what it's supposed to do, consistently, under both expected and unexpected conditions.
>
> | Reliable | Unreliable |
> |---|---|
> | Correct results for valid input | Wrong results or crashes |
> | **Robust** to bad input and unusual conditions | Breaks on unexpected input |
> | Consistent over time and load | Intermittent failures (race conditions, leaks) |
> | Tested, documented, maintainable | Untested edge cases, cryptic errors |
> | Fails safely | Fails silently or dangerously |
>
> **"Die gracefully":** when it fails, it minimizes harm: goes to a **safe state**, **preserves data**, gives a **clear message**, and allows recovery. A radiation machine should refuse to fire when uncertain, not fire at full power.

**Q2.** What were the main causes of the Therac-25 accidents, and how did software design and management failures contribute to the outcomes?
> [!check]- Answer
> **What happened:** AECL's Therac-25 radiation machine gave massive overdoses in six known accidents (1985–87), killing at least three patients.
>
> **Software design failures:**
> - **Hardware interlocks removed**: software was the only safeguard.
> - **Race condition** (fast operator edits) and a **counter overflow** that skipped a safety check.
> - **Reused code** from earlier models whose hardware interlocks had hidden the bugs.
> - **Cryptic error messages** ("Malfunction 54") that operators could bypass with one key.
> - No independent review; little documentation; inadequate testing.
>
> **Management failures:**
> - **Overconfidence**: AECL insisted overdoses were impossible.
> - Blamed operators and hardware; slow, superficial fixes.
> - Poor incident reporting between hospitals and AECL.
> - FDA didn't review software at the time.

**Q3.** Explain the concept of a "race condition" and how it led to the Therac-25 overdoses.
> [!check]- Answer
> A **race condition** is a bug where the outcome depends on the **timing** of concurrent tasks, so an unlucky ordering produces wrong behavior.
>
> **Therac-25:** an operator typed "X" (high-power X-ray), then quickly edited it to "E" (electron). If the edit happened **within about 8 seconds**, the data-entry task recorded the change, but the task setting the **magnets** had already read the old values and didn't recheck. The machine fired a **high-power beam without the target in place**, an enormous overdose. It only happened with **fast, experienced operators**, making it hard to reproduce. (A separate bug: a one-byte counter rolled over to zero every 256th pass, skipping a safety check.)

**Q4.** Identify three major software system failures described in the chapter and summarize the root causes of each.
> [!check]- Answer
> Any three:
> - **Ariane 5 (1996):** reused Ariane 4 code converted a 64-bit float (horizontal velocity) to a 16-bit integer; Ariane 5 was faster, so it **overflowed**; the backup ran the same code. Self-destructed 37 seconds after launch.
> - **Patriot missile (1991):** **clock drift** from rounding error grew to ~0.34 s after 100 hours of operation, so the system missed a Scud; 28 soldiers killed. Designed for short runs.
> - **AT&T network (1990):** a bug in a switch software update made switches reset each other in a **cascade**; about half of long-distance calls failed for ~9 hours.
> - **Denver airport baggage system:** **overambitious scope**, changing requirements and an unrealistic schedule; airport opened 16 months late; system abandoned.
> - **Therac-25:** race condition, removed hardware interlocks.
> - **DRE voting machines:** no paper trail; lost votes when memory filled.

**Q5.** What were the ethical and engineering shortcomings in Boeing's design and rollout of the 737 MAX?
> [!check]- Answer
> **Engineering:**
> - Larger engines moved forward caused pitch-up; Boeing added **MCAS** software instead of redesigning the airframe.
> - MCAS relied on a **single angle-of-attack sensor**; could activate **repeatedly** and overpower pilots.
> - Its authority was **increased late** without full re-evaluation.
> - The **AoA disagree alert** was effectively optional.
>
> **Ethical:**
> - MCAS **left out of pilot manuals**; pilots didn't know it existed (**honesty**, ACM 1.3).
> - Pushed to **avoid simulator training** to make the plane cheaper for airlines (profit over safety).
> - **FAA delegated** certification to Boeing staff; internal messages mocked regulators.
> - **Schedule and competitive pressure** (vs. Airbus A320neo).
> - Slow to acknowledge the problem after the first crash.
>
> **Result:** Lion Air 610 and Ethiopian 302, **346 deaths**; worldwide grounding (2019–2020); $2.5B DOJ settlement (2021).

---

### Bias, Automation and Responsibility

**Q6.** How does algorithmic bias arise, and what are the three main types of bias (preexisting, technical, and emergent)?
> [!check]- Answer
> Algorithmic bias arises when data, design choices or deployment context produce **systematically unfair** results for some groups.
>
> **Friedman & Nissenbaum's types:**
> - **Preexisting:** from **society**: prejudice in historical data or people (a hiring model learning to prefer men from past hires).
> - **Technical:** from **technical constraints or design** (alphabetical ranking, proxy variables, cameras calibrated for light skin).
> - **Emergent:** arises **later** in a new context or with new users (a system built for one population used on another; a chatbot learning from hostile users).

**Q7.** Describe the ethical issues surrounding the deployment of Tesla's Autopilot and the Uber self-driving test vehicle.
> [!check]- Answer
> **Tesla Autopilot (Level 2):**
> - **Misleading names** ("Autopilot," "Full Self-Driving") encourage overreliance.
> - **Weak driver monitoring**; 2023 recall of ~2M vehicles to strengthen it.
> - **Public roads as a test track** without other road users' consent.
> - Fatal crashes (Brown 2016, Huang 2018); **selective data release** emphasizing driver fault.
>
> **Uber (Tempe, 2018, Elaine Herzberg killed):**
> - System **detected her ~6 seconds early** but misclassified her.
> - Uber **disabled the Volvo's emergency braking** and suppressed its own to reduce false positives.
> - Relied on **one distracted safety driver**, with no alert to her.
> - Weak safety culture; lax state oversight.
>
> **Shared issues:** testing on the public, humans set up to fail, profit and speed over safety, responsibility shifted to drivers.

**Q8.** Using utilitarian and Kantian perspectives, evaluate Amazon's decision not to honor the erroneous iPad price listings. Was the company's action ethically justified?
> [!check]- Answer
> *Check your class notes for the case details; this answer covers the general situation.* Amazon listed iPads at a **mistakenly low price**; customers ordered; Amazon **cancelled** the orders, citing its terms allowing cancellation for pricing errors.
>
> **Utilitarian:**
> - *Honoring:* customers gain a windfall; Amazon (or a seller) takes a large loss; could encourage people to hunt for and exploit errors.
> - *Cancelling:* customers lose an unexpected bargain but pay nothing and lose little; prevents large losses; preserves fair pricing.
> - Likely **justified**, especially if Amazon notified quickly, refunded promptly, and perhaps offered goodwill (a credit) to reduce disappointment and protect trust.
>
> **Kantian:**
> - A contract requires **genuine mutual agreement**; a price both sides know is an obvious error isn't a real agreement. Customers who knowingly exploit a mistake aren't acting on a universalizable maxim.
> - *But* Amazon must be **honest and transparent**: clear terms disclosed upfront, prompt notice, no deception.
> - **Justified** if handled honestly.
>
> **Conclusion:** generally justified, provided the error was obvious, the terms were disclosed, and Amazon acted quickly and transparently.

**Q9.** Analyze the moral responsibility in the Therac-25 case using the criteria of causal responsibility, including mental state. Who bears responsibility, and why?
> [!check]- Answer
> **Criteria:** **causal condition** (action or omission caused the harm) and **mental condition** (intended it, or was **negligent/careless**).
>
> - **AECL management: most responsible.** Causal: removed hardware interlocks, shipped without independent review, slow response. Mental: overconfidence and dismissing reports = negligence.
> - **Programmer(s): partly.** Causal: wrote buggy concurrent code. Mental: poor practice, but within the company's process and resources.
> - **Hospitals/physicists: some.** Kept using machines after early incidents, but relied on AECL's assurances.
> - **Operators: little.** Followed normal practice; error messages were routine and cryptic.
> - **FDA: some (system-level).** Approved without software review.
>
> **Key point:** responsibility **isn't divided like a pie**; each party is responsible for its own failures. Collective causes don't excuse individuals.

**Q10.** In the Boeing 737 MAX case, discuss whether engineers or executives bear greater moral responsibility for the crashes. Support your reasoning with ethical principles.
> [!check]- Answer
> **Executives bear greater responsibility**, though engineers share it.
>
> **Executives:**
> - Set the **schedule, cost and competitive pressure** (match Airbus, avoid simulator training).
> - Decided to keep MCAS **out of manuals**; shaped the relationship with the FAA.
> - Had the **power and knowledge** to halt or redesign.
> - **Kantian:** treated passengers and pilots as means to profit. **Utilitarian:** traded catastrophic risk for savings. **ACM 3.1:** leaders must keep the public good central.
>
> **Engineers:**
> - Designed MCAS on a single sensor and expanded its authority.
> - Some raised concerns; others went along. **ACM 1.2 and 2.5** require thorough risk evaluation and speaking up (or escalating) about serious risks.
>
> **Conclusion:** responsibility tracks **power, knowledge and choice**. Executives created the conditions and made the key decisions; engineers are responsible for their designs and for not escalating harder.

**Q11.** Suppose a hospital relies on a diagnostic AI system that occasionally misclassifies patients. What obligations do the designers and users of this system have under the ACM Code of Ethics?
> [!check]- Answer
> **Designers:**
> - **1.2 Avoid harm:** minimize errors; mitigate harm when errors happen.
> - **2.5 Thorough evaluation:** test for accuracy and **error rates by patient group**; extraordinary care with ML; reassess as it's used.
> - **1.3 Honesty:** clearly communicate limits and error rates.
> - **1.4 Fairness:** check for bias across demographics.
> - **2.1 Quality**; **2.9 security** of patient data.
>
> **Users (hospital, clinicians):**
> - Keep **humans in the loop**: AI supports, doesn't replace, clinical judgment.
> - Understand limits; avoid **automation bias**.
> - **Report errors** back to designers; monitor performance.
> - Inform patients when appropriate; **3.1** keep the public (patient) good central; **3.7** take special care with systems embedded in critical infrastructure.

**Q12.** Discuss how bias in AI systems like COMPAS or predictive policing tools can perpetuate existing social inequalities. What technical and ethical steps can be taken to mitigate these issues? If these issues cannot be fully mitigated, should such systems be deployed? Justify your answer.
> [!check]- Answer
> **How bias perpetuates inequality:**
> - **COMPAS:** ProPublica (2016) found Black defendants who didn't reoffend were nearly **twice as likely** to be labeled high-risk; scores affect bail and sentencing.
> - **Predictive policing:** trained on past arrests, sends more police to the same neighborhoods, generating more arrests: a **feedback loop**.
> - Historical data encodes past discrimination (**preexisting bias**); proxies (ZIP code) stand in for race.
>
> **Mitigation:**
> - *Technical:* audit data; remove/examine proxies; fairness constraints; measure error rates by group; ongoing monitoring.
> - *Ethical:* transparency; independent audits; human review and **appeal**; community input; limit use (inform, not decide).
>
> **Deploy if not fully fixable?** A defensible answer: **only in limited, advisory roles with strong oversight**, or not at all where liberty is at stake. Fairness definitions **conflict** when base rates differ, so some unfairness is unavoidable. **Kantian / justice:** people shouldn't lose liberty based on group statistics they can't challenge. **Utilitarian:** benefits must clearly beat human judgment, with harms distributed fairly. **ACM 2.5:** if risks can't be reliably managed, **don't deploy**.

**Q13.** Evaluate the ethical implications of Tesla's data collection and reporting practices after fatal Autopilot accidents. How do transparency and accountability apply here?
> [!check]- Answer
> **Practices:**
> - Teslas record detailed driving data, and Tesla controls access.
> - After crashes (e.g., Huang 2018), Tesla quickly **published selected details** emphasizing driver inattention; the **NTSB removed Tesla** from the investigation for releasing information prematurely.
> - Crash reports to regulators were heavily redacted; in a 2025 Florida trial over a 2019 crash, a jury found Tesla partly liable after plaintiffs showed crash data existed that Tesla had said it couldn't find.
>
> **Ethical implications:**
> - **Conflict of interest:** the party that may be at fault controls the evidence.
> - **Selective disclosure** is misleading (ACM 1.3 honesty).
> - Undermines independent investigation and public trust.
>
> **Transparency:** full, timely data sharing with investigators and families; honest marketing about limits.
> **Accountability:** accept responsibility for design choices (driver monitoring, naming), not just blame drivers; cooperate with regulators; fix issues.

**Q14.** Consider Uber's decision to reduce false positives by disabling its vehicle's emergency braking system. Was this a reasonable engineering trade-off? Defend your position.
> [!check]- Answer
> **Position: not reasonable.**
>
> - **The trade-off:** false positives (braking for harmless objects) make rides jerky and can cause rear-end collisions; false negatives (failing to brake for a person) kill. The costs are **wildly unequal**.
> - Uber disabled the Volvo's emergency braking and suppressed its own, relying on a **single safety driver** whom the system didn't even alert.
> - Removing a safety layer **without a reliable replacement** violates basic safety engineering (redundancy, fail-safe design).
> - Testing on **public roads** exposed people who never consented.
> - **Utilitarian:** comfort gains don't outweigh risk of death. **Kantian:** pedestrians treated as means to faster development. **ACM 1.2, 2.5.**
>
> **What would be reasonable:** keep emergency braking active (accept some false positives), alert the safety driver, use two operators, test in closed environments until classification improves.

**Q15.** Compare the ethical issues in the Tesla, Uber, and Boeing cases. What common factors link these failures, and what lessons should engineers draw from them?
> [!check]- Answer
> **Common factors:**
> - **Commercial and schedule pressure** shaping safety decisions.
> - **Overconfidence in software**; weakened backups (single sensor, disabled braking).
> - **Humans as the last safeguard**, set up to fail (pilots unaware of MCAS; distracted safety driver; overtrusting Autopilot drivers).
> - **Poor transparency** with users, regulators, investigators.
> - **Weak or delegated regulation.**
> - Responsibility shifted to individuals (pilots, drivers) rather than system design.
>
> **Lessons:**
> - Build **redundancy** and fail-safe defaults.
> - **Design for real human behavior** (complacency, slow takeovers).
> - **Communicate limits honestly**.
> - Support **independent oversight**.
> - **Speak up and escalate** safety concerns (ACM 1.2, 2.5).
> - Safety must not be traded for speed or cost.

**Q16.** Discuss whether autonomous vehicles at SAE Level 3 should be allowed on public roads given the "hand-off problem." Support your argument with ethical reasoning.
> [!check]- Answer
> **Level 3:** the car drives in defined conditions and the driver needn't monitor, but must **take over when asked**.
>
> **The hand-off problem:** people who aren't actively driving lose attention and situational awareness; regaining control can take several seconds, often too long in an emergency.
>
> **Allow (with limits):**
> - **Utilitarian:** could reduce crashes from human error if restricted to safe conditions (slow highway traffic) with **long takeover warnings** and a **safe fallback** (stopping if the driver doesn't respond).
> - Some manufacturers accept **legal liability** while the system is engaged, aligning incentives.
>
> **Don't allow:**
> - Depends on a human ability research shows is unreliable; **Kantian:** other road users bear risk without consent.
> - Unclear responsibility in crashes.
>
> **Defensible position:** allow only where the system can reach a **minimal-risk state on its own** if the driver doesn't take over, in tightly defined conditions, with manufacturer liability and transparent data reporting. Otherwise, skip to Level 4 in limited areas.

**Q17.** In the context of algorithmic fairness, explain the difference between demographic parity, equality of opportunity, and equalized odds. Can an AI system satisfy all three simultaneously?
> [!check]- Answer
> - **Demographic parity:** each group receives positive predictions at the **same rate** (e.g., same loan-approval rate).
> - **Equality of opportunity:** equal **true positive rates**: qualified people in each group are equally likely to be approved.
> - **Equalized odds:** equal **true positive and false positive rates** across groups.
>
> **All three?** Generally **no**. When actual **base rates differ** between groups, satisfying demographic parity forces unequal error rates, and equalized odds conflicts with calibration (the COMPAS debate). Only a perfect classifier or equal base rates escape this. Choosing a metric is an **ethical decision** about which kind of fairness matters in the context.

**Q18.** What obligations do computing professionals have under the ACM Code to prevent harm when working on systems with potential life-and-death consequences?
> [!check]- Answer
> - **1.2 Avoid harm:** anticipate and minimize harm; **undo or mitigate** unintended harm; report risks.
> - **2.5 Comprehensive evaluation** of systems and risks; extraordinary care with ML; don't deploy if risks can't be managed.
> - **2.1 High quality** in process and product (testing, review).
> - **1.3 Honesty** about capabilities and limits.
> - **2.9 Robust and usably secure** systems.
> - **3.1 Public good** is the central concern; **3.7** special care for systems integrated into society's infrastructure.
> - **Escalate and, if necessary, blow the whistle** when serious risks are ignored.
>
> Lessons from Therac-25, Boeing and Uber all map onto these.

**Q19.** Analyze the trade-offs between automation, safety, and moral responsibility in cases such as Tesla Autopilot and Boeing 737 MAX. Can ethical design principles reduce risk in such systems?
> [!check]- Answer
> **Trade-offs:**
> - Automation can **reduce human error** but introduces **new failure modes** (sensor faults, software bugs, misclassification).
> - **Automation complacency:** humans monitor poorly and lose skill.
> - **Responsibility gap:** blame drifts to the human "in the loop" even when the system put them in an impossible position (pilots fighting MCAS; drivers overtrusting Autopilot).
>
> **Ethical design principles that reduce risk:**
> - **Redundancy** (multiple sensors, hardware backups).
> - **Fail-safe defaults** and **graceful degradation**.
> - **Meaningful human control:** clear alerts, enough time, training.
> - **Honest communication** (names, manuals, limitations).
> - **Driver/pilot monitoring.**
> - **Independent testing and certification**; transparent incident data.
> - **Clear assignment of responsibility** (manufacturer liability when automation is in control).
>
> Yes, they reduce risk substantially, but only if organizations value safety over speed and cost.

**Q20.** Suppose you are part of a design team developing a medical AI system. How would you incorporate principles of fairness, reliability, and harm avoidance into your workflow?
> [!check]- Answer
> **Fairness:** representative training data across demographics; measure performance **by group**; examine proxy variables; diverse team and clinician/patient input; choose a fairness metric suited to the clinical context.
>
> **Reliability:** rigorous validation on **external** datasets; stress-test edge cases; uncertainty estimates ("I don't know" output); version control and documentation; post-deployment **monitoring for drift**.
>
> **Harm avoidance:**
> - **Human-in-the-loop**: AI as decision support.
> - **Fail safe**: low-confidence cases sent to clinicians.
> - Clear communication of limits to users.
> - Incident reporting and rapid correction.
> - Privacy and security of patient data.
> - Regulatory review (FDA).
> - Independent audits.
>
> Ground each in the ACM Code: **1.2, 1.4, 2.1, 2.5, 3.1**.

**Q21.** One argument against utilitarian models is that they allow one to "fine-tune" the amount of wrong one does. A person (or company) can do something harmful, but profitable, as long as the total "good" outweighs the total harm. Critique this argument against the description of utilitarian models from Chapter 2.
> [!check]- Answer
> **Where the criticism is right:**
> - It applies to **act utilitarianism**, which has no built-in rights or justice: if harming a few produces more total good, act utilitarianism can endorse it. Chapter 2 lists this (and unfair distribution of harm) as a real weakness.
>
> **Where it misreads utilitarianism:**
> - Utilitarianism counts the happiness of **everyone affected equally**, not company profit. Corporate cost-benefit analyses (Ford Pinto) usually count only the firm's gains, which is closer to **ethical egoism**.
> - Real utilitarian calculation must include victims' suffering, families, **lost trust**, legal and regulatory consequences, and precedent, which usually makes "profitable harm" a net loss.
> - **Rule utilitarianism** rejects it: a general rule "harm people when it's profitable" would destroy trust and produce terrible outcomes overall.
>
> **Remaining problems:** measuring and monetizing lives; ignoring **justice** in how harms are distributed.
>
> **Conclusion:** the criticism exposes a real weakness of *act* utilitarianism but often attacks a caricature. Combining utilitarian reasoning with **Kantian** limits (never treat people merely as means) or **social contract** rights blocks "fine-tuned" wrongdoing.

---

### Key Terms Drill

Cover the right column and define each term.

| Term | Definition |
|---|---|
| Data-entry vs. data-retrieval error | Wrong data put in vs. right data retrieved for wrong person |
| Race condition | Outcome depends on timing of concurrent tasks |
| Ariane 5 | 64-bit to 16-bit overflow in reused code |
| Patriot Missile | Clock drift after 100 hours; 28 killed |
| AT&T failure | Switch software bug cascade, 1990 |
| Denver baggage system | Overambitious, 16-month delay |
| DRE voting machines | No paper trail |
| MCAS | 737 MAX nose-down software on one AoA sensor |
| Causal condition | Action/omission caused the harm |
| Mental condition | Intent or negligence |
| Preexisting bias | From society |
| Technical bias | From design constraints |
| Emergent bias | From new contexts of use |
| Demographic parity | Equal positive-prediction rates |
| Equality of opportunity | Equal true positive rates |
| Equalized odds | Equal TPR and FPR |

---

### Exam Traps

> [!warning] Mistakes that cost points
> - **Therac-25's** core problem: **hardware interlocks removed** plus a **race condition**. Mention both.
> - **Ariane 5** = integer **overflow** in reused code. **Patriot** = **clock drift**. Don't swap them.
> - **Tesla Autopilot is Level 2**: the driver must monitor at all times.
> - **Uber's car detected the pedestrian**; the failure was classification and disabled braking.
> - **MCAS relied on one sensor** and was **missing from manuals**.
> - **Moral responsibility = causal + mental** (negligence counts). It's not a pie.
> - **Equality of opportunity** = equal **TPR** only; **equalized odds** = equal **TPR and FPR**.
> - Fairness metrics **can't all hold** when base rates differ.
> - **ACM 2.5** is the section with the special ML duty.

---

### Self-Test

Answer from memory, then check against the answers above.

1. Define reliable software and "die gracefully."
2. Explain the Therac-25 race condition step by step.
3. Name three system failures and each root cause.
4. List three engineering and three ethical failures of the 737 MAX.
5. Define preexisting, technical and emergent bias with an example each.
6. What went wrong in the Uber crash?
7. Apply causal + mental responsibility to Therac-25.
8. Define the three fairness metrics; why can't all hold?
9. What is the hand-off problem, and should Level 3 be allowed?
10. Critique the "fine-tuning wrongdoing" objection to utilitarianism.

---

## Chapter 9 Questions: Professional Ethics
*Answers written for this review from the textbook (no Ch9 notes existed).*

### Review Questions

**Q1.** What characteristics define a mature profession, and how do computing professions compare?
> [!check]- Answer
> Eight: **initial professional education**, **accreditation**, **skills development**, **certification**, **licensing**, **professional development**, **code of ethics**, **professional society**. Computing has degrees, ABET accreditation, codes (ACM, SE Code) and societies, but **no mandatory licensing** or required degree, and weak skills-development structure, so it's **not a fully mature profession**.

**Q2.** Why is the concept of personal responsibility especially important for computing professionals?
> [!check]- Answer
> Software controls safety-critical and widespread systems (medical devices, cars, finance, elections), affects **millions at once**, and is **invisible** to users, who can't check it. Without licensing or strong oversight, often **only the individual developer** is positioned to catch a problem, so they must own the quality and consequences of their work.

**Q3.** How does licensure provide protection for professionals faced with ethically questionable situations in the workplace?
> [!check]- Answer
> A licensed professional can refuse an unethical order by saying "I'd **lose my license**." The legal accountability gives them **leverage** against employer pressure, and employers know the professional's signature carries personal legal responsibility.

**Q4.** Why are software engineers not licensed at present?
> [!check]- Answer
> No agreed **body of knowledge** for such a broad, fast-changing field; the **ACM opposed licensing** (2000) as premature and unlikely to ensure safety; most software isn't safety-critical; a global workforce; and almost no one took the exam: the NCEES software PE exam (from 2013) was **discontinued in 2019** for low participation (Texas licensed SEs from 1998).

**Q5.** What are the key principles of the Software Engineering Code of Ethics?
> [!check]- Answer
> Eight principles (ACM/IEEE-CS, 1999): **Public** (act in the public interest), **Client and Employer** (consistent with the public interest), **Product** (highest standards), **Judgment** (integrity and independence), **Management** (ethical management), **Profession** (advance its integrity), **Colleagues** (fair and supportive), **Self** (lifelong learning). Public comes first.

**Q6.** How does the ACM Code of Ethics address issues of honesty, fairness, and respect for privacy?
> [!check]- Answer
> **1.3 Honesty:** no false or misleading claims, disclose limitations and **conflicts of interest**, be transparent. **1.4 Fairness:** equality, tolerance, respect; **no discrimination** (race, sex, religion, age, disability, national origin, etc.); harassment counts. **1.6 Privacy:** collect only necessary data, use it only for stated purposes, get informed consent, protect it, give people control. (1.7 also requires confidentiality.)

**Q7.** How do the ACM and Software Engineering Codes of Ethics differ in focus and application?
> [!check]- Answer
> The **SE Code** targets **software engineers** and the development lifecycle, organized by eight relationships (public, client, product...) with concrete clauses. The **ACM Code** applies to **all computing professionals**, organized as general principles → professional responsibilities → leadership → compliance, and addresses newer issues (ML risks, security, societal infrastructure). Both put the **public good first**.

**Q8.** Why is it important for computing professionals to avoid deception and disclose conflicts of interest?
> [!check]- Answer
> Clients and the public **rely on** professionals' judgment because they can't verify it. Deception or hidden interests betray that trust, can harm people relying on the advice, and erode the profession's credibility. Disclosure lets others weigh the advice knowing your interests (ACM 1.3; SE 4.05).

**Q9.** How does the concept of "acting consistently with the public interest" apply to software engineering decisions?
> [!check]- Answer
> SE Principle 1: accept responsibility for your work; approve software only if it's safe, meets specs, is tested, and doesn't harm quality of life, privacy or the environment; **disclose** dangers; avoid deception; consider accessibility and the disadvantaged. When employer or client wishes conflict with public safety, **the public wins** (e.g., refusing to ship a safety-critical system with known defects).

**Q10.** In the Hyatt Regency skywalk collapse, who held ultimate responsibility for the design flaw, and why?
> [!check]- Answer
> The **structural engineer of record** (Jack Gillum's firm). A design change from continuous rods to **two offset rods** (suggested by the fabricator) **doubled the load** on the fourth-floor connection; the engineers **approved the shop drawings** without checking it. Their **seal** meant personal responsibility; their licenses were revoked. 114 people died (1981).

**Q11.** What ethical principles were violated in the "Dark UX Patterns" case, and how could they have been avoided?
> [!check]- Answer
> **Honesty** (ACM 1.3), **informed consent** and **user autonomy**, **avoid harm** (1.2), respect for the public (SE 1). Deceptive designs (hidden fees, pre-checked boxes, hard-to-cancel subscriptions, confirmshaming) trick users against their interests. Avoid by designing for clear choices from the start, raising concerns with the manager, citing legal risk (FTC enforcement) and reputation, and proposing honest alternatives.

**Q12.** How should professionals respond to conflicts of interest, as seen in the "Software Recommendation" case?
> [!check]- Answer
> **Disclose** the conflict (financial interest, relationship) to the person seeking advice, give an honest, impartial assessment, or **recuse** yourself and refer them elsewhere. Recommending a product you profit from isn't wrong in itself; hiding the interest is (ACM 1.3, SE 4.05).

**Q13.** How does the "Anti-Worm" case illustrate the ethical implications of unauthorized access to computer systems?
> [!check]- Answer
> Jamila released a worm that patched machines without permission. Good intentions don't make **unauthorized access** acceptable (ACM **2.8**); owners didn't consent (autonomy, property); self-propagating code has **unpredictable consequences** (the real Welchia anti-worm flooded networks); and it's illegal (CFAA). Proper route: report the flaw, distribute patches, notify administrators.

**Q14.** In the "Child Pornography" case, what ethical principles conflicted, and how should the administrator have proceeded?
> [!check]- Answer
> **Privacy and confidentiality** (1.6, 1.7) vs. **avoiding harm, protecting children and obeying the law** (1.2, 2.3, public good). The admin should **not** investigate further or confront the employee, but follow policy and **report to management and/or law enforcement**, preserving evidence. Privacy doesn't cover evidence of serious crimes harming children.

**Q15.** Under what conditions does DeGeorge argue that whistle-blowing is morally required?
> [!check]- Answer
> Permissible when: (1) **serious, considerable harm** to the public; (2) concern reported to the **immediate supervisor**; (3) **internal channels exhausted**. **Required** when also: (4) **documented evidence** that would convince a reasonable, impartial observer; (5) **good reason to believe going public will prevent the harm**.

**Q16.** How does the Challenger disaster exemplify the ethical dilemmas faced by engineers and organizations?
> [!check]- Answer
> Thiokol engineers (Roger Boisjoly) warned the O-rings could fail in the cold and recommended no launch; under NASA schedule pressure, Thiokol management ("take off your engineering hat and put on your management hat") reversed it. Seven died. Dilemmas: **schedule and money vs. safety**, management overriding technical judgment, burden of proof flipped onto engineers, **groupthink**, loyalty vs. public duty, and retaliation (Boisjoly was ostracized after testifying).

**Q17.** How might organizations reduce the need for whistle-blowing?
> [!check]- Answer
> Create **internal channels** that work: open-door culture, **anonymous** hotlines, an independent **ombudsperson** or ethics office reporting to the board, clear investigation procedures with feedback, real **anti-retaliation** protection, ethics training, and giving technical experts authority over safety decisions.

**Q18.** What does Michael McFarland mean by the idea that a team should be held to a higher level of moral responsibility than its members?
> [!check]- Answer
> A team has **more knowledge, resources and power** than any individual, so it can foresee and prevent more harm, and thus bears greater responsibility. Members must contribute to the group's moral reasoning and resist **groupthink** rather than hiding behind "I only did my part" (the problem of many hands).

**Q19.** What psychological and social challenges do whistle-blowers typically face?
> [!check]- Answer
> **Retaliation** (firing, demotion, blacklisting), **ostracism** by colleagues, being labeled disloyal, long legal battles, financial loss, stress, depression, strained families and health problems (e.g., Hughes Aircraft's Goodearl and Ibarra, Boisjoly).

**Q20.** Why is diversity important in computing professions?
> [!check]- Answer
> Products serve diverse users, and homogeneous teams miss problems (facial recognition errors on darker skin, poorly handled accents); **fairness** and equal opportunity in an influential, well-paid field (ACM 1.4); a larger **talent** pool; and technology shapes everyone's lives, so everyone deserves a voice in building it.

**Q21.** How can language choices in technical environments reinforce or reduce bias?
> [!check]- Answer
> Terms like **master/slave**, **whitelist/blacklist**, default "he" or "guys" can signal who belongs and carry racial or gendered connotations. Inclusive alternatives (primary/replica, allowlist/denylist, "main" branch, "they," "folks") reduce exclusion at little cost. Plain, idiom-free language helps multicultural teams.

**Q22.** What are some best practices for promoting inclusion in computing workplaces?
> [!check]- Answer
> **Structured interviews** and rubrics, diverse panels, anonymized résumé screening; **mentorship and sponsorship**; employee resource groups; **pay-equity audits** and transparent promotion criteria; enforced **codes of conduct** against harassment; flexible work and parental leave; accessibility; measuring outcomes and holding leaders accountable.

**Q23.** How do unconscious biases affect the participation and advancement of women in computing?
> [!check]- Answer
> Identical résumés with men's names are rated higher; recommendation letters for women use weaker language; women are interrupted more and receive less credit; "culture fit" favors similar people; **stereotype threat** and harassment push women out (the leaky pipeline). Result: women went from **37% of CS degrees (1984)** to about 20%, and hold roughly a quarter of computing jobs.

### Challenge Questions (answer outlines)

**Q24.** You're a project manager and discover your team used unlicensed software tools. How do you apply the SE Code?
> [!check]- Answer
> SE 2.02 (don't knowingly use illegally obtained or retained software), Principle 5 (Management: ethical management), Principle 6 (Profession). Stop using the tools, inform management, purchase licenses or switch to licensed/open-source alternatives, assess whether shipped work is affected, and set policy to prevent recurrence. Don't hide it.

**Q25.** A client requests a feature that collects user data without consent. How do you apply the ACM Code?
> [!check]- Answer
> 1.6 (privacy, informed consent), 1.3 (honesty), 1.2 (avoid harm), 2.3 (respect laws, e.g., GDPR, state privacy laws). Explain the ethical and legal problems to the client, propose a consent-based alternative (opt-in, minimal data), and **decline** to build covert collection if they insist.

**Q26.** You observe a colleague falsifying test results to meet a deadline. What should you do?
> [!check]- Answer
> Talk to the colleague first if safe; if it continues, report to your supervisor/QA (SE 1.03, 3.10 testing, 6, 7 Colleagues; ACM 1.3, 2.1). Document what you saw. If the product is safety-critical and internal channels fail, DeGeorge's conditions may make external reporting permissible or required.

**Q27.** How should a professional balance duty to the employer with responsibility to the public in safety-critical systems?
> [!check]- Answer
> Both codes say the **public comes first** (SE 1 and 2: serve the client consistent with the public interest; ACM 3.1). Be loyal and work through internal channels, document concerns, refuse to sign off on unsafe work, and escalate (DeGeorge) if serious harm remains.

**Q28.** You're writing an AI system that could be used for hiring decisions. How do you ensure fairness and compliance?
> [!check]- Answer
> Audit training data for historical bias (e.g., Amazon's résumé tool penalizing "women's"), remove proxies for protected characteristics, test fairness metrics across groups (demographic parity, equalized odds; see Ch8), keep **humans in the loop**, explain decisions, comply with law (EEOC, NYC Local Law 144 bias audits), monitor after deployment (ACM 1.4, 2.5).

**Q29.** In the Challenger case, what principles did NASA and Morton Thiokol violate, and what could have prevented the tragedy?
> [!check]- Answer
> Public safety first (SE 1, ACM 1.2/3.1), integrity of professional judgment (SE 4), honest disclosure of risk; managers overrode engineers and shifted the burden of proof. **Prevention:** a "prove it's safe" standard; giving engineers veto power over safety; independent safety oversight; launch criteria set in advance; a culture where dissent is welcomed.

**Q30.** As a system administrator, you find evidence of wrongdoing on an employee's computer. How do you balance privacy and protecting the organization?
> [!check]- Answer
> Follow written policy; access only what's needed for your task (2.8); don't snoop further; report through proper channels (management, HR, legal, or law enforcement for crimes); preserve evidence; keep it confidential (1.7); respect due process. Employees' privacy expectations on company systems are limited but not zero.

**Q31.** If you were Stewart in the "Dark UX Patterns" case, how would you address the manager's request?
> [!check]- Answer
> Ask clarifying questions about the business goal; explain the legal (FTC) and reputational risks and ACM 1.3; propose honest alternatives that still help retention (clear value, easy pause option, reminders); put concerns in writing; escalate to the manager's superior or ethics office if needed; refuse to implement outright deception as a last resort.

**Q32.** Could Jamila's anti-worm ever be justified?
> [!check]- Answer
> Only in extreme circumstances: imminent, serious harm; no authorized way to act in time; owners can't be reached; the action is minimal, reversible and tested; and she accepts responsibility. A utilitarian might allow it then; a Kantian would still object to overriding owners' autonomy. In practice these conditions are almost never met.

**Q33.** You discover a safety risk in a public software product. How do you apply DeGeorge's criteria?
> [!check]- Answer
> Is the harm **serious**? Have I told my **supervisor**? Have I **exhausted internal channels**? (If yes to all three, going public is permissible.) Do I have **documented evidence** convincing to an impartial observer, and good reason to think going public will **prevent the harm**? (If yes, it's required.) Also consider responsible disclosure routes (regulators, CERT) before the press.

**Q34.** Design an internal mechanism for handling ethical concerns before they escalate to whistle-blowing.
> [!check]- Answer
> Example outline: (1) multiple reporting channels incl. **anonymous** hotline; (2) independent **ethics ombudsperson** reporting to the board; (3) triage within 48 hours, investigation with a deadline; (4) feedback to the reporter; (5) written **anti-retaliation** policy with enforcement; (6) periodic reports of outcomes; (7) training.

**Q35.** Using the Challenger case, did the engineers fulfill their moral duty under DeGeorge's five conditions?
> [!check]- Answer
> Conditions 1–3: serious harm (yes), told supervisors (yes), internal channels (yes within the time available, though they didn't go above Thiokol to NASA leadership). 4: evidence was suggestive but incomplete (limited cold-temperature data). 5: unlikely going public overnight would stop the launch. So whistle-blowing was **permissible but not required** by DeGeorge; most conclude the engineers acted responsibly and management failed.

**Q36.** Hughes Aircraft: what culture changes might have prevented the ethical breaches and retaliation?
> [!check]- Answer
> Leadership prioritizing quality over schedules; independent QA with authority; protected, anonymous reporting; consequences for managers who pressure falsification or retaliate; rewarding employees who raise problems; ethics training.

**Q37.** How can professionals foster environments where ethical concerns are raised without fear?
> [!check]- Answer
> Model openness as leaders, thank people who raise issues, hold blameless postmortems, include ethics in design reviews, support colleagues who speak up, and build formal channels (ACM 3.2, 3.4).

**Q38.** Design a DEI initiative for software teams. What principles guide it?
> [!check]- Answer
> Guided by ACM 1.4 (fairness), 3.3 (quality of working life), 3.5 (growth). Elements: structured hiring with diverse panels; mentorship and sponsorship; inclusive-language guide; accessibility standards; pay-equity audits; ERGs; harassment code of conduct; metrics and accountability.

**Q39.** How can inclusive language improve communication in a multicultural team? Give examples.
> [!check]- Answer
> Plain English without idioms ("ballpark," "hit it out of the park"), avoid sarcasm in writing, gender-neutral terms ("everyone," "they"), allowlist/denylist and primary/replica, define acronyms, write clear documentation and summaries.

**Q40.** Your organization's hiring algorithm favors certain demographics. How do you evaluate and correct it?
> [!check]- Answer
> Measure outcomes by group; identify proxy features; check training data; apply fairness criteria; retrain or remove features; add human review; disclose the problem to leadership; monitor continuously (ACM 1.4, 2.5, 1.2). If it can't be fixed, stop using it.

**Q41.** How can professional codes guide responses to workplace discrimination or bias?
> [!check]- Answer
> ACM 1.4 (no discrimination; harassment is discrimination), 3.3 (quality of working life), SE 7 (be fair to colleagues). They give a shared standard to point to, obligate leaders to act, and support reporting.

**Q42.** Your product unintentionally discriminates against people with disabilities. How do you address and communicate it?
> [!check]- Answer
> Acknowledge it honestly (1.3), assess the harm, prioritize a fix (WCAG compliance), involve disabled users in testing, provide interim workarounds, communicate transparently with affected users and stakeholders, and change processes so accessibility is part of design reviews (1.4, 2.1).
>

---

## Chapter 10 Questions: Work, Wealth, and AI (plus Generative AI and Bias in Machine Learning)
*Source: your [[CS304 Ch10 Prep]] note.*

---

### Recall: Generative AI

**R1.** What is the basic process by which text-to-image generators create images?
> [!check]- Answer
> **Diffusion:** trained on billions of image–caption pairs to **remove noise** step by step, guided by the caption. To generate, start from **random noise** and repeatedly denoise toward an image matching the **text prompt**.

**R2.** List two major copyright-related concerns associated with generative AI training.
> [!check]- Answer
> 1. Training on **copyrighted works without consent or compensation**.
> 2. **Outputs that imitate or reproduce** creators' work (style mimicry, memorized copies), competing with them. (Also: unclear ownership of AI output.)

**R3.** What are two commonly cited problems with video deepfakes?
> [!check]- Answer
> Any two: **nonconsensual intimate imagery**; **fraud/impersonation** (voice and video scams); **political disinformation**; the **"liar's dividend"** (real evidence dismissed as fake); harassment and reputational harm.

**R4.** Why do LLMs sometimes leak user-provided information?
> [!check]- Answer
> User inputs may be **used for training**, and models can **memorize** and later reproduce them; also **prompt injection** attacks, and **bugs or sharing features** exposing chats (e.g., Samsung's code pasted into ChatGPT, 2023).

**R5.** What cognitive effects were identified as correlated with frequent AI use?
> [!check]- Answer
> **Cognitive offloading**, **reduced critical thinking**, weaker **memory/recall** of one's own work, lower **sense of ownership**, and **overreliance**.

**R6.** In the MIT EEG study, which essay-writing condition showed the strongest neural connectivity?
> [!check]- Answer
> The **brain-only** (no tools) group.

**R7.** According to the study, which group reported the lowest sense of "ownership" of their essays?
> [!check]- Answer
> The **LLM (ChatGPT)** group.

**R8.** What requirement did the proposed U.S. federal AI regulations include regarding agencies' explanations to those affected by AI systems? ⚠️
> [!check]- Answer
> Agencies using AI in decisions that affect people's rights must **notify affected individuals and give them an explanation** of AI-influenced decisions, with a way to seek **human review or remedy**. (Check the slide's exact wording.)

**R9.** What is meant by an AI "alignment" problem?
> [!check]- Answer
> Ensuring AI systems pursue the **goals and values their designers intend**, rather than literal or proxy goals that cause harmful behavior.

**R10.** Name two environmental concerns associated with large-scale AI training.
> [!check]- Answer
> Any two: **energy use / carbon emissions**; **water** for cooling data centers; **mineral mining and e-waste**; strain on **power grids**.

**R11.** Identify two areas where AI tools have already shown capacity to scale misinformation or disinformation.
> [!check]- Answer
> Any two: **elections/politics** (deepfake robocalls, fake videos); **fake news websites**; **social media bots and fake reviews**; **health misinformation**; **scams**.

**R12.** What MU System policy applies to student use of generative AI? ⚠️
> [!check]- Answer
> Unauthorized generative AI use on coursework is treated as **academic dishonesty** under the University of Missouri System's student standard of conduct, with **instructors setting** what's permitted in each course. (Confirm the policy name on the slide.)

---

### Recall: Bias in Machine Learning

**R13.** What happened to Microsoft's Twitter bot after it interacted with users for 24 hours?
> [!check]- Answer
> **Tay** began posting **racist, sexist and pro-Nazi** tweets, taught by trolls, and Microsoft **shut it down**.

**R14.** What was Facebook's algorithm criticized for when generating ad-targeting categories?
> [!check]- Answer
> Auto-generating **antisemitic and hateful categories** like **"Jew haters"** that advertisers could target (ProPublica, 2017). (Facebook was also criticized for letting housing advertisers exclude users by "ethnic affinity.")

**R15.** What variable did United Healthcare originally use that resulted in racially biased predictions?
> [!check]- Answer
> **Past healthcare costs** (spending) as a proxy for health need. Less had been spent on Black patients with the same needs, so they scored as healthier.

**R16.** What change in the healthcare algorithm removed roughly 85% of the racial bias?
> [!check]- Answer
> Predicting **actual health** (e.g., number of **active chronic conditions**) instead of **cost**.

**R17.** What feedback loop problem is associated with predictive policing?
> [!check]- Answer
> Police sent to areas with past arrests make **more arrests there**, which become new data that sends **even more police** there, regardless of actual crime rates.

**R18.** What keyword difference ("three teenagers" vs. "three black teenagers") led to biased Google image-search results?
> [!check]- Answer
> **"Three black teenagers"** returned **mugshots**, while "three teenagers" / "three white teenagers" returned smiling **stock photos** of white teens.

**R19.** How did Google's resume-screening algorithm learn to downgrade applicants despite explicit rules not to consider gender?
> [!check]- Answer
> It was trained on **years of past hires who were mostly men**, so it learned **proxies** for gender (words like "women's," women's colleges) and penalized them. (This case is widely reported as **Amazon's** tool, scrapped in 2017.)

**R20.** Why do image-generation models often autocomplete women into sexualized clothing?
> [!check]- Answer
> Their web-scraped training data **overrepresents sexualized images of women**, with stereotyped captions, so the model learns that association.

**R21.** Identify two sources of bias in large Internet-based image datasets.
> [!check]- Answer
> Any two: **who posts online** (Western, English, wealthier, male); **stereotyped captions/alt-text**; **sexualized/pornographic content**; **geographic/cultural imbalance**; **filtering choices**; **labeler bias**.

---

### Recall: Work and Wealth

**R22.** Since 1970, manufacturing output has increased while manufacturing jobs have done what?
> [!check]- Answer
> **Declined** substantially.

**R23.** What are two examples of white-collar job areas reduced by software or AI tools?
> [!check]- Answer
> Any two: **tax preparation**, **bookkeeping**, **travel agents**, **legal document review**, **customer service**, **translation**, **bank tellers**, entry-level **writing/programming**.

**R24.** What economic claim from classical economics links productivity and wages?
> [!check]- Answer
> **When productivity rises, wages rise** (workers are paid roughly their marginal productivity).

**R25.** What is one ethical question raised by autonomous or superintelligent systems?
> [!check]- Answer
> Any one: Who is **responsible** when they cause harm? Can we keep **control** of them? Should machines make **life-and-death** decisions? Could misaligned AI pose **existential risk**?

**R26.** Identify two advantages of telework mentioned in the slides.
> [!check]- Answer
> Any two: **no commute**; **flexibility / work–life balance**; employers **hire from anywhere**; lower **office costs**; access for people with disabilities or caregiving duties.

**R27.** Identify two disadvantages of telework.
> [!check]- Answer
> Any two: **isolation**; **blurred work–home boundaries**; less **mentoring**; reduced **career visibility**; home distractions; **monitoring**.

**R28.** What distinguishes gig-economy work from traditional employment?
> [!check]- Answer
> Workers are **independent contractors** paid **per task** via **platforms**, with **no benefits**, no guaranteed minimum wage or unemployment insurance, and **algorithmic management**.

**R29.** What is one documented effect of workplace monitoring on employees?
> [!check]- Answer
> Any one: increased **stress/anxiety**; lower **morale and trust**; reduced job satisfaction; **gaming metrics**; higher injury rates under pace pressure.

**R30.** Identify two benefits claimed by supporters of globalization.
> [!check]- Answer
> Any two: **lower prices**; **larger export markets**; **growth and poverty reduction** in developing countries; specialization and efficiency.

**R31.** Identify two concerns raised by critics of globalization.
> [!check]- Answer
> Any two: **job losses / wage pressure** at home; **exploitation** of low-wage workers; **environmental** harm; loss of local control.

**R32.** What U.S. visa allows companies to hire specialized foreign workers when no qualified Americans are available?
> [!check]- Answer
> The **H-1B** visa.

**R33.** What concept describes markets where very small performance differences lead to very large differences in reward?
> [!check]- Answer
> **Winner-take-all markets** (Frank and Cook).

**R34.** What is one cultural or economic effect of winner-take-all markets?
> [!check]- Answer
> Any one: **income inequality**; **wasteful competition** for long-shot rewards; **cultural homogenization**; **monopoly power**.

**R35.** What is Universal Basic Income (UBI)?
> [!check]- Answer
> A **regular, unconditional cash payment to every individual**, regardless of work or need.

**R36.** In the Stockton experiment, how much was spent on alcohol and tobacco?
> [!check]- Answer
> **Less than 1%** of tracked spending.

**R37.** What is one proposed method for funding UBI or UBS?
> [!check]- Answer
> Any one: **VAT**; **wealth or high-income taxes**; **carbon tax dividends**; **robot/automation tax**; **sovereign wealth fund** (Alaska); replacing existing welfare programs.

**R38.** Define the "digital divide."
> [!check]- Answer
> The gap between people who have **access to information technology** (devices, broadband, skills) and those who don't, within and between countries.

**R39.** What two models describe how technology diffuses across socioeconomic groups?
> [!check]- Answer
> The **normalization model** and the **stratification model**.

**R40.** Which model predicts permanent inequality in tech adoption?
> [!check]- Answer
> The **stratification model**.

**R41.** What critique suggests that lack of tech access may be a symptom rather than the root problem?
> [!check]- Answer
> The argument that the digital divide is a **symptom of deeper inequality** (poverty, education, social structures); giving people devices alone doesn't fix it, since technology **amplifies** existing advantages (Warschauer; Toyama).

**R42.** What does net neutrality require about how Internet traffic is treated?
> [!check]- Answer
> ISPs must **treat all traffic equally**: no **blocking**, **throttling** or **paid prioritization**.

**R43.** Which U.S. administration adopted (2015) and which repealed (2017) net neutrality rules?
> [!check]- Answer
> Adopted by the **Obama** administration's FCC (2015); repealed by the **Trump** administration's FCC (2017).

---

### ACM Code

**A1.** According to Section 1.1, whose needs should receive increased priority when interests conflict?
> [!check]- Answer
> The needs of **those less advantaged**.

**A2.** Which section requires mitigation of harms as much as possible?
> [!check]- Answer
> **1.2 Avoid harm**.

**A3.** Which section explicitly prohibits prejudicial discrimination?
> [!check]- Answer
> **1.4 Be fair and take action not to discriminate**.

**A4.** What does Section 2.1 emphasize with respect to quality?
> [!check]- Answer
> High quality in **both the processes and the products** of professional work.

**A5.** What special duty does Section 2.5 note with regard to machine-learning systems?
> [!check]- Answer
> **Extraordinary care** to identify and mitigate risks; if future risks can't be reliably predicted, **reassess frequently or don't deploy**.

**A6.** What must leaders ensure under Section 3.1?
> [!check]- Answer
> That the **public good is the central concern** during all professional computing work.

**A7.** What does Section 3.3 require leaders to consider when managing personnel?
> [!check]- Answer
> Managing people and resources to **enhance the quality of working life** (workers' well-being, dignity, growth, safe conditions).

**A8.** What responsibility does Section 3.5 highlight for ongoing professional development?
> [!check]- Answer
> Leaders should **create opportunities for members to grow as professionals** (education, training, development).

---

### Challenge Questions

**C1.** Explain how generative AI systems (e.g., text-to-image models) are trained, and analyze why this process raises significant copyright and consent concerns.
> [!check]- Answer
> **Training:** diffusion models learn from **billions of image–caption pairs** scraped from the web (LAION), learning to denoise images guided by text; generation reverses noise into an image matching a prompt.
>
> **Concerns:**
> - **No consent or compensation**: creators' copyrighted work was used commercially without permission; no practical opt-out after collection.
> - **Competition with creators**: models produce work "in the style of" living artists, flooding their markets (fair-use **factor 4**).
> - **Memorization**: models can reproduce near-copies of training images.
> - **Attribution**: outputs carry no credit.
> - **Ownership** of outputs unclear (U.S. requires human authorship).
>
> **Ethics:** **Kantian**: artists used merely as means. **Utilitarian**: benefits of creative tools vs. harm to creative livelihoods and future incentives. **Social contract**: creators wouldn't agree without consent and compensation. Possible fixes: licensing, opt-in datasets, compensation funds, transparency about training data.

**C2.** Provide an example of how deepfake technologies can be misused. Evaluate the ethical responsibilities of engineers developing such systems.
> [!check]- Answer
> **Examples:** **nonconsensual intimate deepfakes** (overwhelmingly targeting women); a 2024 **video-call fraud** where deepfaked executives tricked an Arup employee into paying ~$25M; a **deepfaked Biden robocall** telling voters not to vote (2024).
>
> **Engineers' responsibilities:**
> - **Anticipate misuse** (ACM **1.2** avoid harm; **2.5** risk evaluation): dual-use technology needs safeguards.
> - Build **safeguards**: block real people's likenesses without consent; refuse sexual content of real people; **watermarks / provenance metadata** (C2PA); detection tools.
> - **Honesty** about capabilities and limits (1.3).
> - **Refuse** to build products whose main use is harmful (e.g., "nudify" apps).
> - Support laws (e.g., the Take It Down Act).
>
> **Theories:** **virtue ethics** (a responsible engineer doesn't hide behind "it's just a tool"); **utilitarian** weighing of legitimate uses (film, accessibility) vs. predictable harms; rejecting the **neutrality thesis**: design choices shape use.

**C3.** Large Language Models (LLMs) often produce "hallucinations." Explain the technical origins of this behavior and discuss its ethical implications for professional use.
> [!check]- Answer
> **Technical origins:**
> - Trained on **next-token prediction**: they learn what's **plausible**, not what's **true**.
> - No inherent link to verified sources (unless grounded via retrieval).
> - **Training data errors and gaps**; rare facts learned poorly.
> - Sampling randomness; fine-tuning can reward confident answers over "I don't know."
>
> **Ethical implications:**
> - **Fabricated citations** in court filings (*Mata v. Avianca*, 2023), false medical or financial advice.
> - **Automation bias**: fluent text gets trusted.
> - **Responsibility stays with the professional** (ACM **1.3** honesty, **2.1** quality, **1.2** avoid harm): verify output, disclose AI use where appropriate, don't use it for high-stakes facts without checking.
> - Vendors must be honest about limits and reduce hallucinations (retrieval grounding, citations, uncertainty).

**C4.** Studies show reduced neural engagement and lowered critical-thinking performance among frequent AI users. Assess how this should influence university or corporate AI use policies.
> [!check]- Answer
> **Evidence:** the MIT EEG study found **brain-only** writers had the strongest neural connectivity and the **LLM** group the weakest, with the **lowest ownership**; surveys link heavy AI use to **cognitive offloading** and weaker critical thinking. Caveats: small samples, correlation, early research.
>
> **Policy implications:**
> - **Universities:** require foundational skills **without AI first**; assignments that show process (drafts, oral defense, in-class writing); clear **course-level policies**; teach **AI literacy** (when and how to use it, verification); allow AI for brainstorming or feedback where appropriate.
> - **Corporations:** use AI to **augment, not replace** judgment; keep humans reviewing output; train employees; preserve skill development for junior staff.
>
> **Ethics:** **virtue ethics**: education aims at developing intellectual virtues, which outsourcing thinking undermines. **Utilitarian**: productivity gains vs. long-term skill loss. Avoid a total ban (unrealistic, ignores benefits); aim for **intentional use**.

**C5.** Using two real-world examples of bias in ML systems, analyze how biased training data leads to discriminatory outcomes, and propose mitigation strategies.
> [!check]- Answer
> **Example 1: healthcare risk algorithm (Optum).** Used **past costs** as a proxy for need. Historically less was spent on Black patients with equal needs, so the model rated them healthier; Black patients had to be much sicker to get extra care. **Fix:** predicting actual health (chronic conditions) removed ~84–85% of the bias.
>
> **Example 2: resume screening (Amazon).** Trained on 10 years of mostly male hires; learned to penalize "women's" and women's colleges, even after gender terms were removed (**proxies**). Scrapped.
>
> (Other options: COMPAS, Google image search, image generators sexualizing women.)
>
> **How it happens:** data encode **past discrimination** (preexisting bias); models find **proxies**; label choice matters.
>
> **Mitigation:** audit data and outcomes **by group**; choose labels that measure the true target; remove or examine proxies; fairness constraints; diverse teams; human review and appeal; ongoing monitoring; transparency. (ACM **1.4**, **2.5**.)

**C6.** Predictive policing systems have been shown to produce feedback loops. Explain how this occurs and whether such systems can be ethically deployed.
> [!check]- Answer
> **How:** models trained on **past arrest data** (which reflects where police patrolled, not just where crime occurred) predict more crime in those areas → more police sent → **more arrests recorded** there → the model's prediction is "confirmed" and reinforced. Neighborhoods (often minority, low-income) get over-policed; crime elsewhere goes unrecorded.
>
> **Can it be ethical?**
> - **Against:** entrenches discrimination; treats residents as suspects by location (Kantian concern); violates fairness (ACM 1.4); opaque.
> - **For (conditionally):** with data based on **reported crimes** (not arrests), **independent audits**, transparency, community oversight, and limits on use (allocating services, not just patrols).
> - **Defensible conclusion:** deployment is hard to justify unless the loop can be broken and audited; ACM **2.5** says don't deploy if risks can't be reliably managed. Several cities (Los Angeles, Chicago) dropped such programs.

**C7.** Evaluate the argument that AI-driven job loss (both blue-collar and white-collar) is fundamentally different today compared with prior industrial automation cycles. Support your answer with examples from lecture materials.
> [!check]- Answer
> **Different:**
> - Reaches **cognitive, white-collar** work (tax prep, legal review, customer service, translation, coding), not just manual labor.
> - **Speed**: software deploys instantly worldwide.
> - **General purpose**: affects many industries at once, so displaced workers have fewer places to go.
> - Gains flow to **capital owners**; the productivity–pay gap since the 1970s suggests workers won't automatically share the benefits.
> - Winner-take-all dynamics concentrate wealth further.
>
> **Not different:**
> - Past waves (Luddites, 1960s automation panic) predicted mass unemployment that didn't happen; new jobs emerged.
> - AI usually automates **tasks**, not whole jobs; manufacturing output rose even as jobs fell, a long-running trend.
>
> **Balanced conclusion:** the pattern (displacement plus new work) may repeat, but the **breadth and speed**, and weak mechanisms for sharing gains, make the transition potentially harsher. Policy (retraining, safety nets, UBI/UBS) matters more than ever.

**C8.** Explain how technologies that increase productivity can still lead to stagnant wages and increased economic inequality. Use concepts from the Work & Wealth lectures.
> [!check]- Answer
> - **Classical claim:** productivity ↑ → wages ↑. True until about **1973**; since then productivity has far outpaced typical pay (**productivity–pay gap**).
> - **Why:**
>   - Gains go to **capital owners** and top earners rather than workers.
>   - **Automation** replaces middle-skill jobs (**job polarization**); manufacturing output up, jobs down.
>   - Weaker **unions** and bargaining power.
>   - **Globalization**: competition from lower-wage countries.
>   - **Winner-take-all markets**: small advantages capture most rewards.
>   - **Gig economy** shifts costs and risks to workers.
>   - Policy: minimum wage stagnation, tax changes.
> - **Result:** rising inequality even in a growing economy.

**C9.** Analyze how the gig economy restructures employee–employer relationships. What ethical issues arise regarding fairness, autonomy, and economic stability?
> [!check]- Answer
> **Restructuring:** workers become **independent contractors** paid per task via **platforms**; no long-term contract; the platform sets prices and assigns work through **algorithms**; workers supply their own tools (cars, phones).
>
> **Fairness:** costs and risks shift to workers (vehicle, insurance, idle time); pay can fall below minimum wage after expenses; no benefits; ratings can be biased.
> **Autonomy:** flexible hours are real, but **algorithmic management** controls pay, assignments, and **deactivation** with little explanation or appeal.
> **Economic stability:** unpredictable income; no unemployment insurance, health insurance or retirement plans.
>
> **Ethics:** **Kantian**: workers treated as means if deprived of fair terms and explanation. **Social contract / Rawls**: rules should protect the least advantaged. **Utilitarian**: consumer convenience vs. worker insecurity. Policy debate: California's AB5 vs. Prop 22.

**C10.** Describe two forms of workplace monitoring and evaluate whether they can be justified under the ACM Code of Ethics.
> [!check]- Answer
> **Forms (any two):** keystroke/screen logging of remote workers; warehouse **rate tracking** ("time off task"); **GPS** tracking of drivers; email and chat scanning; webcam or AI attention monitoring.
>
> **Evaluation under the ACM Code:**
> - **1.6 Respect privacy**: collect only what's necessary, with transparency and consent.
> - **1.2 Avoid harm**: documented stress, injuries and lower morale count as harms.
> - **3.3 Enhance the quality of working life**.
> - **1.3 Honesty**: covert monitoring is deceptive.
>
> **Verdict:** **justifiable** when **transparent**, **proportionate** to a legitimate purpose (security, safety, compliance) and minimally invasive (e.g., GPS on company vehicles during shifts for safety). **Not justifiable** when secret, constant or used to push unsafe pace (keystroke surveillance with punitive scores; warehouse quotas linked to injuries).

**C11.** Discuss globalization's mixed impact on workers in the U.S. and abroad, and evaluate whether its long-term effects align with the ACM Code's emphasis on well-being and fairness.
> [!check]- Answer
> **U.S. workers:** consumers gained **lower prices**; high-skill and export sectors grew; but **manufacturing communities** lost jobs (the "China shock"), with wage pressure and regional decline.
>
> **Workers abroad:** hundreds of millions moved out of poverty (China, India, Southeast Asia), but also **sweatshops**, unsafe factories (Rana Plaza collapse, Bangladesh, 2013), weak labor and environmental standards.
>
> **ACM alignment:**
> - **1.1**: everyone is a stakeholder; aggregate global well-being has improved.
> - But **1.1** also prioritizes the **less advantaged**, and **1.4** fairness: displaced workers and exploited laborers bear costs without fair sharing of gains.
>
> **Conclusion:** partly aligned: net global gains, unfair distribution. Alignment requires labor and environmental standards, support for displaced workers, and fair supply-chain practices.

**C12.** Compare the normalization and stratification models of technological diffusion. Which model better explains the digital divide today? Provide evidence.
> [!check]- Answer
> - **Normalization:** wealthy adopt first; prices fall; everyone catches up; gap **closes** (TVs, cell phones).
> - **Stratification:** poorer groups adopt, but the wealthy keep moving to newer tech; gap **persists permanently**.
>
> **Which fits today?**
> - **Basic access** (smartphone ownership is near-universal in the U.S.) supports **normalization**.
> - **Quality of access** supports **stratification**: lower-income and rural households are less likely to have **home broadband** or computers and rely on phones ("smartphone-only"); the pandemic **homework gap**; premium AI tools and digital skills.
> - **Conclusion:** stratification better explains the divide **today**: the gap has shifted from *having access* to *the quality of access and the skills to use it*. Critics add the gap is a **symptom** of broader inequality.

**C13.** Explain the debate over net neutrality and apply an ethical framework to argue for or against legally mandated neutrality.
> [!check]- Answer
> **Net neutrality:** ISPs must treat all traffic equally: no blocking, throttling or paid fast lanes. Adopted by the Obama FCC (2015), repealed by the Trump FCC (2017); restored in 2024 and struck down by a federal court in 2025; some states have their own rules.
>
> **For (example argument, utilitarian + justice):**
> - Many Americans have only **one or two broadband providers**, so ISPs can act as gatekeepers.
> - Neutrality protects **small competitors, free expression** and equal access; a startup or nonprofit can't afford a fast lane.
> - **Rawls:** rules should benefit the least advantaged; paid prioritization favors the wealthy.
>
> **Against (libertarian / market):**
> - ISPs should be free to manage their networks and offer differentiated pricing to fund investment.
> - Competition and consumer choice, not regulation, should discipline ISPs.
>
> Either side can earn credit if the framework is applied clearly.

**C14.** Identify three provisions of the ACM Code especially relevant to AI deployment. Discuss how each applies to a specific real-world AI system.
> [!check]- Answer
> - **1.4 Be fair, don't discriminate → resume-screening AI (Amazon):** penalized women via proxies; the code requires testing for and preventing discriminatory outcomes.
> - **2.5 Thorough evaluation, extraordinary care with ML → healthcare risk algorithm (Optum):** a cost proxy produced racial bias; proper evaluation of the label choice would have caught it. If risks can't be predicted, reassess or don't deploy.
> - **1.2 Avoid harm → LLMs that hallucinate** (fabricated legal citations) or **deepfake tools**: anticipate misuse, mitigate harm, build safeguards.
>
> Other good choices: **1.6** privacy (LLMs leaking data), **1.1** less-advantaged priority (predictive policing), **3.1** public good (social media recommendation algorithms).

**C15.** Assess whether universal basic income (UBI) or universal basic services (UBS) is a more ethically compelling response to large-scale technological unemployment.
> [!check]- Answer
> **UBI (cash to everyone):**
> - Respects **autonomy and dignity** (people decide their own needs); simple, no stigma.
> - Stockton evidence: spending on necessities, **<1%** on alcohol/tobacco, employment rose.
> - Risks: very **expensive** at meaningful levels; prices/rents may absorb it.
>
> **UBS (free essential services):**
> - Guarantees **needs are actually met** (health care, education, housing, transport, internet).
> - Potentially cheaper through collective provision.
> - Risks: less choice; depends on government quality.
>
> **Ethical assessment:**
> - **Kantian / libertarian:** UBI better respects persons as autonomous agents.
> - **Rawlsian:** UBS more reliably protects the least advantaged.
> - **Utilitarian:** depends on cost-effectiveness; evidence for both is limited.
> - **Defensible answer:** a **combination** (core services plus a modest cash floor) best balances autonomy and security.

**C16.** Evaluate the ethics of developing technologies that carry low-probability, high-impact existential risk (e.g., "rogue AI"). What degree of risk is acceptable?
> [!check]- Answer
> - **Expected-value view (utilitarian):** risk = probability × magnitude; when the downside is extinction, even tiny probabilities dominate, which argues for extreme caution.
> - **Precautionary principle:** don't proceed until risks are understood and controllable.
> - **Counterarguments:** risks are speculative; focus on present harms (bias, jobs, misinformation); halting is impractical (others continue); benefits (medicine, science) are large.
> - **Social contract:** humanity as a whole bears the risk but never consented; decisions shouldn't rest with a few companies.
>
> **Acceptable risk:** risks that are **understood, monitored, reversible and subject to independent oversight**. Invest in alignment and safety research, staged deployment, testing, international coordination, and the ability to pause. Accepting **uncontrollable, irreversible** catastrophic risk isn't ethically justifiable.

**C17.** Using examples from image-generation models, analyze how training data leads to gendered or sexualized outputs. Discuss whether technical fixes alone are sufficient.
> [!check]- Answer
> **How:** models learn from web-scraped image–caption datasets that **overrepresent sexualized images of women** and stereotyped captions. Results: prompts for women produce revealing clothing and sexualized poses far more than for men (e.g., Lensa avatars, 2022, especially for Asian women); "CEO" or "doctor" prompts produce men, "nurse" produces women.
>
> **Technical fixes:** dataset filtering and rebalancing; better captions; fine-tuning; output filters; prompt rewriting for diversity.
>
> **Are they enough? No.**
> - Filtering can **erase** groups or overcorrect (e.g., historically inaccurate images).
> - Deciding what's fair or appropriate is a **social and ethical choice**, not just engineering.
> - The data reflect **real-world inequality**; fixing outputs doesn't fix causes.
> - Needs **diverse teams**, stakeholder input, transparency about datasets, consent from people depicted, and ongoing audits (ACM **1.4**, **2.5**).

**C18.** Explain the concept of "winner-take-all" dynamics in digital markets and evaluate their societal consequences.
> [!check]- Answer
> **Concept:** in winner-take-all markets, **tiny differences in performance yield huge differences in reward** (Frank & Cook). Digital goods have near-zero copying costs and **network effects**, so the top product (search engine, social network, app, song) can serve everyone, and runners-up get little.
>
> **Consequences:**
> - **Inequality**: superstar firms and individuals capture most income.
> - **Monopoly power**: less competition, higher barriers for startups, more control over data and speech.
> - **Wasteful competition**: many people pour resources into long-shot bids.
> - **Cultural homogenization**: everyone consumes the same few hits.
> - **Regional concentration** of wealth in tech hubs.
> - Benefits: consumers get the best product, often free; innovation rewards.
>
> **Evaluation:** **utilitarian**: consumer benefits vs. concentration harms; **Rawlsian**: inequality is justified only if it benefits the least advantaged, which is doubtful. Responses: antitrust, data portability, progressive taxation.

**C19.** Describe how algorithmic disinformation spreads at scale and evaluate whether platform self-regulation is ethically defensible.
> [!check]- Answer
> **How it spreads:**
> - **Engagement-optimizing recommendation algorithms** amplify emotional, outrageous content, which false content often is.
> - **Generative AI** produces fake text, images, video and entire news sites cheaply.
> - **Bots and coordinated networks** create fake popularity.
> - **Microtargeting** delivers tailored falsehoods to receptive audiences; filter bubbles reinforce them.
>
> **Platform self-regulation:**
> - **For:** platforms know their systems best; government control of speech risks censorship (First Amendment concerns); flexible and fast.
> - **Against:** platforms **profit from engagement**, a conflict of interest; rules are opaque and inconsistently enforced; moderation teams cut when convenient; little accountability.
>
> **Evaluation:** self-regulation **alone isn't ethically defensible** given the conflict of interest (**utilitarian** harms to democracy and public health; **social contract**: public infrastructure needs accountable rules). A defensible middle path: **transparency requirements**, independent audits, researcher data access, labeling and provenance standards, while avoiding direct government content control.

---

### Exam Traps

> [!warning] Mistakes that cost points
> - **MIT study:** brain-only = **strongest** connectivity; LLM = **lowest ownership**.
> - **Healthcare algorithm:** bias came from using **cost** as the label; fix = predict **health** (~84–85% of bias removed).
> - **Resume screener:** learned **proxies** for gender from past (mostly male) hires.
> - **Tay** lasted about **one day**.
> - **Stratification** = permanent inequality; **normalization** = gap closes.
> - **Net neutrality:** adopted **2015 (Obama)**, repealed **2017 (Trump)**.
> - **UBI** = cash; **UBS** = services.
> - **ACM 1.1** = less advantaged; **1.2** = mitigate harm; **1.4** = no discrimination; **2.5** = ML care; **3.3** = quality of working life; **3.5** = professional growth.
> - **Productivity–wage link** broke around **1973**.
