"""Level 2: functions with branches.

Count the possible paths before writing anything: you need at least one test
per path, and one test on each boundary.
"""


def shipping_cost(total, country, express=False):
    """Computes shipping costs, in euros.

    - "FR": 5, free from an order total of 50
    - "BE", "DE", "ES", "IT": 12, free from an order total of 100
    - any other country: 25, never free
    - express: adds 10 in every case, even when shipping is free
    """
    if country == "FR":
        cost = 0 if total >= 50 else 5
    elif country in ("BE", "DE", "ES", "IT"):
        cost = 0 if total >= 100 else 12
    else:
        cost = 25
    if express:
        cost += 10
    return cost


def grade_label(mark):
    """Returns the label for a mark out of 20.

    - below 10: "Fail"
    - 10 to below 12: "Pass"
    - 12 to below 14: "Fair"
    - 14 to below 16: "Good"
    - 16 and above: "Very good"
    - mark outside 0 to 20: raises ValueError
    """
    if mark < 0 or mark > 20:
        raise ValueError("mark out of range")
    if mark < 10:
        return "Fail"
    if mark < 12:
        return "Pass"
    if mark < 14:
        return "Fair"
    if mark < 16:
        return "Good"
    return "Very good"


def is_leap_year(year):
    """Tells whether a year is a leap year.

    - divisible by 4: yes
    - unless it is divisible by 100: no
    - unless it is divisible by 400: yes
    """
    if year % 400 == 0:
        return True
    if year % 100 == 0:
        return False
    return year % 4 == 0


def triangle_type(a, b, c):
    """Returns the type of a triangle from its three sides.

    - a side that is zero or negative: "invalid"
    - a side greater than or equal to the sum of the other two: "invalid"
    - three equal sides: "equilateral"
    - exactly two equal sides, in any position: "isosceles"
    - otherwise: "scalene"
    """
    if a <= 0 or b <= 0 or c <= 0:
        return "invalid"
    if a >= b + c or b >= a + c or c >= a + b:
        return "invalid"
    if a == b == c:
        return "equilateral"
    if a == b or b == c or a == c:
        return "isosceles"
    return "scalene"


def is_valid_password(password):
    """Tells whether a password is accepted. All of these are required:

    - at least 8 characters
    - at least one digit
    - at least one uppercase letter
    - no spaces
    """
    if len(password) < 8:
        return False
    if " " in password:
        return False
    has_digit = any(c.isdigit() for c in password)
    has_uppercase = any(c.isupper() for c in password)
    return has_digit and has_uppercase


def apply_voucher(total, code):
    """Applies a discount voucher and returns the new total, in euros.

    - "MINUS10": takes 10 euros off
    - "TENPERCENT": takes 10 % off
    - "XMAS25": takes 25 % off if the total is at least 100, otherwise changes nothing
    - the result is never negative
    - unknown code: raises ValueError
    """
    if code == "MINUS10":
        new_total = total - 10
    elif code == "TENPERCENT":
        new_total = total * 90 / 100
    elif code == "XMAS25":
        new_total = total * 75 / 100 if total >= 100 else total
    else:
        raise ValueError("unknown code")
    return max(new_total, 0)
