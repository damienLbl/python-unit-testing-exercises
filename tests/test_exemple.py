"""Complete example. One test is RED on purpose: it found the bug."""
import pytest

from exemple import tarif_cinema


# 1. A normal case. Test name: test_<function>_<what is checked>
def test_tarif_cinema_adult():
    # Arrange
    age = 30
    # Act
    price = tarif_cinema(age)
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
def test_tarif_cinema_boundaries(age, expected):
    assert tarif_cinema(age) == expected


# 3. Expected errors.
def test_tarif_cinema_negative_age():
    with pytest.raises(ValueError):
        tarif_cinema(-1)
