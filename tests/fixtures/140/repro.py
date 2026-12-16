"""Checks of the fake SymPy used by the tests: add and mul."""
import sys

from sympy import add, mul

CHECKS = [
    ("add 2 3", lambda: add(2, 3), 5),
    ("add 0 0", lambda: add(0, 0), 0),
    ("mul 2 3", lambda: mul(2, 3), 6),
    ("mul 0 3", lambda: mul(0, 3), 0),
]

bug = False
for name, compute, expected in CHECKS:
    try:
        got = compute()
    except Exception as e:
        print(f"BUG [{name}] exception: {type(e).__name__}: {e}")
        bug = True
        continue
    if got == expected:
        print(f"OK [{name}]")
    else:
        print(f"BUG [{name}] wrong-result: gave {got}, expected {expected}")
        bug = True
sys.exit(1 if bug else 0)
