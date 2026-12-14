# 25819: ValueError: Rational Solution doesn't exist when solve differential equation: `Derivative(y(x), x) - (12*x + y(x)**2 + 8*y(x))/x`

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#25819](https://github.com/sympy/sympy/issues/25819) |
| **State** | open |
| **Labels** | `solvers.dsolve` |
| **Opened** | 2023-10-21 |
| **Updated** | 2023-10-21 |

## Body

```python
from sympy import Derivative, Function, Symbol
x = Symbol('x')
y = Function('y')
from sympy import Derivative, Function, Symbol, dsolve
dsolve(Derivative(y(x), x) - (12*x + y(x)**2 + 8*y(x))/x, y(x))

```

the error:

```python
Traceback (most recent call last):

  File "sympy/solvers/ode/ode.py", line 640, in dsolve
    return _helper_simplify(eq, hint, hints, simplify, ics=ics)
  File "sympy/solvers/ode/ode.py", line 669, in _helper_simplify
    sols = solvefunc.get_general_solution()
  File "sympy/solvers/ode/single.py", line 283, in get_general_solution
    return self._get_general_solution(simplify_flag=simplify)
  File "sympy/solvers/ode/single.py", line 1043, in _get_general_solution
    return solve_riccati(fx, x, b0, b1, b2, gensol=True)
  File "sympy/solvers/ode/riccati.py", line 827, in solve_riccati
    raise ValueError("Rational Solution doesn't exist")
ValueError: Rational Solution doesn't exist

```
