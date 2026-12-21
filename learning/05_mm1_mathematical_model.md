# 05 · M/M/1 mathematical model

Let λ>0 denote arrivals per time unit and μ>0 denote services per time unit. Service durations have mean `1/μ`. The stationary model below requires λ<μ.

## Traffic intensity and stability

When the server is busy, service completions occur at rate μ; arrivals occur at rate λ. Their load ratio is `ρ=λ/μ`. It is dimensionless. For long-run balance the server must have idle time available to absorb random fluctuations, requiring λ<μ, or ρ<1. At ρ near one, only a small fraction of time is idle and queues can become very long. The formulas diverge as ρ approaches one from below.

## Stationary distribution

The number N(t) in system is a birth-death continuous-time Markov chain: from state n, an arrival moves to n+1 at rate λ; if n>0, a service completion moves to n-1 at rate μ. In stationarity, flow between neighboring states balances: `π_n λ = π_(n+1) μ`, hence `π_(n+1)=ρπ_n` and `π_n=π_0ρ^n`. Normalization requires probabilities sum to one: `1=Σ_(n=0)^∞ π_0ρ^n=π_0/(1-ρ)`, using the geometric series for |ρ|<1. Thus `π_0=1-ρ` and

`P(N=n)=π_n=(1-ρ)ρ^n`, n=0,1,2,… .

This is the function `MM1Theory.probability_n`. The geometric distribution describes occupancy at a randomly selected stationary time. It is not automatically the empirical distribution seen by a finite sequence of arrivals; this project plots the arrival-seen queue distribution separately.

## Mean number in system and in queue

For this geometric distribution, `L=E[N]=Σ n(1-ρ)ρ^n=ρ/(1-ρ)`. One derivation differentiates `Σρ^n=1/(1-ρ)`: multiplying the derivative by ρ gives `Σnρ^n=ρ/(1-ρ)²`, then multiply by (1-ρ). L counts both queued and in-service customers.

The server is busy exactly when N≥1, so `P(N≥1)=ρ`; the mean number in service is therefore ρ. Subtracting this from L gives `L_q=L-ρ=ρ²/(1-ρ)`. `mean_number_system` and `mean_number_queue` implement these expressions.

## Little's Law and time quantities

Little's Law states `L=λW` for a stable system in long-run equilibrium, with finite means and consistent population boundaries: average number in system equals throughput times mean system time. Thus `W=L/λ = [ρ/(1-ρ)]/λ = 1/(μ-λ)`. This is `mean_system_time`.

Apply the same argument to the waiting room: `L_q=λW_q`, so `W_q=L_q/λ = λ/[μ(μ-λ)]`. Alternatively `W=W_q+1/μ`, since system time is waiting plus mean service; substituting verifies the same expression. These are `mean_waiting_time` and the `L_q` theory value. Little's Law is not a finite-run identity: boundary customers and finite windows create discrepancies.

## Probability that an arrival waits

An arrival waits precisely when it finds the server busy. In a Poisson input process, the PASTA property (“Poisson Arrivals See Time Averages”) says arrivals see stationary state probabilities, so `P(wait)=P(N≥1)=ρ`. This is represented by `probability_wait`. A sample estimates it as the fraction of retained customers with strictly positive waiting time. Exact ties have probability zero under continuous input, though floating-point logic still uses `> 0`.

## Example

For λ=4 and μ=5, ρ=0.8, `L=4`, `L_q=3.2`, `W=1`, `W_q=0.8`, and `P(wait)=0.8`. Little's Law checks: `4×1=4` and `4×0.8=3.2`. Units: L and Lq are customers, W values are time units, probabilities and ρ are dimensionless.

## Why delay grows sharply near capacity

`W=1/[μ(1-ρ)]` and `W_q=ρ/[μ(1-ρ)]`. The denominator `1-ρ` shrinks toward zero; this is a reciprocal blow-up, not a linear increase. At fixed μ, changing ρ from .8 to .9 doubles `1/(1-ρ)` from 5 to 10; changing .9 to .95 doubles it again. Random bursts then take longer to clear because spare service capacity is only μ-λ. This effect is intrinsic to the model, not a plotting artifact.
