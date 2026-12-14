# 7365: Solve cannot solve 1/x == 0

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#7365](https://github.com/sympy/sympy/issues/7365) |
| **State** | open |
| **Labels** | `Needs Decision`, `solvers.solve` |
| **Opened** | 2014-04-04 |
| **Updated** | 2020-03-08 |

## Body

I'm using sympy 0.7.5 and get the following:

``` python
from sympy import solve
from sympy.abc import x
solve(1/x)  # returns []
```

I expect it to return the complement of the singleton set containing 0.

