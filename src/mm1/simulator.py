"""Vectorized customer-level simulation of a FIFO M/M/1 queue."""

from dataclasses import dataclass
import numpy as np


@dataclass(frozen=True)
class ReplicationResult:
    """Customer observations and time-average state statistics for one run."""

    arrival_times: np.ndarray
    service_times: np.ndarray
    service_start_times: np.ndarray
    waiting_times: np.ndarray
    departure_times: np.ndarray
    system_times: np.ndarray
    queue_lengths_at_arrivals: np.ndarray
    mean_queue_length: float
    utilization: float


def schedule_fifo(arrival_times: np.ndarray, service_times: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
    """Return FIFO service-start and departure arrays for given arrivals and services."""
    arrivals = np.asarray(arrival_times, dtype=float)
    services = np.asarray(service_times, dtype=float)
    if arrivals.ndim != 1 or services.ndim != 1 or arrivals.size != services.size or arrivals.size == 0:
        raise ValueError("arrival_times and service_times must be nonempty one-dimensional arrays of equal size")
    if not np.all(np.isfinite(arrivals)) or not np.all(np.isfinite(services)):
        raise ValueError("times must be finite")
    if np.any(np.diff(arrivals) < 0) or np.any(services <= 0):
        raise ValueError("arrivals must be ordered and services must be positive")
    starts = np.empty(arrivals.size)
    departures = np.empty(arrivals.size)
    starts[0] = arrivals[0]
    departures[0] = starts[0] + services[0]
    for i in range(1, arrivals.size):
        starts[i] = max(arrivals[i], departures[i - 1])
        departures[i] = starts[i] + services[i]
    return starts, departures


def _time_average_states(arrivals: np.ndarray, departures: np.ndarray,
                         start: float, end: float) -> tuple[float, float]:
    """Integrate queue size and busy status over [start, end] from event times."""
    if end <= start:
        raise ValueError("observation interval must have positive duration")
    # Events at equal times have zero duration, so grouping their net state change is safe.
    times = np.concatenate((arrivals, departures))
    changes = np.concatenate((np.ones(arrivals.size), -np.ones(departures.size)))
    order = np.argsort(times, kind="stable")
    times, changes = times[order], changes[order]
    keep = (times >= start) & (times < end)
    event_times, inverse = np.unique(times[keep], return_inverse=True)
    net_changes = np.zeros(event_times.size)
    np.add.at(net_changes, inverse, changes[keep])
    before = int(np.count_nonzero(arrivals < start) - np.count_nonzero(departures <= start))
    current = before
    previous = start
    area_queue = area_busy = 0.0
    for event_time, change in zip(event_times, net_changes):
        duration = event_time - previous
        area_queue += max(current - 1, 0) * duration
        area_busy += (current > 0) * duration
        current += int(change)
        previous = float(event_time)
    duration = end - previous
    area_queue += max(current - 1, 0) * duration
    area_busy += (current > 0) * duration
    horizon = end - start
    return area_queue / horizon, area_busy / horizon


def simulate_replication(arrival_rate: float, service_rate: float, customers: int,
                         rng: np.random.Generator, warmup: int = 0) -> ReplicationResult:
    """Simulate a customer-count-terminated run and discard ``warmup`` initial customers.

    The reported time averages use the interval from the first retained arrival to the
    last retained arrival. Customers from the warm-up still affect the queue state.
    """
    if not np.isfinite(arrival_rate) or arrival_rate <= 0:
        raise ValueError("arrival_rate must be finite and positive")
    if not np.isfinite(service_rate) or service_rate <= 0 or arrival_rate >= service_rate:
        raise ValueError("service_rate must be positive and greater than arrival_rate")
    if isinstance(customers, bool) or not isinstance(customers, int) or customers < 2:
        raise ValueError("customers must be an integer of at least 2")
    if isinstance(warmup, bool) or not isinstance(warmup, int) or not 0 <= warmup < customers - 1:
        raise ValueError("warmup must be an integer in [0, customers - 2]")
    count = customers + warmup
    interarrivals = rng.exponential(scale=1.0 / arrival_rate, size=count)
    all_arrivals = np.cumsum(interarrivals)
    all_services = rng.exponential(scale=1.0 / service_rate, size=count)
    all_starts, all_departures = schedule_fifo(all_arrivals, all_services)
    all_waiting = all_starts - all_arrivals
    all_system = all_departures - all_arrivals
    first, last = warmup, count
    arrivals = all_arrivals[first:last]
    services = all_services[first:last]
    starts = all_starts[first:last]
    departures = all_departures[first:last]
    waiting = all_waiting[first:last]
    systems = all_system[first:last]
    # Number already present immediately before each arrival equals prior departures
    # not yet completed; ties have probability zero under continuous distributions.
    prior = np.arange(first, count)
    system_before = prior - np.searchsorted(all_departures, arrivals, side="right")
    queue_at_arrival = np.maximum(system_before - (system_before > 0), 0)
    mean_queue, utilization = _time_average_states(all_arrivals, all_departures,
                                                   float(arrivals[0]), float(arrivals[-1]))
    return ReplicationResult(arrivals, services, starts, waiting, departures, systems,
                             queue_at_arrival, mean_queue, utilization)
