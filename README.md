# Exercises: find the buggy functions

20 functions or classes. Each docstring says what it must do. Some are correct, some are not.
You write the tests, and you decide.

> The function, class and variable names are in French: they are part of the exercise
> and stay as they are. Everything else (docstrings, comments, grader output) is in English.

## The golden rule

**The docstring is right, the code is suspect.** Write the expected value from the docstring, never from what the code returns.
Do not fix the code in `fonctions/`: a red test that proves a bug is a success.

## The loop, for each function

1. Read the docstring in `fonctions/`. Hide the code at first.
2. List the cases: a normal case, each boundary, the empty input, the expected error.
3. Write the tests in `tests/test_niveauX.py`. Either the name starts with `test_` followed by the function name (`test_est_majeur_boundaries`), or the test lives in a class named after the function (`class TestEstMajeur:` then `def test_boundaries(self):`).
4. Run the tests.
5. Put `"OK"` or `"BUG"` in `verdicts.py`.
6. Run `corriger.py` (the grader).

## Commands

In the VS Code terminal (Terminal menu, then New Terminal):

```powershell
.venv\Scripts\python -m pytest
```

A single function:

```powershell
.venv\Scripts\python -m pytest -k est_majeur -v
```

See the branches your tests never ran (Missing column):

```powershell
.venv\Scripts\python -m pytest --cov=fonctions --cov-branch --cov-report=term-missing
```

Grade:

```powershell
.venv\Scripts\python corriger.py
```

## Cheat sheet

```python
assert fonction(3) == 6                         # a value
assert prix == pytest.approx(10.54)             # a float

with pytest.raises(ValueError):                 # an expected error
    fonction(-1)

@pytest.mark.parametrize("value, expected", [   # several cases, one test
    (17, False),
    (18, True),
])
def test_est_majeur_boundaries(value, expected):
    assert est_majeur(value) is expected
```

## What corriger.py says

| Message | Meaning |
|---|---|
| bug proven by a test | Passed |
| function is correct, well spotted | Passed |
| test disagrees with the docstring | Your expected value is wrong, reread the docstring |
| there is a bug your tests do not catch | A case is missing, often a boundary |
| you say BUG, but none of your tests fails | Write the test that shows it |

## How the grader works

Your tests run twice: once against `fonctions/` (the code under test, which may contain bugs),
then against `solutions/` (the reference implementation). A good test fails on the buggy code
and passes on the reference one. This is a simple form of mutation testing.

The `solutions/` folder is hidden in VS Code to spare you the temptation. It contains `CORRIGE.md` (answer key) and model tests, visible in Windows Explorer.
