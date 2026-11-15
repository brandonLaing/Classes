---
course: CS304
chapter: 4
topic: Intellectual Property
tags: [CS304, ethics, intellectual-property, exam-prep, review]
---

# CS304 Ch4 Review: Intellectual Property

A read-through review of Quinn Chapter 4. No questions here, just the material explained. For practice, use [[CS304 Ch4 Prep]], which answers every question on the instructor's review sheet.

> [!summary] If you only have 10 minutes
> Read **The Big Picture**, the **four protections table**, the **fair use four factors**, and the **DMCA** section. Those four ideas sit under almost every review question.

---

## The Big Picture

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

## 1. Why Protect Intellectual Property?

### What intellectual property is

**Intellectual property** is any unique product of the human intellect that has commercial value: books, songs, software, inventions, logos, formulas. The law protects the **expression** or **application** of an idea, not the bare idea itself.

The ethical problem is that intellectual objects are **non-rivalrous**. If I take your bike, you no longer have it. If I copy your song, you still have it. That's why arguments built for physical property don't transfer cleanly.

### John Locke's natural-rights theory

From the *Second Treatise of Government* (1690):

1. People have a natural right to their own body and their own **labor**.
2. When you **mix your labor** with something from the commons, it becomes yours.
3. Two limits (the **Lockean provisos**): you must leave **"enough and as good"** for others, and you may not take more than you can use before it **spoils**.

Applied to IP: if I labor to write a novel, the novel is mine, just as the field I clear and plant is mine.

### Why Locke struggles with ideas (and especially digital ideas)

| Problem | Why it matters |
|---|---|
| **Independent creation** | Two people can independently produce the same idea or work. Under labor-mixing, both labored, so who owns it? Land can't be "independently" cleared twice. |
| **Copying isn't taking** | Locke's theory explains why taking your property wrongs you: you lose it. Copying an idea leaves you with it. The harm, if any, is lost *profit*, not lost *property*. |
| **Ideas build on ideas** | Every work draws on earlier works. It's hard to say whose labor is in what. |
| **The provisos** | Owning an idea forever can fail to leave "enough and as good" for others. Ideas don't spoil, so the spoilage limit never applies. |
| **Digital contexts** | Perfect copies cost nothing, so the "loss" from copying is even harder to pin down; remixes and mashups blur whose labor is whose. |

### Natural rights vs. prudential rights

| | Natural right | Prudential right |
|---|---|---|
| Source | Exists by nature, before and apart from any law | Granted by society |
| Justification | Inherent in being human (Locke) | Granting it makes society better off (consequentialist) |
| Limits | Hard to justify limiting it | Limited by design to whatever maximizes the benefit |
| Fit for IP | Poor (see the problems above) | **Quinn's preferred view** |

Quinn's conclusion: IP rights are best seen as **limited prudential rights**. Society gives creators temporary control *because* that encourages creation, and only for as long as it serves that purpose.

### The U.S. Constitution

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

## 2. The Four Legal Protections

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

### Moral rights

Separate from economic rights. Recognized strongly in Europe (Berne Convention), weakly in the U.S. (the Visual Artists Rights Act of 1990 covers only visual art).
- **Attribution:** the right to be credited as the author.
- **Integrity:** the right to object to distortion or mutilation of the work.

---

## 3. Copying, Plagiarism and Fair Use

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

### The fair use test (17 U.S.C. §107)

Courts weigh **four factors**. No single one decides.

1. **Purpose and character of the use.** Commercial or nonprofit/educational? **Transformative** (new meaning or purpose) or just a substitute?
2. **Nature of the copyrighted work.** Factual works get less protection than highly creative ones; unpublished works get more.
3. **Amount and substantiality used.** How much was taken, and was it the "heart" of the work?
4. **Effect on the market** for the original. Does the use substitute for it or cut into licensing? Often the most important factor.

Typical fair uses: criticism, commentary, news reporting, teaching, scholarship, research, parody.

### Landmark cases

| Case | Holding | Lesson |
|---|---|---|
| **Sony v. Universal** (1984, "Betamax") | Recording TV to watch later (**time-shifting**) is fair use; a device with **substantial non-infringing uses** isn't illegal just because it *can* infringe | Technology isn't guilty for how some people use it |
| **Campbell v. Acuff-Rose** (1994) | 2 Live Crew's parody of "Oh, Pretty Woman" could be fair use even though commercial | Transformative use matters more than commercial status |
| **Kelly v. Arriba Soft** (2003), **Perfect 10 v. Amazon** (2007) | Search-engine thumbnails are fair use | New purpose (finding images) = transformative |
| **Authors Guild v. Google** (2015) | Scanning millions of books to make them searchable, showing snippets, is fair use | Mass copying can be fair if the output doesn't substitute for the book |
| **Google v. Oracle** (2021) | Google's reuse of Java API declarations in Android was fair use | Interfaces that let programmers reuse skills get breathing room |
| **Warhol Foundation v. Goldsmith** (2023) | Licensing a Warhol print of Prince to a magazine was *not* fair use | "Transformative" has limits when the use competes with the original's market |

### Thinking about fair use ethically

The creator's interest (fair compensation, control) and the public's interest (access to knowledge, criticism, education) are both legitimate. Fair use is the place where IP law admits that **the public's interest is the reason the right exists at all**. A use is ethically strongest when it adds something new, takes no more than needed, and doesn't replace the original in its market.

---

## 4. The Public Domain, Term Extension and Orphan Works

### The public domain

Works no one owns: expired copyrights, works dedicated to the public, and things that can't be copyrighted (facts, government works). Anyone can copy, adapt or sell them.

**Why it matters for creativity:** new work is built from old work. Disney's *Snow White*, *Pinocchio*, *Cinderella* and *The Jungle Book* were built on public-domain stories. Shakespeare borrowed plots freely.

### Copyright term extension

| Year | Term |
|---|---|
| 1790 | 14 years + one 14-year renewal |
| 1976 | Life + 50 years |
| 1998 (**Sonny Bono Copyright Term Extension Act**, the "Mickey Mouse Protection Act") | Life + 70; corporate works 95 years |

- **Eldred v. Ashcroft** (2003): the Supreme Court upheld the extension. Congress can set any "limited" term, even a very long one.
- The 1998 extension **froze the public domain for 20 years**: almost nothing new entered it from 1999 to 2018.
- *Steamboat Willie* (1928) finally entered the public domain on January 1, **2024**. Works from 1930 entered on January 1, 2026.

**The ethical critique:** extending terms for works **already created** can't encourage their creation. It transfers value from the public to current owners, which contradicts the Constitution's own prudential justification.

### Orphan works

A work still under copyright whose **owner can't be found or contacted** (dead author, defunct publisher, no records). Nobody can get permission, so nobody uses it, and old films, photographs and books decay unused, even though the owner probably wouldn't object.

Reform ideas:
- **Diligent-search safe harbor:** if you searched in good faith, you owe only reasonable compensation if the owner later appears (proposed in the U.S. Shawn Bentley Orphan Works Act, 2008, which passed the Senate but died in the House).
- **The EU Orphan Works Directive** (2012) lets libraries and archives digitize orphan works after a diligent search.
- **Registration or renewal formalities** so ownership stays traceable.
- **Shorter terms** or **extended collective licensing**.

### Creative Commons

Founded in 2001 by **Lawrence Lessig**. Lets creators keep copyright but grant permissions in advance with standard licenses, mixing these elements:
- **BY** (credit me) · **SA** (share-alike: derivatives must use the same license) · **NC** (non-commercial) · **ND** (no derivatives)
- **CC0** puts a work as close to the public domain as the law allows.

It's a middle path between "all rights reserved" and "no rights reserved."

---

## 5. Digital Reproduction and the Industry's Response

### Why digital changed everything

- **Perfect copies:** no quality loss, unlike tape.
- **Near-zero cost** to copy and distribute.
- **Global reach** through the internet.
- **Separation of content from medium:** the "book" or "CD" (the thing you owned) disappears; you have a file, or just access.

Traditional ownership was tied to a physical copy you could lend, resell (the **first-sale doctrine**) or keep. Digital copies are usually *licensed*, not sold, so those rights can vanish.

### Peer-to-peer networks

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

### Digital Rights Management (DRM)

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

### The Secure Digital Music Initiative (SDMI)

- Formed in **1998** by the recording industry and about 200 technology companies.
- Goal: a **digital watermarking** standard so compliant players would refuse to play unauthorized copies.
- In 2000 it ran a public **"Hack SDMI" challenge**. A Princeton team led by **Edward Felten** defeated the watermarks. When they tried to publish, SDMI and the RIAA threatened them under the DMCA, which caused a backlash.
- SDMI was effectively abandoned in **2001**.

**Why it failed:**
1. **The technology was weak**: the watermarks could be removed without noticeably degrading the audio.
2. **Billions of unprotected CDs** already existed, and MP3 was already the standard, so the protected format had nothing to offer.
3. **Consumers had no reason** to buy players that did *less*.
4. **Members' interests conflicted**: record labels wanted restrictions; hardware makers wanted to sell devices people liked.

### The Digital Millennium Copyright Act (DMCA, 1998)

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

### Content ID, YouTube monetization and freebooting

- **Content ID** (YouTube, 2007): rights holders upload reference files; YouTube automatically scans every upload for matches. The owner chooses to **block** the video, **track** it, or **monetize** it (run ads and take the revenue).
- It goes beyond what the DMCA requires and is far more common than formal takedowns.
- **Problems:** false matches (public-domain classical music, bird song, white noise), fair-use videos losing their revenue to whoever claims them, and bad actors claiming content they don't own.
- **Freebooting:** re-uploading someone else's video (often to Facebook or another platform) to collect the views and ad money. The original creator loses both income and credit, so it's infringement *and* plagiarism.

---

## 6. Software and Intellectual Property

### How software is protected

| Protection | Applied to software |
|---|---|
| Trade secret | Source code kept secret; employees sign NDAs. Lost if the code leaks or is reverse engineered |
| Copyright | Source and object code are "literary works." Protects the code, not the algorithm or idea |
| Patent | Protects a novel, non-obvious process. Controversial (see below) |
| Trademark | Product names and logos (Windows, Photoshop) |

### Software licensing

When you "buy" software, you usually buy a **license** under an **end-user license agreement (EULA)**. The EULA can forbid copying, reverse engineering, resale or use on more than one machine. It lets the vendor keep more control than copyright alone would give.

### Clean room development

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

### Proprietary vs. open-source software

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

### Software patents and patent trolls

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

## 7. AI and Intellectual Property

### Training AI on copyrighted works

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

### Should AI-generated works get copyright?

**Current U.S. position:** **no human author, no copyright.**
- *Thaler v. Perlmutter* (D.C. Cir., 2025): a work generated autonomously by an AI isn't copyrightable.
- The Copyright Office's *Zarya of the Dawn* decision (2023): the human-written text and arrangement of a comic were protected, the Midjourney images weren't.
- Copyright Office guidance (2025): prompts alone generally aren't enough; a human's creative **selection, arrangement or modification** of AI output can be protected.

**Arguments for protection:** encourages investment in AI creative tools; human effort goes into prompting and curating.
**Arguments against:** copyright's purpose is to give *humans* an incentive, and a machine needs none; it would let companies flood and fence off the creative commons; authorship implies responsibility and intent.

### Consumer-generated data

Companies train AI and target marketing on users' posts, photos, reviews, voice and behavior, often based on broad **terms of service** few people read. Backlash examples: Zoom's 2023 terms change and Adobe's 2024 terms change, both of which users read as permitting training on their content and which the companies then clarified or walked back.

**Responsibilities:** clear, specific **informed consent** (opt-in rather than buried opt-out); transparency about what's used and how; real **opt-outs**; data minimization; not using private content without permission; sharing value with contributors. A Kantian would say burying consent in fine print treats users merely as means.

---

## 8. The ACM Code of Ethics on Intellectual Property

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

## Key Terms Glossary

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

## One-Page Summary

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
