# 25776: AttributeError when run `dsolve(Eq(y(x)**3*Derivative(y(x), (x, 2)) + 1, 0), y(x))`

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#25776](https://github.com/sympy/sympy/issues/25776) |
| **State** | open |
| **Labels** | `solvers.dsolve` |
| **Opened** | 2023-10-09 |
| **Updated** | 2023-10-09 |

## Body

```python
from sympy import dsolve, Symbol, Function, Eq
y = Function('y')
x = Symbol('x')

eq = Eq(y(x).diff(x, 2)*y(x)**3 + 1, 0)
dsolve(eq, y(x))
```

The error:
```python
Traceback (most recent call last):
    dsolve(eq, y(x))
  File "/lib/python3.10/site-packages/sympy/solvers/ode/ode.py", line 640, in dsolve
    return _helper_simplify(eq, hint, hints, simplify, ics=ics)
  File "/lib/python3.10/site-packages/sympy/solvers/ode/ode.py", line 690, in _helper_simplify
    rv = _remove_redundant_solutions(eq, rv, order, func.args[0])
  File "/lib/python3.10/site-packages/sympy/solvers/ode/ode.py", line 2627, in _remove_redundant_solutions
    if is_special_case_of(soln1, soln2):
  File "/lib/python3.10/site-packages/sympy/solvers/ode/ode.py", line 2622, in is_special_case_of
    return _is_special_case_of(soln1, soln2, eq, order, var)
  File "/lib/python3.10/site-packages/sympy/solvers/ode/ode.py", line 2655, in _is_special_case_of
    soln1 = soln1.rhs - soln1.lhs
AttributeError: 'list' object has no attribute 'rhs'

```
