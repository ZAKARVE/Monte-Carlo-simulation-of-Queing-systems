import numpy as np
import pytest

from mm1.simulator import _time_average_states, schedule_fifo, simulate_replication


def test_reproducibility_and_customer_identities():
    a = simulate_replication(.8, 1, 100, np.random.default_rng(42), warmup=10)
    b = simulate_replication(.8, 1, 100, np.random.default_rng(42), warmup=10)
    np.testing.assert_array_equal(a.arrival_times, b.arrival_times)
    np.testing.assert_array_equal(a.waiting_times, b.waiting_times)
    assert np.all(np.diff(a.arrival_times) > 0)
    assert np.all(a.service_times > 0)
    assert np.all(a.waiting_times >= 0)
    np.testing.assert_allclose(a.departure_times, a.service_start_times + a.service_times)
    np.testing.assert_allclose(a.system_times, a.waiting_times + a.service_times)
    assert np.all(np.diff(a.departure_times) > 0)


def test_fifo_schedule_matches_hand_calculation():
    arrivals = np.array([1, 3, 4, 7, 8], dtype=float)
    services = np.array([2, 4, 3, 1, 2], dtype=float)
    starts, departures = schedule_fifo(arrivals, services)
    np.testing.assert_array_equal(starts, [1, 3, 7, 10, 11])
    np.testing.assert_array_equal(departures, [3, 7, 10, 11, 13])


def test_event_integration_matches_hand_calculated_occupancy():
    # One customer occupies [0, 2), the second arrives at 1 and leaves at 3.
    mean_queue, utilization = _time_average_states(
        np.array([0.0, 1.0]), np.array([2.0, 3.0]), 0.0, 3.0
    )
    assert mean_queue == pytest.approx(1 / 3)
    assert utilization == pytest.approx(1.0)


def test_exponential_generators_have_requested_means():
    rng = np.random.default_rng(99)
    gaps = rng.exponential(scale=1 / 4, size=100_000)
    services = rng.exponential(scale=1 / 5, size=100_000)
    assert gaps.mean() == pytest.approx(.25, abs=.004)
    assert services.mean() == pytest.approx(.2, abs=.003)


@pytest.mark.parametrize("arrival,service,n,warmup", [
    (1, 1, 2, 0), (0, 1, 2, 0), (.9, .8, 2, 0), (.5, 1, 1, 0), (.5, 1, 2, 1),
])
def test_invalid_simulator_inputs(arrival, service, n, warmup):
    with pytest.raises(ValueError):
        simulate_replication(arrival, service, n, np.random.default_rng(1), warmup)


def test_queue_and_utilization_are_bounded():
    result = simulate_replication(.6, 1, 1_000, np.random.default_rng(7), warmup=100)
    assert result.mean_queue_length >= 0
    assert 0 <= result.utilization <= 1
    assert np.all(result.queue_lengths_at_arrivals >= 0)
