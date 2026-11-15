---
course: CS304
chapter: 4
topic: Intellectual Property
source: Chapter 4 Review Questions (instructor handout)
tags: [CS304, ethics, intellectual-property, exam-prep]
---

# CS304 Ch4 Prep: Intellectual Property

**Covers:** Quinn Chapter 4 (Intellectual Property)
**Source:** Chapter 4 Review Questions (instructor handout), all 24 questions in the handout's order, plus a key-term drill
**Read first:** [[CS304 Ch4 Review]] explains everything referenced here.

> [!tip] How to use this note
> Every answer is hidden in a collapsed callout. Answer out loud or on paper **before** you expand it. For ethics essay questions, a strong answer has three parts: **define** the concept, **give an example or case**, and **evaluate** it with at least one ethical theory ([[Kantianism]], [[Act Utilitarianism|utilitarianism]], [[Social Contract Theory|social contract]], [[Virtue Ethics|virtue ethics]]). Tag anything you miss with `#review`.

---

## Foundations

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

## Copying, Fair Use and Clean Rooms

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

## The Four Protections and Digital Reproduction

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

## AI, Clean Rooms and Software Models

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

## Fair Use, the ACM Code and Corporate Responsibility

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

## Key Terms Drill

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

## Exam Traps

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

## Self-Test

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
