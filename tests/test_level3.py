from datetime import date
from unittest.mock import Mock, patch

import pytest

from level3_complex import (
    Address,
    AlertService,
    BankAccount,
    Customer,
    Login,
    Order,
    OrderLine,
    Voucher,
    check_disk,
    compress,
    merge_intervals,
    order_total,
    ranking,
    retry,
    send_reminders,
    sign_up,
    use_voucher,
)


# TODO: create tests/builders.py (make_voucher, make_invoice, make_address, make_customer,
# make_line, make_order) before testing use_voucher, send_reminders and order_total.

# Write your tests here, for example in classes named after what they test:
# class TestBankAccount:, class TestLogin:, class TestUseVoucher:...
