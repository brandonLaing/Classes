# CS461 Program 2 — Understand It and Explain It (video guide)
*Genetic algorithm activity scheduler · Python + NumPy + plotext · code in `Program 2 - Genetic Algorithm/` · run with `python main.py`*

**How to use this note**
1. Read Parts 1–3 once, top to bottom, to understand the program.
2. Use Part 4 to find the code to show on screen.
3. Record from Part 5, the video plan with scripts for each graded question.
4. Part 6 is a 60-second summary to practice out loud. Part 7 has likely follow-up questions. The appendix has the fine print.

All numbers below come from the real run (`RANDOM_SEED = 461`).

---

## Part 1 — The big picture
### The problem
- The SLA has **11 activities** to schedule: SLA101A/B, 191A/B, 201, 291, 303, 304, 394, 449, 451.
- Each activity needs **3 choices**:
  - a **room**: 9 options
  - a **time**: 6 options, 10 AM–3 PM
  - a **facilitator**: 10 options
- That's 9 × 6 × 10 = 540 options per activity, and 540¹¹ ≈ 10³⁰ possible schedules. Trying them all is impossible.
- There's no single "correct" schedule, only better and worse ones. A **fitness score** from the rubric says how good a schedule is.

### What a genetic algorithm does, in one sentence
> Start with lots of random schedules, let the better ones "breed" more often, mix their parts, add a few random changes, and repeat. The population gets better generation after generation.

### The vocabulary, mapped to this project
| GA term | In this project |
|---|---|
| Individual / chromosome | one full schedule (11 activities × room/time/facilitator) |
| Gene | one choice, e.g. "SLA303's room" (33 genes per schedule) |
| Population | 500 schedules |
| Fitness | rubric score (higher is better, max possible 12.5) |
| Selection | pick parents, with better schedules picked more often (softmax) |
| Crossover | a child takes each activity's choices from one parent or the other |
| Mutation | a gene randomly changes (rate starts at 1%) |
| Generation | one round of select → crossover → mutate → score |

### The whole program in 6 steps (`main()` → `genetic_algorithm.run()`)
1. Make 500 completely random schedules (generation 0).
2. Score them all.
3. Build the next generation: pick parents → crossover → mutate → keep the 2 best old ones.
4. Print best / average / worst / improvement % / mutation rate.
5. If the average stops improving, halve the mutation rate (while that keeps helping).
6. Repeat from step 2 until at least 100 generations have run and the average improves less than 1%. Then print the best schedule, save it to `schedule_output.txt`, and draw the chart.

---

## Part 2 — How a schedule is scored (with worked examples)
### The rubric, grouped
**Per activity** (each activity starts at 0):
| Rule | Score |
|---|---|
| Another activity in the same room at the same time | −0.5 |
| Room too small | −0.5 |
| Room > 3× enrollment | −0.4 |
| Room > 1.5× enrollment | −0.2 |
| Room fits well | +0.3 |
| Preferred facilitator | +0.5 |
| "Other" listed facilitator | +0.2 |
| Anyone else | −0.1 |
| Facilitator has only this activity in this time slot | +0.2 |
| Facilitator double-booked in this slot | −0.2 |
| Facilitator has > 4 activities total | −0.5 |
| Facilitator has < 3 activities (Tyler: no penalty if < 2) | −0.4 |
| Facilitator in back-to-back slots, one room in Roman/Beach and the other not | −0.4 |

**Per schedule** (the SLA101 / SLA191 rules):
| Rule | Score |
|---|---|
| The two 101 sections > 4 hours apart | +0.5 |
| The two 101 sections in the same slot | −0.5 |
| The two 191 sections, same two rules | +0.5 / −0.5 |
| A 101 and a 191 section back-to-back | +0.5 (−0.4 if exactly one is in Roman/Beach) |
| A 101 and a 191 section 1 hour apart (e.g. 10 & 12) | +0.25 |
| A 101 and a 191 section in the same slot | −0.25 |

**Schedule fitness = sum of the 11 activity scores + the 101/191 adjustments.**

### Worked example 1: a bad activity from a random generation-0 schedule
SLA303 (25 students) at 3 PM in Frank 119 (95 seats) with Richards:
| Check | Why | Score |
|---|---|---|
| Room clash | SLA201 is also in Frank 119 at 3 PM | −0.5 |
| Room size | 95 > 3 × 25 = 75, so way too big | −0.4 |
| Facilitator | Richards isn't on SLA303's list (Glen, Zeldin / Banks) | −0.1 |
| Slot load | Richards has nothing else at 3 PM | +0.2 |
| Total load | Richards has 4 activities, OK (3–4 has no penalty) | 0 |
| Back-to-back | Richards has nothing at 2 PM | 0 |
| **SLA303 total** | | **−0.8** |

That whole random schedule scored **−3.3**, which was the median of generation 0.

### Worked example 2: a perfect activity from the final schedule
SLA101A (40 students) at 12 PM in Loft 206 (55 seats) with Glen:
| Check | Why | Score |
|---|---|---|
| Room clash | none | 0 |
| Room size | 55 ≥ 40 and 55 ≤ 1.5 × 40 = 60 | +0.3 |
| Facilitator | Glen is preferred for SLA101 | +0.5 |
| Slot load | Glen has only this at 12 PM | +0.2 |
| Total load | Glen has 4, OK | 0 |
| Back-to-back | Glen's 11 AM and 1 PM rooms are Loft 206 and Slater 003, neither in Roman/Beach | 0 |
| **SLA101A total** | | **+1.0 (the max for one activity)** |

### Why 12.5 is the max
- 11 activities × 1.0 = 11.0.
- The 101/191 rules can add at most +1.5. Every combination of the four section times was checked.
- So the max is 11.0 + 1.5 = 12.5. The final schedule from seed 461 scored **12.0**: all 11 activities at +1.0, plus +1.0 from the 101/191 rules (one back-to-back pair and two "1 hour apart" pairs).

---

## Part 3 — One generation, step by step (`GeneticAlgorithm.step`)
### Step 1: Selection with softmax (`softmax`, `_select_parents`)
- Softmax turns scores into probabilities: `p = e^fitness / sum of all e^fitness`. Every schedule gets a chance, and better ones get exponentially more.
- **Generation 0** (scores from −10.2 to 1.5):
  - The best schedule (1.5) has p = 5.4%, so it's picked ~27 times out of ~500 parent picks.
  - The median schedule (−3.3) has p = 0.045%, so it's picked ~0.2 times.
  - The top 10 schedules get 29% of all picks. That's strong pressure toward the best.
- **Generation 50** (everyone is around 11–12):
  - The scores are close, so the probabilities are close: the best schedule has only 0.3%.
  - Selection becomes almost random among very similar schedules. This is why progress slows down (useful for video question iii).
- The code subtracts the max score before `exp()`. That prevents overflow and doesn't change the probabilities.

### Step 2: Crossover (`_crossover`)
- Each pair of parents makes **2 children**. For each activity, a coin flip decides which parent the first child takes that activity's room + time + facilitator from. The second child gets the opposite pick.
- Illustration:
```
              SLA101A   SLA101B   SLA191A   ...
Parent 1      P1's      P1's      P1's
Parent 2      P2's      P2's      P2's
coin flip     1         2         2
Child 1       P1's      P2's      P2's
Child 2       P2's      P1's      P1's
```
- An activity's three choices travel together, because they belong together. A room that fits SLA451 is only good *for* SLA451.
- The children are **copies**. The parents are never modified, as the PDF's programming note requires.

### Step 3: Mutation (`_mutate`)
- Every gene of every child gets a roll. With probability = the mutation rate, it's replaced by a random value from its own list (a random room, time or facilitator).
- At 1%: 498 children × 33 genes × 0.01 ≈ **164 changes per generation**, about 1 in 3 children.
- At 0.25%: ≈ 41 changes per generation.
- Mutation adds new ideas that weren't in any parent. Crossover can only mix what already exists.

### Step 4: Elitism, then score
- The 2 best schedules from the old generation are copied over unchanged. That guarantees the best score never goes down, which is why the "best" line on the chart never dips.
- The 498 children + 2 elites = the new generation of 500. All of them are scored, and the stats are recorded and printed.

### Step 5: Mutation-rate halving (`_adjust_mutation_rate`)
This is the PDF's note: *watch the fitness, cut the rate in half, keep cutting while it improves, until stable.*
1. **Levelled off** = the average improved < 1% since the last generation. The rate is halved.
2. At least 10 generations later (`GENERATIONS_BETWEEN_CUTS`), at the next level-off, the program checks whether the cut helped: the best went up, or the average rose ≥ 1%.
3. If it helped, it halves again. If not, the rate is **stable** and it stops cutting. `MAXIMUM_CUTS` (5) caps the number of cuts.

**What happened in the real run:**
| Gen | Event | Effect |
|---|---|---|
| 0–13 | rate 0.01; fast climb (avg −3.5 → 9.6) | exploring |
| 13 | levelled off → **0.01 to 0.005** | over the next 10 gens: avg 9.6 → 11.0, best 11.3 → 12.0 |
| 23 | levelled off → **0.005 to 0.0025** | avg stayed ~11.0, best stayed 12.0 |
| 33 | the cut didn't help → **rate stays 0.0025** | settling; the worst line rises and steadies |
| 100 | ≥ 100 gens, rate stable, avg improving < 1% → **stop** | final best 12.0 |

**Why lowering it helps:** early on, lots of mutation explores. Near a good answer, most random changes *break* a good schedule. Less mutation lets the population settle instead of being knocked back down.

### Step 6: When to stop (`should_stop`)
The run stops when all three are true: ≥ 100 generations, the rate is stable, and the average improved < 1% from the previous generation. The PDF asks for at least 100 generations and a 1% stop. There's also a 2000-generation safety cap.

---

## Part 4 — Code map (what to show on screen)
| Idea | File → function | What to point at |
|---|---|---|
| Settings | `main.py` top | `POPULATION_SIZE = 500`, `MUTATION_RATE = 0.01`, `MINIMUM_GENERATIONS = 100`, `GENERATIONS_BETWEEN_CUTS`, `MAXIMUM_CUTS` |
| Run order | `main.py` → `main()` | run → list rate changes → print/save schedule → `plot_fitness_history()` |
| Problem data | `scheduler/data.py` | `ACTIVITIES` (enrollment, preferred/other), `ROOMS`, `TIMES`, `FACILITATORS` |
| Room / facilitator rules | `data.py` → `room_size_score`, `facilitator_score` | the if-chains match the rubric line for line |
| Per-activity rules | `fitness.py` → `activity_scores` | one comment + one line per rubric rule |
| 101/191 rules | `fitness.py` → `section_adjustments` | the `gap == 1`, `gap == 2`, `gap > 4` checks |
| Random start | `genetic_algorithm.py` → `__init__` | three `random_generator.integers(...)` lines, `PCG64DXSM` |
| Selection | `genetic_algorithm.py` → `softmax`, `_select_parents` | `np.exp(fitness_scores - fitness_scores.max())`, `random_generator.choice(..., p=selection_probabilities)` |
| Crossover | `genetic_algorithm.py` → `_crossover` | `take_from_first_parent` coin flips, `np.where(...)` for the first child and the swapped version for the second |
| Mutation | `genetic_algorithm.py` → `_mutate` | `should_mutate = random < mutation_rate`, replaced with a random value |
| One generation | `genetic_algorithm.py` → `step` | select → crossover → mutate → elites → evaluate |
| Rate halving | `genetic_algorithm.py` → `_adjust_mutation_rate` | level-off check, `last_cut_helped` check, `maximum_cuts` |
| Stop rule | `genetic_algorithm.py` → `should_stop` | ≥ 100, stable, < 1% |

**How the code stores things** (worth one sentence in the video):
- Each schedule is three lists of 11 numbers (room index, time index, facilitator index).
- The whole population is three 500 × 11 NumPy arrays.
- `fitness.py` compares every pair of activities in every schedule at once with NumPy, instead of nested loops. Scoring a whole generation takes under a millisecond, and a full run takes a fraction of a second.

---

## Part 5 — Video plan (6 minutes + 1, 70 points)
**Before recording**
- Run `python main.py` once and keep that terminal open: the generation lines, the "Mutation rate changes" list, the schedule and the chart.
- Have `genetic_algorithm.py`, `fitness.py` and `main.py` open in your editor, zoomed in.
- Optional: run once with `MAXIMUM_CUTS = 0` (no halving) as a comparison for question v.

**Suggested timeline**
| Time | Section | Points |
|---|---|---|
| 0:00–0:40 | Intro + what the program does | — |
| 0:40–1:55 | i. A challenge | 15 |
| 1:55–3:25 | ii. The schedule | 20 |
| 3:25–4:10 | iii. Periods of no improvement | 10 |
| 4:10–5:15 | iv. Improvements | 15 |
| 5:15–6:00 | v. Mutation rate | 10 |

### 0:00 — Intro (show: terminal scrolling, then `step()`)
- "This program uses a genetic algorithm to schedule 11 SLA activities: room, time and facilitator."
- "It starts with 500 random schedules, scores them with the rubric, and each generation it selects parents with softmax, does crossover, mutates, and keeps the 2 best."
- "It ran 100 generations, and the best went from 1.5 to 12.0 out of a possible 12.5."

### i. A challenge (15 pts). Pick ONE and tell it as problem → attempt → fix → result
**Option A: scoring speed** (show: `activity_scores` in `fitness.py`)
- **Problem:** every generation scores 500 schedules, and many rules compare every pair of activities. That's 500 × 55 pairs × several rules, in Python loops, every generation.
- **Fix:** store the population as NumPy arrays and compare all pairs at once (`same_time_slot`, `same_room`, `same_facilitator` matrices). For example, a room clash is `(same_time_slot & same_room & ~same_activity).any(...)`.
- **Result:** a whole run takes well under a second, so I could test lots of settings.

**Option B: ambiguous rules in the PDF** (show: `data.py` and the Tyler line in `fitness.py`)
- The PDF says 7 rooms but lists 9. I used all 9.
- SLA449 lists Zeldin as both preferred and other. I counted it as preferred.
- The Tyler exception, "no penalty if < 2", is coded literally.
- "Facilitator consecutive slots, same rules as 101/191": I applied only the Roman/Beach distance penalty, because a bonus for every back-to-back facilitator would encourage stacking someone's whole day.

**Option C: when to cut the mutation rate** (show: `_adjust_mutation_rate`)
- The average wobbles from generation to generation, so a single noisy dip could trigger a cut.
- The fix: wait 10 generations after each cut, compare the average over 5 generations, and only keep cutting if the best rose or the average rose ≥ 1%.

### ii. The schedule (20 pts) (show: the printed schedule)
**What's good:**
- Every activity scores the max +1.0: no room clashes, no double-booked facilitators, every room fits, and every facilitator is a preferred one.
- SLA101A and SLA191A are back-to-back in the same building.

**What still looks odd:**
- **Glen has 4 activities, three back-to-back** (11 AM, 12 PM, 1 PM) with no break. The rubric only penalizes more than 4.
- **6 of 10 facilitators get nothing** (Lock, Zeldin, Uther, Richards, Shaw, Numen). The under-load penalty only applies to someone who has an activity, so an idle facilitator costs nothing. That's arguably unfair for a real organization.
- **The two SLA191 sections are exactly 4 hours apart** (11 AM & 3 PM), one hour short of the "more than 4 hours" bonus.
- **The two SLA101 sections are back-to-back** (12 & 1), so students can't choose very different times.
- **SLA191B is in a room exactly at capacity** (40/40). It's legal, but there's no slack.
- **A lot of Loft 206.** It hosts 3 activities, because 55 seats fits many of the 40–50 enrollments.

### iii. Periods of little or no improvement (10 pts) (show: the chart's flat region after ~gen 25)
- **What happens:** after ~20 generations the population is full of near-copies of one good schedule. Selection pressure fades (at gen 50 the best schedule has only a 0.3% pick chance versus 5.4% at gen 0), and crossover between near-copies makes near-copies.
- **Why it can't reach 12.5:** going from 12.0 to 12.5 needs several coordinated changes (moving multiple 101/191 sections), and one random mutation at a time can't climb there without getting worse first.
- **Ways to fix it:**
  - Raise the mutation rate when stuck, instead of only lowering it.
  - Add random newcomers ("immigrants") each generation, or restart from a fresh population.
  - Use a gentler selection (softmax with a temperature, or tournament selection) to keep diversity.
  - Use a bigger population. With 2000 instead of 500, 5 of 20 seeds hit 12.5 instead of 3 of 20.

### iv. How I'd improve the program or the fitness function (15 pts)
**Fitness function:**
- Penalize a facilitator having 3+ back-to-back activities.
- Spread the load: penalize unused facilitators, or reward a balanced number of activities per person.
- Add the PDF's optional rules: time-of-day preferences (Glen likes mornings, Tyler avoids them), room equipment (labs and projectors), and finer room-size scoring.
- Reward keeping two sections of the same course far apart, even if not "> 4 hours".

**Program:**
- Run several seeds in parallel and keep the best. Results ranged from 10.8 to 12.5 across 10 seeds.
- Add the diversity fixes from iii.
- When a mutation cut doesn't help, go back to the previous rate instead of keeping the lower one.

### v. Mutation rate (10 pts) (show: the `<-` lines and the "Mutation rate changes" list)
- "I started at 0.01, which the PDF gives. That's about one random change in every third child."
- "When the average levelled off at gen 13, the program cut the rate to 0.005. Over the next 10 generations the average went from 9.6 to 11.0 and the best from 11.3 to 12.0. So the cut helped."
- "At gen 23 it cut to 0.0025. That didn't help (the average stayed around 11.0 and the best at 12.0), so it stopped cutting there."
- "Impact: the worst line got much less jumpy after the cuts, because fewer good schedules were being broken by mutation."
- Optional: show a `MAXIMUM_CUTS = 0` run, which stays at 0.01 the whole time, for comparison.

---

## Part 6 — The 60-second explanation (practice out loud)
> "The goal is to schedule 11 activities, picking a room, a time and a facilitator for each, so the rubric score is as high as possible. There are about 10³⁰ possible schedules, so I used a genetic algorithm. It starts with 500 random schedules and scores each one: penalties for room clashes, wrong-size rooms, overloaded facilitators, and bonuses for preferred facilitators and good spacing of the SLA101 and 191 sections. Each generation, softmax turns the scores into probabilities, so better schedules become parents more often. Each pair of parents makes two children by taking each activity's choices from one parent or the other. Then each choice has a small chance to mutate to something random, and the two best old schedules are kept. When the average stops improving, the mutation rate is cut in half, so the population settles instead of breaking good schedules. After at least 100 generations, once the average improves less than 1%, it stops and prints the best schedule. My run went from 1.5 to 12.0 out of a possible 12.5."

---

## Part 7 — Likely questions, short answers
- **Why softmax?** The PDF requires it. It also keeps every schedule possible as a parent while strongly favoring the good ones.
- **Why 2 children per pair?** The PDF lets you choose. Two children keep both halves of each coin-flip mix, so nothing is thrown away.
- **Why keep the 2 best (elitism)?** So the best schedule can't be lost to bad luck. That's why the best line never drops.
- **Why pick facilitators from all 10, not just the preferred list?** The PDF says to use the lists for scoring only. That explores more, and lets the GA learn who's best.
- **What does "improve +36694%" at gen 3 mean?** The average went from about −0.006 to +2.0. Dividing by a number that close to zero makes a huge percentage. It's correct, just a quirk of percentages near zero.
- **Why did it stop at exactly 100?** The average had stopped improving long before. 100 is the PDF's minimum.
- **Same result every time?** Yes, with `USE_FIXED_SEED = True` and the same `RANDOM_SEED`. With `USE_FIXED_SEED = False`, every run is different, and the seed it used is printed.
- **What random generator?** NumPy's `PCG64DXSM`, which the PDF recommends.

---

## Appendix — Fine print
- **Interpretation choices:**
  - All 9 rooms are used (the PDF says 7 but lists 9).
  - SLA449's Zeldin counts as preferred.
  - Tyler's exception is literal (0–1 activities have no penalty; exactly 2 still gets −0.4).
  - For facilitator back-to-back slots, only the −0.4 Roman/Beach penalty is applied.
  - The 101/191 rules are counted once per pair, at the schedule level.
- **Improvement %** = (avg this gen − avg last gen) / |avg last gen| × 100.
- **plotext** must be version 5.3.2 (`pip install plotext==5.3.2`). Version 6 removed `plt.plot`.
- **Fixed or random seed:** `USE_FIXED_SEED = True` uses `RANDOM_SEED`, so the run is the same every time. `False` takes a fresh seed from the operating system each run. The seed is printed at the top and saved in `schedule_output.txt`, so you can repeat a good run by copying it into `RANDOM_SEED`.
- **Settings to experiment with:** `POPULATION_SIZE`, `MUTATION_RATE`, `GENERATIONS_BETWEEN_CUTS`, `MAXIMUM_CUTS`, `RANDOM_SEED`. `RANDOM_SEED = 467` reaches 12.5 with the default settings.
- **Files:** `main.py` (settings, output, chart), `scheduler/data.py` (problem data), `scheduler/fitness.py` (scoring), `scheduler/genetic_algorithm.py` (the GA).
