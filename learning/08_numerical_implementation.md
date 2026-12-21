# 08 · Numerical implementation

## A five-customer hand calculation

Take deterministic interarrival gaps `[1, 2, 1, 3, 1]` and service times `[2, 1, 3, 1, 2]`. These are chosen values for understanding the scheduling rule, not random experimental output. Cumulative gaps give arrivals `[1,3,4,7,8]`.

| Customer | Arrival | Service | Service start | Wait | Departure |
|---:|---:|---:|---:|---:|---:|
| 1 | 1 | 2 | 1 | 0 | 3 |
| 2 | 3 | 1 | 3 | 0 | 4 |
| 3 | 4 | 3 | 4 | 0 | 7 |
| 4 | 7 | 1 | 7 | 0 | 8 |
| 5 | 8 | 2 | 8 | 0 | 10 |

To see a queue, change customer 2 service to 4: customer 2 departs at 7, customer 3 arrives at 4 and starts at 7 (wait 3, departure 10), customer 4 starts at 10 (wait 3), and customer 5 starts at 11 (wait 3). The recurrence is

`A_i = cumulative sum of gaps`, `B_1=A_1`, `B_i=max(A_i,D_(i-1))`, `D_i=B_i+S_i`, `W_i=B_i-A_i`, `T_i=D_i-A_i`.

The maximum has direct meaning: service cannot start before arrival or before the previous customer leaves. The recurrence enforces a single FIFO server. Departures remain ordered, so no overtaking is possible.

## Why this is discrete-event simulation

The state changes only at arrivals and departures. Instead of advancing a tiny clock increment repeatedly, the implementation jumps across sampled arrival times and calculated departure times. It samples all random inputs with NumPy, then evaluates the mathematically equivalent recurrence in a loop. The loop is necessary because customer i depends on departure i-1. Arrival construction and many calculations are vectorized.

At time t, system count is arrivals so far minus departures completed; queue count is `max(system count-1,0)`. `_time_average_states` sorts arrival/departure events and integrates state×duration between consecutive events. Busy-time area integrates indicator `N(t)>0`; utilization divides by window length. Queue area integrates `max(N(t)-1,0)` and similarly yields time-average Lq. Equal-time events have zero duration and are grouped by their net changes.

The queue-length histogram uses values seen at retained arrival instants (queue excluding the server). This is an arrival-seen distribution, not the time-stationary geometric distribution; PASTA connects their theoretical state probabilities for Poisson arrivals at stationarity, but a finite, warm-up affected run can differ.

## Warm-up and finite horizons

Starting empty is a convenient initial condition but not stationary: early customers initially see no backlog. The simulator generates `warmup + customers` customers, schedules all of them, then drops the first `warmup` from customer-level summaries. They still affect later waits. State averages use the interval from first retained arrival to last retained arrival. This customer-count horizon has random duration and stops before the last retained customer's departure; events after the final arrival are not part of the time-average window.

An alternative is a fixed time horizon, which samples a fixed duration but may end with customers still in the system (right censoring). A customer-count horizon gives a fixed number of complete customer records but random elapsed time. Neither is universally superior; the observation definition must match the statistic. Boundary residual work and finite warm-up remain possible sources of bias.

## Computational choices

Arrays store one value per customer, reducing Python object overhead. The service recurrence is O(n) time and O(n) memory. Event sorting for state averages is O(n log n). This is readable and adequate for the study size. For extremely large event streams, a streaming event heap or compiled loop could reduce memory, but it would add complexity. Float64 represents time; mathematically nonnegative waits can have tiny roundoff errors, but the recurrence uses the same stored values for start and arrival and normally leaves zero exactly zero when max selects arrival.
