"""Checks your verdicts AND the quality of your tests.

Your tests run twice: against the exercise code, then against a corrected
version. A good test fails on the buggy code and passes on the corrected code.

Only functions that have a verdict in verdicts.py are graded.
"""
import os
import subprocess
import sys
import tempfile
import xml.etree.ElementTree as ET
from pathlib import Path

from verdicts import VERDICTS

ICI = Path(__file__).resolve().parent
BOGUEES = set((ICI / "solutions" / "boguees.txt").read_text("utf-8").split())


def compacter(texte):
    """'TestPrixTTC', 'prix_ttc' and 'Test_prix_ttc' all give 'prixttc'."""
    return texte.lower().removeprefix("test").replace("_", "")


def nom_du_test(cas):
    """'TestEstMajeur::test_limites[17-False]' for a test inside a class,
    'test_est_majeur_adulte' otherwise."""
    module_et_classe = cas.get("classname", "").split(".")
    classe = module_et_classe[-1] if module_et_classe[-1].startswith("Test") else ""
    return f"{classe}::{cas.get('name')}" if classe else cas.get("name")


def appartient(test, nom):
    """A test targets the function `nom` if its class is called TestNom (CamelCase
    or not), or if its own name starts with test_nom."""
    classe, _, methode = test.rpartition("::")
    if classe and compacter(classe) == compacter(nom):
        return True
    return methode.startswith(f"test_{nom}")


def lancer(dossier_tests, corrige):
    """Returns {test name: True if passed}, or None if pytest could not load the tests."""
    with tempfile.TemporaryDirectory() as tmp:
        rapport = Path(tmp) / "rapport.xml"
        env = {**os.environ, "EXERCICES_CORRIGES": "1" if corrige else "0",
               "PYTHONUTF8": "1"}
        fini = subprocess.run(
            [sys.executable, "-m", "pytest", str(dossier_tests), "-q",
             "-p", "no:cacheprovider", f"--junitxml={rapport}"],
            cwd=ICI, env=env, capture_output=True, text=True, encoding="utf-8",
        )
        if fini.returncode not in (0, 1, 5):  # 5: no tests written yet
            print(fini.stdout or fini.stderr)
            return None
        return {
            nom_du_test(cas): cas.find("failure") is None and cas.find("error") is None
            for cas in ET.parse(rapport).iter("testcase")
        }


def juger(nom, verdict, exercice, corrige):
    """Returns (passed, message) for one function."""
    miens = [t for t in exercice if appartient(t, nom)]
    if not miens:
        classe = "Test" + "".join(mot.capitalize() for mot in nom.split("_"))
        return False, f"no test found: name it test_{nom}... or put it in a class {classe}"
    faux = [t for t in miens if not corrige[t]]
    if faux:
        return False, f"test disagrees with the docstring: {', '.join(faux)}"
    detecte = any(not exercice[t] for t in miens)
    if verdict == "BUG" and not detecte:
        return False, "you say BUG, but none of your tests fails: prove it"
    if verdict == "OK" and detecte:
        return False, "you say OK, but one of your tests fails"
    if verdict == "OK" and nom in BOGUEES:
        return False, "there is a bug your tests do not catch"
    return True, "bug proven by a test" if detecte else "function is correct, well spotted"


def main(dossier_tests=ICI / "tests"):
    exercice = lancer(dossier_tests, corrige=False)
    corrige = lancer(dossier_tests, corrige=True) if exercice is not None else None
    if exercice is None or corrige is None:
        print("pytest could not load your tests: fix the error shown above.")
        return 2

    reussis = juges = 0
    for nom, verdict in VERDICTS.items():
        verdict = verdict.strip().upper()
        if verdict == "?":
            continue
        juges += 1
        if verdict not in ("OK", "BUG"):
            print(f'[retry] {nom}: write "OK" or "BUG" in verdicts.py')
            continue
        bon, message = juger(nom, verdict, exercice, corrige)
        reussis += bon
        print(f"[{'passed' if bon else 'retry'}] {nom}: {message}")

    print(f"\n{reussis} passed out of {juges} graded, {len(VERDICTS) - juges} still to do.")
    return 0 if reussis == juges else 1


if __name__ == "__main__":
    sys.exit(main())
