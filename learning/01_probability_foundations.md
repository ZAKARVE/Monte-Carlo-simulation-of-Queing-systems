# 01 · Probability foundations

A random variable is a numerical outcome whose value is uncertain before an experiment. Write it as uppercase `X`; a realized value is lowercase `x`.

## Distributions, densities, and cumulative probabilities

A distribution specifies probabilities of possible values. Its cumulative distribution function is `F_X(x)=P(X≤x)`. For a continuous variable, a probability density `f_X` satisfies `P(a<X≤b)=∫_a^b f_X(x)dx` and `F_X(x)=∫_{-∞}^x f_X(u)du`. A density is not probability at a point: a continuous variable has `P(X=x)=0`. For X uniform on [0,1], density is 1 there and `P(0.2<X<0.5)=0.3`.

In this project, an interarrival or service duration is continuous and nonnegative. The exponential CDF gives the chance a duration has finished by a chosen time.

## Expectation and variance

For discrete X taking values `x_i` with probabilities `p_i`, expectation is `E[X]=Σ_i x_i p_i`. For continuous X with density f, `E[X]=∫x f(x)dx`, when the integral exists. Expectation is a probability-weighted long-run average, not necessarily a value X can take. A fair die has mean 3.5.

Variance is `Var(X)=E[(X-E[X])²]=E[X²]-E[X]²`. Standard deviation is its square root and has the same units as X. `np.var(x, ddof=1)` estimates variance from observations using denominator `n-1`.

## Independence and conditional probability

Events A and B are independent when `P(A∩B)=P(A)P(B)`. Variables are independent when their joint distribution factors into marginal distributions. Conditional probability is `P(A|B)=P(A∩B)/P(B)` when `P(B)>0`; it describes probability after learning B occurred.

Arrival gaps and service durations are assumed independent in M/M/1. Service durations of different customers are also generated independently. Waiting times are generally dependent: a long service delay for one customer can propagate to later customers. Independent inputs do not imply independent output observations.

## Law of large numbers and central limit theorem

For independent identically distributed variables with finite mean μ, the law of large numbers says sample mean `X̄_n=(1/n)Σ_i X_i` converges to μ as n grows. This justifies estimating an expectation by an average.

The central limit theorem says, under finite-variance conditions, `(X̄_n-μ)/(σ/√n)` approaches a standard normal distribution; σ is population standard deviation. Typical error shrinks like `1/√n`, not `1/n`. Quadrupling sample size roughly halves standard error. These are asymptotic statements, not guarantees for small or dependent samples.

Here confidence intervals use independent replication summaries rather than treating every customer as independent. Each replication contributes a mean wait, utilization, and so on. The Student-t interval accounts for estimating the between-replication standard deviation.

## Common misconceptions

- A density can exceed 1; interval integrals, not point heights, are probabilities.
- Many customers do not automatically erase warm-up bias.
- A random seed makes a pseudo-random sequence repeatable; it does not improve the statistical design.
- A theoretical expectation is not the expected value of every finite run; sampling error remains.
