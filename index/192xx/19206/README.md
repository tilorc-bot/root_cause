# 19206: Integral of rational function with floating points fail

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#19206](https://github.com/sympy/sympy/issues/19206) |
| **State** | open |
| **Labels** | `floats`, `integrals` |
| **Opened** | 2020-04-27 |
| **Updated** | 2020-04-27 |

## Body

This was discovered in #18985
```
t = Symbol('t')
f = t/(0.2*t**2 - 940.8)
Integral(f, t).doit()
```
succeeds but
```
f = -0.00416666666666667*t/(0.00208333333333333*t**2 - 9.8)
Integral(f, t).doit()
```
fails with `NotInvertible: zero divisor`
