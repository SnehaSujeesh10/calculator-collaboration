def validate_numbers(a, b):
    if not isinstance(a, (int, float)) or isinstance(a, bool):
        raise TypeError("Inputs must be numbers.")

    if not isinstance(b, (int, float)) or isinstance(b, bool):
        raise TypeError("Inputs must be numbers.")


def add(a, b):
    validate_numbers(a, b)
    return a + b


def subtract(a, b):
    validate_numbers(a, b)
    return a - b
