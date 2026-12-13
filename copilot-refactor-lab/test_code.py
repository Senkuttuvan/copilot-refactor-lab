import pytest

from main import bubble_sort, sum_of_squares


@pytest.mark.parametrize(
    ("values", "expected"),
    [
        ([3, 1, 2], [1, 2, 3]),
        ([5, 5, 1, 3, 1], [1, 1, 3, 5, 5]),
        ([], []),
        ([4], [4]),
        ([1, 2, 3], [1, 2, 3]),
    ],
)
def test_bubble_sort(values, expected):
    assert bubble_sort(values) == expected


def test_bubble_sort_returns_sorted_list_in_place():
    values = [3, 1, 2]

    result = bubble_sort(values)

    assert result is values
    assert values == [1, 2, 3]


@pytest.mark.parametrize(
    ("numbers", "expected"),
    [
        ([1, 2, 3], 14),
        ([], 0),
        ([0, 0, 0], 0),
        ([2, -2], 8),
        ((n for n in [1, 2, 3]), 14),
        ([1.5, 2.5], 8.5),
    ],
)
def test_sum_of_squares(numbers, expected):
    assert sum_of_squares(numbers) == expected
