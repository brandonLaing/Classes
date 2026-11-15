---
tags: [CS304, ethics, history-of-computing, information-age, views-of-technology]
type: lecture
course: CS304
chapter: 1
---
# Ch1 - Catalysts for Change
*Quinn, Ethics for the Information Age (9e), Ch. 1 · Slides: [[QUINNEdition9Chapter1.pdf]] · [[Ch1 - Catalysts for Change - MOC|MOC]]*

## 1.1 Introduction — The Information Age

The [[Information Age]] is the modern era of unprecedented access to information. Two catalysts made it possible:
- **Low-cost computers**
- **High-speed communication networks**

Examples: smartphones, streaming, voice assistants, cheap drones, self-driving cars.

**COVID-19 showed both the power and importance of IT**
- *Power* — lockdowns made people dependent on devices; IT let people work and attend school from home.
- *Importance* — exposed the [[Digital Divide]]: students without up-to-date computers and broadband fell behind.

### Our relationship with technology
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

## 1.2 Milestones in Computing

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

## 1.3 Milestones in Networking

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

## 1.4 Milestones in Information Storage and Retrieval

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

## 1.5 Information Technology Issues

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

## 1.6 Views of Technology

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

## Summary
- The Information Age has a long history; today's devices are the result of centuries of incremental progress.
- Social conditions give rise to new technologies, and adopting technologies changes society.
- Computing professionals are responsible for thinking about the future they help build.

## Related Topics
- [[Ch2 - Ethical Systems]]
- [[Ethics & Bias in Computing]]
- [[Views of Technology]] · [[Social-Technological Cycle]] · [[Digital Divide]]
