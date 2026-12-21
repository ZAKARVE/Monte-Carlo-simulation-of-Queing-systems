# 12 · Complete code walkthrough

This is the source map after the mathematical chapters. Names below refer to `src/mm1/`.

## `theory.py`

Imports `dataclass` and `math`. Frozen `MM1Theory` stores `arrival_rate` (λ) and `service_rate` (μ). `__post_init__` rejects nonfinite/nonpositive rates and λ≥μ because stationary formulas require ρ<1. Properties calculate ρ, L, Lq, W, Wq, and P(wait); properties give attribute-like syntax but compute from stored parameters. `probability_n(n)` checks a nonnegative integer and returns `(1-ρ)ρⁿ`. `as_dict()` provides named values to experiments. This module imports no random generator, keeping exact mathematics independent of simulation.

## `simulator.py`

`ReplicationResult` is a frozen record of arrays and scalar time averages. `schedule_fifo` is a deterministic scheduling helper: it checks ordered arrivals and positive services, then applies the recurrence `start[i]=max(arrival[i], departure[i-1])`. It makes FIFO logic testable with a hand-calculated input. `_time_average_states` receives full arrival and departure arrays plus a time window. It concatenates event timestamps and `+1/-1` state changes, sorts them, groups coincident timestamps, starts from the number present just before the window, and accumulates queue and busy-state area until each event. Dividing by window length yields time averages.

`simulate_replication` validates stable rates, integer customer count, and warm-up size. It samples `customers+warmup` exponential gaps and service times, each using reciprocal rate as NumPy scale. `np.cumsum` forms arrivals. The first customer starts at arrival; later starts use `max(arrival, previous departure)` and departure is start plus service. It slices off warm-up customer records while retaining the whole history for time-state calculation. Customer queue length at arrival uses departures completed before that arrival and excludes a busy server. The result keeps arrays to support distribution plots and analysis.

## `statistics.py`

`Estimate` stores mean, sample variance, standard deviation, standard error, interval limits, and sample count. `estimate(values)` requires a finite one-dimensional sample with at least two replication values. It calculates `ddof=1` variance and a 95% t interval using a small tabulation; the large-df normal approximation is 1.96. Independent replications are the units supplied by the experiment module.

## `experiments.py`

`METRICS` is the canonical table order. `MetricComparison` pairs an `Estimate` with the exact value and exposes absolute and relative error. `ExperimentResult` stores ρ, rates, comparisons and replication outputs. `run_experiment` sets λ=ρμ, constructs theory, spawns independent child random streams, and runs each replication. It reduces each run to five metrics, then estimates across replications. `run_study` repeats that process over rho values with deterministic seed offsets. `write_comparisons` creates parent folders and writes a CSV with estimates, theory, errors, intervals and standard errors.

## `visualization.py`

Uses Matplotlib's `Agg` backend for files without a display. `plot_study` creates five errorbar metric figures, a five-panel estimate-vs-theory figure, and waiting/arrival-seen queue histograms from the last replication at the highest supplied rho. Paths are returned so the caller can report them. `savefig` writes PNGs and `close` releases figure memory.

## `cli.py` and package initialization

`argparse` parses one configuration or `--study`. The single path computes rho from arrival/service rates and prints a table. Study mode writes CSV and plots. `cli.py`'s `if __name__ == "__main__"` guard supports direct execution; `__main__.py` imports and calls `main()` so `python -m mm1` works. `__init__.py` re-exports the theory object, result type, and main simulation function as a small public API.

## Data flow

```text
CLI options → experiment → child RNGs → simulator replication records
                         ↘ exact theory → metric comparisons → CSV / plots / table
```

Separation is useful for learning and validation: formulas can be tested without random numbers, event scheduling can be checked without confidence intervals, and plotting does not decide the mathematical definition of a metric. The central mathematical expression in the simulator is `start[i]=max(arrival[i],departure[i-1])`; the corresponding theoretical quantities are calculated separately in `theory.py` using the stationary assumptions established in chapter 05.
