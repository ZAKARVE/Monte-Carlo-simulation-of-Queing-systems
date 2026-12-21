# Mathematical model

The system is an M/M/1 queue. Arrivals form a homogeneous Poisson process with rate λ>0, services are independent exponential durations with rate μ>0, one server follows FIFO, and the waiting room has unlimited capacity. Arrival and service processes are independent. The stationary model requires λ<μ.

Define traffic intensity ρ=λ/μ. The system population is a birth-death chain: arrivals move n→n+1 at rate λ and service completions move n→n−1 at rate μ for n>0. Neighboring stationary flows balance, giving `π_(n+1)=ρπ_n`; normalization of the geometric series gives `π_n=(1-ρ)ρ^n`.

From that distribution, `L=E[N]=ρ/(1-ρ)`. The server is busy with probability ρ, so mean waiting-room occupancy is `Lq=L-ρ=ρ²/(1-ρ)`. Little's Law (`L=λW` and `Lq=λWq`) gives `W=1/(μ-λ)` and `Wq=λ/[μ(μ-λ)]`. Poisson Arrivals See Time Averages (PASTA), so an arrival waits with probability `P(N≥1)=ρ`. Formula details and assumptions are derived in [learning chapter 05](../learning/05_mm1_mathematical_model.md); implementation is independent in `src/mm1/theory.py`.

The simulator samples interarrival durations with exponential scale 1/λ and services with scale 1/μ. Arrival timestamps are cumulative gaps. FIFO starts and departures satisfy `B_1=A_1`, `B_i=max(A_i,D_(i-1))`, and `D_i=B_i+S_i`. Then queue wait is `B_i-A_i` and system time is `D_i-A_i`. Simulation estimates target the stationary formulas after a customer warm-up.
