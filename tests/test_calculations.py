import pytest

from calculations import analyze_numbers, calculate_average, count_positive, find_max


def test_calculate_average():
    assert calculate_average([10, 20, 30]) == 20


def test_average_single_value():
    assert calculate_average([5]) == 5


def test_average_negative_values():
    assert calculate_average([-10, 0, 10]) == 0


def test_average_empty_list():
    with pytest.raises(ValueError):
        calculate_average([])


def test_find_max():
    assert find_max([1, 5, 3]) == 5


def test_find_max_negative_values():
    assert find_max([-10, -5, -20]) == -5


def test_count_positive():
    assert count_positive([-1, 0, 1]) == 1


def test_count_positive_all_positive():
    assert count_positive([2, 3, 4]) == 3


def test_analyze_mixed_values():
    assert analyze_numbers([-2, 4, 8]) == (-2, 8, 10 / 3)


def test_analyze_positive_values():
    assert analyze_numbers([2, 4, 6]) == (2, 6, 4)


def test_analyze_negative_values():
    assert analyze_numbers([-9, -3, -6]) == (-9, -3, -6)


def test_analyze_single_value():
    assert analyze_numbers ([5]) == (5, 5, 5)


def test_analyze_empty_list():
    with pytest.raises(ValueError):
            calculate_average([])
