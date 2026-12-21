from datetime import date
from unittest.mock import Mock

import pytest

from niveau3_complexe import (
    CompteBancaire,
    Connexion,
    Voucher,
    classement,
    compresser,
    envoyer_rappels,
    fusionner_intervalles,
    utiliser_voucher,
)


# Write your tests here, for example in classes named after what they test:
# class TestCompteBancaire:, class TestConnexion:, class TestUtiliserVoucher:...
