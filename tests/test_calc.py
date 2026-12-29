import inspect
import math
import re

import pytest

import smokecalc
from smokecalc import (
    add,
    calc,
    clamp,
    count_positive,
    cumulative_product,
    cumulative_sum,
    differences,
    geometric_mean,
    harmonic_mean,
    maximum,
    mean,
    median,
    minimum,
    mode,
    moving_average,
    normalize,
    percent,
    running_max,
    spread,
    stdev,
    variance,
)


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


def test_median_of_odd_count_returns_middle_value():
    assert median([1, 2, 3]) == 2.0


def test_median_of_even_count_returns_mean_of_middle_values():
    assert median([1, 2, 3, 4]) == 2.5


def test_median_does_not_depend_on_input_order():
    assert median([5, 1, 4, 2, 3]) == 3.0
    assert median([3, 2, 1]) == median([1, 2, 3])


def test_median_accepts_generator():
    assert median(x for x in [3, 1, 2]) == 2.0


@pytest.mark.parametrize(
    ("values", "expected"),
    [([1, 3], 2.0), ([1, 2, 3], 2.0), ([4], 4.0)],
)
def test_median_always_returns_float(values, expected):
    result = median(values)
    assert isinstance(result, float)
    assert result == expected


def test_median_does_not_modify_caller_list():
    values = [5, 1, 4, 2, 3]
    median(values)
    assert values == [5, 1, 4, 2, 3]


@pytest.mark.parametrize(
    "values",
    [[], (x for x in [])],
    ids=["empty_list", "empty_generator"],
)
def test_median_rejects_empty_input(values):
    with pytest.raises(ValueError, match=re.escape("median() requires at least one value")):
        median(values)


def test_median_is_exported_from_package():
    assert "median" in smokecalc.__all__
    assert smokecalc.median is median


def test_variance_of_known_data_set():
    assert variance([2, 4, 4, 4, 5, 5, 7, 9]) == 4.0


def test_variance_of_single_value_is_zero():
    result = variance([7])
    assert isinstance(result, float)
    assert result == 0.0


def test_variance_generator_matches_list():
    assert variance(x for x in [2, 4, 4, 4, 5, 5, 7, 9]) == variance([2, 4, 4, 4, 5, 5, 7, 9])


def test_variance_returns_float_for_integer_input():
    result = variance([1, 2, 3])
    assert isinstance(result, float)
    assert result == pytest.approx(2 / 3)


def test_variance_does_not_modify_caller_list():
    values = [5, 1, 4, 2, 3]
    variance(values)
    assert values == [5, 1, 4, 2, 3]


@pytest.mark.parametrize(
    "values",
    [[], (x for x in [])],
    ids=["empty_list", "empty_generator"],
)
def test_variance_rejects_empty_input(values):
    with pytest.raises(ValueError, match=re.escape("variance() requires at least one value")):
        variance(values)


def test_variance_empty_input_error_message_is_exact():
    with pytest.raises(ValueError) as error:
        variance([])
    assert str(error.value) == "variance() requires at least one value"


def test_variance_is_exported_from_package():
    assert "variance" in smokecalc.__all__
    assert smokecalc.variance is variance


def test_stdev_of_known_data_set():
    assert stdev([2, 4, 4, 4, 5, 5, 7, 9]) == 2.0


def test_stdev_of_single_value_is_zero():
    assert stdev([7]) == 0.0


def test_stdev_is_square_root_of_variance():
    values = [2, 4, 4, 4, 5, 5, 7, 9]
    assert stdev(values) == math.sqrt(variance(values))


def test_stdev_generator_matches_list():
    assert stdev(x for x in [2, 4, 4, 4, 5, 5, 7, 9]) == 2.0
    assert stdev(x for x in [1, 2, 3]) == stdev([1, 2, 3])


def test_stdev_returns_float_for_integer_input():
    result = stdev([1, 2, 3])
    assert isinstance(result, float)
    assert result == pytest.approx(math.sqrt(2 / 3))


def test_stdev_does_not_modify_caller_list():
    values = [5, 1, 4, 2, 3]
    stdev(values)
    assert values == [5, 1, 4, 2, 3]


@pytest.mark.parametrize(
    "values",
    [[], (x for x in [])],
    ids=["empty_list", "empty_generator"],
)
def test_stdev_rejects_empty_input(values):
    with pytest.raises(ValueError, match="at least one value"):
        stdev(values)


def test_stdev_empty_input_error_message_is_exact():
    with pytest.raises(ValueError) as error:
        stdev([])
    assert str(error.value) == "stdev() requires at least one value"


def test_stdev_is_exported_from_package():
    assert "stdev" in smokecalc.__all__
    assert smokecalc.stdev is stdev


def test_geometric_mean_of_integers():
    assert geometric_mean([1, 2, 4]) == pytest.approx(2.0)


def test_geometric_mean_of_floats():
    assert geometric_mean([2.0, 8.0]) == pytest.approx(4.0)


def test_geometric_mean_accepts_generator_same_as_list():
    assert geometric_mean(x for x in [1, 2, 4]) == geometric_mean([1, 2, 4])


def test_geometric_mean_of_single_value_is_float():
    result = geometric_mean([7])
    assert isinstance(result, float)
    assert result == 7.0


@pytest.mark.parametrize(
    "values",
    [[], (x for x in [])],
    ids=["empty_list", "empty_generator"],
)
def test_geometric_mean_rejects_empty_input(values):
    with pytest.raises(ValueError, match=re.escape("geometric_mean() requires at least one value")):
        geometric_mean(values)


@pytest.mark.parametrize("values", [[1, 0, 2], [3, -1]], ids=["zero", "negative"])
def test_geometric_mean_rejects_non_positive_values(values):
    with pytest.raises(ValueError):
        geometric_mean(values)


def test_geometric_mean_does_not_modify_caller_list():
    values = [1, 2, 4]
    geometric_mean(values)
    assert values == [1, 2, 4]


def test_geometric_mean_stays_finite_for_long_large_inputs():
    result = geometric_mean([1e300] * 10000)
    assert math.isfinite(result)
    assert result == pytest.approx(1e300)


def test_geometric_mean_is_exported_from_package():
    assert "geometric_mean" in smokecalc.__all__
    assert smokecalc.geometric_mean is geometric_mean


def test_harmonic_mean_of_integers():
    result = harmonic_mean([1, 2, 4])
    assert isinstance(result, float)
    assert result == pytest.approx(3 / 1.75)


def test_harmonic_mean_of_floats():
    result = harmonic_mean([0.5, 1.5])
    assert isinstance(result, float)
    assert result == pytest.approx(0.75)


def test_harmonic_mean_generator_matches_list():
    assert harmonic_mean(x for x in [1, 2, 4]) == harmonic_mean([1, 2, 4])


def test_harmonic_mean_of_single_value():
    result = harmonic_mean([4])
    assert isinstance(result, float)
    assert result == 4.0


@pytest.mark.parametrize(
    "values",
    [[], (x for x in [])],
    ids=["empty_list", "empty_generator"],
)
def test_harmonic_mean_rejects_empty_input(values):
    with pytest.raises(ValueError, match=re.escape("harmonic_mean() requires at least one value")):
        harmonic_mean(values)


@pytest.mark.parametrize("values", [[1, 0, 2], [1, -3]], ids=["zero", "negative"])
def test_harmonic_mean_rejects_non_positive_values(values):
    with pytest.raises(ValueError, match=re.escape("harmonic_mean() requires positive values")):
        harmonic_mean(values)


def test_harmonic_mean_does_not_modify_caller_list():
    values = [1, 2, 4]
    harmonic_mean(values)
    assert values == [1, 2, 4]


def test_harmonic_mean_is_exported_from_package():
    assert "harmonic_mean" in smokecalc.__all__
    assert smokecalc.harmonic_mean is harmonic_mean


def test_mode_of_integers():
    result = mode([1, 2, 2, 3])
    assert result == 2
    assert isinstance(result, int)


def test_mode_of_floats_returns_float():
    result = mode([1.5, 2.5, 2.5])
    assert result == 2.5
    assert isinstance(result, float)


def test_mode_accepts_generator_same_as_list():
    assert mode(x for x in [1, 2, 2, 3]) == mode([1, 2, 2, 3])


def test_mode_of_single_element_returns_that_element():
    assert mode([7]) == 7
    assert mode([7.5]) == 7.5


def test_mode_tie_returns_smallest_tied_value():
    assert mode([3, 1, 3, 1, 2]) == 1


def test_mode_treats_equal_values_of_different_types_as_same():
    assert mode([1, 1.0, 2]) == 1


@pytest.mark.parametrize(
    "values",
    [[], (x for x in [])],
    ids=["empty_list", "empty_generator"],
)
def test_mode_rejects_empty_input(values):
    with pytest.raises(ValueError, match=re.escape("mode() requires at least one value")):
        mode(values)


def test_mode_does_not_modify_caller_list():
    values = [3, 1, 3, 1, 2]
    mode(values)
    assert values == [3, 1, 3, 1, 2]


def test_spread_of_positive_integers_returns_int():
    result = spread([3, 1, 2])
    assert result == 2
    assert isinstance(result, int)


def test_spread_of_floats():
    assert spread([1.5, 4.0, 2.25]) == 2.5


def test_spread_of_all_negative_values():
    assert spread([-4, -1, -3]) == 3


def test_spread_of_mixed_sign_values():
    assert spread([-5, 0, 7]) == 12


def test_spread_of_mixed_int_and_float_follows_native_subtraction():
    assert spread([1, 2.5]) == 1.5


def test_spread_accepts_generator():
    assert spread(x for x in [5, 2, 9]) == 7


def test_spread_of_single_value_is_zero():
    assert spread([7]) == 0


@pytest.mark.parametrize(
    "values",
    [[], (x for x in [])],
    ids=["empty_list", "empty_generator"],
)
def test_spread_rejects_empty_input(values):
    with pytest.raises(ValueError, match=re.escape("spread() requires at least one value")):
        spread(values)


def test_spread_empty_input_error_message_is_exact():
    with pytest.raises(ValueError) as error:
        spread([])
    assert str(error.value) == "spread() requires at least one value"


def test_spread_does_not_modify_caller_list():
    values = [3, 1, 2]
    spread(values)
    assert values == [3, 1, 2]


def test_spread_is_exported_from_package():
    assert "spread" in smokecalc.__all__
    assert smokecalc.spread is calc.spread


def test_mode_is_exported_from_package():
    assert "mode" in smokecalc.__all__
    assert smokecalc.mode is mode


def test_cumulative_sum_of_integers():
    assert cumulative_sum([1, 2, 3]) == [1, 3, 6]


def test_cumulative_sum_preserves_integer_type():
    result = cumulative_sum([1, 2])
    assert result == [1, 3]
    assert all(type(item) is int for item in result)


def test_cumulative_sum_of_floats():
    assert cumulative_sum([0.5, 0.25]) == pytest.approx([0.5, 0.75])


def test_cumulative_sum_returns_floats_for_float_input():
    result = cumulative_sum([0.5, 0.25])
    assert all(isinstance(item, float) for item in result)


def test_cumulative_sum_accepts_generator():
    assert cumulative_sum(x for x in [1, 2, 3]) == cumulative_sum([1, 2, 3]) == [1, 3, 6]


def test_cumulative_sum_of_single_element():
    assert cumulative_sum([7]) == [7]


def test_cumulative_sum_of_negative_numbers():
    assert cumulative_sum([-1, 2, -3]) == [-1, 1, -2]


def test_cumulative_sum_of_empty_list_is_empty_list():
    assert cumulative_sum([]) == []


def test_cumulative_sum_of_empty_generator_is_empty_list():
    assert cumulative_sum(x for x in []) == []


def test_cumulative_sum_does_not_modify_caller_list():
    values = [1, 2, 3]
    cumulative_sum(values)
    assert values == [1, 2, 3]


def test_cumulative_sum_returns_new_list_each_call():
    values = [1, 2, 3]
    first = cumulative_sum(values)
    second = cumulative_sum(values)
    assert first is not second
    first.append(99)
    assert second == [1, 3, 6]
    assert cumulative_sum(values) == [1, 3, 6]


def test_cumulative_sum_rejects_non_numeric_items():
    with pytest.raises(TypeError):
        cumulative_sum([1, "two", 3])


def test_cumulative_sum_is_exported_from_package():
    assert "cumulative_sum" in smokecalc.__all__
    assert smokecalc.cumulative_sum is cumulative_sum


def test_cumulative_product_of_positive_integers():
    assert cumulative_product([1, 2, 3, 4]) == [1, 2, 6, 24]


def test_cumulative_product_with_zero_stays_zero_afterwards():
    assert cumulative_product([2, 0, 5]) == [2, 0, 0]


def test_cumulative_product_of_floats():
    assert cumulative_product([0.5, 2.0, 3.0]) == pytest.approx([0.5, 1.0, 3.0])


def test_cumulative_product_of_negative_numbers():
    assert cumulative_product([-2, 3, -4]) == [-2, -6, 24]


def test_cumulative_product_accepts_generator():
    assert cumulative_product(x for x in [2, 3]) == [2, 6]


def test_cumulative_product_of_single_element():
    assert cumulative_product([5]) == [5]


def test_cumulative_product_of_empty_list_is_empty_list():
    assert cumulative_product([]) == []


def test_cumulative_product_of_empty_generator_is_empty_list():
    assert cumulative_product(x for x in []) == []


def test_cumulative_product_does_not_modify_caller_list():
    values = [1, 2, 3]
    cumulative_product(values)
    assert values == [1, 2, 3]


def test_cumulative_product_returns_new_list_object():
    values = [1, 2, 3]
    result = cumulative_product(values)
    assert result is not values
    assert result == [1, 2, 6]


def test_cumulative_product_preserves_integer_type():
    result = cumulative_product([2, 3])
    assert result == [2, 6]
    assert all(type(item) is int for item in result)


def test_cumulative_product_is_exported_from_package():
    assert "cumulative_product" in smokecalc.__all__
    assert smokecalc.cumulative_product is cumulative_product


def test_cumulative_product_is_listed_before_cumulative_sum_in_all():
    names = smokecalc.__all__
    assert names.index("cumulative_product") < names.index("cumulative_sum")


def test_package_all_is_alphabetical():
    assert smokecalc.__all__ == sorted(smokecalc.__all__)


def test_normalize_integers_map_min_to_zero_and_max_to_one():
    assert normalize([1, 2, 3]) == [0.0, 0.5, 1.0]


def test_normalize_floats_follow_min_max_formula():
    assert normalize([1.0, 2.0, 4.0]) == pytest.approx([0.0, 1 / 3, 1.0])
    assert normalize([0.5, 1.5, 2.5]) == [0.0, 0.5, 1.0]


def test_normalize_returns_list_of_floats_for_integer_input():
    result = normalize([10, 20, 30])
    assert isinstance(result, list)
    assert all(isinstance(item, float) for item in result)


def test_normalize_generator_matches_list():
    assert normalize(x for x in [1, 2, 3]) == normalize([1, 2, 3])


def test_normalize_single_element_returns_zero():
    assert normalize([42]) == [0.0]


def test_normalize_all_equal_values_return_zeros_of_same_length():
    assert normalize([5, 5, 5]) == [0.0, 0.0, 0.0]


def test_normalize_negative_numbers():
    assert normalize([-3, -1, 1]) == [0.0, 0.5, 1.0]


@pytest.mark.parametrize(
    "values",
    [[], (x for x in [])],
    ids=["empty_list", "empty_generator"],
)
def test_normalize_rejects_empty_input(values):
    with pytest.raises(ValueError, match=re.escape("normalize() requires at least one value")):
        normalize(values)


def test_normalize_does_not_modify_caller_list():
    values = [5, 1, 4, 2, 3]
    result = normalize(values)
    assert values == [5, 1, 4, 2, 3]
    assert result is not values


def test_normalize_is_exported_from_package():
    assert "normalize" in smokecalc.__all__
    assert smokecalc.normalize is normalize


def test_running_max_of_mixed_sequence_from_spec():
    assert running_max([1, 3, 2, 5, 4]) == [1, 3, 3, 5, 5]


def test_running_max_takes_single_iterable_argument():
    parameters = list(inspect.signature(calc.running_max).parameters.values())
    assert len(parameters) == 1
    assert parameters[0].default is inspect.Parameter.empty


def test_running_max_of_increasing_sequence_returns_values_unchanged():
    assert running_max([1, 2, 3]) == [1, 2, 3]


def test_running_max_of_decreasing_sequence_repeats_first_value():
    assert running_max([3, 2, 1]) == [3, 3, 3]


def test_running_max_of_mixed_rises_and_falls():
    assert running_max([2, 1, 4, 3, 5]) == [2, 2, 4, 4, 5]


def test_running_max_of_floats():
    assert running_max([0.5, 0.25, 1.5]) == [0.5, 0.5, 1.5]


def test_running_max_of_negative_numbers():
    assert running_max([-4, -1, -3]) == [-4, -1, -1]


def test_running_max_generator_matches_list():
    assert running_max(x for x in [1, 3, 2, 5, 4]) == running_max([1, 3, 2, 5, 4])


def test_running_max_of_single_element():
    assert running_max([7]) == [7]


@pytest.mark.parametrize(
    "values",
    [[], (x for x in [])],
    ids=["empty_list", "empty_generator"],
)
def test_running_max_of_empty_input_is_empty_list(values):
    assert running_max(values) == []


def test_running_max_does_not_modify_caller_list_and_returns_new_list():
    values = [3, 1, 2]
    result = running_max(values)
    assert values == [3, 1, 2]
    assert result is not values
    assert running_max(values) is not result


def test_running_max_preserves_integer_type():
    result = running_max([1, 3, 2])
    assert all(type(item) is int for item in result)


def test_running_max_returns_tied_value():
    assert running_max([2, 2, 1]) == [2, 2, 2]


def test_running_max_rejects_non_numeric_items():
    with pytest.raises(TypeError):
        running_max([1, "two"])


def test_running_max_is_exported_from_package():
    assert "running_max" in smokecalc.__all__
    assert smokecalc.running_max is calc.running_max


def test_moving_average_window_one_returns_each_value_as_float():
    assert moving_average([1, 2, 3], 1) == [1.0, 2.0, 3.0]


def test_moving_average_window_two_takes_mean_of_each_pair():
    assert moving_average([1, 2, 3, 4], 2) == [1.5, 2.5, 3.5]


def test_moving_average_window_three_takes_mean_of_each_triple():
    assert moving_average([1, 2, 3, 4, 5], 3) == [2.0, 3.0, 4.0]


@pytest.mark.parametrize(("values", "window"), [([1, 5, 2, 8, 3], 2), ([1, 5, 2, 8, 3], 3)])
def test_moving_average_result_length_and_elements_match_windows(values, window):
    result = moving_average(values, window)
    assert len(result) == len(values) - window + 1
    for index, element in enumerate(result):
        assert element == sum(values[index : index + window]) / window


def test_moving_average_window_equal_to_length_returns_single_mean():
    assert moving_average([2, 4, 6], 3) == [4.0]


def test_moving_average_window_larger_than_length_returns_empty_list():
    assert moving_average([1, 2], 3) == []


@pytest.mark.parametrize("window", [1, 2])
def test_moving_average_returns_floats_for_integer_input(window):
    result = moving_average([1, 2, 3], window)
    assert all(isinstance(element, float) for element in result)


def test_moving_average_of_floats():
    assert moving_average([0.5, 1.5, 2.5], 2) == [1.0, 2.0]


def test_moving_average_of_negative_numbers():
    assert moving_average([-3, -1, 1, 3], 2) == [-2.0, 0.0, 2.0]


def test_moving_average_generator_matches_list():
    assert moving_average((x for x in [1, 2, 3, 4]), 2) == moving_average([1, 2, 3, 4], 2)


@pytest.mark.parametrize("window", [0, -1])
def test_moving_average_rejects_window_below_one(window):
    with pytest.raises(ValueError, match=re.escape("moving_average() requires window >= 1")):
        moving_average([1, 2, 3], window)


def test_moving_average_rejects_window_below_one_even_for_empty_input():
    with pytest.raises(ValueError, match=re.escape("moving_average() requires window >= 1")):
        moving_average([], 0)


@pytest.mark.parametrize(
    "values",
    [[], (x for x in [])],
    ids=["empty_list", "empty_generator"],
)
def test_moving_average_of_empty_input_is_empty_list(values):
    assert moving_average(values, 2) == []


def test_moving_average_does_not_modify_caller_list_and_returns_new_list():
    values = [1, 2, 3]
    result = moving_average(values, 2)
    assert values == [1, 2, 3]
    assert result is not values


def test_moving_average_is_exported_from_package():
    assert "moving_average" in smokecalc.__all__
    assert smokecalc.moving_average is calc.moving_average


def test_differences_of_increasing_sequence():
    assert differences([1, 3, 6, 10]) == [2, 3, 4]


def test_differences_of_decreasing_sequence():
    assert differences([10, 7, 3, 0]) == [-3, -4, -3]


def test_differences_of_constant_sequence_are_zero():
    assert differences([5, 5, 5, 5]) == [0, 0, 0]


def test_differences_of_floats():
    result = differences([1.5, 2.0, 4.25])
    assert result == pytest.approx([0.5, 2.25])
    assert all(isinstance(item, float) for item in result)


def test_differences_of_negative_numbers():
    assert differences([-2, -5, 1]) == [-3, 6]


def test_differences_accepts_generator():
    assert differences(x for x in [1, 4, 9]) == [3, 5]
    assert differences(x for x in [1, 4, 9]) == differences([1, 4, 9])


def test_differences_of_single_value_is_empty():
    assert differences([7]) == []


@pytest.mark.parametrize(
    "values",
    [[], (x for x in [])],
    ids=["empty_list", "empty_generator"],
)
def test_differences_of_empty_input_is_empty_list(values):
    assert differences(values) == []


def test_differences_does_not_modify_caller_list_and_returns_new_list():
    values = [1, 3, 6, 10]
    result = differences(values)
    assert values == [1, 3, 6, 10]
    assert result is not values


def test_differences_keeps_integer_type():
    result = differences([1, 2, 4])
    assert result == [1, 2]
    assert all(type(item) is int for item in result)


def test_differences_is_exported_from_package():
    assert "differences" in smokecalc.__all__
    assert smokecalc.differences is calc.differences


def test_count_positive_counts_values_greater_than_zero():
    assert count_positive([1, 2, 3]) == 3


def test_count_positive_does_not_count_zero():
    assert count_positive([0, 0]) == 0
    assert count_positive([0, 5, 0]) == 1


def test_count_positive_does_not_count_negative_values():
    assert count_positive([-1, -2, 3]) == 1


def test_count_positive_counts_decimals():
    assert count_positive([0.5, 1.5, -0.1, 0.0]) == 2


def test_count_positive_single_positive_element():
    assert count_positive([5]) == 1


def test_count_positive_single_negative_element():
    assert count_positive([-5]) == 0


def test_count_positive_accepts_generator_in_one_pass():
    assert count_positive(x for x in [1, -1, 2]) == 2


def test_count_positive_accepts_tuple():
    assert count_positive((4, -4, 0, 9)) == 2


@pytest.mark.parametrize(
    "values",
    [[], (x for x in [])],
    ids=["empty_list", "empty_generator"],
)
def test_count_positive_of_empty_input_is_zero(values):
    assert count_positive(values) == 0


def test_count_positive_returns_int_type():
    result = count_positive([1, 2])
    assert result == 2
    assert type(result) is int


def test_count_positive_does_not_modify_caller_list():
    values = [3, -1, 0, 2]
    count_positive(values)
    assert values == [3, -1, 0, 2]


def test_count_positive_propagates_native_comparison_error_for_non_numeric():
    with pytest.raises(TypeError, match=r"'>' not supported"):
        count_positive([1, "a"])


def test_count_positive_is_exported_from_package():
    assert "count_positive" in smokecalc.__all__
    assert smokecalc.count_positive is calc.count_positive


def test_existing_all_names_are_kept_after_count_positive_added():
    existing_names = {
        "add",
        "clamp",
        "cumulative_product",
        "cumulative_sum",
        "differences",
        "geometric_mean",
        "harmonic_mean",
        "maximum",
        "mean",
        "median",
        "minimum",
        "mode",
        "moving_average",
        "normalize",
        "percent",
        "running_max",
        "spread",
        "stdev",
        "variance",
    }
    assert existing_names <= set(smokecalc.__all__)
