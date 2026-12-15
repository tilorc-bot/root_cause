"""Checks of the fake SymPy used by the tests: add(1, 1)."""
import sys

from sympy import add

got = add(1, 1)
if got == 2:
    print("OK [add 1 1]")
    sys.exit(0)
print(f"BUG [add 1 1] wrong-result: gave {got}, expected 2")
sys.exit(1)
