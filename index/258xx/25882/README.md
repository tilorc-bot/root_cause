# 25882: IndexError when run `classify_ode`

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#25882](https://github.com/sympy/sympy/issues/25882) |
| **State** | open |
| **Labels** | `solvers.dsolve` |
| **Opened** | 2023-11-07 |
| **Updated** | 2025-02-08 |

## Body

```python
from sympy import classify_ode, Derivative, Function, Symbol

y = Function('y')
x = Symbol('x')

eq = (x - 1)*Derivative(y(x), (x, 2)) - Derivative(y(x), x)

classify_ode(eq, y(x))

```

The error:
```python
Traceback (most recent call last):
    classify_ode(eq, y(x))
  File "sympy/solvers/ode/ode.py", line 1033, in classify_ode
    if solver.matches():
  File "sympy/solvers/ode/single.py", line 276, in matches
    self._matched = self._matches()
  File "sympy/solvers/ode/single.py", line 2082, in _matches
    self.match_object = match_2nd_2F1_hypergeometric(d['I0'], d['k'], d['sing_point'], func)
  File "sympy/solvers/ode/hypergeometric.py", line 161, in match_2nd_2F1_hypergeometric
    _delta = -gamma*sing_point[1]
IndexError: list index out of range
```
