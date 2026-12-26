"""Level 3: state, dates, collections and dependencies.

Here, checking the return value is not always enough:
also look at what changed, and at what should not have changed.
"""
from dataclasses import dataclass
from datetime import date
from shutil import disk_usage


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


def sign_up(email, password, users, leaks, mailer, log):
    """Creates a user account and sends a welcome email.

    The dependencies:
    - users.exists(email): returns True if an account has this email
    - users.add(email): saves a new account
    - leaks.is_leaked(password): asks an online service, returns True or False
    - mailer.send(email, subject): sends an email
    - log.warning(message): writes in the application log

    The rules:
    - the email is cleaned first: no spaces around it, all in lowercase.
      Only the cleaned email is saved and used
    - one account per email: "ada@x.com" and " ADA@X.com" are the same person
    - email already used, or leaked password: raises ValueError, saves nothing, sends nothing
    - otherwise: saves the account, then sends exactly one email with the subject "Welcome"
    - returns True if the welcome email was sent
    - if mailer.send raises ConnectionError: the account is kept, and the function returns False
    - if leaks.is_leaked raises ConnectionError: the sign-up goes on, with one log.warning.
      The log is not used in any other case

    Tip: use the five kinds of test doubles at least once in your tests of this function:
    dummy, stub, spy, mock and fake. Which one fits which dependency, and for which rule?
    """
    clean_email = email.strip().lower()
    if users.exists(clean_email):
        raise ValueError("email already used")
    try:
        leaked = leaks.is_leaked(password)
    except ConnectionError:
        log.warning("leak check unavailable")
        leaked = False
    if leaked:
        raise ValueError("leaked password")
    users.add(clean_email)
    try:
        mailer.send(clean_email, "Welcome")
    except ConnectionError:
        return False
    return True


def retry(action, sleep, attempts=3):
    """Calls an unreliable action again when the network fails.

    - calls action() without arguments and returns its result
    - if it raises ConnectionError: waits, then tries again, up to attempts calls in total
    - waits by calling sleep(seconds): 1 before the second call, then 2, then 4, and so on,
      twice as long each time
    - if the last call fails too: raises ConnectionError, without waiting again
    - any other error: raised at once, without a new call
    - attempts below 1: raises ValueError and never calls action

    Tip: your tests must run instantly. sleep is a parameter so that you can replace it.
    """
    if attempts < 1:
        raise ValueError("attempts must be at least 1")
    for i in range(attempts - 1):
        try:
            return action()
        except ConnectionError:
            sleep(2 ** i)
    return action()


class AlertService:
    """Sends real text messages. Nothing to test here, and no test may really call it."""

    def send(self, phone, message):  # pragma: no cover
        raise RuntimeError("a real text message would have been sent")


def check_disk(path, phone):
    """Checks how full a disk is, and sends an alert when it is almost full.

    - reads disk_usage(path), a function of the standard library: its result has
      the attributes total and used, in bytes
    - less than 80 % used: returns "ok"
    - from 80 % to less than 95 %: returns "warning"
    - 95 % and above: returns "critical", and sends exactly one message to phone:
      "Disk 97 % full", where the percentage is a whole number, always rounded down
    - no message is sent for "ok" and "warning"

    Tip: nothing is injected here, on purpose. You have to replace, from your test,
    a function (disk_usage) and a method of an object created inside (AlertService.send).
    Where must disk_usage be patched: where it is defined, or where it is used?
    """
    usage = disk_usage(path)
    percent = usage.used * 100 / usage.total
    if percent < 80:
        return "ok"
    if percent < 95:
        return "warning"
    AlertService().send(phone, f"Disk {int(percent)} % full")
    return "critical"
