---
course: CS304
chapter: 10
topic: Work and Wealth, Generative AI, Bias in Machine Learning
source: Chapter 10 Review (instructor handout, incl. "Work and Wealth Addendum" and "Bias in Machine Learning" slides)
tags: [CS304, ethics, work, wealth, generative-ai, algorithmic-bias, exam-prep]
---

# CS304 Ch10 Prep: Work, Wealth, and AI

**Covers:** Quinn Chapter 10 plus the "Work and Wealth Addendum" and "Bias in Machine Learning" slide decks
**Source:** Chapter 10 Review (instructor handout): all recall, ACM Code and challenge questions in the handout's order
**Read first:** [[CS304 Ch10 Review]] explains everything referenced here.

> [!tip] How to use this note
> Every answer is hidden in a collapsed callout. The **recall** questions are short-answer; the **challenge** questions are essay-style (define, give an example, evaluate with a theory). Items marked ⚠️ depend on slides this note was written without, so check them against the slides.

---

## Recall: Generative AI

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

## Recall: Bias in Machine Learning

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

## Recall: Work and Wealth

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

## ACM Code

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

## Challenge Questions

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

## Exam Traps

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
