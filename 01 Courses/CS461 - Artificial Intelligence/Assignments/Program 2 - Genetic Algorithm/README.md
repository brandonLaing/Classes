# CS461 Program 2 — Genetic Algorithm Activity Scheduler

```
pip install -r requirements.txt
python main.py
```
Settings are constants at the top of `main.py`. Set `USE_FIXED_SEED = False` to get a new random seed every run (the seed used is printed, so a good run can be repeated).

It runs the GA once, starting at mutation rate 0.01. Whenever the average fitness levels off (< 1% improvement), it halves the mutation rate, and it keeps doing that while the cuts keep helping, up to `MAXIMUM_CUTS` times. It prints best / average / worst fitness, the improvement % and the current mutation rate every generation, and marks each cut. At the end it prints the best schedule ordered by time, writes it to `schedule_output.txt`, and draws a fitness chart in the terminal.

| File | Contents |
|---|---|
| `main.py` | settings, run, printing, chart |
| `scheduler/data.py` | Appendix A data + lookup tables |
| `scheduler/fitness.py` | fitness function (vectorized over the population) |
| `scheduler/genetic_algorithm.py` | genetic algorithm, including the in-run mutation-rate halving |
