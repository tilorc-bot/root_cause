# 22400: Minpoly doesn't terminate

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#22400](https://github.com/sympy/sympy/issues/22400) |
| **State** | open |
| **Labels** | `Performance`, `polys` |
| **Opened** | 2021-11-01 |
| **Updated** | 2022-01-23 |

## Body

This code

```
from sympy import *
minpoly(root(2,3)+root(3,3)+(-1+I*sqrt(3))/2*root(5,3))
```

doesn't terminate.
