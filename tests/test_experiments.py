import pytest

from mm1.experiments import run_experiment


def test_independent_replication_experiment_is_reproducible():
    a = run_experiment(.5, 1, customers=1_000, replications=4, seed=3, warmup=100)
    b = run_experiment(.5, 1, customers=1_000, replications=4, seed=3, warmup=100)
    assert a.comparisons["mean_waiting_time"].estimate.mean == pytest.approx(
        b.comparisons["mean_waiting_time"].estimate.mean)
    assert len(a.replications) == 4


def test_large_run_is_reasonably_close_to_mm1_theory():
    result = run_experiment(.5, 1, customers=20_000, replications=12, seed=191, warmup=1_000)
    wait = result.comparisons["mean_waiting_time"]
    utilization = result.comparisons["server_utilization"]
    # Broad statistical tolerances avoid requiring any particular noisy realization.
    assert wait.estimate.mean == pytest.approx(wait.theoretical, rel=.12)
    assert utilization.estimate.mean == pytest.approx(utilization.theoretical, abs=.04)


def test_bad_experiment_parameters_rejected():
    with pytest.raises(ValueError):
        run_experiment(1.0, 1, customers=100, replications=2, warmup=0)
