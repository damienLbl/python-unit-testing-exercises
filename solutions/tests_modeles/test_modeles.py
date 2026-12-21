"""One possible solution for every function. Read it AFTER trying."""
from datetime import date
from unittest.mock import Mock, call

import pytest

from exemple import tarif_cinema
from niveau1_simple import (borner, compter_voyelles, est_majeur, est_palindrome,
                            maximum, moyenne, prix_ttc)
from niveau2_branches import (appliquer_voucher, est_bissextile, frais_livraison,
                              mention, mot_de_passe_valide, type_triangle)
from niveau3_complexe import (CompteBancaire, Connexion, Voucher, classement, compresser,
                              envoyer_rappels, fusionner_intervalles, utiliser_voucher)


@pytest.mark.parametrize("age, expected", [(0, 6), (11, 6), (12, 10), (64, 10), (65, 7)])
def test_tarif_cinema_boundaries(age, expected):
    assert tarif_cinema(age) == expected


# ---------- Level 1 ----------

@pytest.mark.parametrize("age, expected", [(0, False), (17, False), (18, True), (19, True)])
def test_est_majeur_boundaries(age, expected):
    assert est_majeur(age) is expected


def test_est_majeur_negative_age():
    with pytest.raises(ValueError):
        est_majeur(-1)


@pytest.mark.parametrize("net, rate, expected", [(100, 20, 120), (0, 20, 0), (9.99, 5.5, 10.54)])
def test_prix_ttc(net, rate, expected):
    assert prix_ttc(net, rate) == pytest.approx(expected)


def test_prix_ttc_default_rate():
    assert prix_ttc(10) == pytest.approx(12)


def test_prix_ttc_negative():
    with pytest.raises(ValueError):
        prix_ttc(-1)


@pytest.mark.parametrize("text, expected", [
    ("", 0), ("bcd", 0), ("aeiouy", 6), ("AEIOUY", 6), ("été", 0), ("Bonjour", 3),
])
def test_compter_voyelles(text, expected):
    assert compter_voyelles(text) == expected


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
def test_est_palindrome(text, expected):
    assert est_palindrome(text) is expected


@pytest.mark.parametrize("grades, expected", [([], None), ([12], 12), ([10, 15], 12.5), ([0, 0], 0)])
def test_moyenne(grades, expected):
    assert moyenne(grades) == expected


@pytest.mark.parametrize("value, expected", [(-1, 0), (0, 0), (5, 5), (10, 10), (11, 10)])
def test_borner(value, expected):
    assert borner(value, 0, 10) == expected


def test_borner_equal_bounds():
    assert borner(5, 3, 3) == 3


def test_borner_reversed_bounds():
    with pytest.raises(ValueError):
        borner(5, 10, 0)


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
def test_frais_livraison(total, country, express, expected):
    assert frais_livraison(total, country, express) == expected


@pytest.mark.parametrize("country", ["BE", "DE", "ES", "IT"])
def test_frais_livraison_each_neighbour_country(country):
    assert frais_livraison(10, country) == 12


@pytest.mark.parametrize("mark, expected", [
    (0, "Ajourné"), (9.99, "Ajourné"), (10, "Passable"), (11.99, "Passable"),
    (12, "Assez bien"), (13.99, "Assez bien"), (14, "Bien"), (15.99, "Bien"),
    (16, "Très bien"), (20, "Très bien"),
])
def test_mention_boundaries(mark, expected):
    assert mention(mark) == expected


@pytest.mark.parametrize("mark", [-0.01, 20.01])
def test_mention_out_of_range(mark):
    with pytest.raises(ValueError):
        mention(mark)


@pytest.mark.parametrize("year, expected", [(2023, False), (2024, True), (1900, False), (2000, True)])
def test_est_bissextile(year, expected):
    assert est_bissextile(year) is expected


@pytest.mark.parametrize("sides, expected", [
    ((3, 3, 3), "equilateral"),
    ((3, 3, 4), "isocele"), ((4, 3, 3), "isocele"), ((3, 4, 3), "isocele"),
    ((3, 4, 5), "scalene"),
    ((0, 3, 3), "invalide"), ((3, 0, 3), "invalide"), ((3, 3, 0), "invalide"),
    ((1, 2, 3), "invalide"), ((3, 1, 2), "invalide"), ((2, 3, 1), "invalide"),
    ((-1, 3, 3), "invalide"),
])
def test_type_triangle(sides, expected):
    assert type_triangle(*sides) == expected


@pytest.mark.parametrize("password, expected", [
    ("Abcdefg1", True),
    ("Abcdef1", False),      # 7 characters
    ("Abcdefgh", False),     # no digit
    ("abcdefg1", False),     # no uppercase letter
    ("Abcd efg1", False),    # a space
    ("", False),
])
def test_mot_de_passe_valide(password, expected):
    assert mot_de_passe_valide(password) is expected


@pytest.mark.parametrize("total, code, expected", [
    (50, "MOINS10", 40), (10, "MOINS10", 0), (5, "MOINS10", 0),
    (50, "DIXPOURCENT", 45),
    (99, "NOEL25", 99), (100, "NOEL25", 75),
])
def test_appliquer_voucher(total, code, expected):
    assert appliquer_voucher(total, code) == pytest.approx(expected)


def test_appliquer_voucher_unknown_code():
    with pytest.raises(ValueError):
        appliquer_voucher(50, "PIRATE")


# ---------- Level 3 ----------

@pytest.fixture
def account():
    a = CompteBancaire()
    a.deposer(100)
    return a


def test_compte_bancaire_initial_balance():
    assert CompteBancaire().solde == 0


def test_compte_bancaire_withdraw_everything(account):
    account.retirer(100)
    assert account.solde == 0


def test_compte_bancaire_withdrawal_refused(account):
    with pytest.raises(ValueError):
        account.retirer(101)
    assert account.solde == 100


def test_compte_bancaire_overdraft():
    a = CompteBancaire(decouvert=50)
    a.retirer(50)
    assert a.solde == -50
    with pytest.raises(ValueError):
        a.retirer(1)


@pytest.mark.parametrize("amount", [0, -5])
def test_compte_bancaire_invalid_amount(account, amount):
    with pytest.raises(ValueError):
        account.deposer(amount)
    with pytest.raises(ValueError):
        account.retirer(amount)
    assert account.solde == 100


def test_compte_bancaire_transfer(account):
    other = CompteBancaire()
    account.virer(other, 30)
    assert (account.solde, other.solde) == (70, 30)


def test_compte_bancaire_refused_transfer_changes_nothing(account):
    other = CompteBancaire()
    with pytest.raises(ValueError):
        account.virer(other, 101)
    assert (account.solde, other.solde) == (100, 0)


def make_voucher(**values):
    defaults = dict(pourcentage=20, minimum=50, expire_le=date(2026, 6, 30), utilisations=1)
    return Voucher(**{**defaults, **values})


@pytest.mark.parametrize("day", [date(2026, 6, 29), date(2026, 6, 30)])
def test_utiliser_voucher_valid(day):
    v = make_voucher()
    assert utiliser_voucher(v, 50, day) == pytest.approx(40)
    assert v.utilisations == 0


@pytest.mark.parametrize("values, total, day", [
    ({}, 50, date(2026, 7, 1)),
    ({}, 49, date(2026, 6, 1)),
    ({"utilisations": 0}, 50, date(2026, 6, 1)),
])
def test_utiliser_voucher_refused(values, total, day):
    v = make_voucher(**values)
    before = v.utilisations
    with pytest.raises(ValueError):
        utiliser_voucher(v, total, day)
    assert v.utilisations == before


@pytest.mark.parametrize("intervals, expected", [
    ([], []),
    ([(1, 2)], [(1, 2)]),
    ([(5, 8), (1, 3), (2, 4)], [(1, 4), (5, 8)]),
    ([(1, 3), (3, 5)], [(1, 5)]),
    ([(1, 3), (4, 5)], [(1, 3), (4, 5)]),
    ([(1, 10), (2, 3)], [(1, 10)]),
])
def test_fusionner_intervalles(intervals, expected):
    assert fusionner_intervalles(intervals) == expected


def test_fusionner_intervalles_does_not_modify_input():
    intervals = [(5, 8), (1, 3), (2, 4)]
    fusionner_intervalles(intervals)
    assert intervals == [(5, 8), (1, 3), (2, 4)]


@pytest.mark.parametrize("text, expected", [
    ("", ""), ("a", "a1"), ("aaabb", "a3b2"), ("abc", "a1b1c1"), ("aabaa", "a2b1a2"),
    ("a" * 12, "a12"),
])
def test_compresser(text, expected):
    assert compresser(text) == expected


@pytest.mark.parametrize("scores, expected", [
    ({}, []),
    ({"Léa": 10, "Tom": 30}, [(1, "Tom", 30), (2, "Léa", 10)]),
    ({"Zoé": 20, "Ali": 20, "Tom": 5}, [(1, "Ali", 20), (1, "Zoé", 20), (3, "Tom", 5)]),
])
def test_classement(scores, expected):
    assert classement(scores) == expected


def test_connexion_success():
    assert Connexion("secret").essayer("secret") is True


def test_connexion_locked_on_third_failure():
    c = Connexion("secret")
    c.essayer("x")
    c.essayer("x")
    assert c.bloque is False
    c.essayer("x")
    assert c.bloque is True
    assert c.essayer("secret") is False


def test_connexion_success_resets_counter():
    c = Connexion("secret")
    for password in ["x", "x", "secret", "x", "x"]:
        c.essayer(password)
    assert c.bloque is False


TODAY = date(2026, 6, 15)


def invoice(email, due=date(2026, 6, 1), paid=False):
    return {"email": email, "echeance": due, "payee": paid}


def test_envoyer_rappels_only_overdue():
    mailer = Mock()
    invoices = [
        invoice("late@x.com"),
        invoice("paid@x.com", paid=True),
        invoice("today@x.com", due=TODAY),
    ]
    assert envoyer_rappels(invoices, mailer, TODAY) == 1
    mailer.envoyer.assert_called_once_with("late@x.com", "Facture en retard")


def test_envoyer_rappels_continues_after_failure():
    mailer = Mock()
    mailer.envoyer.side_effect = [ConnectionError, None]
    assert envoyer_rappels([invoice("a@x.com"), invoice("b@x.com")], mailer, TODAY) == 1
    assert mailer.envoyer.call_args_list == [
        call("a@x.com", "Facture en retard"),
        call("b@x.com", "Facture en retard"),
    ]
