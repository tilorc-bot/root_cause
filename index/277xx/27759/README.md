# 27759: `Eq(X, I*Y)` should simplify to `Eq(X, 0) & Eq(Y, 0)` when X and Y are real

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#27759](https://github.com/sympy/sympy/issues/27759) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2025-03-14 |
| **Updated** | 2025-03-14 |

## Body

```
from sympy import *

X = Symbol("X", real=True)
Y = Symbol("Y", real=True)

Eq(X, Y * I).simplify()
```

gives `Eq(X, I*Y)`, but it should just give `Eq(X, 0) & Eq(Y, 0)` since X and Y are both real.
