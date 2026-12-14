# 21480: Simplify of `Eq(f(x), x**n)` hangs

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#21480](https://github.com/sympy/sympy/issues/21480) |
| **State** | open |
| **Labels** | `Performance`, `simplify` |
| **Opened** | 2021-05-17 |
| **Updated** | 2023-05-31 |

## Body

I have encountered an issue that this hangs infinitely.

```
from sympy import *

f = Function('f')
x = Symbol('x')
n = Symbol('n')
simplify(Eq(f(x), x**n))
```
