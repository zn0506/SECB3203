"""Week 9 - NumPy for a genes x samples count matrix."""

import numpy as np


def cpm(counts: np.ndarray) -> np.ndarray:
    """Counts per million, computed per sample (column)."""

    counts_float = np.asarray(counts, dtype=float)

    totals = counts_float.sum(axis=0)

    if np.any(totals == 0):
        raise ValueError("Sample total cannot be zero")

    return (counts_float / totals) * 1_000_000


def log2p(x: np.ndarray, pseudocount: float = 1.0) -> np.ndarray:
    """log2(x + pseudocount); the pseudocount avoids log2(0)."""
    x_float = np.asarray(x, dtype=float)

    if pseudocount <= 0:
        raise ValueError("Pseudocount must be positive")

    if np.any(x_float < 0):
        raise ValueError("Input array must be non-negative")

    return np.log2(x_float + pseudocount)


def zscore_rows(x: np.ndarray) -> np.ndarray:
    """Standardise each row (gene) to mean 0 and standard deviation 1.

    Uses the population standard deviation. Rows with zero variance become 0.0.
    """
    x_float = np.asarray(x, dtype=float)

    mean = x_float.mean(axis=1, keepdims=True)

    std = x_float.std(axis=1, ddof=0, keepdims=True)

    centered = x_float - mean
    return np.divide(
        centered,
        std,
        out=np.zeros_like(centered),
        where=std > 0,
    )


def top_variable(x: np.ndarray, n: int) -> np.ndarray:
    """Indices of the n rows with the highest variance, most variable first."""
    x_float = np.asarray(x, dtype=float)

    variance = x_float.var(axis=1)

    indices = np.argsort(-variance, kind="stable")

    return indices[:n]
