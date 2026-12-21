"""Level 1: simple functions.

Each docstring says what the function MUST do.
The code itself may be wrong. Your job is to prove it with tests.
"""


def est_majeur(age):
    """Tells whether a person is an adult.

    - True from age 18
    - False below
    - negative age: raises ValueError
    """
    if age < 0:
        raise ValueError("negative age")
    return age >= 18


def prix_ttc(prix_ht, taux=20):
    """Adds VAT to a price excluding tax.

    - taux is a percentage, 20 by default
    - result rounded to 2 decimal places
    - negative price: raises ValueError
    """
    if prix_ht < 0:
        raise ValueError("negative price")
    return round(prix_ht * (1 + taux / 100), 2)


def compter_voyelles(texte):
    """Counts the vowels in a text.

    - vowels: a, e, i, o, u, y
    - uppercase letters count too
    - accented letters do not count
    - empty text: 0
    """
    total = 0
    for lettre in texte.lower():
        if lettre in "aeiouy":
            total += 1
    return total


def maximum(nombres):
    """Returns the largest number in a list.

    - works with any numbers
    - empty list: raises ValueError
    """
    if not nombres:
        raise ValueError("empty list")
    plus_grand = nombres[0]
    for n in nombres:
        if n > plus_grand:
            plus_grand = n
    return plus_grand


def est_palindrome(texte):
    """Tells whether a text reads the same in both directions.

    - ignores case and spaces
    - an empty text is a palindrome
    """
    propre = texte.lower().replace(" ", "")
    return propre == propre[::-1]


def moyenne(notes):
    """Computes the average of a list of grades.

    - empty list: returns None
    """
    if not notes:
        return None
    return sum(notes) / len(notes)


def borner(valeur, mini, maxi):
    """Clamps a value between mini and maxi, both included.

    - too small: returns mini
    - too large: returns maxi
    - otherwise: returns the value unchanged
    - mini greater than maxi: raises ValueError
    """
    if mini > maxi:
        raise ValueError("bounds reversed")
    if valeur < mini:
        return mini
    if valeur > maxi:
        return maxi
    return valeur
