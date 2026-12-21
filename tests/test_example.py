"""Complete example. One test is RED on purpose: it found the bug."""
import pytest

from example import cinema_price


# 1. A normal case. Test name: test_<function>_<what is checked>
def test_cinema_price_adult():
    # Arrange
    age = 30
    # Act
    price = cinema_price(age)
    # Assert
    assert price == 10


# 2. Boundaries: the last value before, and the first value after.
@pytest.mark.parametrize("age, expected", [
    (0, 6),
    (11, 6),
    (12, 10),
    (64, 10),
    (65, 7),
])
def test_cinema_price_boundaries(age, expected):
    assert cinema_price(age) == expected


# 3. Expected errors.
def test_cinema_price_negative_age():
    with pytest.raises(ValueError):
        cinema_price(-1)
