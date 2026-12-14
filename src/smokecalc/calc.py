"""Pure arithmetic helpers with explicit error handling."""

import math
from collections.abc import Iterable


def add(a: float, b: float) -> float:
    """Return the sum of two numbers."""
    return a + b


def mean(values: Iterable[float]) -> float:
    """Return the arithmetic mean; an empty input is an error, not zero."""
    items = list(values)
    if not items:
        raise ValueError("mean() requires at least one value")
    return sum(items) / len(items)


def maximum(values: Iterable[float]) -> float:
    """Return the largest value; an empty input is an error."""
    items = list(values)
    if not items:
        raise ValueError("maximum() requires at least one value")
    return max(items)


def minimum(values: Iterable[float]) -> float:
    """Return the smallest value; an empty input is an error."""
    items = list(values)
    if not items:
        raise ValueError("minimum() requires at least one value")
    return min(items)


def median(values: Iterable[float]) -> float:
    """Return the median as a float; an empty input is an error."""
    items = sorted(values)
    if not items:
        raise ValueError("median() requires at least one value")
    middle = len(items) // 2
    if len(items) % 2:
        return float(items[middle])
    return (items[middle - 1] + items[middle]) / 2


def variance(values: Iterable[float]) -> float:
    """Return the population variance; an empty input is an error."""
    items = list(values)
    if not items:
        raise ValueError("variance() requires at least one value")
    average = sum(items) / len(items)
    return sum((item - average) ** 2 for item in items) / len(items)


def stdev(values: Iterable[float]) -> float:
    """Return the population standard deviation; an empty input is an error."""
    items = list(values)
    if not items:
        raise ValueError("stdev() requires at least one value")
    return math.sqrt(variance(items))


def geometric_mean(values: Iterable[float]) -> float:
    """Return the geometric mean of positive values, computed in log space to avoid overflow."""
    items = list(values)
    if not items:
        raise ValueError("geometric_mean() requires at least one value")
    if any(item <= 0 for item in items):
        raise ValueError("geometric_mean() requires positive values")
    if len(items) == 1:
        return float(items[0])
    return math.exp(math.fsum(math.log(item) for item in items) / len(items))


def harmonic_mean(values: Iterable[float]) -> float:
    """Return the harmonic mean of positive values."""
    items = list(values)
    if not items:
        raise ValueError("harmonic_mean() requires at least one value")
    if any(item <= 0 for item in items):
        raise ValueError("harmonic_mean() requires positive values")
    return len(items) / sum(1 / item for item in items)


def clamp(value: float, low: float, high: float) -> float:
    """Limit value to the closed range [low, high]."""
    if low > high:
        raise ValueError("low must not be greater than high")
    if value < low:
        return low
    if value > high:
        return high
    return value


def percent(part: float, whole: float) -> float:
    """Return part as a percentage of whole, rounded to two decimals."""
    if whole == 0:
        raise ZeroDivisionError("whole must not be zero")
    return round(part / whole * 100, 2)


def percentile(values: Iterable[float], p: float) -> float:
    """Return the p-th percentile (0 to 100) by linear interpolation between closest ranks."""
    if not 0 <= p <= 100:
        raise ValueError("percentile() requires 0 <= p <= 100")
    items = sorted(values)
    if not items:
        raise ValueError("percentile() requires at least one value")
    rank = p / 100 * (len(items) - 1)
    lower = math.floor(rank)
    upper = min(lower + 1, len(items) - 1)
    return float(items[lower] + (items[upper] - items[lower]) * (rank - lower))
