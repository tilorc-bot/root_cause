# 8426: solve(y - 0.1667*exp(-1.087*x), x) just hangs forever

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#8426](https://github.com/sympy/sympy/issues/8426) |
| **State** | open |
| **Labels** | `floats`, `solvers.solve` |
| **Opened** | 2014-11-11 |
| **Updated** | 2019-03-24 |

## Body

I have tried executing:

``` python
from sympy import *
x=Symbol('x')
y=Symbol('y')
solve(y - 0.1667*exp(-1.087*x), x)
```

and it just hangs forever. SymPy is at `a38346e1d8841744dee54895eeb3ad15c8c2b5f0` (Nov 11); Python 2.7.6, Ubuntu 14.04 LTS.

---

If it is any help: `solve(y - 0.1667*exp(-1.087*x), x, rational=False)` finishes normally.

