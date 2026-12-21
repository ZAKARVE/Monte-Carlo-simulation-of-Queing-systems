# 11 · Testing and validation

Tests provide several kinds of evidence. A deterministic test checks exact logic; a distribution test checks broad random-generator behavior; a statistical validation test checks that sufficiently large queue estimates are close to theory without requiring exact equality.

## Test layers

1. **Theory tests** check formulas and invalid unstable parameters independently of the simulator.
2. **Statistics tests** check sample variance, standard error, and interval arithmetic on known arrays.
3. **Simulator tests** check nonnegative waits, recurrence identities, FIFO departure order, and reproducibility with equal seeds.
4. **Experiment tests** check parameter handling and agreement with theory at a deliberately moderate utilization and substantial sample size.

For stochastic checks, use tolerances derived from sampling uncertainty or broad relative bounds. A brittle test that expects a particular noisy sample mean to equal its target to many decimals is invalid. Deterministic reproducibility tests may use exact array equality for the same generator and environment.

## Running and interpreting

Run `python -m pytest`. A passing suite is evidence for specified cases, not proof of all mathematical correctness. A statistical test has its own false-failure probability; if it is too strict, valid randomness can fail. The analytical formulas and hand-worked scheduling example are independent checks. The full experiment adds end-to-end comparison and generated artifacts.

## Generator validation

For many exponential samples with scale θ, the sample mean should be near θ and sample variance near θ². Tolerances must reflect finite-sample error. Arrival cumulative sums should be strictly increasing with probability one; with continuous random values exact ties have probability zero, but use `np.diff(times)>0` for a sampled finite array. Service times must be nonnegative. Reproducibility means equal seeds and identical calls produce equal arrays, not that different library versions promise identical streams forever.
