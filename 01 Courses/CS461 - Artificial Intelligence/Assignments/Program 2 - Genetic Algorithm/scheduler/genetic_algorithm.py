"""The genetic algorithm.

One generation:
  1. Score every schedule (fitness.evaluate_fitness, vectorized).
  2. Softmax the scores into selection probabilities.
  3. Pick parent pairs with those probabilities.
  4. Uniform crossover: each pair makes TWO children, copied into a new pool.
     (The parent arrays are never written to.)
  5. Mutate the new pool: every gene (room/time/facilitator of every
     activity) is replaced by a random value from its own list with
     probability = mutation rate.
  6. The best `elite_count` parents are copied over unchanged, and the new
     pool becomes the next generation.

Mutation-rate halving (the PDF's note on rate), done during the run:
  - Start at 0.01. When the average fitness levels off (improves less than 1%
    from one generation to the next), cut the mutation rate in half.
  - At the next level-off, check whether the cut helped: the best fitness went
    up, or the average fitness rose by at least 1% compared with just before
    the cut (average taken over 5 generations, because it wobbles). If it
    helped, halve again. If not, stop cutting: the rate is "stable".
  - `generations_between_cuts` generations must pass between cuts, so a cut
    has time to show its effect before it's judged.
  - At most `maximum_cuts` cuts per run; after that the rate is treated as stable.

Stop rule from the spec: run at least `minimum_generations`, then stop once the
average fitness improves by less than 1% from one generation to the next
(and the mutation rate has settled).
"""
from dataclasses import dataclass

import numpy as np

from . import data, fitness
from .data import ScoringTables


@dataclass
class GeneticAlgorithmSettings:
    population_size: int = 500                # spec: at least 250
    mutation_rate: float = 0.01               # spec: start at 0.01, then halve
    elite_count: int = 2                      # best parents copied unchanged each generation
    minimum_generations: int = 100            # spec: at least 100
    maximum_generations: int = 2000           # safety cap
    improvement_threshold_percent: float = 1.0  # "levelled off" / stop threshold
    generations_between_cuts: int = 10        # generations between mutation-rate cuts
    maximum_cuts: int = 5                     # most times the rate may be halved in one run
    random_seed: int = 461


@dataclass
class GenerationStatistics:
    generation: int
    best_fitness: float
    average_fitness: float
    worst_fitness: float
    improvement_percent: float        # change in average fitness vs the previous generation
    mutation_rate: float              # rate used to make this generation
    note: str = ""                    # e.g. "rate halved" when a cut happens here


def softmax(fitness_scores):
    exponentials = np.exp(fitness_scores - fitness_scores.max())   # subtract the max so exp() can't overflow
    return exponentials / exponentials.sum()


class GeneticAlgorithm:
    def __init__(self, settings: GeneticAlgorithmSettings):
        self.settings = settings
        self.scoring_tables = ScoringTables()
        # PCG64DXSM: the random generator the spec recommends
        self.random_generator = np.random.Generator(np.random.PCG64DXSM(settings.random_seed))
        self.history: list[GenerationStatistics] = []
        self.generation = 0
        self.mutation_rate = settings.mutation_rate
        self.mutation_rate_is_stable = False  # True once a cut stops helping
        self.last_cut_generation = None       # generation of the most recent cut
        self.cut_count = 0                    # how many times the rate has been halved
        self.average_before_last_cut = None   # smoothed average fitness just before that cut
        self.best_before_last_cut = None      # best fitness just before that cut

        population_shape = (settings.population_size, data.NUMBER_OF_ACTIVITIES)
        # Generation 0: completely random room/time/facilitator for every activity
        self.rooms = self.random_generator.integers(0, data.NUMBER_OF_ROOMS, population_shape)
        self.times = self.random_generator.integers(0, data.NUMBER_OF_TIMES, population_shape)
        self.facilitators = self.random_generator.integers(0, data.NUMBER_OF_FACILITATORS, population_shape)
        self.fitness_scores = fitness.evaluate_fitness(self.rooms, self.times, self.facilitators,
                                                       self.scoring_tables)
        self._record_statistics()

    def _record_statistics(self):
        average_fitness = float(self.fitness_scores.mean())
        if self.history:
            previous_average = self.history[-1].average_fitness
            if previous_average != 0:
                improvement_percent = (average_fitness - previous_average) / abs(previous_average) * 100
            else:
                improvement_percent = float("inf")
        else:
            improvement_percent = float("nan")
        self.history.append(GenerationStatistics(
            self.generation, float(self.fitness_scores.max()), average_fitness,
            float(self.fitness_scores.min()), improvement_percent, self.mutation_rate))

    def _select_parents(self, pair_count):
        selection_probabilities = softmax(self.fitness_scores)
        return self.random_generator.choice(len(selection_probabilities), size=(pair_count, 2),
                                            p=selection_probabilities)

    def _crossover(self, parent_pairs):
        """Uniform crossover: each activity (its room + time + facilitator together)
        comes from a randomly chosen parent. Returns the children's
        rooms, times and facilitators, each of shape (2 * pair_count, 11)."""
        first_parents, second_parents = parent_pairs[:, 0], parent_pairs[:, 1]
        take_from_first_parent = self.random_generator.random(
            (len(parent_pairs), data.NUMBER_OF_ACTIVITIES)) < 0.5
        children = []
        for population_genes in (self.rooms, self.times, self.facilitators):
            first_parent_genes = population_genes[first_parents]     # indexing with arrays makes copies
            second_parent_genes = population_genes[second_parents]
            first_child = np.where(take_from_first_parent, first_parent_genes, second_parent_genes)
            second_child = np.where(take_from_first_parent, second_parent_genes, first_parent_genes)
            children.append(np.concatenate([first_child, second_child]))
        return children

    def _mutate(self, rooms, times, facilitators):
        """Changes the NEW pool in place. Each gene mutates with probability = mutation rate."""
        for genes, choice_count in ((rooms, data.NUMBER_OF_ROOMS),
                                    (times, data.NUMBER_OF_TIMES),
                                    (facilitators, data.NUMBER_OF_FACILITATORS)):
            should_mutate = self.random_generator.random(genes.shape) < self.mutation_rate
            genes[should_mutate] = self.random_generator.integers(0, choice_count, int(should_mutate.sum()))

    def step(self) -> GenerationStatistics:
        """Make one new generation."""
        elite_count = self.settings.elite_count
        children_count = self.settings.population_size - elite_count
        parent_pairs = self._select_parents((children_count + 1) // 2)
        rooms, times, facilitators = self._crossover(parent_pairs)
        rooms = rooms[:children_count]
        times = times[:children_count]
        facilitators = facilitators[:children_count]
        self._mutate(rooms, times, facilitators)
        if elite_count > 0:   # copy the elite parents over (unchanged) to start the next round
            elite_indices = np.argsort(self.fitness_scores)[-elite_count:]
            rooms = np.concatenate([rooms, self.rooms[elite_indices]])
            times = np.concatenate([times, self.times[elite_indices]])
            facilitators = np.concatenate([facilitators, self.facilitators[elite_indices]])
        self.rooms, self.times, self.facilitators = rooms, times, facilitators
        self.fitness_scores = fitness.evaluate_fitness(rooms, times, facilitators, self.scoring_tables)
        self.generation += 1
        self._record_statistics()
        self._adjust_mutation_rate()
        return self.history[-1]

    def _recent_average_fitness(self, generation_count=5):
        return float(np.mean([statistics.average_fitness
                              for statistics in self.history[-generation_count:]]))

    def _adjust_mutation_rate(self):
        """Halve the rate when the average levels off, while cuts keep helping."""
        latest = self.history[-1]
        if self.mutation_rate_is_stable or latest.improvement_percent >= self.settings.improvement_threshold_percent:
            return                                    # still improving, or tuning is done
        if (self.last_cut_generation is not None
                and self.generation - self.last_cut_generation < self.settings.generations_between_cuts):
            return                                    # give the last cut time to work
        recent_average = self._recent_average_fitness()
        if self.average_before_last_cut is not None:
            average_gain_percent = ((recent_average - self.average_before_last_cut)
                                    / abs(self.average_before_last_cut) * 100)
            last_cut_helped = (latest.best_fitness > self.best_before_last_cut
                               or average_gain_percent >= self.settings.improvement_threshold_percent)
            if not last_cut_helped:                   # the last cut didn't help: stop cutting
                self.mutation_rate_is_stable = True
                latest.note = f"last cut didn't help; rate stays {self.mutation_rate:g}"
                return
        if self.cut_count >= self.settings.maximum_cuts:   # cut limit reached: stop cutting
            self.mutation_rate_is_stable = True
            latest.note = f"max cuts ({self.settings.maximum_cuts}) reached; rate stays {self.mutation_rate:g}"
            return
        previous_rate = self.mutation_rate
        self.mutation_rate /= 2                       # used from the next generation on
        self.cut_count += 1
        self.last_cut_generation = self.generation
        self.average_before_last_cut = recent_average
        self.best_before_last_cut = latest.best_fitness
        latest.note = f"levelled off -> rate halved {previous_rate:g} -> {self.mutation_rate:g}"

    def should_stop(self) -> bool:
        if self.generation >= self.settings.maximum_generations:
            return True
        return (self.generation >= self.settings.minimum_generations
                and self.mutation_rate_is_stable
                and self.history[-1].improvement_percent < self.settings.improvement_threshold_percent)

    def run(self, on_generation=None):
        """Run until the stop rule. on_generation(statistics) is called after each generation."""
        if on_generation:
            on_generation(self.history[-1])
        while not self.should_stop():
            statistics = self.step()
            if on_generation:
                on_generation(statistics)
        return self.best_schedule()

    def best_schedule(self):
        """(fitness, rooms, times, facilitators) of the best schedule in the final generation."""
        best_index = int(self.fitness_scores.argmax())
        return (float(self.fitness_scores[best_index]), self.rooms[best_index],
                self.times[best_index], self.facilitators[best_index])
