import pytest
from level2_branches import (
    apply_voucher,
    grade_label,
    is_leap_year,
    is_valid_password,
    shipping_cost,
    triangle_type,
)


## shipping_cost unit tests ##
def test_shipping_cost_normal_case():
    assert shipping_cost(20, "US", False) == 25

@pytest.mark.parametrize("total, country, expected_result", [
    (99,  "BE", 12),
    (100, "BE", 0),

    (99,  "DE", 12),
    (100, "DE", 0),

    (99,  "ES", 12),
    (100, "ES", 0),

    (99,  "IT", 12),
    (100, "IT", 0)
])
def test_shipping_cost_BE_DE_ES_IT_countries_cases(total, country, expected_result):
    assert shipping_cost(total, country) == expected_result

@pytest.mark.parametrize("total, country, expected_result", [
    (49,  "FR", 5),
    (50,  "FR", 0)
])
def test_shipping_cost_FR_country_case(total, country, expected_result):
    assert shipping_cost(total, country) == expected_result

def test_shipping_cost_other_country_case():
    assert shipping_cost(100, "US") == 25

@pytest.mark.parametrize("total, country, expected_result", [
    (49,  "FR", 15), #non free base shipping cost case
    (50,  "FR", 10)  #base free shipping cost case
])
def test_shipping_cost_express_cases(total, country, expected_result):
    assert shipping_cost(total, country, True) == expected_result

## grade_label unit tests ##
def test_grade_label_normal_case():
    assert grade_label(15) == "Good"

@pytest.mark.parametrize("mark, expected_result", [
    (0, "Fail"), #below 0 raise ValueError tested below

    (9.99, "Fail"),
    (10, "Pass"),

    (11.99, "Pass"),
    (12, "Fair"),

    (13.99, "Fair"),
    (14, "Good"),

    (15.99, "Good"),
    (16, "Very good"),

    (20, "Very good") #above 20 raise ValueError tested below
])
def test_grade_label_boundaries(mark, expected_result):
    assert grade_label(mark) == expected_result

@pytest.mark.parametrize("mark", [(-0.01), (20.01)])
def test_grade_label_errors(mark):
    with pytest.raises(ValueError):
        grade_label(mark)

## is_leap_year unit tests ##
def test_is_leap_year_normal_case():
    assert is_leap_year(1999) is False

def test_is_leap_year_div_by_4_not_div_by_100():
    assert is_leap_year(2004) is True

def test_is_leap_year_div_by_4_and_by_100_not_by_400():
    assert is_leap_year(2100) is False

def test_is_leap_year_div_by_4_by_100_and_by_400():
    assert is_leap_year(2000) is True

def test_is_leap_year_not_leap_year():
    assert is_leap_year(2027) is False

## triangle_type unit tests ##
def test_triangle_type_normal_case():
    assert triangle_type(3, 4, 5) == "scalene"

def test_triangle_type_equilateral():
    assert triangle_type(5, 5, 5) == "equilateral"

@pytest.mark.parametrize("side_a, side_b, side_c", [
    (5, 5, 4),
    (5, 4, 5),
    (4, 5, 5)
])
def test_triangle_type_isosceles(side_a, side_b, side_c):
    assert triangle_type(side_a, side_b, side_c) == "isosceles"

def test_triangle_type_scalene():
    assert triangle_type(5.5, 6, 7.5) == "scalene"

@pytest.mark.parametrize("side_a, side_b, side_c", [
    (5, 5, 10),
    (5, 10, 5),
    (10, 5, 5)
])
def test_triangle_type_side_equal_of_the_summ_of_the_two_others(side_a, side_b, side_c):
    assert triangle_type(side_a, side_b, side_c) == "invalid"

@pytest.mark.parametrize("side_a, side_b, side_c", [
    (5, 5, 10.01),
    (5, 10.01, 5),
    (10.01, 5, 5)
])
def test_triangle_type_side_greater_than_summ_of_the_two_others(side_a, side_b, side_c):
    assert triangle_type(side_a, side_b, side_c) == "invalid"

@pytest.mark.parametrize("side_a, side_b, side_c", [
    (-5, 5, 5),
    (5, -5, 5),
    (5, 5, -5)
])
def test_triangle_type_negative_side(side_a, side_b, side_c):
    assert triangle_type(side_a, side_b, side_c) == "invalid"

@pytest.mark.parametrize("side_a, side_b, side_c", [
    (0, 5, 5),
    (5, 0, 5),
    (5, 5, 0)
])
def test_triangle_type_zero_side(side_a, side_b, side_c):
    assert triangle_type(side_a, side_b, side_c) == "invalid"


## is_valid_password unit tests ##
def test_is_valid_password_normal_case():
    assert is_valid_password("My_Password123") is True

def test_is_valid_password_valid_password():
    assert is_valid_password("Validpw1") is True

def test_is_valid_password_no_upper_case():
       assert is_valid_password("invalid1") is False

def test_is_valid_password_no_digit():
    assert is_valid_password("Invalidp") is False

def test_is_valid_password_contain_space():
    assert is_valid_password("Invalid 1") is False

@pytest.mark.parametrize("password, expected_result", [
    ("7Charsp", False),
    ("8Charspw", True)
])
def test_is_valid_password_8_char_min_rule(password, expected_result):
    assert is_valid_password(password) is expected_result

## apply_voucher unit tests ##
def test_apply_voucher_normal_case():
    assert apply_voucher(100, "MINUS10") == 90

def test_apply_voucher_MINUS10_case():
    assert apply_voucher(100.5, "MINUS10") == pytest.approx(90.5)

def test_apply_voucher_TENPERCENT_case():
    assert apply_voucher(100.5, "TENPERCENT") == pytest.approx(90.45)

@pytest.mark.parametrize("total, expected_result", [
    (99.99, 99.99),
    (100, 75)
])
def test_apply_voucher_XMAS25_case(total, expected_result):
    assert apply_voucher(total, "XMAS25") == pytest.approx(expected_result)

def test_apply_voucher_never_negative_case():
    assert apply_voucher(5, "MINUS10") == pytest.approx(0)

def test_apply_voucher_unknow_code_case():
    with pytest.raises(ValueError):
        apply_voucher(100, "unknow456")

def test_apply_voucher_no_code_case():
    with pytest.raises(ValueError):
        apply_voucher(100, "")

# to ask the PO: what should a negative total do? apply_voucher(-25, "TENPERCENT") == ??