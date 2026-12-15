# 102: add and mul give wrong results

`add` in `sympy/adding.py` subtracts, and `mul` in `sympy/multiplying.py` adds
and raises for a zero first argument. Two separate fixes, and both together.
