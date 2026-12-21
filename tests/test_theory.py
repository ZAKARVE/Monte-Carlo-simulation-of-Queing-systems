import math
import pytest

from mm1.theory import MM1Theory


def test_mm1_values_and_little_law():
    model = MM1Theory(4, 5)
    assert model.rho == pytest.approx(.8)
    assert model.mean_number_system == pytest.approx(4)
    assert model.mean_number_queue == pytest.approx(3.2)
    assert model.mean_system_time == pytest.approx(1)
    assert model.mean_waiting_time == pytest.approx(.8)
    assert model.probability_wait == pytest.approx(.8)
    assert model.arrival_rate * model.mean_system_time == pytest.approx(model.mean_number_system)
    assert model.arrival_rate * model.mean_waiting_time == pytest.approx(model.mean_number_queue)
    assert sum(model.probability_n(n) for n in range(1000)) == pytest.approx(1)


@pytest.mark.parametrize("rates", [(1, 1), (2, 1), (0, 1), (1, 0), (math.inf, 2)])
def test_invalid_rates(rates):
    with pytest.raises(ValueError):
        MM1Theory(*rates)


def test_probability_n_rejects_bad_state():
    with pytest.raises(ValueError):
        MM1Theory(1, 2).probability_n(-1)
