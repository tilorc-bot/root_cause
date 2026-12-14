# 27786: A sum of positive elements returns 0

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#27786](https://github.com/sympy/sympy/issues/27786) |
| **State** | open |
| **Labels** | `concrete` |
| **Opened** | 2025-03-19 |
| **Updated** | 2025-03-26 |

## Body

The following code returns 0:
```
import sympy as sp
from sympy.abc import k

sp.summation(1 / ((k + 1) ** 4 + 1), (k, -sp.oo, sp.oo))
```
All elements of this sum are positive. This must be a bug?


