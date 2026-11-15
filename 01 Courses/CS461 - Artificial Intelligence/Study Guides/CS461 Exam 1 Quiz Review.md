---
course: CS461
exam: Exam 1
date: 2026-10-28
sources: [Quiz - Fundamentals (Unguided), Exam 1 Review Quiz 2 (Heuristics), Exam 1 (Sample)]
tags: [cs461, exam-prep, ai, search, review]
---

# CS461 Exam 1 Quiz Review

Everything from the three Unit 1 quizzes in one place, grouped by topic. Each question is listed with its answer and the reason. The exam will have multiple choice **and short answer**, so learn the reasons too.

> [!summary] If you only have 10 minutes
> Read **Search Complexity**, **Heuristics**, and **Game Search** below, then work the **Minimax Practice Tree** by hand.

---

## 1. AI Foundations

### Schools of thought

| Term | Meaning |
|---|---|
| **Mechanist school** | Judge a system by its **results**. It can use a method very different from human cognition, as long as it gets the right answer. |
| **Humanist school** | A system only counts as intelligent if it **follows the same reasoning process as humans**. |
| **Strong AI** (as this course words it) | A truly intelligent system should use the **same methods of learning and cognition as humans** and be **as general-purpose** as human intelligence. |
| **Weak AI** | Intelligent-*seeming* behavior in narrow domains, without claiming real general thought. |

> [!warning] Trap
> "Judged by results, even if the method is different" means **Mechanist**, not strong AI. "Same reasoning as humans" means **Humanist**.

### Quiz questions

- **The Turing Test checks whether a computer can…** act humanly enough to fool a human.
- **Searle's Chinese Room argues that…** a system can produce a response mechanically without understanding how it's done.
- **Natural language processing (contextual meanings, direct vs. indirect references)…** is much more difficult than we might have originally expected.
- **Early AI problems:** some problems (like vision) were harder than anyone realized, *and* programs that solve narrow problems couldn't generalize well to broader problems.
- **Fields AI borrows from:** all of them, including linguistics, economics, mathematics and psychology.
- **Problems well-suited to AI:** "None of these is correct." The wrong options all describe problems that *don't* need AI: small and well-defined, little human judgment needed, a straightforward algorithm already known. AI fits problems that are large or poorly defined, need judgment, and have no simple algorithm.
- **Agent function:** the mapping from what the agent perceives (its percept sequence) to actions. It isn't a "cognitive map," a "perceptron" or an "actuator." Actuators are the parts an agent acts *with*.

### Algorithms vs. heuristics

**Algorithms** may require too much time or storage to be practical. **Heuristics** often get a "good enough" answer, and get it quickly.

---

## 2. Task Environment Properties

These definitions come straight from the quiz dropdowns.

| Property pair | Question it answers |
|---|---|
| **Fully vs. partially observable** | Can the agent's sensors detect all relevant aspects of the environment? |
| **Single agent vs. multi-agent** | How many agents are active in the environment? |
| **Deterministic vs. stochastic** | Is the future state completely determined by the current state and the agent's action, or is randomness involved? |
| **Episodic vs. sequential** | Is it necessary to remember previous states, or just pay attention to the current one? |
| **Static vs. dynamic** | Does the environment "hold still," or might it change while the agent is deciding? |
| **Discrete vs. continuous** | Are time and space handled in unit-sized "steps," or can they take any intermediate value? |
| **Known vs. unknown** | What does the agent know about the "laws of physics" (the rules of the game, etc.)? |
| **Competitive vs. cooperative** | Are the other agents rivals, or will they assist? |

**Nondeterministic** (different from stochastic): an action can have more than one outcome, and **no probabilities are given**.

> [!tip] Memory trick
> - **Episodic:** each decision stands alone, like an inspector checking one part at a time.
> - **Sequential:** decisions build on each other, like chess.

---

## 3. Properties of Search Algorithms

| Term | Quiz definition |
|---|---|
| **Correct** | The algorithm can find a valid solution |
| **Complete** | The algorithm can find every solution, and finds one whenever one exists |
| **Optimal** | The algorithm can find the "best" solution (however "best" is defined) |
| **Optimally efficient** | The algorithm finds the solution at least as fast (in big-O form) as any other algorithm |
| **Informed** | The algorithm can guide its search some way other than blindly generating every possible state |

> [!warning] Distractor
> "Any state rejected as a proposed solution is not proposed again" didn't match any of the five. It describes a **non-redundant (systematic)** search.

---

## 4. Uninformed (Blind) Search

### Strategies

| Description | Search |
|---|---|
| Generate every possible state and pick out the solutions | **Exhaustive enumeration** |
| Follow one path as far as possible; if stuck, back up to the last untried choice | **Depth-first search** (backtracking) |
| Order the search by cost from the origin | **Uniform-cost search** (branch and bound, Dijkstra) |
| Build a solution a piece at a time, checking constraints; if no valid next step exists, **undo a small amount and try another option** | **Backtracking** |

### Search complexity

*n* is the branching factor and *d* is the depth.

| Search | Space | Why |
|---|---|---|
| **BFS** | **O(n^d)** | Keeps the whole frontier of the deepest level in memory |
| **DFS** | **O(nd)** | Only stores the current path, plus the siblings at each level |
| Both (time) | O(n^d) | Can visit every node in the worst case |

> [!tip] Don't flip these
> O(n^d) is exponential, so it's BFS. O(nd) is linear, so it's DFS. O(d^n) is never the answer.

### Iterative deepening

It re-creates the nodes near the root on every pass. That's acceptable because **when the branching factor is high, those nodes are a small proportion of all nodes**. Most nodes sit at the deepest level.

### Why informed search usually beats blind search

All of these are correct:
- Even a crude heuristic is usually more efficient.
- Some blind methods don't guarantee optimal results.
- Exhaustive blind search can take too long.
- Uninformed methods can have very high storage costs.

---

## 5. Informed (Heuristic) Search

### Strategies

| Description | Search |
|---|---|
| Expand the node that is **heuristically closest to the goal**: f(n) = h(n) | **(Greedy) best-first search** |
| Order candidates by **actual cost so far plus estimated cost to the goal**: f(n) = g(n) + h(n) | **A\* search** |
| Keep the **best K (or N) candidates**; generate all their children, remove duplicates, keep the best K again | **Beam search** |
| From the current node, move to the child that **improves the heuristic the most** | **Hill climbing** (steepest ascent) |

### Greedy algorithms and hill climbing

- **Greedy algorithm:** always picks the "best" option based on **purely local information**. It doesn't search blindly, and it doesn't use global information.
- Hill climbing **is a greedy algorithm**.
- **The risk:** it can get trapped in localized regions, meaning **local maxima**, plateaus and ridges.

> [!warning] Distractors that came up
> - "Can get stuck in cycles," "converges on a minimum," "takes arbitrarily long": none of these is the standard answer.
> - "Storage as high as BFS": wrong. Hill climbing uses almost no memory.

### A*

- **Main advantage:** it **examines fewer nodes than any other optimal algorithm** (this is called *optimally efficient*). It's also optimal when the heuristic is admissible.
- Not true: "guaranteed small storage" (A* can use a lot of memory), "works well without a heuristic," or "finds a pretty good solution when none exists."

---

## 6. Heuristics

### Admissibility

A heuristic is **admissible** if it **never overestimates** the actual cost to the goal.

> [!warning] Read carefully
> - "Never **under**estimates": wrong.
> - "**Always** underestimates": wrong. An admissible heuristic can be exactly right; it just can't go over.

### Choosing between several heuristics

If you have several admissible heuristics, use the **maximum** (the largest value). It's still admissible, it's the closest to the true cost, and it **dominates** the others, so fewer nodes get expanded. The answer is never the minimum, the average or the median.

### Ways to generate heuristics

| Description | Name |
|---|---|
| Remove restrictions on how we reach the solution (the same problem, with one or more constraints removed) | **Relaxed problem** |
| Solve a subset of the main problem | **Subproblem** |
| Solve several subsets of the problem, then store and compare the exact cost for each | **Pattern database** |
| At a dead end, jump to a randomly chosen point in the search space and try again | **Random restart** |

> [!example] Relaxed problem: the 8-puzzle
> - If a tile can move to *any* square, you get the **misplaced tiles** heuristic.
> - If a tile can move to any *adjacent* square, even an occupied one, you get **Manhattan distance**.

---

## 7. Game (Adversarial) Search

### Key ideas

- **Main assumption:** both sides play their **best** moves, as predicted by the evaluation function. You don't assume the opponent will make mistakes, and you don't predict "most likely" moves from history.
- **Minimax:** max nodes take the largest child value, min nodes take the smallest, and values pass up from the leaves.
- **Expectimax:** for games with **chance** (backgammon, cards). Chance nodes take the **expected (weighted average) value** of their children.
- **Rollout:** estimate a position's value by **playing out the rest of the game from it many times** and looking at the outcomes. This is the core of Monte Carlo Tree Search.

### Alpha-beta pruning

- It's the algorithm for skipping lines of play that are **definitely worse than moves already examined**.
- It saves work by **pruning branches once it's proven unnecessary to evaluate the remaining states**. It does not prune everything at once, look deeper at promising lines (that's a different technique), or prune within an unknown window.
- **α** is the best value max is guaranteed so far, and **β** is the best value min is guaranteed so far. Prune when **α ≥ β**.
- It gives **the same answer as minimax**, just faster. In the best case it searches about twice as deep in the same time.

---

## 8. Minimax Practice Tree (from the Sample Exam)

The root is a **max** node, the second level is **min** (circles), the third level is **max** (squares), and then come the leaves.

```
                          MAX (root)
         ┌──────────────────┼──────────────────┐
        MIN                MIN                MIN
     ┌───┼───┐          ┌───┼───┐          ┌───┼───┐
    MAX MAX MAX        MAX MAX MAX        MAX MAX MAX
    3,1 4,6 0,1        2,5 7,-2 3,4       4,2 8,2 4,2
```

### Step 1: minimax values

| Branch | Max nodes | Min value |
|---|---|---|
| Left | max(3,1)=3 · max(4,6)=6 · max(0,1)=1 | **1** |
| Center | max(2,5)=5 · max(7,−2)=7 · max(3,4)=4 | **4** |
| Right | max(4,2)=4 · max(8,2)=8 · max(4,2)=4 | **4** |

The center and right branches **tie at 4**. Searching left to right, minimax keeps the first best move it finds, which is the **center (middle)** branch.

> [!note] Quiz quirk
> The answer choices were "Center," "Middel," "Right," and "No decision is possible," with no "Left." Try **Center** first.

### Step 2: alpha-beta, left to right

1. **Left:** the first max child returns 3, so min's β = 3. The second max child sees **4 ≥ 3**, so it **prunes the 6**. The third max child returns 1, so the left branch is worth 1 and the root's α = 1.
2. **Center:** the first max child returns 5, so β = 5. The second max child sees **7 ≥ 5**, so it **prunes the −2**. The third returns 4, so the center branch is worth 4 and the root's α = 4.
3. **Right:** the first max child returns 4, so β = 4, which is **≤ α = 4**. That **prunes both remaining max children** (8, 2, 4, 2).

**Answer:** yes, multiple branches can be pruned.

---

## One-Page Summary

| Topic | Remember |
|---|---|
| Mechanist / Humanist | Judged by results / must reason like humans |
| Turing Test | Acts humanly enough to fool a human |
| Chinese Room | Producing answers mechanically ≠ understanding |
| Agent function | Maps percepts to actions |
| Algorithm vs. heuristic | Exact but maybe impractical vs. quick and good enough |
| Correct / complete / optimal | Valid solution / finds every solution / finds the best one |
| Optimally efficient | No other algorithm is faster (A*) |
| Informed | Guided by more than blind generation |
| BFS / DFS space | O(n^d) / O(nd) |
| Iterative deepening | Re-creating nodes is cheap because most nodes are at the bottom |
| Greedy | Best choice from local information only; hill climbing is greedy and gets stuck at local maxima |
| Best-first / A* / beam | h(n) / g(n)+h(n) / keep the top K |
| Admissible | **Never overestimates** |
| Several heuristics | Use the **max** |
| Heuristic sources | Relaxed problem, subproblem, pattern database, (random restart) |
| Adversarial search | Assume best play by both sides |
| Chance games | Expectimax |
| Rollout | Play the game out many times from a position |
| Alpha-beta | Prune once it's proven a branch can't matter; same result as minimax |
