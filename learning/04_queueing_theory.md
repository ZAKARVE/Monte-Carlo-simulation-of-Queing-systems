# 04 · Queueing theory

A queueing system has an **arrival process**, a **service process**, one or more **servers**, and a rule for choosing the next customer. The waiting room stores customers not yet in service. FIFO means first in, first out: arrivals are served in arrival order.

For customer i:

- arrival time `A_i`: time customer i enters the system;
- service time `S_i`: duration of that customer's service;
- service start `B_i`: when service begins;
- waiting time `Q_i=B_i-A_i`: time waiting before service;
- departure `D_i=B_i+S_i`;
- system time `T_i=D_i-A_i=Q_i+S_i`.

The queue length `Q(t)` counts customers waiting, excluding any in service. The number in system `N(t)` includes the customer in service, so for one server `Q(t)=max(N(t)-1,0)`. These are state quantities at time t; customer waiting time is a duration. Do not confuse these uses of “queue.”

Throughput is completed customers per time. In a stable loss-free system, long-run throughput equals arrival rate λ. Utilization is the long-run fraction of time the server is busy. In M/M/1 it is ρ=λ/μ. Stability means the system has a proper long-run stationary regime; it requires mean service capacity μ to exceed arrival load λ.

## Kendall notation and M/M/1

Kendall notation `A/S/c` identifies interarrival distribution, service distribution, and number of parallel servers. `M/M/1` means Markovian (exponential) interarrival times, Markovian (exponential) service times, and one server. The letters M here signal memoryless distributions, not “mean.”

The model also assumes constant rates, independent arrival and service processes, one FIFO server, an unlimited waiting room, no customer abandonment, no balking, and a stable load. If λ≥μ, a finite simulation still runs for a finite number of arrivals, but steady-state formulas do not apply because backlog grows without bound in the long run.

Arrival time and service time are separate random quantities. A service time does not include queue waiting. The simulator first draws both sequences and then schedules starts and departures under the single-server constraint.
