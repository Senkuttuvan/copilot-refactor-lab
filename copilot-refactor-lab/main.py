def bubble_sort(values):
    """Sort a list of comparable values in ascending order in place.

    Args:
        values (list): The list of comparable values to sort.

    Returns:
        list: The same list instance, with its elements sorted ascending.
    """
    for i in range(len(values)):
        swapped = False

        for j in range(len(values) - i - 1):
            if values[j] > values[j + 1]:
                values[j], values[j + 1] = values[j + 1], values[j]
                swapped = True

        if not swapped:
            break

    return values


def sum_of_squares(numbers):
    """Return the sum of the squares of the provided numbers.

    Args:
        numbers (Iterable): An iterable containing numeric values.

    Returns:
        int | float: The sum of each number multiplied by itself.
    """
    return sum(n * n for n in numbers)

