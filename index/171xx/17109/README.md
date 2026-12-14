# 17109: sympy.integrals.risch.NonElementaryIntegral cannot be numerically evaluated

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#17109](https://github.com/sympy/sympy/issues/17109) |
| **State** | open |
| **Labels** | `core.evalf`, `integrals`, `printing` |
| **Opened** | 2019-06-26 |
| **Updated** | 2019-06-26 |

## Body

```
>>> from sympy import *
>>> x = Symbol('x')
>>> g1 = integrate(log(x) / (1 - x**2), [x, 0, oo])
>>> g2 = -Integral(log(x)/(x**2 - 1), (x, 0, oo))
>>> g1
-Integral(log(x)/(x**2 - 1), (x, 0, oo))
>>> g2
-Integral(log(x)/(x**2 - 1), (x, 0, oo))
>>> N(g1)
-Integral(log(x)/(x**2 - 1), (x, 0, oo))
>>> N(g2)
-2.5
>>> type(g1.args[1])
<class 'sympy.integrals.risch.NonElementaryIntegral'>
>>> type(g2.args[1])
<class 'sympy.integrals.integrals.Integral'>
```

Both integrals appear misleadlingly identical despite the fact that one of them can be evaluated numerically and the other can't.
