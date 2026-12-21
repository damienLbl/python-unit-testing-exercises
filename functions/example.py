"""Worked example: see tests/test_example.py."""


def cinema_price(age):
    """Cinema ticket price, in euros.

    - under 12: 6
    - 12 to 64: 10
    - 65 and over: 7
    - negative age: raises ValueError
    """
    if age < 0:
        raise ValueError("negative age")
    if age <= 12:
        return 6
    if age < 65:
        return 10
    return 7
