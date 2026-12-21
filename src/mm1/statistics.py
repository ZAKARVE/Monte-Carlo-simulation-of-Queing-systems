"""Descriptive statistics and replication-level confidence intervals."""

from dataclasses import dataclass
import math
from collections.abc import Sequence
import numpy as np

# Two-sided 95% Student-t critical values for the common small replication counts.
# For larger degrees of freedom the normal limit 1.96 is used (at df=30 error < .01).
_T95 = {1: 12.706, 2: 4.303, 3: 3.182, 4: 2.776, 5: 2.571, 6: 2.447,
        7: 2.365, 8: 2.306, 9: 2.262, 10: 2.228, 11: 2.201, 12: 2.179,
        13: 2.160, 14: 2.145, 15: 2.131, 16: 2.120, 17: 2.110,
        18: 2.101, 19: 2.093, 20: 2.086, 21: 2.080, 22: 2.074,
        23: 2.069, 24: 2.064, 25: 2.060, 26: 2.056, 27: 2.052,
        28: 2.048, 29: 2.045}


@dataclass(frozen=True)
class Estimate:
    mean: float
    variance: float
    standard_deviation: float
    standard_error: float
    ci_low: float
    ci_high: float
    n: int


def estimate(values: Sequence[float] | np.ndarray, confidence: float = 0.95) -> Estimate:
    """Summarize independent observations; CI uses a two-sided t/normal critical value."""
    array = np.asarray(values, dtype=float)
    if array.ndim != 1 or array.size < 2 or not np.all(np.isfinite(array)):
        raise ValueError("values must be a finite one-dimensional sample of size at least 2")
    if not 0.0 < confidence < 1.0:
        raise ValueError("confidence must lie strictly between 0 and 1")
    n = int(array.size)
    mean = float(np.mean(array))
    variance = float(np.var(array, ddof=1))
    sd = math.sqrt(variance)
    se = sd / math.sqrt(n)
    if confidence != 0.95:
        raise ValueError("only 95% confidence intervals are supported")
    critical = _T95.get(n - 1, 1.96)
    half_width = critical * se
    return Estimate(mean, variance, sd, se, mean - half_width, mean + half_width, n)
