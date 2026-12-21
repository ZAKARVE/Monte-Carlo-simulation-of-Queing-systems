# 06 · Monte Carlo methods

Monte Carlo means using repeated random sampling to approximate a quantity defined by probability. If X has the distribution of customer waiting time, then the target mean is `E[X]`; a simulated sample `X_1,…,X_n` gives estimator `X̄=(1/n)ΣX_i`. Under suitable independence and finite-mean assumptions, the law of large numbers makes this estimate converge to the target.

## Error, bias, and variance

An estimator is a random variable because its value changes with the simulated sample. Its bias is `E[estimate]-target`; its variance measures run-to-run spread. Mean squared error decomposes as `bias²+variance`. More samples reduce sampling variance, but do not necessarily remove bias caused by starting empty, truncating a horizon, or using the wrong model.

The standard error estimates the standard deviation of an estimator. For independent observations with variance σ², sample mean standard error is approximately `σ/√n`. Queue customer observations are dependent, so naively using all customer records as independent can understate uncertainty. This project forms a metric inside each replication and estimates uncertainty across independent replication summaries.

## Why replications and seeds matter

Each replication uses a child stream from `SeedSequence(seed).spawn(R)`. Child streams are designed to be separate reproducible pseudo-random streams. A seed is an integer initializing a deterministic algorithm, not a physical source of randomness. Keep the seed with experiment settings to reproduce a result. Replications must be independently generated; repeating the same stream would produce zero apparent between-run variation and invalid intervals.

## M/M/1 as a validation case

Queue systems with general arrival or service laws can lack convenient closed forms. Simulation can still estimate their behavior. Here the M/M/1 solution is known, so the code can be checked against exact means, probabilities, and utilization. Agreement within statistical uncertainty supports the algorithm and estimator choices; it is not proof that every code path is correct. Deterministic unit tests and statistical comparisons complement each other.

Monte Carlo error is typically proportional to `1/√R` for R independent replications of a fixed-size statistic. Doubling R does not halve error; approximately quadrupling R is needed. Near ρ=1, queueing means and variances are large, so more work or longer runs are required.
