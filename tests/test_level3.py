from datetime import date
from unittest.mock import Mock

import pytest

from level3_complex import (
    Address,
    BankAccount,
    Customer,
    Login,
    Order,
    OrderLine,
    Voucher,
    compress,
    merge_intervals,
    order_total,
    ranking,
    send_reminders,
    use_voucher,
)


# TODO: create tests/builders.py (make_voucher, make_invoice, make_address, make_customer,
# make_line, make_order) before testing use_voucher, send_reminders and order_total.

# Write your tests here, for example in classes named after what they test:
# class TestBankAccount:, class TestLogin:, class TestUseVoucher:...
