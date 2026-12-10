import pytest

import smokecalc
from smokecalc import add, clamp, mean, median, percent


def test_add_integers_and_floats():
    assert add(2, 3) == 5
    assert add(0.5, 0.25) == pytest.approx(0.75)


def test_mean_of_values():
    assert mean([1, 2, 3, 4]) == 2.5
    assert mean(iter([7])) == 7


def test_mean_rejects_empty_input():
    with pytest.raises(ValueError, match="at least one value"):
        mean([])


def test_median_odd_count_returns_middle_value():
    assert median([3, 1, 2]) == 2


def test_median_even_count_averages_middle_pair():
    assert median([4, 1, 3, 2]) == 2.5


def test_median_accepts_unsorted_input():
    assert median([9, -1, 4, 0, 7]) == 4
    assert median([10, 2, 8, 6]) == 7


def test_median_rejects_empty_input():
    with pytest.raises(ValueError, match="median\\(\\) requires at least one value"):
        median([])


def test_median_consumes_iterable_once():
    pulled = []

    def values():
        for value in [5, 1, 3]:
            pulled.append(value)
            yield value

    assert median(values()) == 3
    assert pulled == [5, 1, 3]


def test_median_is_exported_from_package():
    assert "median" in smokecalc.__all__
    assert smokecalc.median is median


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
