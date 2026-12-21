from datetime import date
from unittest.mock import Mock

import pytest

from level3_complex import (
    BankAccount,
    Login,
    Voucher,
    compress,
    merge_intervals,
    ranking,
    send_reminders,
    use_voucher,
)


# Write your tests here, for example in classes named after what they test:
# class TestBankAccount:, class TestLogin:, class TestUseVoucher:...
