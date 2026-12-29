"""Integer parity helpers."""

from collections.abc import Iterable


def count_even(values: Iterable[int]) -> int:
    """Return how many values are even; every occurrence is counted.

    >>> count_even([-4, -1, 0, 2, 2, 3])
    4
    """
    return sum(1 for value in values if value % 2 == 0)
