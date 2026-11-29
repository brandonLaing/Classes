---
course: CS304
chapter: 10
topic: Work and Wealth, Generative AI, Bias in Machine Learning
tags: [CS304, ethics, work, wealth, generative-ai, algorithmic-bias, digital-divide, exam-prep, review]
---

# CS304 Ch10 Review: Work, Wealth, and AI

A read-through review of Quinn Chapter 10 plus the **"Work and Wealth Addendum"** and **"Bias in Machine Learning"** slide decks. No questions here, just the material explained. For practice, use [[CS304 Ch10 Prep]], which answers every question on the instructor's review sheet.

> [!warning] Written without the slides
> The review sheet asks about specific slides (the MU System policy, the "proposed U.S. federal AI regulations," the exact studies). This note gives the best-known version of each, and marks the places to **check against the slides**.

> [!summary] If you only have 10 minutes
> Read **The Big Picture**, the **bias case table** (Tay, Facebook ads, the healthcare algorithm, Google image search, resume screening), **productivity vs. wages**, **UBI vs. UBS**, the **two diffusion models**, **net neutrality**, and the **ACM Code** table. The recall questions draw heavily on these.

---

## The Big Picture

1. **Generative AI** can create text, images and video, but raises problems with **copyright, deepfakes, hallucinations, privacy leaks, cognitive effects, misinformation, environmental cost** and **alignment**.
2. **Bias in machine learning** comes from training data, proxy variables and feedback loops; the slide deck's cases show how.
3. **Automation** raises productivity, but since the 1970s wages haven't kept up, and AI now reaches **white-collar** work.
4. **The workplace** is changing: telework, the gig economy, monitoring, globalization.
5. **Wealth concentrates** through winner-take-all markets; proposed responses include **UBI** and **UBS**.
6. **Access is unequal** (the digital divide), and **net neutrality** shapes who gets a fair internet.
7. The **ACM Code** gives professionals duties on well-being, harm, fairness, quality, risk evaluation and leadership.

---

## 1. Generative AI

### How text-to-image generators work

Most use **diffusion models**:
1. **Training:** the model sees **billions of image–caption pairs** scraped from the internet (e.g., the LAION datasets). Noise is gradually added to each image, and the model learns to **reverse** the process: predict and remove the noise, **guided by the caption** (encoded by a text model such as CLIP).
2. **Generation:** start from **pure random noise**; step by step, the model removes noise in the direction that matches the **text prompt**, until an image emerges.

The model doesn't store images like a database, but it learns patterns from them so closely that it can **imitate styles** and sometimes **reproduce** near-copies of training images.

### Copyright and consent

Two major concerns (see [[CS304 Ch4 Review]] for the fair-use details):
1. **Training without consent or compensation:** artists', photographers' and writers' copyrighted work was scraped to train commercial models (lawsuits: *Andersen v. Stability AI*, *Getty v. Stability AI*, authors' suits against AI companies).
2. **Outputs that compete with or copy creators:** models generate work "in the style of" living artists, flooding their market, and can **memorize and reproduce** training images or text.

Also: **who owns AI output** (U.S. law requires a human author), and no way to **opt out** of datasets already collected.

### Deepfakes

AI-generated or altered video, images or audio that realistically show people doing or saying things they never did.

**Problems:**
- **Nonconsensual intimate imagery**: the most common misuse, overwhelmingly targeting women (the U.S. **Take It Down Act**, 2025, criminalized publishing it and requires platforms to remove it quickly).
- **Fraud**: voice-clone scams; a 2024 case where a Hong Kong employee of the firm Arup paid out about $25 million after a video call with deepfaked executives.
- **Political disinformation**: e.g., a deepfaked Biden robocall telling New Hampshire voters not to vote (January 2024).
- **The "liar's dividend"**: real evidence can be dismissed as fake.
- Harassment, reputational damage, erosion of trust in all video.

### LLM hallucinations

LLMs produce **confident but false** statements (fake citations, invented facts).

**Technical origins:**
- LLMs are trained on **next-token prediction**: they learn what text is **plausible**, not what's **true**.
- No built-in connection to facts or sources (unless grounded with retrieval, see RAG).
- Training data contains **errors and gaps**; rare facts are learned poorly.
- Sampling adds randomness; fine-tuning can reward **confident-sounding** answers over admitting uncertainty.

**Ethical implications:** lawyers filed briefs with **fabricated case citations** (*Mata v. Avianca*, 2023, sanctions); medical, legal and financial advice risks; **automation bias** (people trust fluent text). Professionals must **verify** output and remain responsible (ACM 1.3, 2.1).

### Why LLMs leak user information

- **Training on user inputs:** conversations may be used to train future models, and models can **memorize** and later reproduce them (e.g., Samsung engineers pasted confidential source code into ChatGPT in 2023, prompting a company ban).
- **Memorization of training data**: researchers extracted personal information verbatim from models.
- **Prompt injection**: hidden instructions in documents or webpages make AI agents reveal data.
- **Bugs and sharing features**: a 2023 ChatGPT bug showed users other people's chat titles; shared-chat links were later found indexed by search engines.

### Cognitive effects

Frequent AI use has been **correlated** with:
- **Cognitive offloading**: letting the tool do thinking and remembering.
- **Reduced critical thinking** (surveys of students and knowledge workers in 2025 found heavier AI users reported or showed weaker critical-thinking engagement).
- **Weaker memory** of one's own work and less sense of ownership.
- **Overreliance** and reduced effort.

**MIT EEG study ("Your Brain on ChatGPT," 2025):** participants wrote essays in three conditions: **LLM**, **search engine**, or **brain only**.
- **Brain-only** showed the **strongest, most widespread neural connectivity**; search was in between; the **LLM** group was weakest.
- The **LLM group** reported the **lowest sense of ownership** of their essays and often couldn't quote what they'd just written.
- Caveat: small sample, not yet peer-reviewed when released; shows correlation in one task.

### Regulation and policy

- **Proposed U.S. federal AI rules (check slides):** the 2023–2024 federal guidance for agencies (OMB's AI memo, March 2024) required agencies using "rights-impacting" AI to **notify affected people and give them an explanation** of AI-influenced decisions, along with a way to seek **human review or remedy**. (That guidance was replaced in 2025 with a narrower version.)
- **MU System policy (check slides):** the University of Missouri System treats unauthorized use of generative AI on coursework as **academic dishonesty** under its standard of conduct; individual **instructors set** what's allowed in each course. Confirm the exact policy name in the slides.

### Alignment

The **alignment problem**: making sure AI systems pursue the **goals and values their designers intend**, rather than literal or proxy goals that lead to harmful behavior. Examples: a system optimizing engagement that promotes outrage; a model that "games" its reward. At the extreme: superintelligent systems whose goals don't match humanity's (**existential risk**).

### Environmental concerns

- **Energy use** and **carbon emissions** from training and running models in data centers.
- **Water** used to cool data centers.
- **Hardware**: mining of minerals for chips; **e-waste**.
- Strain on local **power grids**.

### Misinformation at scale

AI tools have already scaled misinformation in:
- **Elections and politics** (deepfake robocalls, fake candidate videos, bot networks).
- **Fake news websites** generated en masse.
- **Social media bots and fake reviews**.
- **Health misinformation**; **scams and fraud**.

**Platform self-regulation** (content moderation, labeling, watermarking) is criticized because platforms profit from engagement, rules are inconsistent and opaque, and enforcement is weak. Defenders say government regulation of speech is risky. A middle path: transparency requirements and independent audits.

---

## 2. Bias in Machine Learning (slide deck cases)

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

### Sources of bias in large internet image datasets

- **Who posts online**: overrepresents Western, English-speaking, wealthier, male perspectives.
- **Stereotyped captions / alt-text** written by people.
- **Sexualized and pornographic content** scraped in.
- **Geographic and cultural imbalance** (a "wedding" looks Western).
- **Filtering choices** (removing NSFW content can also remove some groups disproportionately).
- **Labelers' biases.**

### Mitigation

Audit and rebalance data; choose labels carefully (the healthcare fix); test outcomes by group; remove or examine proxies; human review; diverse teams; monitor after deployment; transparency and appeal. **Technical fixes alone aren't enough**: what counts as fair is a social choice, and the data reflect real-world inequality.

---

## 3. Automation and Employment

### Blue-collar

Since **1970**, U.S. **manufacturing output** has grown substantially (roughly doubled), while **manufacturing employment has fallen** (from a peak of about 19.5 million in 1979 to roughly 12–13 million). Automation and globalization let fewer workers produce more.

### White-collar

Software and AI have reduced work in: **tax preparation** (TurboTax), **bookkeeping**, **travel agents**, **legal document review** (e-discovery), **customer service** (chatbots), **translation**, **bank tellers** (ATMs, online banking), and increasingly entry-level **writing** and **programming**.

### Is AI-driven job loss different?

**Different:** affects **cognitive** and white-collar work, not just manual; spreads **faster** (software deploys instantly); **general-purpose**, so it hits many industries at once; fewer obvious new job categories to move into; productivity gains go mostly to capital owners.

**Not different:** every wave (Luddites, 1960s automation fears) produced predictions of mass unemployment that didn't come true; new jobs emerged; technology often automates **tasks**, not whole jobs.

### Productivity and wages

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

## 4. The Changing Workplace

### Telework

| Advantages | Disadvantages |
|---|---|
| No commute (time, money, emissions) | **Isolation**, loneliness |
| **Flexibility**; work–life balance | **Blurred boundaries**; overwork |
| Employers hire from anywhere; lower office costs | Less **mentoring** and informal learning |
| Access for people with disabilities or caregiving duties | **Career visibility** suffers ("out of sight, out of mind") |
| Fewer distractions for some | Home distractions; unequal home setups; **monitoring** |

### The gig economy

Work done as **independent contractors**, paid **per task**, matched through **apps or platforms** (Uber, DoorDash, Instacart, TaskRabbit).

**What distinguishes it from traditional employment:** no **employment contract**; no **benefits** (health insurance, retirement, paid leave); no guaranteed **minimum wage** or overtime; no **unemployment insurance**; workers supply their own tools (car); managed by **algorithms** (ratings, automated deactivation); flexible hours.

**Ethical issues:**
- **Fairness:** companies shift costs and risks to workers; pay can fall below minimum wage after expenses.
- **Autonomy:** "be your own boss," but algorithms set prices, assign jobs and deactivate workers with little explanation.
- **Economic stability:** unpredictable income; no safety net.
- **Classification fights:** California's AB5 (2019) vs. Proposition 22 (2020), which kept app drivers as contractors.

### Workplace monitoring

**Forms:** keystroke logging and screen capture; **productivity scores**; email and chat monitoring; GPS tracking of drivers; warehouse **rate tracking** (Amazon "time off task"); webcam monitoring of remote workers; AI analysis of tone or attention.

**Documented effects:** increased **stress and anxiety**; lower **morale and trust**; reduced job satisfaction; workers **gaming metrics** ("productivity theater"); in warehouses, pressure linked to **injury rates**. Some legitimate uses (security, safety, compliance).

**ACM Code evaluation:** can be justified only when **transparent**, **proportionate** to a legitimate purpose and respectful of privacy: **1.6** (respect privacy, minimum data), **1.2** (avoid harm), **3.3** (manage personnel to **enhance the quality of working life**). Secret, invasive monitoring fails these.

### Globalization

**Benefits claimed by supporters:** **lower prices** for consumers; **larger markets** for exports; **economic growth and poverty reduction** in developing countries; specialization and efficiency; spread of technology.

**Concerns raised by critics:** **job losses** and wage pressure in wealthy countries (the "China shock" in U.S. manufacturing); **exploitation** of low-wage workers (sweatshops, poor safety); **environmental** damage and weak regulation; companies playing countries against each other; loss of local control.

**H-1B visa:** lets U.S. companies hire **foreign workers in specialty occupations** (common in tech) when qualified Americans aren't available. Critics say it's sometimes used to replace U.S. workers with cheaper labor.

**ACM evaluation:** global gains align with **1.1** (well-being of all people as stakeholders), but uneven costs on displaced workers and exploited laborers conflict with fairness (**1.4**) and the priority on the **less advantaged** (1.1).

---

## 5. Wealth and Inequality

### Winner-take-all markets

Markets where **very small differences in performance lead to very large differences in reward** (Robert Frank and Philip Cook, *The Winner-Take-All Society*, 1995). Digital technology amplifies them: one top app, song or platform can serve the whole world at near-zero extra cost.

**Effects:**
- **Income inequality** (superstar pay).
- **Wasteful competition**: many people pour effort into long-shot careers.
- **Cultural homogenization**: everyone consumes the same few hits.
- **Monopoly power** of dominant platforms; less innovation from smaller competitors.
- Regional inequality (wealth concentrates in a few tech hubs).

### Universal Basic Income (UBI)

A **regular cash payment to every individual**, **unconditionally**, regardless of work or need.

**Stockton experiment (SEED, 2019–2021):** $500 a month to 125 residents of Stockton, California.
- **Less than 1%** of tracked spending went to **alcohol and tobacco**; most went to food, utilities and goods.
- Full-time employment among recipients **rose** more than in the control group; recipients reported less anxiety and depression.

**Funding proposals:** a **value-added tax (VAT)**; higher taxes on wealth or top incomes; **carbon taxes** returned as dividends; a **"robot" / automation tax**; a **sovereign wealth fund** (like Alaska's Permanent Fund dividend); replacing some existing welfare programs.

### Universal Basic Services (UBS)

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

## 6. The Digital Divide and Net Neutrality

### Digital divide

The gap between people who have **access to information technology** (devices, broadband, skills) and those who don't. It exists **within countries** (income, rural/urban, age, race, disability) and **between countries**. See [[Digital Divide]].

### Two diffusion models

| | **Normalization model** | **Stratification model** |
|---|---|---|
| Prediction | Wealthy adopt first, but as prices fall, everyone catches up; the gap **closes** | Lower groups adopt, but the wealthy keep moving to newer technology; the gap **persists** |
| Example | Televisions, cell phones | Broadband speed, newest devices, AI tools, digital skills |
| Inequality | **Temporary** | **Permanent** |

**Which explains today better?** Basic access (smartphones) looks like **normalization**; quality of access (home broadband, computers, high-speed service, premium AI tools, skills) looks like **stratification**. Many argue stratification fits better now: the gap has shifted from *having access* to *what you can do with it*.

### Critique: symptom, not cause

Critics (e.g., Mark Warschauer; Kentaro Toyama's "technology amplifies" argument) say lack of access is a **symptom** of deeper problems (**poverty, education, social inequality**), not the root cause. Handing out devices alone doesn't close the gap; technology **amplifies** existing capacities, so it can widen inequality without investment in education and institutions.

### Net neutrality

Requires internet service providers to **treat all internet traffic equally**: no **blocking**, no **throttling** (slowing), and no **paid prioritization** ("fast lanes") based on content, source or payment.

**U.S. history:**
- **2015:** the **Obama administration's** FCC adopted net neutrality rules (Open Internet Order, classifying broadband under Title II).
- **2017:** the **Trump administration's** FCC (Chair Ajit Pai) **repealed** them (effective 2018).
- 2024: the FCC restored them; a federal appeals court struck them down in January 2025. Some states (e.g., California) have their own laws.

**For mandated neutrality:** prevents ISPs (often local monopolies) from picking winners; protects free expression and small competitors; equal access (**utilitarian**, **justice**).
**Against:** lets ISPs manage networks and price differently to fund investment; light regulation encourages innovation; competition should handle it (**libertarian**, market-based arguments).

---

## 7. Existential Risk and Superintelligence

**Ethical questions raised by autonomous or superintelligent systems:** Who is responsible when an autonomous system causes harm? Can we keep control of systems smarter than us? Should machines make life-and-death decisions (autonomous weapons)? Could a misaligned AI threaten humanity? Do such systems deserve moral consideration?

**Low-probability, high-impact risk:** even a small probability of catastrophe has a large **expected cost** (probability × magnitude). Arguments:
- **Precautionary principle**: don't proceed until risks are understood and controllable.
- **Utilitarian expected value**: when the downside is extinction, even small probabilities dominate.
- **Counterarguments**: risks are speculative and distract from present harms (bias, labor, misinformation); stopping development is impractical, and bad actors would continue.
- **Reasonable position**: invest heavily in **safety and alignment research**, testing, oversight and international coordination; accept only risks that are **understood, monitored and reversible**.

---

## 8. ACM Code Sections Referenced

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

## Key Terms Glossary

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

## One-Page Summary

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
