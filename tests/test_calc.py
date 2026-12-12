import re

import pytest

import smokecalc
from smokecalc import add, clamp, maximum, mean, minimum, percent


def test_add_integers_and_floats():
    assert add(2, 3) == 5
    assert add(0.5, 0.25) == pytest.approx(0.75)


def test_mean_of_values():
    assert mean([1, 2, 3, 4]) == 2.5
    assert mean(iter([7])) == 7


def test_mean_rejects_empty_input():
    with pytest.raises(ValueError, match="at least one value"):
        mean([])


@pytest.mark.parametrize(
    ("value", "expected"),
    [(-5, 0), (0, 0), (5, 5), (10, 10), (15, 10)],
)
def test_clamp_limits_to_range(value, expected):
    assert clamp(value, 0, 10) == expected


def test_clamp_rejects_inverted_range():
    with pytest.raises(ValueError, match="greater than high"):
        clamp(1, 10, 0)


def test_percent_rounds_to_two_decimals():
    assert percent(1, 3) == 33.33
    assert percent(50, 200) == 25.0


def test_percent_rejects_zero_whole():
    with pytest.raises(ZeroDivisionError):
        percent(1, 0)


def test_maximum_returns_largest_of_unsorted_list():
    assert maximum([3, 1, 2]) == 3


def test_maximum_of_single_value():
    assert maximum([7]) == 7


def test_maximum_of_all_negative_values():
    assert maximum([-4, -1, -3]) == -1


def test_maximum_accepts_generator():
    assert maximum(x for x in [2, 5]) == 5


@pytest.mark.parametrize(
    "values",
    [[], (x for x in [])],
    ids=["empty_list", "empty_generator"],
)
def test_maximum_rejects_empty_input(values):
    with pytest.raises(ValueError, match=re.escape("maximum() requires at least one value")):
        maximum(values)


def test_maximum_is_exported_from_package():
    assert "maximum" in smokecalc.__all__
    assert smokecalc.maximum is maximum


def test_minimum_returns_smallest_of_unsorted_list():
    assert minimum([3, 1, 2]) == 1


def test_minimum_of_single_value():
    assert minimum([7]) == 7


def test_minimum_of_all_negative_values():
    assert minimum([-4, -1, -3]) == -4


def test_minimum_accepts_generator():
    assert minimum(x for x in [5, 2]) == 2


@pytest.mark.parametrize(
    "values",
    [[], (x for x in [])],
    ids=["empty_list", "empty_generator"],
)
def test_minimum_rejects_empty_input(values):
    with pytest.raises(ValueError, match=re.escape("minimum() requires at least one value")):
        minimum(values)


def test_minimum_is_exported_from_package():
    assert "minimum" in smokecalc.__all__
    assert smokecalc.minimum is minimum
