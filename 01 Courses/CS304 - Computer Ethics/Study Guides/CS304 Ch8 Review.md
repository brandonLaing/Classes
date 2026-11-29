---
course: CS304
chapter: 8
topic: Computer Reliability
tags: [CS304, ethics, reliability, safety, algorithmic-bias, exam-prep, review]
---

# CS304 Ch8 Review: Computer Reliability

A read-through review of Quinn Chapter 8. No questions here, just the material explained. For practice, use [[CS304 Ch8 Prep]], which answers every question on the instructor's review sheet.

> [!summary] If you only have 10 minutes
> Read **The Big Picture**, **Therac-25** (race condition and responsibility), **Boeing 737 MAX / Tesla / Uber**, the **three types of bias**, and the **fairness metrics** table. Most questions build on those.

---

## The Big Picture

1. **Errors come from data, software and systems.** Bad data entry, bad retrieval, buggy code and badly designed systems all cause harm.
2. **Famous failures** (Therac-25, Ariane 5, Patriot, AT&T, Denver) show recurring causes: reused code in a new context, missing hardware safeguards, overconfidence, poor testing, schedule pressure.
3. **Moral responsibility** requires a **causal** link and a **mental** condition (intent or negligence), and it can be shared.
4. **Automation in vehicles and aircraft** (Tesla, Uber, Boeing) adds the question of how humans and machines share control.
5. **Algorithmic bias** is a reliability failure too: systems that work worse, or unfairly, for some groups. Fairness has competing definitions that can't all be satisfied at once.
6. The **ACM Code** requires professionals to avoid harm, evaluate risks thoroughly, and take extra care with ML systems.

---

## 1. Reliable Software and Everyday Errors

### What reliable software is

**Reliable software** does what it's supposed to do, consistently, under expected and unexpected conditions. Characteristics:

| Reliable | Unreliable |
|---|---|
| Correct output for valid input | Wrong results, crashes |
| **Robust**: handles bad input and unusual conditions without failing | Breaks on unexpected input |
| Consistent over time and load | Intermittent failures (race conditions, memory leaks) |
| **Fails safely** | Fails silently or dangerously |
| Tested, documented, maintainable | Untested edge cases, poor error messages |

**"Die gracefully":** when software does fail, it should fail in a way that **minimizes harm**: move to a **safe state** (fail-safe), **save data** and avoid corruption, **tell the user clearly** what happened, and allow recovery. Example: a radiation machine that refuses to fire when uncertain, rather than firing at full power.

### Data-entry and data-retrieval errors

- **Data-entry errors:** wrong information typed or loaded into a system.
- **Data-retrieval errors:** correct data retrieved for the wrong person or misinterpreted.
- **Examples:**
  - **Florida 2000** felon-purge list wrongly flagged thousands of eligible voters (many Black) because of loose name matching: **disenfranchised voters**.
  - **NCIC** errors leading to **false arrests**: Terry Dean Rogan was arrested repeatedly after an impostor used his identity and the records weren't corrected.
  - Mistaken identity from shared names.

### Software and billing errors

Bugs that send wrong bills, payments or notices: utility bills for millions of dollars, benefit systems wrongly cutting off payments, government systems issuing false fraud accusations (Michigan's MiDAS unemployment system, ~93% error rate in fraud findings; the UK Post Office Horizon scandal, where faulty accounting software led to hundreds of wrongful prosecutions of subpostmasters).

---

## 2. Notable System Failures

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

## 3. Therac-25

### Background

- Built by **Atomic Energy of Canada Limited (AECL)**; successor to the Therac-6 and Therac-20.
- Could deliver a **low-power electron beam** or a **high-power X-ray beam** (which needed a metal target and flattener in the beam path).
- Earlier models had **hardware interlocks** that physically prevented dangerous configurations. The Therac-25 **removed them** and relied entirely on **software**.

### The race condition

A **race condition** happens when a system's behavior depends on the **timing** of concurrent tasks, so an unlucky ordering produces a wrong result.

**In the Therac-25 (Tyler, Texas, 1986):**
1. The operator typed **"X"** (X-ray mode), then quickly noticed the mistake and edited it to **"E"** (electron mode).
2. If the edit was done **within about 8 seconds**, the data-entry task recorded the change, but the task that sets the **magnets** had already started using the old values and **didn't notice** the edit.
3. Result: the machine delivered the **high-power beam without the target in place**, an enormous overdose.
4. The screen showed a cryptic **"Malfunction 54"**, and operators, used to frequent harmless error messages, pressed **P** to proceed.

Only **fast, experienced operators** triggered it, which made it hard to reproduce. A second bug (**Yakima**, 1987): a one-byte counter incremented on each pass and **rolled over to zero** every 256th time, skipping a safety check.

### Causes: software design and management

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

### Moral responsibility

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

## 4. Automation: Tesla, Uber and Boeing

### SAE levels of driving automation

| Level | Name | Human role |
|---|---|---|
| 0 | No automation | Drives |
| 1 | Driver assistance (adaptive cruise *or* lane keeping) | Drives, monitors |
| 2 | Partial automation (both together; Tesla Autopilot) | **Must monitor constantly** and be ready instantly |
| 3 | Conditional automation | Doesn't need to monitor, but **must take over when asked** |
| 4 | High automation (within a defined area) | Not needed in that area |
| 5 | Full automation | Not needed anywhere |

**The hand-off problem:** humans are bad at supervising automation. When the system handles most driving, attention drifts (automation complacency), and when it suddenly hands control back, the driver may need several seconds to regain awareness, which may be too late. Level 3 depends on exactly this handoff.

### Tesla Autopilot

- A **Level 2** system: drivers must keep hands on the wheel and watch the road. Marketing names "**Autopilot**" and "**Full Self-Driving**" suggest more.
- **Fatal crashes:** Joshua Brown (2016, Florida: car drove under a tractor-trailer the system didn't recognize); Walter Huang (2018, California: hit a highway barrier).
- **Ethical issues:**
  - **Misleading marketing** encourages overreliance.
  - **Weak driver monitoring** (originally steering-wheel torque only); NHTSA forced a recall of ~2 million vehicles in late 2023 to strengthen it.
  - **Beta testing on public roads** with other drivers and pedestrians who didn't consent.
  - **Data practices:** Tesla quickly published selected crash-log details that emphasized driver fault; the NTSB removed Tesla from the Huang investigation (2018) for releasing information prematurely. In a 2025 Florida trial over a 2019 crash, a jury found Tesla partly liable after plaintiffs showed crash data existed that Tesla had said it couldn't find.
- **Transparency and accountability** require complete, timely data sharing with investigators, honest marketing and acknowledgment of system limits.

### Uber self-driving test vehicle (2018)

- **March 18, 2018, Tempe, Arizona:** an Uber test vehicle killed **Elaine Herzberg**, walking a bicycle across the road. First pedestrian killed by a self-driving car.
- The system **detected her about 6 seconds** before impact but repeatedly **misclassified** her (vehicle, bicycle, other) and didn't predict her path.
- Uber had **disabled the Volvo's built-in automatic emergency braking** in autonomous mode, and its own system **suppressed emergency braking** (about a 1-second delay) to avoid **false positives** (erratic braking for harmless objects). It relied on the **safety driver** to intervene, but didn't alert her.
- Uber had reduced to **one safety driver** instead of two; she was watching video on her phone.
- **NTSB (2019):** cited Uber's inadequate safety culture and oversight, the driver's distraction, and Arizona's lax regulation. The driver later pleaded guilty to endangerment; Uber wasn't criminally charged and sold its self-driving unit in 2020.

### Boeing 737 MAX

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

### Common factors across Tesla, Uber and Boeing

- **Competitive and schedule pressure** shaping safety decisions.
- **Overconfidence in software**, removing or weakening backups (single sensor, disabled braking, hardware interlocks in Therac-25).
- **Humans as the last line of defense**, set up to fail (unaware of MCAS, distracted safety driver, overtrusting Autopilot drivers).
- **Poor transparency** with users, regulators and investigators.
- **Weak or captured regulation.**
- **Lessons:** redundancy; design for real human behavior; honest communication; independent oversight; engineers speaking up.

---

## 5. Algorithmic Bias

### How it arises: Friedman and Nissenbaum's three types

| Type | Source | Example |
|---|---|---|
| **Preexisting bias** | Comes from **society**: prejudices in people, institutions or historical data | A hiring model trained on past (mostly male) hires learns to prefer men |
| **Technical bias** | Comes from **technical constraints or design choices** | Ranking results alphabetically or by a proxy variable; cameras calibrated for lighter skin |
| **Emergent bias** | Arises **later**, when the system is used in a new context or with new users | A system designed for one population deployed on another; a chatbot learning from hostile users |

### COMPAS and predictive policing

- **COMPAS** predicts a defendant's risk of reoffending; used in sentencing and bail decisions.
- **ProPublica (2016)** found Black defendants who didn't reoffend were nearly **twice as likely** to be labeled high risk as white defendants (false positives), while white defendants who did reoffend were more often labeled low risk.
- The vendor (Northpointe) replied that scores were equally **accurate (calibrated)** for both groups. Both were true, which led to the fairness-impossibility results.
- **Predictive policing** sends officers where past arrests occurred; more police there produce more recorded crime, which "confirms" the prediction: a **feedback loop** that over-polices minority neighborhoods.

### Fairness metrics

| Metric | Requires | Intuition |
|---|---|---|
| **Demographic parity** | Same **rate of positive predictions** for each group | Equal outcomes |
| **Equality of opportunity** | Same **true positive rate** for each group (qualified people are equally likely to be approved) | Equal chance for the deserving |
| **Equalized odds** | Same **true positive rate and false positive rate** for each group | Equal error rates both ways |

**Can a system satisfy all three?** Generally **no**. When the **base rates** (actual rates of the outcome) differ between groups, it's mathematically impossible to satisfy demographic parity together with equalized odds, or equalized odds together with calibration, except with a perfect classifier. Designers must **choose** which fairness matters most for the context, which is an ethical choice, not just a technical one.

### Mitigation

- **Technical:** audit training data for representation; remove or examine **proxy variables** (ZIP code for race); fairness constraints in training; test error rates by group; continuous monitoring after deployment.
- **Ethical/organizational:** diverse teams; stakeholder input; transparency about how decisions are made; human review and appeal; independent audits; not deploying when harms can't be controlled.

---

## 6. Professional Responsibility and the ACM Code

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

## 7. Utilitarianism and "Fine-Tuning" Wrongdoing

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

## Key Terms Glossary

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

## One-Page Summary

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
