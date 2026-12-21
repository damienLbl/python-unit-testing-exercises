import pytest

from niveau1_simple import (
    borner,
    compter_voyelles,
    est_majeur,
    est_palindrome,
    maximum,
    moyenne,
    prix_ttc,
)


# Write your tests here. Start each name with test_<function name>.
# First one to complete:

# def test_est_majeur_adulte():
#     assert est_majeur(30) == ...


def test_est_majeur_adulte():
    assert est_majeur(30) == True

@pytest.mark.parametrize("age, expected", [
    (17, False),
    (18,True)
])
def test_est_majeur_boundaries(age, expected):
    assert est_majeur(age) is expected

def test_est_majeur_negative():
    with pytest.raises(ValueError):
        est_majeur(-1)

def test_prix_ttc_basic_reduction():
    assert prix_ttc(100) == 120

def test_prix_ttc_custom_reduction():
    assert prix_ttc(100, 33) == 133

@pytest.mark.parametrize("price, tva, expected", [
    (100, 0, 100),
    (100, 100, 200),
    (100, 101, 201),
    (0, 20, 0)
    #(100, -20, 80)   to ask the PO: what should a negative VAT rate do?
])
def test_prix_ttc_boundaries(price, tva, expected):
    assert prix_ttc(price, tva) == expected

def test_prix_ttc_negative():
    with pytest.raises(ValueError):
        prix_ttc(-0.01)

def test_prix_ttc_rounded_two_digits():
    assert prix_ttc(10.53) == pytest.approx(12.64)


def test_compter_voyelles_normal_case():
    assert compter_voyelles("hello world") == 3

def test_compter_voyelles_no_voyelle():
    assert compter_voyelles("crwths") == 0

def test_compter_voyelles_accents():
    assert compter_voyelles("ËéeÄàaèÜùuiïÏîôÖoyÿ") == 6

def test_compter_voyelle_majuscules():
    assert compter_voyelles("AaEeIiOoUuYyZz") == 12

def test_compter_voyelle_empty():
    assert compter_voyelles("") == 0


def test_maximum_normal_case():
    assert maximum([1, 2, 3])