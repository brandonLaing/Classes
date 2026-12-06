"""CS461 Program 2 - Genetic Algorithm activity scheduler.

Run:  python main.py
Change the settings below to try other values.
"""
import numpy as np
import plotext

from scheduler import data
from scheduler.genetic_algorithm import GeneticAlgorithm, GeneticAlgorithmSettings

# ------------------------------------------------------------------ settings --
POPULATION_SIZE = 500                # spec: at least 250
MUTATION_RATE = 0.01                 # starting rate; halved during the run while cuts keep helping
ELITE_COUNT = 2                      # best parents copied unchanged each generation
MINIMUM_GENERATIONS = 100            # spec: at least 100
MAXIMUM_GENERATIONS = 2000           # safety cap
IMPROVEMENT_THRESHOLD_PERCENT = -3.0 # "levelled off" / stop when average fitness improves less than this
GENERATIONS_BETWEEN_CUTS = 10        # generations between mutation-rate cuts
MAXIMUM_CUTS = 3                     # most times the mutation rate may be halved in one run
USE_FIXED_SEED = False               # True: use RANDOM_SEED (same run every time). False: a new random seed each run
RANDOM_SEED = 467                    # only used when USE_FIXED_SEED is True
OUTPUT_FILE = "schedule_output.txt"


def format_generation_line(statistics):
    if statistics.improvement_percent != statistics.improvement_percent:   # NaN for generation 0
        improvement_text = "    -   "
    else:
        improvement_text = f"{statistics.improvement_percent:+8.2f}%"
    line = (f"gen {statistics.generation:4d}  best {statistics.best_fitness:7.3f}  "
            f"avg {statistics.average_fitness:7.3f}  worst {statistics.worst_fitness:7.3f}  "
            f"improve {improvement_text}  mut {statistics.mutation_rate:g}")
    if statistics.note:
        line += f"   <- {statistics.note}"
    return line


def format_schedule(best_fitness, rooms, times, facilitators):
    lines = [f"Best fitness: {best_fitness:.3f}", "",
             f"{'Time':<7}{'Activity':<10}{'Room':<12}{'Cap':>4}{'Enr':>5}  Facilitator"]
    activities_by_time = sorted(range(data.NUMBER_OF_ACTIVITIES),
                                key=lambda activity_index: (times[activity_index], activity_index))
    for activity_index in activities_by_time:
        room_name, capacity = data.ROOMS[rooms[activity_index]]
        activity = data.ACTIVITIES[activity_index]
        time_text = data.TIMES[times[activity_index]]
        facilitator_name = data.FACILITATORS[facilitators[activity_index]]
        lines.append(f"{time_text:<7}{activity.name:<10}{room_name:<12}{capacity:>4}"
                     f"{activity.enrollment:>5}  {facilitator_name}")
    return "\n".join(lines)


def plot_fitness_history(history):
    generations = [statistics.generation for statistics in history]
    plotext.clf()
    plotext.plot(generations, [statistics.best_fitness for statistics in history], label="best")
    plotext.plot(generations, [statistics.average_fitness for statistics in history], label="average")
    plotext.plot(generations, [statistics.worst_fitness for statistics in history], label="worst")
    plotext.title("Fitness over generations")
    plotext.xlabel("generation")
    plotext.ylabel("fitness")
    plotext.plotsize(100, 25)
    plotext.show()


def main():
    if USE_FIXED_SEED:
        random_seed = RANDOM_SEED
    else:
        # Fresh randomness from the operating system. It's printed, so a good run can be repeated
        # by setting USE_FIXED_SEED = True and RANDOM_SEED to this number.
        random_seed = int(np.random.SeedSequence().entropy)
    print(f"Random seed: {random_seed}" + ("" if USE_FIXED_SEED else " (new random seed for this run)") + "\n")

    settings = GeneticAlgorithmSettings(
        population_size=POPULATION_SIZE,
        mutation_rate=MUTATION_RATE,
        elite_count=ELITE_COUNT,
        minimum_generations=MINIMUM_GENERATIONS,
        maximum_generations=MAXIMUM_GENERATIONS,
        improvement_threshold_percent=IMPROVEMENT_THRESHOLD_PERCENT,
        generations_between_cuts=GENERATIONS_BETWEEN_CUTS,
        maximum_cuts=MAXIMUM_CUTS,
        random_seed=random_seed)

    # 1. One run: print the metrics every generation (the rate is halved along the way)
    genetic_algorithm = GeneticAlgorithm(settings)
    best_fitness, rooms, times, facilitators = genetic_algorithm.run(
        on_generation=lambda statistics: print(format_generation_line(statistics)))
    print(f"\nStopped after {genetic_algorithm.generation} generations "
          f"(avg improvement {genetic_algorithm.history[-1].improvement_percent:+.3f}%)")

    # 2. Mutation-rate changes during the run
    print("\nMutation rate changes:")
    for statistics in genetic_algorithm.history:
        if statistics.note:
            print(f"  gen {statistics.generation:4d}: {statistics.note}")
    print(f"Final mutation rate: {genetic_algorithm.mutation_rate:g}\n")

    # 3. Report the best schedule and write it to the output file
    schedule_text = format_schedule(best_fitness, rooms, times, facilitators)
    print(schedule_text)
    with open(OUTPUT_FILE, "w") as output_file:
        output_file.write(f"Random seed {random_seed}, "
                          f"final mutation rate {genetic_algorithm.mutation_rate:g}, "
                          f"population {settings.population_size}, "
                          f"{genetic_algorithm.generation} generations\n\n{schedule_text}\n")
    print(f"\nSchedule written to {OUTPUT_FILE}\n")

    # 4. Fitness chart in the terminal
    plot_fitness_history(genetic_algorithm.history)


if __name__ == "__main__":
    main()
