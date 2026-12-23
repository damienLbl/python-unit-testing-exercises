# Exercises: find the buggy functions

24 functions or classes. Each docstring says what it must do. Some are correct, some are not.
You write the tests, and you decide.

## The golden rule

**The docstring is right, the code is suspect.** Write the expected value from the docstring, never from what the code returns.
Do not fix the code in `functions/`: a red test that proves a bug is a success.

## The loop, for each function

1. Read the docstring in `functions/`. Hide the code at first.
2. List the cases: a normal case, each boundary, the empty input, the expected error.
3. Write the tests in `tests/test_levelX.py`. Either the name starts with `test_` followed by the function name (`test_is_adult_boundaries`), or the test lives in a class named after the function (`class TestIsAdult:` then `def test_boundaries(self):`).
4. Run the tests.
5. Put `"OK"` or `"BUG"` in `verdicts.py`.
6. Run `grade.py`.

## Commands

In the VS Code terminal (Terminal menu, then New Terminal):

```powershell
.venv\Scripts\python -m pytest
```

A single function:

```powershell
.venv\Scripts\python -m pytest -k is_adult -v
```

See the branches your tests never ran (Missing column):

```powershell
.venv\Scripts\python -m pytest --cov=functions --cov-branch --cov-report=term-missing
```

Grade:

```powershell
.venv\Scripts\python grade.py
```

## Cheat sheet

```python
assert function(3) == 6                         # a value
assert price == pytest.approx(10.54)            # a float

with pytest.raises(ValueError):                 # an expected error
    function(-1)

@pytest.mark.parametrize("value, expected", [   # several cases, one test
    (17, False),
    (18, True),
])
def test_is_adult_boundaries(value, expected):
    assert is_adult(value) is expected
```

## Level 4: too many cases to write them all

- **Pairwise**: many options to combine. Choose a small set of cases in which every pair of values appears.
- **Properties**: endless possible values. Describe a rule that is always true, and let Hypothesis look for a counterexample.

```python
from hypothesis import given, strategies as st

@given(st.integers(), st.integers())
def test_addition_is_commutative(a, b):
    assert a + b == b + a
```

## What grade.py says

| Message | Meaning |
|---|---|
| bug proven by a test | Passed |
| function is correct, well spotted | Passed |
| test disagrees with the docstring | Your expected value is wrong, reread the docstring |
| there is a bug your tests do not catch | A case is missing, often a boundary |
| you say BUG, but none of your tests fails | Write the test that shows it |

## How the grader works

Your tests run twice: once against `functions/` (the code under test, with seeded bugs),
then against `solutions/` (the reference implementation). A good test fails on the buggy code
and passes on the reference one.

The `solutions/` folder is hidden in VS Code to spare you the temptation. It contains `ANSWER_KEY.md` and model tests, visible in Windows Explorer.
