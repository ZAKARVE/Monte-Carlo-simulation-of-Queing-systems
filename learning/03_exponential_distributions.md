# 03 · Exponential distributions

An exponential duration with rate r>0 has PDF `f(x)=r exp(-rx)` for `x≥0`, zero otherwise, and CDF `F(x)=1-exp(-rx)`. Integrating gives `E[X]=1/r`; its variance is `1/r²`, and standard deviation is `1/r`. Rate has units 1/time; duration has units time.

## Memorylessness

For nonnegative s,t, `P(X>s+t | X>s)=P(X>s+t)/P(X>s)=exp(-r(s+t))/exp(-rs)=exp(-rt)=P(X>t)`. Knowing a service has already lasted s does not change remaining-time distribution. This property is special to the exponential among continuous nonnegative distributions. It supports the Markov description of M/M/1 occupancy: current number in system suffices to describe future transition rates.

## Rate versus scale in NumPy

Mathematics often writes `Exp(rate=r)`. NumPy's `Generator.exponential(scale=θ)` uses θ as the mean, so `θ=1/r`. For service rate μ=5, use `rng.exponential(scale=1/5, size=n)`. Passing `scale=5` would make mean duration five and service rate 0.2; this reciprocal error is common.

```python
rng = np.random.default_rng(42)
samples = rng.exponential(scale=1 / 5, size=100_000)
print(samples.mean())  # approximately 0.2 time units
```

The exact output depends on seed and sample; the mean approaches 0.2 as sample size grows. `size` sets output shape. The project generates a vector of gaps and a separate vector of services from one `numpy.random.Generator`; independence is assumed by the model, while repeatability is supplied by the generator's seeded stream.
