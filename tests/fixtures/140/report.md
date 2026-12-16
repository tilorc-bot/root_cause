# 140: add and mul give wrong results (entry format 3)

The same entry as 130, in entry format 3: `cause.json` lists candidates
instead of `same_cause_as`, and has no `cause_in`, so the cause is in SymPy.
`add` in `sympy/adding.py` subtracts, and `mul` in `sympy/multiplying.py`
adds and raises for a zero first argument.
