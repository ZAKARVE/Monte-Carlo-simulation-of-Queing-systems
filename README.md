# Monte Carlo simulation of an M/M/1 queue

This project is a reproducible scientific Python study of a single-server FIFO queue. It simulates Poisson arrivals and exponential service, estimates steady-state measures by independent replications, and compares them with exact M/M/1 theory. The companion `learning/` directory is a progressive tutorial intended for a first graduate course in applied mathematics.

## Learning objectives

Connect probability models to a discrete-event algorithm; derive and interpret standard M/M/1 results; distinguish customer averages from time averages; quantify Monte Carlo uncertainty; use seeded NumPy generators; and assess whether simulation output agrees with analytical theory.

## Prerequisites

Basic algebra, sums, functions, and introductory Python are helpful but not assumed by the learning documents. No queueing or simulation background is assumed. The implementation uses Python 3.10+, NumPy and Matplotlib. Pytest is needed to run tests.

## Installation

```bash
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
python -m pip install -e '.[test]'
```

## Project structure

```text
src/mm1/             theory, simulation, statistics, experiments, plots, CLI
tests/               deterministic and statistical validation tests
learning/            progressive self-study tutorial and exercises
results/figures/     generated PNG figures
results/tables/      generated CSV comparison table
```

## Recommended learning order

1. [Roadmap](learning/00_learning_roadmap.md)
2. [Probability foundations](learning/01_probability_foundations.md)
3. [Poisson processes](learning/02_poisson_processes.md), then [exponential distributions](learning/03_exponential_distributions.md)
4. [Queueing terminology](learning/04_queueing_theory.md) and the [M/M/1 derivation](learning/05_mm1_mathematical_model.md)
5. [Monte Carlo](learning/06_monte_carlo_methods.md) and [statistical estimation](learning/07_statistical_estimation.md)
6. [Numerical algorithm](learning/08_numerical_implementation.md), [Python and NumPy](learning/09_python_and_numpy.md), and [plots](learning/10_visualization_and_analysis.md)
7. [Testing](learning/11_testing_and_validation.md), the [code walkthrough](learning/12_complete_code_walkthrough.md), and [exercises with solutions](learning/13_exercises_and_solutions.md)

## Run the simulator

```bash
python -m mm1 --arrival-rate 4 --service-rate 5 --customers 100000 --replications 30 --seed 42 --warmup 10000
```

Complete study with CSV and eight figures (five metric curves, a comparison panel, and two distributions):

```bash
python -m mm1 --study --service-rate 1 --customers 100000 --replications 30 --seed 42 --warmup 10000
```

Smaller counts provide a quick workflow check but may have wide uncertainty, especially at ρ=0.95. `--rhos` overrides study intensities. Times use the reciprocal of the chosen service-rate unit.

## Tests and reproduction

```bash
python -m pytest
python -m mm1 --study --service-rate 1 --customers 100000 --replications 30 --seed 42 --warmup 10000
```

The fixed seed and NumPy `SeedSequence` make runs reproducible for a fixed software environment. Numerical Monte Carlo outcomes are estimates, not guaranteed exact matches. See `learning/07_statistical_estimation.md` for intervals and `learning/08_numerical_implementation.md` for warm-up and horizon conventions.

For the recorded run and its interpretation, see [results analysis](docs/results_analysis.md). The analytical model and experimental protocol are also available as [mathematical model](docs/mathematical_model.md) and [methodology](docs/methodology.md) notes.
