# 13792: Regression: an improper integral is no longer evaluated, worked in 1.1.1

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#13792](https://github.com/sympy/sympy/issues/13792) |
| **State** | open |
| **Labels** | `integrals`, `integrals.definite` |
| **Opened** | 2017-12-24 |
| **Updated** | 2017-12-24 |

## Body

In SymPy 1.1.1, the following commands correctly evaluate the improper integral as `polylog(2, -exp_polar(I*pi))`.
```
from sympy import *
x = Symbol('x', positive=True)
integrate(log(1/x) / (1 - x), (x, 0, 1))
```
However, the current development version returns this integral unevaluated: `Integral(log(x)/(x - 1), (x, 0, 1))`
