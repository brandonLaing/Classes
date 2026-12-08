"""Finds a random seed that reaches the maximum fitness (12.5) on THIS computer,
using the settings in main.py, then writes it into main.py.

Run:  python find_max_seed.py
(Seeds only repeat exactly on the same computer / NumPy version, so this has to
run on the machine you'll record on. You can delete this file afterwards.)
"""
import re

import main
from scheduler.genetic_algorithm import GeneticAlgorithm, GeneticAlgorithmSettings

MAXIMUM_FITNESS = 12.5
SEEDS_TO_TRY = range(1, 501)

for random_seed in SEEDS_TO_TRY:
    settings = GeneticAlgorithmSettings(
        population_size=main.POPULATION_SIZE,
        mutation_rate=main.MUTATION_RATE,
        elite_count=main.ELITE_COUNT,
        minimum_generations=main.MINIMUM_GENERATIONS,
        maximum_generations=main.MAXIMUM_GENERATIONS,
        improvement_threshold_percent=main.IMPROVEMENT_THRESHOLD_PERCENT,
        generations_between_cuts=main.GENERATIONS_BETWEEN_CUTS,
        maximum_cuts=main.MAXIMUM_CUTS,
        random_seed=random_seed)
    genetic_algorithm = GeneticAlgorithm(settings)
    best_fitness = genetic_algorithm.run()[0]
    print(f"seed {random_seed:4d}: best fitness {best_fitness:.2f}")
    if best_fitness >= MAXIMUM_FITNESS - 1e-9:
        with open("main.py") as main_file:
            main_source = main_file.read()
        main_source = re.sub(r"^RANDOM_SEED = \d+", f"RANDOM_SEED = {random_seed}",
                             main_source, count=1, flags=re.MULTILINE)
        main_source = re.sub(r"^USE_FIXED_SEED = (True|False)", "USE_FIXED_SEED = True",
                             main_source, count=1, flags=re.MULTILINE)
        with open("main.py", "w") as main_file:
            main_file.write(main_source)
        print(f"\nFound it: seed {random_seed} reaches {MAXIMUM_FITNESS}. "
              f"main.py now has RANDOM_SEED = {random_seed} and USE_FIXED_SEED = True.")
        print("Run  python main.py  to see the full run.")
        break
else:
    print("\nNo seed in the range reached the maximum. Try a bigger POPULATION_SIZE in main.py.")
