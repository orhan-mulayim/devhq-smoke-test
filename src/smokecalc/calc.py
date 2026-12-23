"""Pure arithmetic helpers with explicit error handling."""

import math
from collections import Counter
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


def mode(values: Iterable[float]) -> float:
    """Return the most frequent value; ties go to the smallest; an empty input is an error."""
    items = list(values)
    if not items:
        raise ValueError("mode() requires at least one value")
    counts = Counter(items)
    highest = max(counts.values())
    return min(item for item, count in counts.items() if count == highest)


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


def count_positive(values: Iterable[float]) -> int:
    """Return how many values are greater than zero; zero and negative values are not counted."""
    return sum(1 for item in values if item > 0)


def percent(part: float, whole: float) -> float:
    """Return part as a percentage of whole, rounded to two decimals."""
    if whole == 0:
        raise ZeroDivisionError("whole must not be zero")
    return round(part / whole * 100, 2)


def normalize(values: Iterable[float]) -> list[float]:
    """Rescale values to [0, 1] as a new list; all-equal values give 0.0; empty is an error."""
    items = list(values)
    if not items:
        raise ValueError("normalize() requires at least one value")
    low = minimum(items)
    high = maximum(items)
    if low == high:
        return [0.0] * len(items)
    span = high - low
    return [(item - low) / span for item in items]


def cumulative_sum(values: Iterable[float]) -> list[float]:
    """Return the running totals of values as a new list; an empty input gives an empty list."""
    totals = []
    running = 0
    for item in values:
        running += item
        totals.append(running)
    return totals


def cumulative_product(values: Iterable[float]) -> list[float]:
    """Return the running products of values as a new list; an empty input gives an empty list."""
    products = []
    running = 1
    for item in values:
        running *= item
        products.append(running)
    return products


def moving_average(values: Iterable[float], window: int) -> list[float]:
    """Return the mean of each run of window consecutive values; window below 1 is an error."""
    if window < 1:
        raise ValueError("moving_average() requires window >= 1")
    items = list(values)
    return [
        sum(items[start : start + window]) / window
        for start in range(len(items) - window + 1)
    ]


def differences(values: Iterable[float]) -> list[float]:
    """Return successive differences as a new list; fewer than two values give an empty list."""
    items = list(values)
    return [items[index + 1] - items[index] for index in range(len(items) - 1)]


def running_max(values: Iterable[float]) -> list[float]:
    """Return the prefix maxima of values as a new list; an empty input gives an empty list."""
    maxima: list[float] = []
    for item in values:
        if maxima:
            item = max(maxima[-1], item)
        maxima.append(item)
    return maxima


def spread(values: Iterable[float]) -> float:
    """Return the largest value minus the smallest; an empty input is an error."""
    items = list(values)
    if not items:
        raise ValueError("spread() requires at least one value")
    return max(items) - min(items)
