"""Independent-replication experiments and theory comparisons."""

from dataclasses import dataclass
import csv
from pathlib import Path
import numpy as np

from .simulator import ReplicationResult, simulate_replication
from .statistics import Estimate, estimate
from .theory import MM1Theory

METRICS = ("mean_waiting_time", "mean_system_time", "probability_wait",
           "server_utilization", "mean_queue_length")


@dataclass(frozen=True)
class MetricComparison:
    metric: str
    estimate: Estimate
    theoretical: float

    @property
    def absolute_error(self) -> float:
        return abs(self.estimate.mean - self.theoretical)

    @property
    def relative_error(self) -> float:
        return self.absolute_error / abs(self.theoretical) if self.theoretical else float("nan")


@dataclass(frozen=True)
class ExperimentResult:
    rho: float
    arrival_rate: float
    service_rate: float
    comparisons: dict[str, MetricComparison]
    replications: tuple[ReplicationResult, ...]


def run_experiment(rho: float, service_rate: float = 1.0, customers: int = 20_000,
                   replications: int = 20, seed: int = 42, warmup: int = 2_000) -> ExperimentResult:
    """Run independent replications at a selected utilization."""
    if not 0 < rho < 1:
        raise ValueError("rho must lie strictly between 0 and 1")
    if not np.isfinite(service_rate) or service_rate <= 0:
        raise ValueError("service_rate must be finite and positive")
    if isinstance(replications, bool) or not isinstance(replications, int) or replications < 2:
        raise ValueError("replications must be an integer of at least 2")
    arrival_rate = rho * service_rate
    theory = MM1Theory(arrival_rate, service_rate)
    streams = np.random.SeedSequence(seed).spawn(replications)
    runs = tuple(simulate_replication(arrival_rate, service_rate, customers,
                                      np.random.default_rng(stream), warmup)
                 for stream in streams)
    values = {
        "mean_waiting_time": [float(np.mean(run.waiting_times)) for run in runs],
        "mean_system_time": [float(np.mean(run.system_times)) for run in runs],
        "probability_wait": [float(np.mean(run.waiting_times > 0.0)) for run in runs],
        "server_utilization": [run.utilization for run in runs],
        "mean_queue_length": [run.mean_queue_length for run in runs],
    }
    exact = theory.as_dict()
    comparisons = {name: MetricComparison(name, estimate(sample), exact[name])
                   for name, sample in values.items()}
    return ExperimentResult(rho, arrival_rate, service_rate, comparisons, runs)


def run_study(rhos: tuple[float, ...] = (0.2, 0.4, 0.6, 0.8, 0.9, 0.95),
              service_rate: float = 1.0, customers: int = 20_000,
              replications: int = 20, seed: int = 42, warmup: int = 2_000) -> list[ExperimentResult]:
    """Run one experiment for each requested traffic intensity."""
    return [run_experiment(rho, service_rate, customers, replications,
                           seed + i * 1_000_003, warmup) for i, rho in enumerate(rhos)]


def write_comparisons(results: list[ExperimentResult], path: str | Path) -> None:
    """Write estimates, theory, errors, and confidence limits as CSV."""
    target = Path(path)
    target.parent.mkdir(parents=True, exist_ok=True)
    with target.open("w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow(["rho", "metric", "estimate", "theory", "absolute_error",
                         "relative_error", "ci_low", "ci_high", "standard_error"])
        for result in results:
            for name in METRICS:
                item = result.comparisons[name]
                e = item.estimate
                writer.writerow([result.rho, name, e.mean, item.theoretical,
                                 item.absolute_error, item.relative_error, e.ci_low,
                                 e.ci_high, e.standard_error])
