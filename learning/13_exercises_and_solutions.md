# 13 · Exercises and solutions

Try each problem before opening its solution. Times are arbitrary consistent units unless stated. Use the earlier documents when a symbol is unfamiliar.

## Exercises

1. A die has values 1 through 6 equally likely. Compute its expectation and variance.
2. For exponential rate r=4, compute mean, variance, and `P(X>0.5)`.
3. With λ=3, what is the probability of exactly 2 Poisson arrivals in an interval of length 1? What is the mean gap?
4. In Python, generate 10,000 independent exponential durations of rate 2 with a fixed seed and compare their sample mean to the theoretical mean.
5. Use gaps `[1,2,1,3,1]` and services `[2,4,3,1,2]`. Calculate all five arrivals, starts, waits and departures by hand.
6. For λ=4, μ=5, compute ρ, L, Lq, W, Wq and P(wait). Verify both Little's Law equations.
7. Run `simulate_replication` with λ=0.8, μ=1, n=20,000 and warm-up 1,000. Estimate the customer mean wait and compare to theory. Repeat with a different seed.
8. Run the study at ρ=.2, .6, .9, .95. Explain why waits increase nonlinearly and why intervals may widen near .95.
9. At a fixed ρ, compare 5,000 and 20,000 customers per replication with several independent replications. Does standard error fall by exactly a factor of two? Explain why not necessarily.
10. Extension: implement an M/M/2 simulator. A new customer starts at the earliest available of two server departure times, or immediately if one server is idle. Which M/M/1 formulas still apply? (The M/M/1 formulas do not; derive or research the birth-death stationary law.)

## Solutions

1. Mean is `(1+2+3+4+5+6)/6=3.5`. Variance is average squared deviation: `[(−2.5)²+(−1.5)²+(−0.5)²+(0.5)²+(1.5)²+(2.5)²]/6=35/12≈2.9167`.
2. Mean `1/r=.25`; variance `1/r²=.0625`; survival is `exp(-4×0.5)=exp(-2)≈.1353`.
3. `P(N=2)=exp(-3)3²/2≈.2240`. Mean interarrival is `1/3` time unit.
4. NumPy code: `rng=np.random.default_rng(7); x=rng.exponential(scale=.5,size=10_000); print(x.mean())`. It should be near .5, with random discrepancy of order `0.5/√10000=.005` standard error.
5. Arrivals are `[1,3,4,7,8]`. Customer 1: start 1, wait 0, depart 3. Customer 2: start 3, wait 0, depart 7. Customer 3: start 7, wait 3, depart 10. Customer 4: start 10, wait 3, depart 11. Customer 5: start 11, wait 3, depart 13.
6. ρ=.8, L=4, Lq=3.2, W=1, Wq=.8, P(wait)=.8. `λW=4=L` and `λWq=3.2=Lq`.
7. Theory is `Wq=.8/(1×.2)=4`. A finite run should be in the neighborhood of 4 but no exact output is promised; use the replication confidence interval to discuss uncertainty. Different seeds should alter values, not the theoretical target.
8. The factor `1/(1-ρ)` rises rapidly as denominator shrinks. High utilization means little spare capacity, long busy spells and high variability. Increased skew and slow mixing can make replication estimates variable; use larger warm-up, customer count and replication count.
9. If observations were independent and variance unchanged, multiplying sample size by four would approximately halve standard error. Queue observations are dependent and finite-run bias/variance also change, so the actual ratio is not exactly two. Compare replication-level SEs across repeated studies.
10. Two servers require tracking two residual service completions; arrivals can begin service whenever either is idle. The one-server recurrence and stationary formula no longer represent this model. A separate theory module should derive the M/M/2 stationary probabilities before comparing simulation.
