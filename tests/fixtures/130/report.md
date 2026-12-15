# 130: add and mul give wrong results (entry format 2)

The same entry as 102, in entry format 2: each item of `same_cause_as` has a
`kind`. `add` in `sympy/adding.py` subtracts, and `mul` in
`sympy/multiplying.py` adds and raises for a zero first argument.
