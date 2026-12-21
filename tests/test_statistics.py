import numpy as np
import pytest

from mm1.statistics import estimate


def test_estimator_known_values():
    result = estimate([1, 2, 3, 4])
    assert result.mean == pytest.approx(2.5)
    assert result.variance == pytest.approx(5 / 3)
    assert result.standard_deviation == pytest.approx(np.sqrt(5 / 3))
    assert result.standard_error == pytest.approx(np.sqrt(5 / 12))
    assert result.ci_low < result.mean < result.ci_high
    assert result.n == 4


@pytest.mark.parametrize("values", [[], [1], [[1, 2]], [1, np.nan]])
def test_bad_samples_rejected(values):
    with pytest.raises(ValueError):
        estimate(values)


def test_unsupported_confidence_rejected():
    with pytest.raises(ValueError):
        estimate([1, 2, 3], confidence=.9)
