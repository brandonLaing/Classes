---
course: CS304
chapter: 8
topic: Computer Reliability
source: Chapter 8 Review Questions (instructor handout)
tags: [CS304, ethics, reliability, algorithmic-bias, exam-prep]
---

# CS304 Ch8 Prep: Computer Reliability

**Covers:** Quinn Chapter 8 (Computer Reliability)
**Source:** Chapter 8 Review Questions (instructor handout), all 21 questions in the handout's order, plus a key-term drill
**Read first:** [[CS304 Ch8 Review]] explains everything referenced here.

> [!tip] How to use this note
> Every answer is hidden in a collapsed callout. Answer out loud or on paper **before** you expand it. For ethics essay questions, a strong answer has three parts: **define** the concept, **give an example or case**, and **evaluate** it with at least one ethical theory ([[Kantianism]], [[Act Utilitarianism|utilitarianism]], [[Social Contract Theory|social contract]], [[Virtue Ethics|virtue ethics]]). Tag anything you miss with `#review`.

---

## Reliability and Classic Failures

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

## Bias, Automation and Responsibility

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

## Key Terms Drill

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

## Exam Traps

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

## Self-Test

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
