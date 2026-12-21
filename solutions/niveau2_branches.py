"""Level 2: functions with branches.

Count the possible paths before writing anything: you need at least one test
per path, and one test on each boundary.
"""


def frais_livraison(total, pays, express=False):
    """Computes shipping costs, in euros.

    - "FR": 5, free from an order total of 50
    - "BE", "DE", "ES", "IT": 12, free from an order total of 100
    - any other country: 25, never free
    - express: adds 10 in every case, even when shipping is free
    """
    if pays == "FR":
        frais = 0 if total >= 50 else 5
    elif pays in ("BE", "DE", "ES", "IT"):
        frais = 0 if total >= 100 else 12
    else:
        frais = 25
    if express:
        frais += 10
    return frais


def mention(note):
    """Returns the French grade label for a mark out of 20.

    - below 10: "Ajourné" (fail)
    - 10 to below 12: "Passable" (pass)
    - 12 to below 14: "Assez bien" (fairly good)
    - 14 to below 16: "Bien" (good)
    - 16 and above: "Très bien" (very good)
    - mark outside 0 to 20: raises ValueError
    """
    if note < 0 or note > 20:
        raise ValueError("mark out of range")
    if note < 10:
        return "Ajourné"
    if note < 12:
        return "Passable"
    if note < 14:
        return "Assez bien"
    if note < 16:
        return "Bien"
    return "Très bien"


def est_bissextile(annee):
    """Tells whether a year is a leap year.

    - divisible by 4: yes
    - unless it is divisible by 100: no
    - unless it is divisible by 400: yes
    """
    if annee % 400 == 0:
        return True
    if annee % 100 == 0:
        return False
    return annee % 4 == 0


def type_triangle(a, b, c):
    """Returns the type of a triangle from its three sides.

    - a side that is zero or negative: "invalide"
    - a side greater than or equal to the sum of the other two: "invalide"
    - three equal sides: "equilateral"
    - exactly two equal sides, in any position: "isocele"
    - otherwise: "scalene"
    """
    if a <= 0 or b <= 0 or c <= 0:
        return "invalide"
    if a >= b + c or b >= a + c or c >= a + b:
        return "invalide"
    if a == b == c:
        return "equilateral"
    if a == b or b == c or a == c:
        return "isocele"
    return "scalene"


def mot_de_passe_valide(mdp):
    """Tells whether a password is accepted. All of these are required:

    - at least 8 characters
    - at least one digit
    - at least one uppercase letter
    - no spaces
    """
    if len(mdp) < 8:
        return False
    if " " in mdp:
        return False
    a_un_chiffre = any(c.isdigit() for c in mdp)
    a_une_majuscule = any(c.isupper() for c in mdp)
    return a_un_chiffre and a_une_majuscule


def appliquer_voucher(total, code):
    """Applies a discount voucher and returns the new total, in euros.

    - "MOINS10": takes 10 euros off
    - "DIXPOURCENT": takes 10 % off
    - "NOEL25": takes 25 % off if the total is at least 100, otherwise changes nothing
    - the result is never negative
    - unknown code: raises ValueError
    """
    if code == "MOINS10":
        nouveau = total - 10
    elif code == "DIXPOURCENT":
        nouveau = total * 90 / 100
    elif code == "NOEL25":
        nouveau = total * 75 / 100 if total >= 100 else total
    else:
        raise ValueError("unknown code")
    return max(nouveau, 0)
