"""Checks written from 109's examples, on the fake SymPy."""
import sys

from sympy import add, mul

CHECKS = [
    ("example 1: mul 0 3", lambda: mul(0, 3), 0),
    ("example 2: add 0 0", lambda: add(0, 0), 0),
    ("control, add 1 0", lambda: add(1, 0), 1),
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
