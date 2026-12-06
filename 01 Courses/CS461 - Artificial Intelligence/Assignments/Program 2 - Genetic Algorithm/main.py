"""CS461 Program 2 - Genetic Algorithm activity scheduler.

Run:  python main.py
Change the settings below to try other values.
"""
import plotext as plt

from scheduler import data
from scheduler.ga import GAConfig, GeneticAlgorithm

# ------------------------------------------------------------------ settings --
POPULATION_SIZE = 500        # spec: N >= 250
MUTATION_RATE = 0.01         # starting rate; halved during the run while cuts keep helping
ELITISM = 2                  # best parents copied unchanged each generation
MIN_GENERATIONS = 100        # spec: at least 100
MAX_GENERATIONS = 2000       # safety cap
IMPROVEMENT_THRESHOLD = -3.0  # "levelled off" / stop when average fitness improves less than this (%)
CUT_SPACING = 10             # generations between mutation-rate cuts
MAX_CUTS = 3                 # most times the mutation rate may be halved in one run
SEED = 467
OUTPUT_FILE = "schedule_output.txt"


def format_gen(s):
    imp = "    -   " if s.improvement_pct != s.improvement_pct else f"{s.improvement_pct:+8.2f}%"
    return (f"gen {s.generation:4d}  best {s.best:7.3f}  avg {s.average:7.3f}  "
            f"worst {s.worst:7.3f}  improve {imp}  mut {s.mutation_rate:g}"
            + (f"   <- {s.note}" if s.note else ""))


def format_schedule(fit, rooms, times, facs):
    lines = [f"Best fitness: {fit:.3f}", "",
             f"{'Time':<7}{'Activity':<10}{'Room':<12}{'Cap':>4}{'Enr':>5}  Facilitator"]
    for a in sorted(range(data.N_ACT), key=lambda a: (times[a], a)):   # ordered by time
        room, cap = data.ROOMS[rooms[a]]
        act = data.ACTIVITIES[a]
        lines.append(f"{data.TIMES[times[a]]:<7}{act.name:<10}{room:<12}{cap:>4}"
                     f"{act.enrollment:>5}  {data.FACILITATORS[facs[a]]}")
    return "\n".join(lines)


def plot(history):
    g = [s.generation for s in history]
    plt.clf()
    plt.plot(g, [s.best for s in history], label="best")
    plt.plot(g, [s.average for s in history], label="average")
    plt.plot(g, [s.worst for s in history], label="worst")
    plt.title("Fitness over generations")
    plt.xlabel("generation")
    plt.ylabel("fitness")
    plt.plotsize(100, 25)
    plt.show()


def main():
    cfg = GAConfig(population_size=POPULATION_SIZE, mutation_rate=MUTATION_RATE, elitism=ELITISM,
                   min_generations=MIN_GENERATIONS, max_generations=MAX_GENERATIONS,
                   improvement_threshold=IMPROVEMENT_THRESHOLD, cut_spacing=CUT_SPACING,
                   max_cuts=MAX_CUTS, seed=SEED)

    # 1. One run: print the metrics every generation (the rate is halved along the way)
    ga = GeneticAlgorithm(cfg)
    fit, rooms, times, facs = ga.run(on_generation=lambda s: print(format_gen(s)))
    print(f"\nStopped after {ga.generation} generations "
          f"(avg improvement {ga.history[-1].improvement_pct:+.3f}%)")

    # 2. Mutation-rate changes during the run
    print("\nMutation rate changes:")
    for s in ga.history:
        if s.note:
            print(f"  gen {s.generation:4d}: {s.note}")
    print(f"Final mutation rate: {ga.mutation_rate:g}\n")

    # 3. Report the best schedule and write it to the output file
    text = format_schedule(fit, rooms, times, facs)
    print(text)
    with open(OUTPUT_FILE, "w") as fh:
        fh.write(f"Final mutation rate {ga.mutation_rate:g}, population {cfg.population_size}, "
                 f"{ga.generation} generations\n\n{text}\n")
    print(f"\nSchedule written to {OUTPUT_FILE}\n")

    # 4. Fitness chart in the terminal
    plot(ga.history)


if __name__ == "__main__":
    main()
