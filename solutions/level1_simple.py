"""Level 1: simple functions.

Each docstring says what the function MUST do.
The code itself may be wrong. Your job is to prove it with tests.
"""


def is_adult(age):
    """Tells whether a person is an adult.

    - True from age 18
    - False below
    - negative age: raises ValueError
    """
    if age < 0:
        raise ValueError("negative age")
    return age >= 18


def price_with_vat(net_price, rate=20):
    """Adds VAT to a price excluding tax.

    - rate is a percentage, 20 by default
    - result rounded to 2 decimal places
    - negative price: raises ValueError
    """
    if net_price < 0:
        raise ValueError("negative price")
    return round(net_price * (1 + rate / 100), 2)


def count_vowels(text):
    """Counts the vowels in a text.

    - vowels: a, e, i, o, u, y
    - uppercase letters count too
    - accented letters do not count
    - empty text: 0
    """
    total = 0
    for letter in text.lower():
        if letter in "aeiouy":
            total += 1
    return total


def maximum(numbers):
    """Returns the largest number in a list.

    - works with any numbers
    - empty list: raises ValueError
    """
    if not numbers:
        raise ValueError("empty list")
    largest = numbers[0]
    for n in numbers:
        if n > largest:
            largest = n
    return largest


def is_palindrome(text):
    """Tells whether a text reads the same in both directions.

    - ignores case and spaces
    - an empty text is a palindrome
    """
    cleaned = text.lower().replace(" ", "")
    return cleaned == cleaned[::-1]


def average(grades):
    """Computes the average of a list of grades.

    - empty list: returns None
    """
    if not grades:
        return None
    return sum(grades) / len(grades)


def clamp(value, low, high):
    """Clamps a value between low and high, both included.

    - too small: returns low
    - too large: returns high
    - otherwise: returns the value unchanged
    - low greater than high: raises ValueError
    """
    if low > high:
        raise ValueError("bounds reversed")
    if value < low:
        return low
    if value > high:
        return high
    return value
