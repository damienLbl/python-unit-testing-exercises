import pytest

from level1_simple import (
    clamp,
    count_vowels,
    is_adult,
    is_palindrome,
    maximum,
    average,
    price_with_vat,
)

## is_adult unit tests ##
def test_is_adult_normal_case():
    assert is_adult(30) is True

@pytest.mark.parametrize("age, expected", [
    (17, False),
    (18,True)
])
def test_is_adult_boundaries(age, expected):
    assert is_adult(age) is expected

def test_is_adult_negative():
    with pytest.raises(ValueError):
        is_adult(-1)

## price_with_vat unit tests ##
def test_price_with_vat_basic_use():
    assert price_with_vat(100) == 120

def test_price_with_vat_custom_application():
    assert price_with_vat(100, 33) == 133

@pytest.mark.parametrize("price, tva, expected", [
    (100, 0, 100),
    (100, 100, 200),
    (100, 101, 201),
    (0, 20, 0)
    #(100, -20, 80)   to ask the PO: what should a negative VAT rate do?
])
def test_price_with_vat_boundaries(price, tva, expected):
    assert price_with_vat(price, tva) == expected

def test_price_with_vat_negative():
    with pytest.raises(ValueError):
        price_with_vat(-0.01)

def test_price_with_vat_rounded_two_digits():
    assert price_with_vat(10.53) == pytest.approx(12.64)

## count_vowels unit tests ##
def test_count_vowels_normal_case():
    assert count_vowels("hello world") == 3

def test_count_vowels_no_vowel():
    assert count_vowels("crwths") == 0

def test_count_vowels_accents():
    assert count_vowels("ËéeÄàaèÜùuiïÏîôÖoyÿ") == 6

def test_count_vowels_majuscules():
    assert count_vowels("AaEeIiOoUuYyZz") == 12

def test_count_vowels_empty():
    assert count_vowels("") == 0

## maximum unit tests ##
# CORRECTION 2: fixed, test_maximum_unsorted_array puts the max in the middle.
# Bonus: a test with the max in FIRST position closes the last gap.
def test_maximum_normal_case():
    assert maximum([1, 2, 3]) == 3

def test_maximum_one_element():
    assert maximum([1]) == 1

def test_maximum_negative_values():
    assert maximum([-3, -2, -1]) == -1

def test_maximum_negative_and_positive_values():
    assert maximum([-3, -1, 2, 50]) == 50

def test_maximum_unsorted_array():
    assert maximum([30, -25, 20, 999, 15, -10, 5]) == 999

def test_maximum_first_position():
    assert maximum([999, 30, -25, 20, 15, -10, 5]) == 999

def test_maximum_last_position():
    assert maximum([30, -25, 20, 15, -10, 5, 999]) == 999

def test_maximum_empty_list():
    with pytest.raises(ValueError):
        maximum([])

## is_palindrome unit tests ##
def test_is_palindrome_normal_case():
    assert is_palindrome("bob") is True

def test_is_palindrome_ignore_case():
    assert is_palindrome("Bob") is True

def test_is_palindrome_ignore_space():
    assert is_palindrome("bob bob") is True

def test_is_palindrome_not_palindreome():
    assert is_palindrome("Hello") is False

def test_is_palindrome_other_char():
    assert is_palindrome("!??!") is True

def test_is_palindrome_empty_string():
    assert is_palindrome("") is True

## average unit tests ##
def test_average_normal_case():
    assert average([14.50,15,15.50]) == pytest.approx(15)

def test_average_negative():
    assert average([-10, -5]) == pytest.approx(-7.5)

def test_average_not_sorted():
    assert average([5, -10, 15, 30]) == pytest.approx(10)

# CORRECTION 3: with 10 / 3 as expected value, abs=0.001 is no longer needed.
def test_average_rational_result():
    assert average([10, 0, 0]) == pytest.approx(10 / 3, abs=0.001)

def test_average_empty_array():
    assert average([]) is None

## clamp unit tests ##
def test_clamp_normal_case():
    assert clamp(15, 0, 10) == 10

def test_clamp_in_range():
    assert clamp(5, 0, 10) == 5

@pytest.mark.parametrize("value, min_val, max_val, expected", [
(120, 0, 100, 100),
(50, 100, 200, 100)
])
def test_clamp_out_of_range(value, min_val, max_val, expected):
    assert clamp(value, min_val, max_val) == expected

@pytest.mark.parametrize("value, min_val, max_val, expected", [
(-120, -100, -20, -100),
(-10, -100, -20, -20),
(-50, -100, -20, -50)
])
def test_clamp_negative_values(value, min_val, max_val, expected):
    assert clamp(value, min_val, max_val) == expected

@pytest.mark.parametrize("value, min_val, max_val, expected", [
(-120, -100, 100, -100),
(150, -100, 100, 100),
(0, -100, 100, 0)
])
def test_clamp_positive_and_negative_values(value, min_val, max_val, expected):
    assert clamp(value, min_val, max_val) == expected

@pytest.mark.parametrize("value, min_val, max_val, expected", [
(10, 10, 10, 10), 

(0, 10, 10, 10),
(20, 10, 10, 10),

(0, -10, -10, -10),
(-20, -10, -10, -10),

(0, 0, 0, 0),
(-10, 0, 0, 0),
(10, 0, 0, 0)
])
def test_clamp_hight_param_low_param_same_value(value, min_val, max_val, expected):
    assert clamp(value, min_val, max_val) == expected

@pytest.mark.parametrize("value, min_val, max_val, expected", [
(9.999, 10, 20, 10),
(10, 10, 20, 10),

(20, 10, 20, 20),
(20.001, 10, 20, 20)
])
def test_clamp_boundaries(value, min_val, max_val, expected):
    assert clamp(value, min_val, max_val) == expected

def test_clamp_low_highter_than_hight():
    with pytest.raises(ValueError):
        clamp(50, 60, 40)