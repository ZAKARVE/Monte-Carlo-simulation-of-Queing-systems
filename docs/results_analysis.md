# Results analysis

## Reproducible configuration

The following values come from the executed study, not a constructed example:

```bash
python -m mm1 --study --service-rate 1 --customers 100000 --replications 30 --seed 42 --warmup 10000
```

The complete 30-row metric comparison, including confidence limits and standard errors, is in [`results/tables/mm1_comparison.csv`](../results/tables/mm1_comparison.csv). Eight PNGs are in [`results/figures/`](../results/figures/): five metric plots, a theory comparison panel, and two distributions.

## Observed estimates

Values below are means over 30 independent replication estimates; theory is exact at μ=1. The 95% intervals are in the CSV and shown in the figures.

| ρ | Mean wait (estimate / theory) | Mean system time | P(wait) | Utilization | Mean queue length |
|---:|---:|---:|---:|---:|---:|
| 0.20 | 0.249652 / 0.25 | 1.24894 / 1.25 | 0.200141 / 0.20 | 0.199884 / 0.20 | 0.0499379 / 0.05 |
| 0.40 | 0.668191 / 0.666667 | 1.66766 / 1.666667 | 0.400282 / 0.40 | 0.400142 / 0.40 | 0.267519 / 0.266667 |
| 0.60 | 1.50636 / 1.50 | 2.50665 / 2.50 | 0.600333 / 0.60 | 0.600669 / 0.60 | 0.904568 / 0.90 |
| 0.80 | 4.00282 / 4.00 | 5.00230 / 5.00 | 0.799684 / 0.80 | 0.799807 / 0.80 | 3.20329 / 3.20 |
| 0.90 | 9.06286 / 9.00 | 10.0633 / 10.00 | 0.900444 / 0.90 | 0.900331 / 0.90 | 8.15697 / 8.10 |
| 0.95 | 19.2194 / 19.00 | 20.2200 / 20.00 | 0.950540 / 0.95 | 0.950296 / 0.95 | 18.2602 / 18.05 |

Every theoretical value was inside its corresponding 95% interval for this run. This is consistent with the model and implementation; it is not guaranteed for every seed. The largest absolute mean difference was 0.21999 time units for system time at ρ=.95; the largest queue-mean difference was 0.21022 customers at ρ=.95. At high utilization, the system has little spare capacity, so delays and occupancy increase sharply and are more variable. The intervals are consequently wider there.

The results support the qualitative and quantitative M/M/1 predictions: waiting and system times curve upward as ρ approaches one, while probability of waiting and utilization track ρ. Small differences from exact values are sampling variability plus finite warm-up/window effects. For a stronger sensitivity analysis, rerun with more replications and customers and compare interval widths rather than requiring exact equality.
