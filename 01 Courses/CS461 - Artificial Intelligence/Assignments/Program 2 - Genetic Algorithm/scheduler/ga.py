"""The genetic algorithm.

One generation:
  1. Score every schedule (fitness.evaluate, vectorized).
  2. Softmax the scores into selection probabilities.
  3. Pick parent pairs with those probabilities.
  4. Uniform crossover: each pair makes TWO children, copied into a new pool.
     (The parent arrays are never written to.)
  5. Mutate the new pool: every gene (room/time/facilitator of every
     activity) is replaced by a random value from its domain with
     probability = mutation rate.
  6. The best `elitism` parents are copied over unchanged, and the new pool
     becomes the next generation.

Mutation-rate halving (the PDF's note on rate), done during the run:
  - Start at 0.01. When the average fitness levels off (improves < 1% from
    one generation to the next), cut the mutation rate in half.
  - At the next level-off, check whether the cut helped: the best fitness went
    up, or the average fitness rose by at least 1% compared with just before
    the cut (average taken over 5 generations, because it wobbles). If it
    helped, halve again. If not, stop cutting: the rate is "stable".
  - `cut_spacing` generations must pass between cuts, so a cut has time to
    show its effect before it's judged.
  - At most `max_cuts` cuts per run; after that the rate is treated as stable.

Stop rule from the spec: run at least `min_generations`, then stop once the
average fitness improves by less than 1% from one generation to the next
(and the mutation rate has settled).
"""
from dataclasses import dataclass

import numpy as np

from . import data, fitness
from .data import Rules


@dataclass
class GAConfig:
    population_size: int = 500        # spec: N >= 250
    mutation_rate: float = 0.01       # spec: start at 0.01, then halve
    elitism: int = 2                  # best parents copied unchanged each generation
    min_generations: int = 100        # spec: at least 100
    max_generations: int = 2000       # safety cap
    improvement_threshold: float = 1.0  # percent; "levelled off" / stop threshold
    cut_spacing: int = 10             # generations between mutation-rate cuts
    max_cuts: int = 5                 # most times the rate may be halved in one run
    seed: int = 461


@dataclass
class GenStats:
    generation: int
    best: float
    average: float
    worst: float
    improvement_pct: float            # change in average fitness vs previous generation
    mutation_rate: float              # rate used to make this generation
    note: str = ""                    # e.g. "rate halved" when a cut happens here


def softmax(x):
    e = np.exp(x - x.max())           # subtract max so exp() can't overflow
    return e / e.sum()


class GeneticAlgorithm:
    def __init__(self, config: GAConfig):
        self.cfg = config
        self.rules = Rules()
        # PCG64DXSM: the generator the spec recommends
        self.rng = np.random.Generator(np.random.PCG64DXSM(config.seed))
        self.history: list[GenStats] = []
        self.generation = 0
        self.mutation_rate = config.mutation_rate
        self.rate_stable = False      # True once a cut stops helping
        self.last_cut_gen = None      # generation of the most recent cut
        self.cuts = 0                 # how many times the rate has been halved
        self.avg_before_cut = None    # smoothed average fitness just before that cut
        self.best_before_cut = None   # best fitness just before that cut
        N, A = config.population_size, data.N_ACT
        # Generation 0: completely random room/time/facilitator for every activity
        self.rooms = self.rng.integers(0, data.N_ROOM, (N, A))
        self.times = self.rng.integers(0, data.N_TIME, (N, A))
        self.facs = self.rng.integers(0, data.N_FAC, (N, A))
        self.fit = fitness.evaluate(self.rooms, self.times, self.facs, self.rules)
        self._record()

    def _record(self):
        f = self.fit
        avg = float(f.mean())
        if self.history:
            prev = self.history[-1].average
            imp = (avg - prev) / abs(prev) * 100 if prev != 0 else float("inf")
        else:
            imp = float("nan")
        self.history.append(GenStats(self.generation, float(f.max()), avg, float(f.min()), imp,
                                     self.mutation_rate))

    def _select_parents(self, n_pairs):
        p = softmax(self.fit)
        return self.rng.choice(len(p), size=(n_pairs, 2), p=p)

    def _crossover(self, pairs):
        """Uniform crossover: each activity (its room+time+facilitator together)
        comes from a random parent. Returns children arrays (2 * n_pairs, A)."""
        p1, p2 = pairs[:, 0], pairs[:, 1]
        mask = self.rng.random((len(pairs), data.N_ACT)) < 0.5   # True -> from parent 1
        kids = []
        for arr in (self.rooms, self.times, self.facs):
            a, b = arr[p1], arr[p2]                              # fancy indexing = copies
            kids.append(np.concatenate([np.where(mask, a, b), np.where(mask, b, a)]))
        return kids

    def _mutate(self, rooms, times, facs):
        """In-place on the NEW pool only. Each gene mutates with prob = mutation rate."""
        for arr, size in ((rooms, data.N_ROOM), (times, data.N_TIME), (facs, data.N_FAC)):
            hit = self.rng.random(arr.shape) < self.mutation_rate
            arr[hit] = self.rng.integers(0, size, int(hit.sum()))

    def step(self) -> GenStats:
        N, e = self.cfg.population_size, self.cfg.elitism
        n_children = N - e
        pairs = self._select_parents((n_children + 1) // 2)
        rooms, times, facs = self._crossover(pairs)
        rooms, times, facs = rooms[:n_children], times[:n_children], facs[:n_children]
        self._mutate(rooms, times, facs)
        if e > 0:   # copy the elite parents over (unchanged) to start the next round
            elite = np.argsort(self.fit)[-e:]
            rooms = np.concatenate([rooms, self.rooms[elite]])
            times = np.concatenate([times, self.times[elite]])
            facs = np.concatenate([facs, self.facs[elite]])
        self.rooms, self.times, self.facs = rooms, times, facs
        self.fit = fitness.evaluate(rooms, times, facs, self.rules)
        self.generation += 1
        self._record()
        self._adjust_mutation_rate()
        return self.history[-1]

    def _smoothed_average(self, n=5):
        return float(np.mean([s.average for s in self.history[-n:]]))

    def _adjust_mutation_rate(self):
        """Halve the rate when the average levels off, while cuts keep helping."""
        g = self.history[-1]
        if self.rate_stable or g.improvement_pct >= self.cfg.improvement_threshold:
            return                                    # still improving, or tuning is done
        if self.last_cut_gen is not None and self.generation - self.last_cut_gen < self.cfg.cut_spacing:
            return                                    # give the last cut time to work
        now = self._smoothed_average()
        if self.avg_before_cut is not None:
            avg_gain = (now - self.avg_before_cut) / abs(self.avg_before_cut) * 100
            helped = g.best > self.best_before_cut or avg_gain >= self.cfg.improvement_threshold
            if not helped:                            # the last cut didn't help: stop cutting
                self.rate_stable = True
                g.note = f"last cut didn't help; rate stays {self.mutation_rate:g}"
                return
        if self.cuts >= self.cfg.max_cuts:            # cut limit reached: stop cutting
            self.rate_stable = True
            g.note = f"max cuts ({self.cfg.max_cuts}) reached; rate stays {self.mutation_rate:g}"
            return
        old = self.mutation_rate
        self.mutation_rate /= 2                       # used from the next generation on
        self.cuts += 1
        self.last_cut_gen, self.avg_before_cut, self.best_before_cut = self.generation, now, g.best
        g.note = f"levelled off -> rate halved {old:g} -> {self.mutation_rate:g}"

    def should_stop(self) -> bool:
        if self.generation >= self.cfg.max_generations:
            return True
        return (self.generation >= self.cfg.min_generations
                and self.rate_stable
                and self.history[-1].improvement_pct < self.cfg.improvement_threshold)

    def run(self, on_generation=None):
        """Run until the stop rule. on_generation(stats) is called after each generation."""
        if on_generation:
            on_generation(self.history[-1])
        while not self.should_stop():
            s = self.step()
            if on_generation:
                on_generation(s)
        return self.best()

    def best(self):
        """(fitness, rooms, times, facs) of the best schedule in the final generation."""
        b = int(self.fit.argmax())
        return float(self.fit[b]), self.rooms[b], self.times[b], self.facs[b]

