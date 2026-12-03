def calculate_average(mass):
    if not mass:
        raise ValueError("Cannot calculate the average of an empty list")

    s = 0
    for num in mass:
        s = s + num
    return s / len(mass)


def find_max(mass):
    m = -(10**100)
    for num in mass:
        m = max(m, num)
    return m


def count_positive(mass):
    count = 0
    for num in mass:
        if num > 0:
            count = count + 1
    return count


def analyze_numbers(mass):
    if not mass:
            raise ValueError("Cannot calculate the average of an empty list")

    total = 0
    maximum = -(10**100)
    minimum = 10**100

    for num in mass:
        total += num
        maximum = max(maximum, num)
        minimum = min(minimum, num)

    return minimum, maximum, total / len(mass)
