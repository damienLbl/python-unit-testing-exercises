# Answer key

Read only after trying. The model tests are in `model_tests/test_model.py`.

| Function | Verdict | The bug | The test that finds it |
|---|---|---|---|
| `is_adult` | BUG | `>` instead of `>=` | age 18 |
| `price_with_vat` | OK | | |
| `count_vowels` | BUG | ignores uppercase letters | `"AEIOUY"` |
| `maximum` | BUG | starts from 0 | a list of negative numbers |
| `is_palindrome` | OK | | |
| `average` | OK | | |
| `clamp` | OK | | |
| `shipping_cost` | BUG | express is not charged when shipping is free | 50 euros, FR, express |
| `grade_label` | OK | | |
| `is_leap_year` | OK | | |
| `triangle_type` | BUG | never compares the first and third sides | `(3, 4, 3)` |
| `is_valid_password` | OK | | |
| `apply_voucher` | BUG | the total can become negative | 5 euros with `MINUS10` |
| `BankAccount` | BUG | a refused transfer still credits the recipient | check both balances after the refusal |
| `use_voucher` | BUG | refused on the expiry day itself | `today == expires_on` |
| `merge_intervals` | BUG | an interval contained in another one shortens it | `[(1, 10), (2, 3)]` |
| `compress` | OK | | |
| `ranking` | OK | | |
| `Login` | BUG | a success does not reset the counter | 2 failures, success, 2 failures |
| `send_reminders` | OK | | |
| `order_total` | BUG | free shipping is decided before the member discount | a member with 52 euros of goods in FR: 54.40 |
| `sign_up` | BUG | the duplicate check uses the raw email, not the cleaned one | sign up twice with a fake: `ada@x.com` then `ADA@X.com` |
| `retry` | OK | | |
| `check_disk` | BUG | the percentage is rounded to the nearest, not down | 97.6 % used: the message must say 97 |
| `rental_price` | BUG | the airport fee is forgotten with full insurance | any case with both `full` and `airport` |
| `RowCodec` | BUG | decode loses the last field when it is empty | round trip, shrunk by Hypothesis to `['']` |
| `split_bill` | OK | | |
