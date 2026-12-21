# 10 · Visualization and analysis

Plots communicate estimates together with scale and uncertainty; they do not prove a model. `plot_study` saves five metric-versus-ρ plots, one five-panel estimate-versus-theory comparison, and distributions for the highest-ρ case. The output folder is `results/figures/` for the CLI's default output.

Each metric plot shows the mean across independent replications, a 95% confidence interval, and the analytical curve or value. As ρ rises, theoretical waiting and system times curve upward; utilization and probability of waiting rise linearly as ρ. Queue length also rises nonlinearly. Axis units matter: waiting and system time are in time units, queue size in customers, and probabilities/utilization are fractions.

The direct comparison panel places simulated values on the vertical axis and theory on the horizontal axis; the dashed diagonal represents equality. Distance from that line is absolute disagreement. Unequal scales across metric panels are expected because metrics have different units and magnitudes.

The waiting-time histogram is density-normalized, so bar heights approximate a density, not probabilities. A bar's area approximates probability for that interval. The queue histogram is a probability mass plot of queue length seen by arrivals. It is discrete; the y values sum to one. The plotted distributions use one representative replication, so they are exploratory and not between-replication confidence bands.

Inspect the CSV alongside plots: confidence intervals may extend below zero for a nonnegative estimate because a symmetric t interval is approximate. Large uncertainty or discrepancy at high utilization suggests increasing replications, customers, and warm-up, then checking sensitivity. Avoid judging convergence from one smooth-looking plot.
