# 17772: simplification of sign(x) * Abs(x) for non-zero x

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#17772](https://github.com/sympy/sympy/issues/17772) |
| **State** | open |
| **Labels** | `simplify` |
| **Opened** | 2019-10-21 |
| **Updated** | 2019-10-24 |

## Body

For all real x, the equality x == sign(x)*abs(x) holds.  However, sympy does not simplify this correctly:
```
from sympy import Abs, sign, simplify, symbols

x = symbols("x", real=True)
simplify(x - Abs(x)*sign(x))
==
x - Abs(x)*sign(x)
```

Interestingly, solveset is able to find the solutions to the above equation:
```
from sympy import Abs, sign, symbols, solveset, Reals

x = symbols("x", real=True)
solveset(x- Abs(x)*sign(x), x, domain=Reals)
==
(-oo, oo)
```
