"""One possible solution for every function. Read it AFTER trying."""
from datetime import date
from unittest.mock import Mock, call

import pytest

from example import cinema_price
from level1_simple import (average, clamp, count_vowels, is_adult, is_palindrome,
                           maximum, price_with_vat)
from level2_branches import (apply_voucher, grade_label, is_leap_year, is_valid_password,
                             shipping_cost, triangle_type)
from level3_complex import (BankAccount, Login, Voucher, compress, merge_intervals, ranking,
                            send_reminders, use_voucher)


@pytest.mark.parametrize("age, expected", [(0, 6), (11, 6), (12, 10), (64, 10), (65, 7)])
def test_cinema_price_boundaries(age, expected):
    assert cinema_price(age) == expected


# ---------- Level 1 ----------

@pytest.mark.parametrize("age, expected", [(0, False), (17, False), (18, True), (19, True)])
def test_is_adult_boundaries(age, expected):
    assert is_adult(age) is expected


def test_is_adult_negative_age():
    with pytest.raises(ValueError):
        is_adult(-1)


@pytest.mark.parametrize("net, rate, expected", [(100, 20, 120), (0, 20, 0), (9.99, 5.5, 10.54)])
def test_price_with_vat(net, rate, expected):
    assert price_with_vat(net, rate) == pytest.approx(expected)


def test_price_with_vat_default_rate():
    assert price_with_vat(10) == pytest.approx(12)


def test_price_with_vat_negative():
    with pytest.raises(ValueError):
        price_with_vat(-1)


@pytest.mark.parametrize("text, expected", [
    ("", 0), ("bcd", 0), ("aeiouy", 6), ("AEIOUY", 6), ("été", 0), ("Hello", 2),
])
def test_count_vowels(text, expected):
    assert count_vowels(text) == expected


@pytest.mark.parametrize("numbers, expected", [
    ([7], 7), ([1, 9, 3], 9), ([9, 1], 9), ([1, 9], 9), ([-5, -2, -8], -2),
])
def test_maximum(numbers, expected):
    assert maximum(numbers) == expected


def test_maximum_empty_list():
    with pytest.raises(ValueError):
        maximum([])


@pytest.mark.parametrize("text, expected", [
    ("", True), ("kayak", True), ("Kayak", True), ("Never odd or even", True),
    ("python", False), ("ab", False),
])
def test_is_palindrome(text, expected):
    assert is_palindrome(text) is expected


@pytest.mark.parametrize("grades, expected", [([], None), ([12], 12), ([10, 15], 12.5), ([0, 0], 0)])
def test_average(grades, expected):
    assert average(grades) == expected


@pytest.mark.parametrize("value, expected", [(-1, 0), (0, 0), (5, 5), (10, 10), (11, 10)])
def test_clamp(value, expected):
    assert clamp(value, 0, 10) == expected


def test_clamp_equal_bounds():
    assert clamp(5, 3, 3) == 3


def test_clamp_reversed_bounds():
    with pytest.raises(ValueError):
        clamp(5, 10, 0)


# ---------- Level 2 ----------

@pytest.mark.parametrize("total, country, express, expected", [
    (49.99, "FR", False, 5),
    (50, "FR", False, 0),
    (99.99, "BE", False, 12),
    (100, "BE", False, 0),
    (1000, "US", False, 25),
    (10, "FR", True, 15),
    (50, "FR", True, 10),
    (100, "IT", True, 10),
    (10, "US", True, 35),
])
def test_shipping_cost(total, country, express, expected):
    assert shipping_cost(total, country, express) == expected


@pytest.mark.parametrize("country", ["BE", "DE", "ES", "IT"])
def test_shipping_cost_each_neighbour_country(country):
    assert shipping_cost(10, country) == 12


@pytest.mark.parametrize("mark, expected", [
    (0, "Fail"), (9.99, "Fail"), (10, "Pass"), (11.99, "Pass"),
    (12, "Fair"), (13.99, "Fair"), (14, "Good"), (15.99, "Good"),
    (16, "Very good"), (20, "Very good"),
])
def test_grade_label_boundaries(mark, expected):
    assert grade_label(mark) == expected


@pytest.mark.parametrize("mark", [-0.01, 20.01])
def test_grade_label_out_of_range(mark):
    with pytest.raises(ValueError):
        grade_label(mark)


@pytest.mark.parametrize("year, expected", [(2023, False), (2024, True), (1900, False), (2000, True)])
def test_is_leap_year(year, expected):
    assert is_leap_year(year) is expected


@pytest.mark.parametrize("sides, expected", [
    ((3, 3, 3), "equilateral"),
    ((3, 3, 4), "isosceles"), ((4, 3, 3), "isosceles"), ((3, 4, 3), "isosceles"),
    ((3, 4, 5), "scalene"),
    ((0, 3, 3), "invalid"), ((3, 0, 3), "invalid"), ((3, 3, 0), "invalid"),
    ((1, 2, 3), "invalid"), ((3, 1, 2), "invalid"), ((2, 3, 1), "invalid"),
    ((-1, 3, 3), "invalid"),
])
def test_triangle_type(sides, expected):
    assert triangle_type(*sides) == expected


@pytest.mark.parametrize("password, expected", [
    ("Abcdefg1", True),
    ("Abcdef1", False),      # 7 characters
    ("Abcdefgh", False),     # no digit
    ("abcdefg1", False),     # no uppercase letter
    ("Abcd efg1", False),    # a space
    ("", False),
])
def test_is_valid_password(password, expected):
    assert is_valid_password(password) is expected


@pytest.mark.parametrize("total, code, expected", [
    (50, "MINUS10", 40), (10, "MINUS10", 0), (5, "MINUS10", 0),
    (50, "TENPERCENT", 45),
    (99, "XMAS25", 99), (100, "XMAS25", 75),
])
def test_apply_voucher(total, code, expected):
    assert apply_voucher(total, code) == pytest.approx(expected)


def test_apply_voucher_unknown_code():
    with pytest.raises(ValueError):
        apply_voucher(50, "PIRATE")


# ---------- Level 3 ----------

@pytest.fixture
def account():
    a = BankAccount()
    a.deposit(100)
    return a


def test_bank_account_initial_balance():
    assert BankAccount().balance == 0


def test_bank_account_withdraw_everything(account):
    account.withdraw(100)
    assert account.balance == 0


def test_bank_account_withdrawal_refused(account):
    with pytest.raises(ValueError):
        account.withdraw(101)
    assert account.balance == 100


def test_bank_account_overdraft():
    a = BankAccount(overdraft=50)
    a.withdraw(50)
    assert a.balance == -50
    with pytest.raises(ValueError):
        a.withdraw(1)


@pytest.mark.parametrize("amount", [0, -5])
def test_bank_account_invalid_amount(account, amount):
    with pytest.raises(ValueError):
        account.deposit(amount)
    with pytest.raises(ValueError):
        account.withdraw(amount)
    assert account.balance == 100


def test_bank_account_transfer(account):
    other = BankAccount()
    account.transfer(other, 30)
    assert (account.balance, other.balance) == (70, 30)


def test_bank_account_refused_transfer_changes_nothing(account):
    other = BankAccount()
    with pytest.raises(ValueError):
        account.transfer(other, 101)
    assert (account.balance, other.balance) == (100, 0)


def make_voucher(**values):
    defaults = dict(percent=20, minimum=50, expires_on=date(2026, 6, 30), uses_left=1)
    return Voucher(**{**defaults, **values})


@pytest.mark.parametrize("day", [date(2026, 6, 29), date(2026, 6, 30)])
def test_use_voucher_valid(day):
    v = make_voucher()
    assert use_voucher(v, 50, day) == pytest.approx(40)
    assert v.uses_left == 0


@pytest.mark.parametrize("values, total, day", [
    ({}, 50, date(2026, 7, 1)),
    ({}, 49, date(2026, 6, 1)),
    ({"uses_left": 0}, 50, date(2026, 6, 1)),
])
def test_use_voucher_refused(values, total, day):
    v = make_voucher(**values)
    before = v.uses_left
    with pytest.raises(ValueError):
        use_voucher(v, total, day)
    assert v.uses_left == before


@pytest.mark.parametrize("intervals, expected", [
    ([], []),
    ([(1, 2)], [(1, 2)]),
    ([(5, 8), (1, 3), (2, 4)], [(1, 4), (5, 8)]),
    ([(1, 3), (3, 5)], [(1, 5)]),
    ([(1, 3), (4, 5)], [(1, 3), (4, 5)]),
    ([(1, 10), (2, 3)], [(1, 10)]),
])
def test_merge_intervals(intervals, expected):
    assert merge_intervals(intervals) == expected


def test_merge_intervals_does_not_modify_input():
    intervals = [(5, 8), (1, 3), (2, 4)]
    merge_intervals(intervals)
    assert intervals == [(5, 8), (1, 3), (2, 4)]


@pytest.mark.parametrize("text, expected", [
    ("", ""), ("a", "a1"), ("aaabb", "a3b2"), ("abc", "a1b1c1"), ("aabaa", "a2b1a2"),
    ("a" * 12, "a12"),
])
def test_compress(text, expected):
    assert compress(text) == expected


@pytest.mark.parametrize("scores, expected", [
    ({}, []),
    ({"Lea": 10, "Tom": 30}, [(1, "Tom", 30), (2, "Lea", 10)]),
    ({"Zoe": 20, "Ali": 20, "Tom": 5}, [(1, "Ali", 20), (1, "Zoe", 20), (3, "Tom", 5)]),
])
def test_ranking(scores, expected):
    assert ranking(scores) == expected


def test_login_success():
    assert Login("secret").attempt("secret") is True


def test_login_locked_on_third_failure():
    login = Login("secret")
    login.attempt("x")
    login.attempt("x")
    assert login.locked is False
    login.attempt("x")
    assert login.locked is True
    assert login.attempt("secret") is False


def test_login_success_resets_counter():
    login = Login("secret")
    for password in ["x", "x", "secret", "x", "x"]:
        login.attempt(password)
    assert login.locked is False


TODAY = date(2026, 6, 15)


def invoice(email, due_date=date(2026, 6, 1), paid=False):
    return {"email": email, "due_date": due_date, "paid": paid}


def test_send_reminders_only_overdue():
    mailer = Mock()
    invoices = [
        invoice("late@x.com"),
        invoice("paid@x.com", paid=True),
        invoice("today@x.com", due_date=TODAY),
    ]
    assert send_reminders(invoices, mailer, TODAY) == 1
    mailer.send.assert_called_once_with("late@x.com", "Invoice overdue")


def test_send_reminders_continues_after_failure():
    mailer = Mock()
    mailer.send.side_effect = [ConnectionError, None]
    assert send_reminders([invoice("a@x.com"), invoice("b@x.com")], mailer, TODAY) == 1
    assert mailer.send.call_args_list == [
        call("a@x.com", "Invoice overdue"),
        call("b@x.com", "Invoice overdue"),
    ]
