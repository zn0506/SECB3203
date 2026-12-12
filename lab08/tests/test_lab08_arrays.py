import warnings

import numpy as np
import pytest

from src.arrays import zscore_rows


def test_zscore_rows_normal():
    x = np.array([[2, 4, 6]])

    result = zscore_rows(x)

    expected = np.array([[-1.22474487, 0.0, 1.22474487]])

    assert result == pytest.approx(expected)
    assert result.mean(axis=1) == pytest.approx([0.0])
    assert result.std(axis=1) == pytest.approx([1.0])


def test_zscore_rows_non_square():
    x = np.array(
        [
            [2, 4, 6, 8],
            [10, 20, 30, 40],
        ]
    )

    result = zscore_rows(x)

    assert result.shape == (2, 4)
    assert result.mean(axis=1) == pytest.approx([0.0, 0.0])
    assert result.std(axis=1) == pytest.approx([1.0, 1.0])


def test_zscore_rows_zero_variance():
    x = np.array(
        [
            [7, 7, 7],
            [2, 4, 6],
        ]
    )

    with warnings.catch_warnings():
        warnings.simplefilter("error", RuntimeWarning)
        result = zscore_rows(x)

    assert result[0] == pytest.approx([0.0, 0.0, 0.0])
    assert result[1] == pytest.approx([-1.22474487, 0.0, 1.22474487])
    assert not np.any(np.isnan(result))
    assert not np.any(np.isinf(result))
