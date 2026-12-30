"""Checks your verdicts AND the quality of your tests.

Your tests run twice: against the exercise code, then against a reference
version. A good test fails on the buggy code and passes on the reference code.

Only functions that have a verdict in verdicts.py are graded.
"""
import os
import subprocess
import sys
import tempfile
import xml.etree.ElementTree as ET
from pathlib import Path

from verdicts import VERDICTS

HERE = Path(__file__).resolve().parent
BUGGY = set((HERE / "solutions" / "buggy.txt").read_text("utf-8").split())


def compact(text):
    """'TestPriceWithVAT', 'price_with_vat' and 'Test_price_with_vat' all give 'pricewithvat'."""
    return text.lower().removeprefix("test").replace("_", "")


def case_id(case):
    """'TestIsAdult::test_boundaries[17-False]' for a test inside a class,
    'test_is_adult_boundaries[17-False]' otherwise."""
    cls = case.get("classname", "").split(".")[-1]
    return f"{cls}::{case.get('name')}" if cls.startswith("Test") else case.get("name")


def targets(test, name):
    """A test targets the function `name` if its class is called TestName (CamelCase
    or not), or if its own name starts with test_name."""
    cls, _, method = test.rpartition("::")
    if cls and compact(cls) == compact(name):
        return True
    return method.startswith(f"test_{name}")


def run_tests(tests_dir, use_solutions):
    """Returns {test id: True if passed}, or None if pytest could not load the tests."""
    with tempfile.TemporaryDirectory() as tmp:
        report = Path(tmp) / "report.xml"
        env = {**os.environ, "USE_SOLUTIONS": "1" if use_solutions else "0",
               "PYTHONUTF8": "1"}
        done = subprocess.run(
            [sys.executable, "-m", "pytest", str(tests_dir), "-q",
             "-p", "no:cacheprovider", f"--junitxml={report}"],
            check=False, cwd=HERE, env=env, capture_output=True, text=True, encoding="utf-8",
        )
        if done.returncode not in (0, 1, 5):  # 5: no tests written yet
            print(done.stdout or done.stderr)
            return None
        return {
            case_id(case): case.find("failure") is None and case.find("error") is None
            for case in ET.parse(report).iter("testcase")
        }


def judge(name, verdict, on_exercise, on_solution):
    """Returns (passed, message) for one function."""
    mine = [t for t in on_exercise if targets(t, name)]
    if not mine:
        cls = "Test" + "".join(word.capitalize() for word in name.split("_"))
        return False, f"no test found: name it test_{name}... or put it in a class {cls}"
    wrong = [t for t in mine if not on_solution[t]]
    if wrong:
        return False, f"test disagrees with the docstring: {', '.join(wrong)}"
    caught = any(not on_exercise[t] for t in mine)
    if verdict == "BUG" and not caught:
        return False, "you say BUG, but none of your tests fails: prove it"
    if verdict == "OK" and caught:
        return False, "you say OK, but one of your tests fails"
    if verdict == "OK" and name in BUGGY:
        return False, "there is a bug your tests do not catch"
    return True, "bug proven by a test" if caught else "function is correct, well spotted"


def main(tests_dir=HERE / "tests"):
    on_exercise = run_tests(tests_dir, use_solutions=False)
    on_solution = run_tests(tests_dir, use_solutions=True) if on_exercise is not None else None
    if on_exercise is None or on_solution is None:
        print("pytest could not load your tests: fix the error shown above.")
        return 2

    passed = graded = 0
    for name, verdict in VERDICTS.items():
        verdict = verdict.strip().upper()
        if verdict == "?":
            continue
        graded += 1
        if verdict not in ("OK", "BUG"):
            print(f'[retry] {name}: write "OK" or "BUG" in verdicts.py')
            continue
        ok, message = judge(name, verdict, on_exercise, on_solution)
        passed += ok
        print(f"[{'passed' if ok else 'retry'}] {name}: {message}")

    print(f"\n{passed} passed out of {graded} graded, {len(VERDICTS) - graded} still to do.")
    return 0 if passed == graded else 1


if __name__ == "__main__":
    sys.exit(main())
