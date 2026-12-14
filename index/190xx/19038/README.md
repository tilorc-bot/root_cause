# 19038: Problem with nonlinsolve : "TypeError: Invalid NaN comparison"

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#19038](https://github.com/sympy/sympy/issues/19038) |
| **State** | open |
| **Labels** | `solvers` |
| **Opened** | 2020-03-31 |
| **Updated** | 2020-04-01 |

## Body

I use the sympy version from Anaconda3-2020.02-Linux-x86_64.sh

This is my program:

from sympy.core.symbol import symbols
from sympy.solvers.solveset import nonlinsolve

x0, x1, x2, x3, x4 = symbols('x0, x1, x2, x3, x4', real=True)

system_of_5_eq = [x0 - 1/(1 + x1 + x2 + x3 + x4), x1 - 1/(1 + x0 + x2 + x3 + x4), x2 - 1/(1 + x0 + x1 + x3 + x4), x3 - 1/(1 + x0 + x1 + x2 + x4), x4 - 1/(1 + x0 + x1 + x2 + x3) ]

solutions_of_5_eq = nonlinsolve(system_of_5_eq, [x0,x1,x2,x3,x4])

The same system works for less than 5 equations but for 5 and more equations we have the following error.

This is the error:

File "./file.py", line 20, in main
    solutions_of_5_eq = nonlinsolve(system_of_5_eq,[x0,x1,x2,x3,x4])
  File "/home/X/anaconda3/lib/python3.7/site-packages/sympy/solvers/solveset.py", line 3388, in nonlinsolve
    return _handle_zero_dimensional(polys, symbols, system)
  File "/home/X/anaconda3/lib/python3.7/site-packages/sympy/solvers/solveset.py", line 3155, in _handle_zero_dimensional
    result = solve_poly_system(polys, *symbols)
  File "/home/X/anaconda3/lib/python3.7/site-packages/sympy/solvers/polysys.py", line 47, in solve_poly_system
    return solve_generic(polys, opt)
  File "/home/X/anaconda3/lib/python3.7/site-packages/sympy/solvers/polysys.py", line 242, in solve_generic
    return sorted(result, key=default_sort_key)
  File "/home/X/anaconda3/lib/python3.7/site-packages/sympy/core/expr.py", line 399, in __lt__
    return self._cmp(other, "<", StrictLessThan)
  File "/home/X/anaconda3/lib/python3.7/site-packages/sympy/core/expr.py", line 342, in _cmp
    raise TypeError("Invalid NaN comparison")
TypeError: Invalid NaN comparison

Thank you
