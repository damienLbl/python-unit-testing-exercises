"""Worked example: see tests/test_exemple.py."""


def tarif_cinema(age):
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
