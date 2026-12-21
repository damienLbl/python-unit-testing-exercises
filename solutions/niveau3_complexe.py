"""Level 3: state, dates, collections and dependencies.

Here, checking the return value is not always enough:
also look at what changed, and at what should not have changed.
"""
from dataclasses import dataclass
from datetime import date


class CompteBancaire:
    """A bank account.

    - solde (balance): 0 at the start
    - decouvert (overdraft): amount allowed below zero, 0 by default
    - deposer(montant): adds to the balance
    - retirer(montant): takes from the balance; it may go down to -decouvert inclusive,
      beyond that it raises ValueError without touching the balance
    - virer(destinataire, montant): withdraws here and deposits there;
      if the withdrawal is refused, raises ValueError and NEITHER account changes
    - any amount that is zero or negative: raises ValueError
    """

    def __init__(self, decouvert=0):
        self.solde = 0
        self.decouvert = decouvert

    def deposer(self, montant):
        if montant <= 0:
            raise ValueError("invalid amount")
        self.solde += montant

    def retirer(self, montant):
        if montant <= 0:
            raise ValueError("invalid amount")
        if self.solde - montant < -self.decouvert:
            raise ValueError("insufficient funds")
        self.solde -= montant

    def virer(self, destinataire, montant):
        self.retirer(montant)
        destinataire.deposer(montant)


@dataclass
class Voucher:
    """The data of a discount voucher. Nothing to test here."""
    pourcentage: int
    minimum: int
    expire_le: date
    utilisations: int = 1


def utiliser_voucher(voucher, total, aujourdhui):
    """Uses a voucher and returns the new total.

    - takes voucher.pourcentage % off the total
    - consumes one use of the voucher
    - the voucher is still valid on the expire_le day, no longer the day after
    - the total must be greater than or equal to voucher.minimum
    - at least one use must remain
    - if any condition is not met: raises ValueError and consumes no use
    """
    if aujourdhui > voucher.expire_le:
        raise ValueError("voucher expired")
    if total < voucher.minimum:
        raise ValueError("minimum not reached")
    if voucher.utilisations <= 0:
        raise ValueError("voucher already used")
    voucher.utilisations -= 1
    return total * (100 - voucher.pourcentage) / 100


def fusionner_intervalles(intervalles):
    """Merges intervals that overlap or touch.

    - receives a list of (start, end) pairs, in any order
    - returns a new list, sorted by start
    - example: [(5, 8), (1, 3), (2, 4)] gives [(1, 4), (5, 8)]
    - (1, 3) and (3, 5) touch: they give (1, 5)
    - the input list is not modified
    - empty list: returns []
    """
    resultat = []
    for debut, fin in sorted(intervalles):
        if resultat and debut <= resultat[-1][1]:
            ancien_debut, ancienne_fin = resultat[-1]
            resultat[-1] = (ancien_debut, max(ancienne_fin, fin))
        else:
            resultat.append((debut, fin))
    return resultat


def compresser(texte):
    """Replaces each run of identical letters with the letter and its count.

    - "aaabb" gives "a3b2"
    - "abc" gives "a1b1c1"
    - "aabaa" gives "a2b1a2"
    - empty text: returns ""
    """
    if not texte:
        return ""
    resultat = ""
    lettre = texte[0]
    nombre = 0
    for c in texte:
        if c == lettre:
            nombre += 1
        else:
            resultat += f"{lettre}{nombre}"
            lettre = c
            nombre = 1
    return resultat + f"{lettre}{nombre}"


def classement(scores):
    """Ranks players from the best score to the worst.

    - receives a dictionary {name: score}
    - returns a list of triples (rank, name, score)
    - equal scores: same rank, names in alphabetical order
    - the next rank skips the tied places: 1, 1, 3
    - empty dictionary: returns []
    """
    resultat = []
    tries = sorted(scores.items(), key=lambda couple: (-couple[1], couple[0]))
    for position, (nom, score) in enumerate(tries, start=1):
        if resultat and resultat[-1][2] == score:
            rang = resultat[-1][0]
        else:
            rang = position
        resultat.append((rang, nom, score))
    return resultat


class Connexion:
    """Protects an account against repeated login attempts.

    - essayer(mdp): returns True if the password is correct, otherwise False
    - 3 failures IN A ROW lock the account (bloque is then True)
    - a successful attempt resets the failure counter to zero
    - locked account: essayer always returns False, even with the right password
    """

    def __init__(self, mot_de_passe):
        self._mot_de_passe = mot_de_passe
        self._erreurs = 0
        self.bloque = False

    def essayer(self, mdp):
        if self.bloque:
            return False
        if mdp == self._mot_de_passe:
            self._erreurs = 0
            return True
        self._erreurs += 1
        if self._erreurs >= 3:
            self.bloque = True
        return False


def envoyer_rappels(factures, messagerie, aujourdhui):
    """Sends a reminder for each overdue invoice.

    - an invoice is a dictionary: {"email": str, "echeance": date, "payee": bool}
      (echeance = due date, payee = paid)
    - overdue: not paid, and due date strictly before aujourdhui (today)
    - sends with messagerie.envoyer(email, "Facture en retard")
    - if a send raises ConnectionError, carry on with the next invoices
    - returns the number of reminders actually sent

    Tip: replace messagerie with a Mock (from unittest.mock import Mock).
    """
    envoyes = 0
    for facture in factures:
        if facture["payee"] or facture["echeance"] >= aujourdhui:
            continue
        try:
            messagerie.envoyer(facture["email"], "Facture en retard")
        except ConnectionError:
            continue
        envoyes += 1
    return envoyes
