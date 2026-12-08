# CS461 Program 2 — Genetic Algorithm Scheduler: how it works
*Python 3 · NumPy · plotext. Code in project files: `CS461 Program 2/` (zip: `CS461_Program2.zip`). Built 2026-12-05.*

## 0. Status
- **Trimmed to only what the PDF requires** (Brandon's request, 2026-12-05). Removed:
  - unit tests
  - the GUI
  - optional scoring rules
  - constraint-violation counts
  - CSV and per-generation log files
  - PNG chart
  - building/facilitator groupings
  - crossover and temperature options
  - command-line flags
- **What's left, all required:**
  - random population (N = 500), fitness function, softmax selection
  - crossover with 2 children per pair, mutation
  - mutation-rate halving during the run
  - ≥ 100 generations + 1% stop rule
  - best/avg/worst/improvement printed every generation
  - schedule printed and written to a file
  - terminal fitness chart
- **Mutation-rate halving changed 2026-12-05.** It now happens *during a single run*, matching the PDF's note (see §6). It used to compare separate runs at 0.01 / 0.005 / 0.0025.
- **Verified:** the program runs. Its fitness function matched the previously tested one on 2,000 random schedules. Seed 461 now ends at fitness **12.0** (all 11 activities at +1.0, +1.0 from the SLA101/191 rules).
- Python, not C# like Program 1, because the PDF points at NumPy (`PCG64DXSM`) and plotext.
- **Still to do yourself:** run it on your PC, record the 6-minute video, submit the zip.

## 1. Run it
```
pip install -r requirements.txt
python main.py
```
- **Settings** are constants at the top of `main.py`: `POPULATION_SIZE`, `MUTATION_RATE` (starting rate), `ELITISM`, `MIN_GENERATIONS`, `MAX_GENERATIONS`, `IMPROVEMENT_THRESHOLD`, `CUT_SPACING`, `MAX_CUTS`, `SEED`, `OUTPUT_FILE`.
- **What it does:**
  1. runs the GA once, printing a line per generation (best, avg, worst, improvement %, current mutation rate), and marks each rate cut with `<-`
  2. lists the mutation-rate changes and the final rate
  3. prints the best schedule and writes it to `schedule_output.txt`
  4. draws the fitness chart in the terminal
- ⚠️ `plotext` is pinned to **5.3.2** because plotext 6.x removed `plt.plot`. If the chart errors, run `pip install plotext==5.3.2`.

## 2. Files
```
main.py               settings, run order, printing, terminal chart
scheduler/data.py     Appendix A: activities, rooms, times, facilitators -> lookup tables
scheduler/fitness.py  score a whole population at once (vectorized)
scheduler/ga.py       GeneticAlgorithm (init, step, mutation-rate halving, stop rule, run)
```
The GA never prints. It only records numbers (`GenStats`), and `main.py` decides what to show.

## 3. How a schedule is stored
- `alldiff` means each activity happens exactly once, so the only unknowns are **room, time, facilitator** per activity.
- One schedule = three int arrays of length 11: `rooms[a]`, `times[a]`, `facs[a]` (indices into `ROOMS`, `TIMES`, `FACILITATORS`).
- **The population is three `(N, 11)` arrays.** Row n is schedule n.
- **Times are slot indices 0–5 (10 AM … 3 PM)**, so `|t1 − t2|` is the gap in hours: 1 = consecutive, 2 = one hour between, > 4 = only 10 AM vs 3 PM.
- **Random init:** each gene comes from its own domain (`rng.integers(0, 9)` for rooms, etc.). Facilitators come from *all 10*, never just the preferred list (spec point 3: the lists are for scoring only).

## 4. The fitness function (`fitness.py`)
### Lookup tables (built once in `data.Rules`)
| Table | Meaning |
|---|---|
| `size_tbl[a, r]` | room-size score of activity a in room r: −0.5 too small, −0.4 if cap > 3× enrollment, −0.2 if > 1.5×, else +0.3 (check 3× **before** 1.5×) |
| `pref_tbl[a, f]` | +0.5 preferred, +0.2 other listed, −0.1 anyone else |

`size_tbl[arange(11), rooms]` then looks up every activity of every schedule in one step.

### Pair matrices: the vectorization trick
```python
same_time[n, i, j] = times[n, i] == times[n, j]     # shape (N, 11, 11)
same_room, same_fac  # same idea
gap[n, i, j] = |times[n,i] - times[n,j]|
```
Every "compare activity i with activity j" rule becomes boolean AND + a reduction over j:

| Rule | Code | Score |
|---|---|---|
| Room clash | `(same_time & same_room & ~eye).any(2)` | −0.5 |
| Facilitator count in this slot | `(same_fac & same_time).sum(2)` (includes itself) | ==1 → +0.2, else −0.2 |
| Facilitator total load | `same_fac.sum(2)` | > 4 → −0.5; < 3 → −0.4 (Tyler: none if < 2) |
| Facilitator back-to-back, one in Roman/Beach, other not | `(same_fac & gap==1 & rb_split).any(2)` | −0.4 |

`~eye` removes "activity i equals itself". No Python loop over the 500 schedules, so a generation scores in well under a millisecond.

### SLA101 / SLA191 rules (`special_scores`)
These are about *pairs* of activities, so each pair is counted **once** and added to the schedule total:
- 101A vs 101B and 191A vs 191B: gap > 4 → +0.5; same slot → −0.5
- each of the 4 (101x, 191y) pairs: gap 1 → +0.5 (and −0.4 if exactly one is in Roman/Beach); gap 2 → +0.25; gap 0 → −0.25

**Schedule fitness = Σ activity scores + special adjustments.**

### Interpretation choices (say these in the video)
- The PDF says "7 Rooms" but lists 9. All 9 are used.
- SLA449 lists Zeldin as both preferred and other, so preferred (+0.5) wins.
- Tyler is read literally: no under-load penalty if he has **0–1** activities. With exactly 2 he still gets −0.4.
- "Facilitator in consecutive slots → same rules as 101/191": only the −0.4 Roman/Beach penalty is applied. A +0.5 for every back-to-back facilitator would reward stacking one person's day.

### Max possible score
Each activity tops out at +1.0 (0.3 size + 0.5 preferred + 0.2 alone in slot), so 11.0 total. The special rules add up to +1.5 more, so **12.5** is the best seen across many long runs.

## 5. One generation (`GeneticAlgorithm.step`)
1. **Softmax** the fitness: `p = exp(f − max f) / Σ`. Subtracting the max avoids overflow and doesn't change p.
2. **Pick parent pairs** with `rng.choice(N, (pairs, 2), p=p)`.
3. **Uniform crossover, 2 children per pair:** each activity's whole (room, time, facilitator) comes from a random parent. Fancy indexing `arr[p1]` makes **copies**, so the parent arrays are never modified (the spec's programming note).
4. **Mutate** the new pool only: every gene independently, with probability λ, gets a random value from its domain.
5. **Elitism 2:** the 2 best parents are copied over unchanged, so the best fitness never drops.
6. The new pool becomes the population, it is scored, and `GenStats` (best, avg, worst, improvement %, mutation rate) is recorded.
7. `_adjust_mutation_rate()` decides whether to halve the rate for the next generation (§6).

**RNG:** `np.random.Generator(np.random.PCG64DXSM(seed))`, as the PDF suggests. The same seed gives an identical run.

### Stop rule
`generation ≥ 100 and rate is stable and improvement% < 1%`, where `improvement% = (avg_g − avg_{g−1}) / |avg_{g−1}| × 100`.
- A negative change also counts as < 1%.
- The average flattens well before gen 100, so runs stop at exactly 100.
- There's also a 2000-generation safety cap.

## 6. Mutation-rate halving during the run (`_adjust_mutation_rate`)
**What the PDF says:** start at 0.01, watch the fitness as generations increase, then cut the rate in half. Keep cutting while results improve, until things look stable.

**How the code does it, inside one run:**
1. The rate starts at `MUTATION_RATE` = 0.01.
2. **Levelled off** = the average fitness improved < 1% since the last generation. At the first level-off, the rate is halved.
3. **At the next level-off** (at least `CUT_SPACING` = 10 generations later, so the cut has time to show its effect), it checks whether the last cut **helped**:
   - the best fitness went up, **or**
   - the average fitness went up by ≥ 1% compared with just before the cut. Each side is averaged over 5 generations, because the average wobbles.
4. If it helped, the rate is halved again. If not, the rate is **stable**: no more cuts.
   - **`MAX_CUTS`** (default 5) also stops cutting once the rate has been halved that many times, and the output says "max cuts (N) reached".
   - `MAX_CUTS = 0` turns halving off, so the whole run stays at `MUTATION_RATE`. That's handy for showing a no-halving run in the video as a comparison.
5. The run can only stop once the rate is stable (plus ≥ 100 generations and < 1% improvement).

**Seed 461:**
```
gen   13: levelled off -> rate halved 0.01 -> 0.005
gen   23: levelled off -> rate halved 0.005 -> 0.0025
gen   33: last cut didn't help; rate stays 0.0025
```
- The first cut helped: the average went from ~9.6 to ~11.0 and the best from 11.3 to 12.0.
- The second cut didn't: the average stayed ~11.0 and the best stayed 12.0.
- Across seeds 461–470, the final rate lands between 0.0025 and 0.0003, the final best between 10.8 and 12.5, and the run always stops at gen 100.

**Why cutting mid-run helps:** early on, a high rate explores. With 33 genes, λ = 0.01 is ~0.33 random changes per child. Once the population is near a good schedule, mutation mostly breaks good schedules, which shows as the jumpy *worst* line. A lower rate lets the population settle, and the worst line climbs toward the average.

**Possible tweak:** when a cut doesn't help, the code keeps the lower rate. It could instead go back to the previous rate.

## 7. Sample result (seed 461, `schedule_output.txt`): fitness 12.0
```
10 AM  SLA449   Slater 003  Tyler      1 PM   SLA101B  Loft 310    Banks
11 AM  SLA191A  Loft 206    Glen       1 PM   SLA303   Slater 003  Glen
11 AM  SLA394   Beach 201   Singer     2 PM   SLA201   Roman 216   Singer
12 PM  SLA101A  Loft 206    Glen       3 PM   SLA191B  Roman 201   Banks
12 PM  SLA304   Beach 301   Singer     3 PM   SLA291   Loft 206    Glen
12 PM  SLA451   James 325   Banks
```
- Every activity scores +1.0. There are no room clashes or double-bookings, and every room fits.
- SLA191B is in Roman 201: capacity 40, enrollment 40, exactly full.
- **SLA101/191 bonuses = +1.0:**
  - 101A (12 PM) & 191A (11 AM) consecutive: +0.5
  - 101B (1 PM) & 191A (11 AM) one hour apart: +0.25
  - 101B (1 PM) & 191B (3 PM) one hour apart: +0.25
- **Missed bonuses:**
  - The 191 sections are 4 hours apart (11 AM & 3 PM), and the bonus needs *more than* 4.
  - The 101 sections are back-to-back (12 & 1).
- **Loads:** Glen has 4 activities (3 in a row, 11 AM–1 PM). Banks and Singer have 3 each, and Tyler has 1.
- Lock, Zeldin, Uther, Richards, Shaw and Numen have nothing.

## 8. Video talking points (6 min + 1)
- **i. A challenge (15 pts).** Pick one:
  - Scoring 500 schedules × 55 activity pairs in Python loops is slow. The fix was (N, 11, 11) boolean pair matrices.
  - The PDF's ambiguous rules (Tyler, facilitator consecutive, 7 vs 9 rooms, SLA449) and how each was decided.
  - plotext 6 broke the terminal chart, so it was pinned to 5.3.2.
- **ii. Is the schedule odd? (20 pts).**
  - Glen has four activities, three of them back-to-back with no break, and that isn't penalized.
  - Six facilitators get nothing, because leaving someone idle costs nothing in the fitness.
  - Most activities cluster in Loft.
  - The 191 sections are exactly 4 hours apart, one hour short of the > 4 bonus. The two 101 sections are back-to-back.
- **iii. Plateaus (10 pts).**
  - Plain softmax is very greedy, so diversity collapses by ~gen 20.
  - Fixes: a softmax temperature or tournament selection, adaptive mutation (raise λ when the average stalls), random immigrants, restarts, or a penalty for duplicate schedules.
- **iv. Improvements (15 pts).**
  - Add the PDF's optional rules: scaled room size, facilitator time preferences, room equipment.
  - Penalize ≥ 3 consecutive slots for one facilitator, and reward spreading load.
  - Run multiple seeds in parallel and keep the best.
- **v. Mutation rate (10 pts).**
  - Show the `<-` lines in the output and the "Mutation rate changes" list.
  - The first cut (gen 13) lifted the average from ~9.6 to ~11.0.
  - The second cut (gen 23) didn't help, so the rate settled at 0.0025.
  - On the chart, the worst line gets less jumpy after the cuts.

## 9. Requirements checklist
- [x] N ≥ 250 (500)
- [x] Random facilitator from all 10, mutation from each gene's domain
- [x] Fitness = sum of activity scores + Appendix A rules
- [x] Softmax selection, two offspring per pair, parents never modified
- [x] Mutation 0.01, halved during the run while it keeps improving
- [x] ≥ 100 generations, then stop when avg improves < 1%
- [x] Best / avg / worst / improvement % every generation
- [x] Report best fitness, print schedule (all activities, ordered by time), write to output file
- [x] Fitness chart (plotext: best, average, worst lines)
- [ ] Run on your own PC
- [ ] Record the video, submit the zip

## 10. Quick self-test
1. Why is the population stored as three (N, 11) int arrays instead of a list of objects?
2. What does subtracting `max(f)` inside softmax change? *(Nothing in p. It only prevents overflow.)*
3. Why does elitism make the best line monotone but not the average?
4. With λ = 0.01 and 33 genes, how many mutations does a child get on average? *(0.33)*
5. Why wait 10 generations after a cut before judging it?
6. Which rules are counted once per schedule rather than per activity, and why?
