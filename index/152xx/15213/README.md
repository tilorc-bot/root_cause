# 15213: Simple integral results in SympifyError unless manual=True kwarg is used

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#15213](https://github.com/sympy/sympy/issues/15213) |
| **State** | open |
| **Labels** | `integrals`, `integrals.risch` |
| **Opened** | 2018-09-10 |
| **Updated** | 2022-06-20 |

## Body

As described in title. Code to reproduce:
```python
from sympy import *
b, u = symbols('b, u', real=True)
integrate(u*b/(u**2+b**2)**Rational(3,2),(u), manual=True) #this works
integrate(u*b/(u**2+b**2)**Rational(3,2),(u))
```
Sympy version is 1.2
