# 23566: integrate(1/sqrt(x**2-1)) shouldn't be acosh(x)

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#23566](https://github.com/sympy/sympy/issues/23566) |
| **State** | open |
| **Labels** | `integrals`, `integrals.meijerg` |
| **Opened** | 2022-06-01 |
| **Updated** | 2026-09-05 |

## Body

### originally
```py
>>> from sympy import *
>>> x=Symbol('x')
>>> integrate(1/sqrt(x**2-1))
acosh(x)
>>> integrate(1/sqrt(x**2-1), (x, 1, 2))
acosh(2)
>>> _.evalf()
1.31695789692482
>>> integrate(1/sqrt(x**2-1), (x, -2, -1))
-acosh(-2) + I*pi
>>> _.evalf()
-1.31695789692482 - 0.e-21*I
```
### now those all give the correct result, but requesting meijerg gives
```python
>>> integrate(1/sqrt(x**2 - 1), x, meijerg=True)
Piecewise((acosh(x), Abs(x**2) > 1), (-I*asin(x), True))
```
