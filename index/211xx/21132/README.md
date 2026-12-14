# 21132: Integral with parameters: wrong and too long result

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#21132](https://github.com/sympy/sympy/issues/21132) |
| **State** | open |
| **Labels** | `functions.elementary.piecewise`, `integrals` |
| **Opened** | 2021-03-20 |
| **Updated** | 2021-03-22 |

## Body

```
from sympy import *
a, k, t = symbols("a k t")
f = Function("f")
f = exp(I*sqrt(k)*t)*cos(a*t)
r = integrate(f, t)
```
The expected result for `a` and `k` nonzero and `a is not +-sqrt(k)` is:
```
-i/(k-a^2)*exp(i*sqrt(k)*t)*(sqrt(k)*cos(a*t)-i*a*sin(a*t)) + C
```
The returned result is contrarily too long, complicated and seems to be wrong.

