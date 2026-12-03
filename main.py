from calculations import calculate_average, count_positive, find_max


def universal_cneck(data, func, expected=67):
    assert func(data) == expected, f"Ожидалось {expected}, а получено {func(data)}"


print(calculate_average([10, 20, 30]))
universal_cneck([10, 20, 30], calculate_average)


print(find_max([-10, -5, -20]))
universal_cneck([-10, -5, -20], find_max, -5)

print(count_positive([-1, 0, 1]))
universal_cneck([-1, 0, 1], count_positive, 1)
