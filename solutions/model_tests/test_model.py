"""One possible solution for every function. Read it AFTER trying."""
from datetime import date
from unittest.mock import Mock, call, patch

import pytest
from hypothesis import given, strategies as st

from example import cinema_price
from level1_simple import (average, clamp, count_vowels, is_adult, is_palindrome,
                           maximum, price_with_vat)
from level2_branches import (apply_voucher, grade_label, is_leap_year, is_valid_password,
                             shipping_cost, triangle_type)
from level3_complex import (Address, AlertService, BankAccount, Customer, Login, Order, OrderLine,
                            Voucher, check_disk, compress, merge_intervals, order_total, ranking,
                            retry, send_reminders, sign_up, use_voucher)
from level4_strategies import RowCodec, rental_price, split_bill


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


def make_address(**values):
    defaults = dict(street="1 Main Street", city="Paris", postal_code="75001", country="FR")
    return Address(**{**defaults, **values})


def make_customer(**values):
    defaults = dict(name="Ada", email="ada@x.com", address=make_address(),
                    is_member=False, is_blocked=False)
    return Customer(**{**defaults, **values})


def make_line(**values):
    defaults = dict(product="Pen", unit_price=10, quantity=1)
    return OrderLine(**{**defaults, **values})


def make_order(**values):
    defaults = dict(reference="A-1", customer=make_customer(), lines=[make_line()],
                    gift_wrap=False)
    return Order(**{**defaults, **values})


def test_order_total_adds_up_all_lines():
    lines = [make_line(unit_price=10, quantity=2), make_line(unit_price=2.5, quantity=4)]
    assert order_total(make_order(lines=lines)) == pytest.approx(35)  # 30 + 5 shipping


@pytest.mark.parametrize("price, expected", [(49.99, 54.99), (50, 50), (50.01, 50.01)])
def test_order_total_free_shipping_threshold(price, expected):
    order = make_order(lines=[make_line(unit_price=price, quantity=1)])
    assert order_total(order) == pytest.approx(expected)


@pytest.mark.parametrize("price, expected", [
    (20, 24),        # 19 + 5 shipping
    (52, 54.40),     # 49.40 after discount: shipping is not free
    (100, 95),
])
def test_order_total_member(price, expected):
    order = make_order(customer=make_customer(is_member=True),
                       lines=[make_line(unit_price=price, quantity=1)])
    assert order_total(order) == pytest.approx(expected)


@pytest.mark.parametrize("price, expected", [(10, 25), (1000, 1015)])
def test_order_total_abroad_is_never_free(price, expected):
    order = make_order(customer=make_customer(address=make_address(country="BE")),
                       lines=[make_line(unit_price=price, quantity=1)])
    assert order_total(order) == pytest.approx(expected)


@pytest.mark.parametrize("price, expected", [(48, 56), (50, 53)])
def test_order_total_gift_wrap_does_not_count_for_free_shipping(price, expected):
    order = make_order(gift_wrap=True, lines=[make_line(unit_price=price, quantity=1)])
    assert order_total(order) == pytest.approx(expected)


def test_order_total_is_rounded():
    order = make_order(customer=make_customer(is_member=True),
                       lines=[make_line(unit_price=9.99, quantity=1)])
    assert order_total(order) == 14.49  # 9.4905 + 5


@pytest.mark.parametrize("values", [
    {"customer": make_customer(is_blocked=True)},
    {"lines": []},
    {"lines": [make_line(quantity=0)]},
    {"lines": [make_line(), make_line(quantity=-1)]},
])
def test_order_total_refused(values):
    with pytest.raises(ValueError):
        order_total(make_order(**values))


# ---------- Level 4 ----------

# Every pair of values appears at least once: 15 cases instead of 243.
@pytest.mark.parametrize("car, insurance, season, driver, pickup, expected", [
    ("city", "none", "low", "adult", "agency", 30),
    ("city", "basic", "mid", "senior", "station", 55),
    ("city", "full", "high", "young", "airport", 86),
    ("family", "none", "low", "senior", "airport", 63),
    ("family", "basic", "mid", "young", "agency", 77),
    ("family", "full", "high", "adult", "station", 91),
    ("van", "none", "low", "young", "station", 98),
    ("van", "basic", "mid", "adult", "airport", 104),
    ("van", "full", "high", "senior", "agency", 119),
    ("city", "none", "mid", "adult", "agency", 35),
    ("city", "none", "high", "adult", "agency", 45),
    ("city", "basic", "low", "adult", "agency", 40),
    ("city", "basic", "high", "adult", "agency", 55),
    ("city", "full", "low", "adult", "agency", 50),
    ("city", "full", "mid", "adult", "agency", 55),
])
def test_rental_price_pairwise(car, insurance, season, driver, pickup, expected):
    assert rental_price(car, insurance, season, driver, pickup) == expected


@pytest.mark.parametrize("position", range(5))
def test_rental_price_unknown_option(position):
    options = ["city", "none", "low", "adult", "agency"]
    options[position] = "?"
    with pytest.raises(ValueError):
        rental_price(*options)


@pytest.mark.parametrize("fields, line", [
    (["a", "b"], "a;b"), (["a;b", "c"], "a\\;b;c"), (["a\\b"], "a\\\\b"), ([""], ""),
])
def test_row_codec_encode(fields, line):
    assert RowCodec().encode(fields) == line


def test_row_codec_empty_list():
    with pytest.raises(ValueError):
        RowCodec().encode([])


# A small alphabet makes the special characters come up often.
@given(st.lists(st.text(alphabet="ab;\\ ") | st.text(), min_size=1))
def test_row_codec_round_trip(fields):
    codec = RowCodec()
    assert codec.decode(codec.encode(fields)) == fields


def test_split_bill_example():
    assert split_bill(100, 3) == [34, 33, 33]


@given(st.integers(0, 1_000_000), st.integers(1, 200))
def test_split_bill_properties(total, people):
    shares = split_bill(total, people)
    assert len(shares) == people
    assert sum(shares) == total
    assert max(shares) - min(shares) <= 1
    assert shares == sorted(shares, reverse=True)


@pytest.mark.parametrize("total, people", [(-1, 2), (100, 0), (100, -1)])
def test_split_bill_refused(total, people):
    with pytest.raises(ValueError):
        split_bill(total, people)


class FakeUsers:
    """Fake: really works, but in memory."""

    def __init__(self, *emails):
        self.emails = list(emails)

    def exists(self, email):
        return email in self.emails

    def add(self, email):
        self.emails.append(email)


class SpyMailer:
    """Spy written by hand: records the calls, the test looks at them afterwards."""

    def __init__(self):
        self.sent = []

    def send(self, email, subject):
        self.sent.append((email, subject))


DUMMY_LOG = object()  # Dummy: any use of it would crash the test


def stub_leaks(answer=False):
    """Stub: always gives the same prepared answer."""
    return Mock(**{"is_leaked.return_value": answer})


def test_sign_up_saves_and_welcomes():
    users, mailer = FakeUsers(), SpyMailer()
    assert sign_up(" Ada@X.com ", "pw", users, stub_leaks(), mailer, DUMMY_LOG) is True
    assert users.emails == ["ada@x.com"]
    assert mailer.sent == [("ada@x.com", "Welcome")]


@pytest.mark.parametrize("second", ["ada@x.com", "ADA@X.com", " ada@x.com "])
def test_sign_up_twice_is_refused(second):
    users, mailer = FakeUsers(), SpyMailer()
    sign_up("ada@x.com", "pw", users, stub_leaks(), mailer, DUMMY_LOG)
    with pytest.raises(ValueError):
        sign_up(second, "pw", users, stub_leaks(), mailer, DUMMY_LOG)
    assert users.emails == ["ada@x.com"]
    assert len(mailer.sent) == 1


def test_sign_up_leaked_password():
    users, mailer = FakeUsers(), SpyMailer()
    with pytest.raises(ValueError):
        sign_up("ada@x.com", "123456", users, stub_leaks(True), mailer, DUMMY_LOG)
    assert users.emails == []
    assert mailer.sent == []


def test_sign_up_leak_service_down():
    users, log = FakeUsers(), Mock()
    leaks = Mock(**{"is_leaked.side_effect": ConnectionError})
    assert sign_up("ada@x.com", "pw", users, leaks, SpyMailer(), log) is True
    assert users.emails == ["ada@x.com"]
    log.warning.assert_called_once()


def test_sign_up_mailer_down():
    users = FakeUsers()
    mailer = Mock(**{"send.side_effect": ConnectionError})
    assert sign_up("ada@x.com", "pw", users, stub_leaks(), mailer, DUMMY_LOG) is False
    assert users.emails == ["ada@x.com"]


def test_sign_up_saves_before_sending():
    world = Mock()  # Mock: one parent records the order of all the calls
    world.users.exists.return_value = False
    sign_up("ada@x.com", "pw", world.users, stub_leaks(), world.mailer, DUMMY_LOG)
    assert world.mock_calls == [
        call.users.exists("ada@x.com"),
        call.users.add("ada@x.com"),
        call.mailer.send("ada@x.com", "Welcome"),
    ]


@pytest.mark.parametrize("failures, waits", [(0, []), (1, [1]), (2, [1, 2]), (3, [1, 2, 4])])
def test_retry_succeeds_after_failures(failures, waits):
    action = Mock(side_effect=[ConnectionError] * failures + ["ok"])
    seconds = []
    assert retry(action, seconds.append, attempts=4) == "ok"
    assert seconds == waits
    assert action.call_count == failures + 1


@pytest.mark.parametrize("options, calls, waits", [({}, 3, [1, 2]), ({"attempts": 1}, 1, [])])
def test_retry_gives_up(options, calls, waits):
    action = Mock(side_effect=ConnectionError)
    seconds = []
    with pytest.raises(ConnectionError):
        retry(action, seconds.append, **options)
    assert action.call_count == calls
    assert seconds == waits


def test_retry_other_errors_are_not_retried():
    action, sleep = Mock(side_effect=KeyError), Mock()
    with pytest.raises(KeyError):
        retry(action, sleep)
    action.assert_called_once_with()
    sleep.assert_not_called()


def test_retry_invalid_attempts():
    action = Mock()
    with pytest.raises(ValueError):
        retry(action, Mock(), attempts=0)
    action.assert_not_called()


def run_check_disk(used, total=1000):
    """Patches the function where it is used, and the method on its class."""
    with patch("level3_complex.disk_usage", return_value=Mock(total=total, used=used)) as usage, \
         patch.object(AlertService, "send") as send:
        status = check_disk("/data", "0600")
    usage.assert_called_once_with("/data")
    return status, send


@pytest.mark.parametrize("used, expected", [(0, "ok"), (799, "ok"), (800, "warning"), (949, "warning")])
def test_check_disk_without_alert(used, expected):
    status, send = run_check_disk(used)
    assert status == expected
    send.assert_not_called()


@pytest.mark.parametrize("used, percent", [(950, 95), (974, 97), (976, 97), (999, 99), (1000, 100)])
def test_check_disk_critical(used, percent):
    status, send = run_check_disk(used)
    assert status == "critical"
    send.assert_called_once_with("0600", f"Disk {percent} % full")
