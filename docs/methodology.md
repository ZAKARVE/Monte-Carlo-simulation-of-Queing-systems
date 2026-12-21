# Experimental methodology

## Design

For every selected ρ, service rate μ is set by the user and arrival rate is λ=ρμ. Each replication simulates 10,000 initial warm-up customers and then 100,000 retained customer records by default. Each run has an independent child random stream created from a base seed. A run uses NumPy's exponential generator and an O(n) FIFO recurrence.

Customer mean waiting time and system time and the fraction with positive waiting time are computed over retained customers. Utilization and mean queue size are time averages over `[arrival[warmup], arrival[warmup+customers-1]]`: busy indicator and queue count are integrated between arrival and departure events and divided by interval length. Queue length at arrivals is reported as an arrival-seen distribution. These are distinct sampling definitions and are not interchanged.

## Uncertainty and theory comparison

For each metric, each replication yields one summary. The estimate is the mean of R replication summaries. Sample variance uses denominator R−1, standard error is sample standard deviation divided by √R, and the 95% interval uses a two-sided Student-t critical value (normal 1.96 approximation only above 29 degrees of freedom). The table records the estimate, exact theory, absolute/relative error, interval, and standard error.

## Bias controls and limitations

Discarding warm-up customer records reduces the initially empty transient, while retaining their effect on later queue state. It cannot prove stationarity; near ρ=1, longer warm-up and larger replications may be needed. The fixed customer-count horizon has random duration, and the state-average window ends at the final retained arrival, so there are boundary effects. Wait observations within one run are dependent; independent replications are the uncertainty units. Intervals assume the replication summaries are sufficiently regular and independent. This experiment validates the implementation against a tractable benchmark; it does not prove correctness for all models or finite sample sizes.
