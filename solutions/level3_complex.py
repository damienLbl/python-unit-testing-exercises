"""Level 3: state, dates, collections and dependencies.

Here, checking the return value is not always enough:
also look at what changed, and at what should not have changed.
"""
from dataclasses import dataclass
from datetime import date


class BankAccount:
    """A bank account.

    - balance: 0 at the start
    - overdraft: amount allowed below zero, 0 by default
    - deposit(amount): adds to the balance
    - withdraw(amount): takes from the balance; it may go down to -overdraft inclusive,
      beyond that it raises ValueError without touching the balance
    - transfer(recipient, amount): withdraws here and deposits there;
      if the withdrawal is refused, raises ValueError and NEITHER account changes
    - any amount that is zero or negative: raises ValueError
    """

    def __init__(self, overdraft=0):
        self.balance = 0
        self.overdraft = overdraft

    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("invalid amount")
        self.balance += amount

    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError("invalid amount")
        if self.balance - amount < -self.overdraft:
            raise ValueError("insufficient funds")
        self.balance -= amount

    def transfer(self, recipient, amount):
        self.withdraw(amount)
        recipient.deposit(amount)


@dataclass
class Voucher:
    """The data of a discount voucher. Nothing to test here."""
    percent: int
    minimum: int
    expires_on: date
    uses_left: int = 1


def use_voucher(voucher, total, today):
    """Uses a voucher and returns the new total.

    - takes voucher.percent % off the total
    - consumes one use of the voucher
    - the voucher is still valid on the expires_on day, no longer the day after
    - the total must be greater than or equal to voucher.minimum
    - at least one use must remain
    - if any condition is not met: raises ValueError and consumes no use
    """
    if today > voucher.expires_on:
        raise ValueError("voucher expired")
    if total < voucher.minimum:
        raise ValueError("minimum not reached")
    if voucher.uses_left <= 0:
        raise ValueError("voucher already used")
    voucher.uses_left -= 1
    return total * (100 - voucher.percent) / 100


def merge_intervals(intervals):
    """Merges intervals that overlap or touch.

    - receives a list of (start, end) pairs, in any order
    - returns a new list, sorted by start
    - example: [(5, 8), (1, 3), (2, 4)] gives [(1, 4), (5, 8)]
    - (1, 3) and (3, 5) touch: they give (1, 5)
    - the input list is not modified
    - empty list: returns []
    """
    result = []
    for start, end in sorted(intervals):
        if result and start <= result[-1][1]:
            prev_start, prev_end = result[-1]
            result[-1] = (prev_start, max(prev_end, end))
        else:
            result.append((start, end))
    return result


def compress(text):
    """Replaces each run of identical letters with the letter and its count.

    - "aaabb" gives "a3b2"
    - "abc" gives "a1b1c1"
    - "aabaa" gives "a2b1a2"
    - empty text: returns ""
    """
    if not text:
        return ""
    result = ""
    letter = text[0]
    count = 0
    for c in text:
        if c == letter:
            count += 1
        else:
            result += f"{letter}{count}"
            letter = c
            count = 1
    return result + f"{letter}{count}"


def ranking(scores):
    """Ranks players from the best score to the worst.

    - receives a dictionary {name: score}
    - returns a list of triples (rank, name, score)
    - equal scores: same rank, names in alphabetical order
    - the next rank skips the tied places: 1, 1, 3
    - empty dictionary: returns []
    """
    result = []
    ordered = sorted(scores.items(), key=lambda pair: (-pair[1], pair[0]))
    for position, (name, score) in enumerate(ordered, start=1):
        if result and result[-1][2] == score:
            rank = result[-1][0]
        else:
            rank = position
        result.append((rank, name, score))
    return result


class Login:
    """Protects an account against repeated login attempts.

    - attempt(password): returns True if the password is correct, otherwise False
    - 3 failures IN A ROW lock the account (locked is then True)
    - a successful attempt resets the failure counter to zero
    - locked account: attempt always returns False, even with the right password
    """

    def __init__(self, password):
        self._password = password
        self._failures = 0
        self.locked = False

    def attempt(self, password):
        if self.locked:
            return False
        if password == self._password:
            self._failures = 0
            return True
        self._failures += 1
        if self._failures >= 3:
            self.locked = True
        return False


def send_reminders(invoices, mailer, today):
    """Sends a reminder for each overdue invoice.

    - an invoice is a dictionary: {"email": str, "due_date": date, "paid": bool}
    - overdue: not paid, and due date strictly before today
    - sends with mailer.send(email, "Invoice overdue")
    - if a send raises ConnectionError, carry on with the next invoices
    - returns the number of reminders actually sent

    Tip: replace mailer with a Mock (from unittest.mock import Mock).
    """
    sent = 0
    for invoice in invoices:
        if invoice["paid"] or invoice["due_date"] >= today:
            continue
        try:
            mailer.send(invoice["email"], "Invoice overdue")
        except ConnectionError:
            continue
        sent += 1
    return sent


@dataclass
class Address:
    """Where an order is delivered. Nothing to test here."""
    street: str
    city: str
    postal_code: str
    country: str


@dataclass
class Customer:
    """Who places an order. Nothing to test here."""
    name: str
    email: str
    address: Address
    is_member: bool
    is_blocked: bool


@dataclass
class OrderLine:
    """One product in an order. Nothing to test here."""
    product: str
    unit_price: float
    quantity: int


@dataclass
class Order:
    """An order. Nothing to test here."""
    reference: str
    customer: Customer
    lines: list[OrderLine]
    gift_wrap: bool


def order_total(order):
    """Computes the amount to pay for an order, in euros.

    - goods: sum of unit_price * quantity over all the lines
    - member customer: 5 % off the goods
    - shipping to "FR": 5, free if the goods cost at least 50 AFTER the member discount
    - shipping to any other country: 15, never free
    - gift wrap: adds 3 per order, and does not count towards free shipping
    - result rounded to 2 decimal places
    - blocked customer, order without lines, or a quantity that is zero or negative:
      raises ValueError

    Tip: an order needs a customer, an address and lines. Write data builders first
    (make_address, make_customer, make_line, make_order) with valid default values,
    so that each test only shows the detail it is about.
    """
    if order.customer.is_blocked:
        raise ValueError("blocked customer")
    if not order.lines:
        raise ValueError("empty order")
    if any(line.quantity <= 0 for line in order.lines):
        raise ValueError("invalid quantity")
    goods = sum(line.unit_price * line.quantity for line in order.lines)
    to_pay = goods * 95 / 100 if order.customer.is_member else goods
    if order.customer.address.country == "FR":
        shipping = 0 if to_pay >= 50 else 5
    else:
        shipping = 15
    if order.gift_wrap:
        to_pay += 3
    return round(to_pay + shipping, 2)
