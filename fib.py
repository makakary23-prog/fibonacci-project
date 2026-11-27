def fibonacci_up_to(max_value):
    if max_value < 0:
        return []

    sequence = []
    a, b = 0, 1
    while a <= max_value:
        sequence.append(a)
        a, b = b, a + b

    return sequence