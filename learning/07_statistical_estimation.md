# 07 · Statistical estimation

Each run provides one replication-level observation per metric. For waiting, system time, and positive-wait probability, the simulator first computes a customer average after warm-up. For utilization and queue length it computes a time average over the retained arrival interval. `experiments.py` then combines the R independent replication values.

## Estimators and units

- Mean waiting time: average `B_i-A_i` among retained customers; units time.
- Mean system time: average `D_i-A_i`; units time.
- Probability of waiting: average indicator `1{B_i>A_i}`; unitless.
- Utilization: busy duration divided by observation duration; unitless and between 0 and 1.
- Mean queue length: integral of number waiting over time divided by observation duration; units customers.

For replication estimates `Y_1,…,Y_R`, sample mean is `Ȳ=ΣY_r/R`. Sample variance is `s²=Σ(Y_r-Ȳ)²/(R-1)`, standard deviation `s=√s²`, and standard error `SE=s/√R`. These are computed in `statistics.py` using `np.mean` and `np.var(..., ddof=1)`.

The two-sided 95% interval is `Ȳ ± t_(0.975,R-1) SE`, where `t` is a Student-t quantile. The source includes a small table of exact t critical values through 29 degrees of freedom and uses 1.96 beyond that, the normal large-sample approximation (at 30 df its difference is under 0.01). It intentionally supports 95% intervals only. This avoids a SciPy dependency. Small R yields wide t intervals. These intervals have approximate repeated-sampling coverage under independent, roughly normal replication summaries; they are not certainty bounds.

## Dependence and replication design

Successive waits share the evolving queue state and are not independent. In one long trajectory, a busy spell creates a cluster of large waits. Independent replications create independent whole-run summaries, which makes the t interval's independence assumption more credible. Replication summaries themselves can still be skewed for high traffic or short runs; use more customers and inspect stability.

## Four types of discrepancy

1. **Statistical variability**: random variation among valid runs; represented by replication spread and interval.
2. **Numerical approximation error**: floating-point arithmetic and finite array precision; generally tiny relative to sampling error here.
3. **Simulation bias**: systematic difference from stationary target, for example empty initialization or a misdefined observation window.
4. **Finite-sample error**: the realized estimate differs from its target because only finitely many customers/replications were used; this decreases with more data but need not have either sign.

Warm-up reduces empty-start transient effects by retaining early arrivals only to create a plausible busy state. A fixed warm-up customer count is a practical choice, not a proof of stationarity. At high ρ, slow mixing may require a longer warm-up. Customer-count termination also gives random elapsed time. The time-average window used here begins at the first retained arrival and ends at the last retained arrival; this avoids including the deliberate pre-window warm-up but has finite-window boundary effects. All measures are therefore estimates of stationary quantities, not exact finite-horizon identities.

Absolute error is `|estimate-theory|`; relative error divides it by `|theory|` (undefined if theory is zero). The CSV stores estimate, theoretical value, both errors, standard error, and confidence limits. If theory lies outside an interval, that can occur by chance; repeated comparisons also make at least one miss more likely.
