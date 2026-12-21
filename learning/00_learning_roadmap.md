# 00 · Learning roadmap

This project has two tracks that meet in the simulator: probability gives meaning to generated random values, and Python turns the mathematical recurrence into a computation. Work in order; each document names the prerequisite ideas it uses.

| Step | Read | Main question | Project connection |
|---|---|---|---|
| 1 | [Probability foundations](01_probability_foundations.md) | What do random variables, expectation, and convergence mean? | Every sampled time and estimate |
| 2 | [Poisson processes](02_poisson_processes.md) | How can random arrival counts be modeled in time? | Arrival gaps in `simulator.py` |
| 3 | [Exponential distributions](03_exponential_distributions.md) | How do rate and scale describe durations? | Arrival and service generators |
| 4 | [Queueing theory](04_queueing_theory.md) | What are waiting, service, and occupancy? | Metric names and event state |
| 5 | [M/M/1 model](05_mm1_mathematical_model.md) | Why do exact benchmark formulas hold? | Independent `theory.py` |
| 6 | [Monte Carlo](06_monte_carlo_methods.md) | Why do random runs estimate expectations? | `experiments.py` |
| 7 | [Statistical estimation](07_statistical_estimation.md) | How uncertain is an estimated metric? | `statistics.py`, CSV intervals |
| 8 | [Numerical implementation](08_numerical_implementation.md) | How do arrivals become FIFO service and averages? | `simulator.py` |
| 9 | [Python and NumPy](09_python_and_numpy.md) | What do the language and array operations compute? | All source modules |
| 10 | [Visualization](10_visualization_and_analysis.md) | How should evidence be plotted and read? | `visualization.py` |
| 11 | [Testing](11_testing_and_validation.md) | What evidence can catch an implementation error? | `tests/` |
| 12 | [Code walkthrough](12_complete_code_walkthrough.md) | How does information flow through every file? | Whole repository |
| 13 | [Exercises](13_exercises_and_solutions.md) | Can you reproduce and extend the reasoning? | Independent practice |

## Before opening the implementation

Understand that rates have units events per time; an exponential sample with rate λ uses NumPy scale `1/λ`; `max(arrival, previous departure)` enforces FIFO single-server availability; a sample mean estimates an expectation but has uncertainty; and M/M/1 steady-state formulas require λ<μ.

## Mathematics-to-code map

`theory.py` evaluates stationary formulas without simulation. `simulator.py` samples and schedules customers. `statistics.py` summarizes independent replication values. `experiments.py` creates distinct streams and pairs estimates with theory. `visualization.py` displays comparisons, and `cli.py` connects command-line inputs to the workflow. Tests check these layers separately so simulation cannot silently redefine theory.
