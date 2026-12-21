"""Analytical stationary results for the M/M/1 queue."""

from dataclasses import dataclass
import math


@dataclass(frozen=True)
class MM1Theory:
    """Exact steady-state quantities for arrival rate lambda and service rate mu."""

    arrival_rate: float
    service_rate: float

    def __post_init__(self) -> None:
        if not math.isfinite(self.arrival_rate) or self.arrival_rate <= 0:
            raise ValueError("arrival_rate must be finite and positive")
        if not math.isfinite(self.service_rate) or self.service_rate <= 0:
            raise ValueError("service_rate must be finite and positive")
        if self.arrival_rate >= self.service_rate:
            raise ValueError("an M/M/1 stationary distribution requires arrival_rate < service_rate")

    @property
    def rho(self) -> float:
        return self.arrival_rate / self.service_rate

    @property
    def mean_number_system(self) -> float:
        return self.rho / (1.0 - self.rho)

    @property
    def mean_number_queue(self) -> float:
        return self.rho**2 / (1.0 - self.rho)

    @property
    def mean_system_time(self) -> float:
        return 1.0 / (self.service_rate - self.arrival_rate)

    @property
    def mean_waiting_time(self) -> float:
        return self.arrival_rate / (self.service_rate * (self.service_rate - self.arrival_rate))

    @property
    def probability_wait(self) -> float:
        return self.rho

    def probability_n(self, n: int) -> float:
        """Return stationary probability of exactly n customers in the system."""
        if isinstance(n, bool) or not isinstance(n, int) or n < 0:
            raise ValueError("n must be a non-negative integer")
        return (1.0 - self.rho) * self.rho**n

    def as_dict(self) -> dict[str, float]:
        return {
            "mean_waiting_time": self.mean_waiting_time,
            "mean_system_time": self.mean_system_time,
            "probability_wait": self.probability_wait,
            "server_utilization": self.rho,
            "mean_queue_length": self.mean_number_queue,
        }
