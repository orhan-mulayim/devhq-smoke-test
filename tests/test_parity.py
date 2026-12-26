import doctest

import pytest

import smokecalc
from smokecalc import parity
from smokecalc.parity import count_even


class SingleIterationOnly:
    def __init__(self, items):
        self._items = list(items)
        self._iterated = False

    def __iter__(self):
        if self._iterated:
            raise AssertionError("input was iterated more than once")
        self._iterated = True
        return iter(self._items)


def test_returns_int():
    result = count_even([2, 4])

    assert type(result) is int


def test_spec_example_counts_four():
    assert count_even([-4, -1, 0, 2, 2, 3]) == 4


def test_empty_input_returns_zero():
    assert count_even([]) == 0


def test_all_odd_input_returns_zero():
    assert count_even([1, 3, -5, 7]) == 0


def test_repeated_evens_are_counted_each_time():
    assert count_even([2, 2]) == 2
    assert count_even([0, 0, 0]) == 3


def test_negative_evens_are_counted():
    assert count_even([-2, -4, -5]) == 2


def test_list_input():
    assert count_even([-4, -1, 0, 2, 2, 3]) == 4


def test_tuple_input():
    assert count_even((-4, -1, 0, 2, 2, 3)) == 4


def test_single_pass_generator_input():
    values = (value for value in [-4, -1, 0, 2, 2, 3])

    assert count_even(values) == 4


def test_iterable_is_traversed_only_once():
    values = SingleIterationOnly([-4, -1, 0, 2, 2, 3])

    assert count_even(values) == 4


def test_input_list_is_not_modified():
    values = [-4, -1, 0, 2, 2, 3]
    before = list(values)

    count_even(values)

    assert values == before


def test_docstring_example_is_correct():
    results = doctest.testmod(parity, verbose=False)

    assert results.attempted > 0
    assert results.failed == 0


def test_count_even_is_not_exported_from_package():
    assert not hasattr(smokecalc, "count_even")
    with pytest.raises(ImportError):
        from smokecalc import count_even as exported  # noqa: F401
