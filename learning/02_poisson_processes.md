# 02 · Poisson processes

A counting process `N(t)` records the number of arrivals in `[0,t]`, with `N(0)=0`. A homogeneous Poisson process with rate λ>0 has independent increments, stationary increments, and `N(t)-N(s) ~ Poisson(λ(t-s))` for `0≤s<t`. Independent increments means counts in disjoint intervals are independent; stationary increments means an interval's count law depends on its length, not start time.

The Poisson mass function is `P(K=k)=exp(-m)m^k/k!` for integer k≥0. Here `m=λ(t-s)`. Rate λ has units arrivals/time, so expected count in interval length h is λh.

## Why exponential gaps produce Poisson arrivals

Let independent gaps `X_i` be exponential with rate λ, so `P(X_i>x)=exp(-λx)`. Write `S_k=X_1+...+X_k` for the kth arrival time. Convolution of k exponential densities gives the Gamma density `f_(S_k)(s)=λ^k s^(k-1)exp(-λs)/(k-1)!` for s>0. Exactly k arrivals by t means `S_k≤t` but the next gap exceeds `t-S_k`. Independence gives

`P(N(t)=k)=∫_0^t f_(S_k)(s)P(X_(k+1)>t-s)ds`

`=∫_0^t [λ^k s^(k-1)exp(-λs)/(k-1)!] exp[-λ(t-s)]ds`

`= exp(-λt) λ^k t^k/k!`.

For k=0 the same result is `P(X_1>t)=exp(-λt)`. Thus the count is Poisson with mean λt. The exponential memoryless property makes residual waiting time after an observation time have the same exponential law. Together with independent gaps, this gives independent, stationary increments. Conversely, a homogeneous Poisson process has independent exponential interarrival times of rate λ. This is the arrival model used here.

The exponential memoryless property makes residual waiting time after an observation time have the same exponential law. Together with independent gaps, this gives independent, stationary increments. Conversely, a homogeneous Poisson process has independent exponential interarrival times of rate λ. This is the arrival model used here.

## Python construction

```python
rng = np.random.default_rng(42)
gaps = rng.exponential(scale=1 / arrival_rate, size=5)
arrival_times = np.cumsum(gaps)
```

`Generator.exponential` accepts a **scale** (mean), not rate. Thus scale is `1/λ`. `cumsum` makes arrival i's timestamp the sum of the first i sampled gaps. `rng.poisson(λ*h)` can generate a count in an interval, but not individual event timestamps; gaps are useful for this queue.

For example λ=2 means two arrivals per time unit on average and a mean gap of 0.5. It does not mean arrivals occur exactly every half unit. Individual intervals are random. Simultaneous arrivals have probability zero under continuous distributions.
