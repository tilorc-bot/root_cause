# 4137: (sin(x)*cos(x)).series(x, 0, 1000) takes forever

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#4137](https://github.com/sympy/sympy/issues/4137) |
| **State** | open |
| **Labels** | `Performance`, `series` |
| **Opened** | 2008-08-25 |
| **Updated** | 2021-04-23 |

## Body

bc.. But this finishes in time:

In [1]: time g = sin(x).series(x, 0, 1000)
CPU times: user 0.96 s, sys: 0.00 s, total: 0.96 s
Wall time: 0.98 s

So the expansion of multiplication is doing something stupid.

p. Original issue for "#4137":https://github.com/sympy/sympy/issues/4137: "http://code.google.com/p/sympy/issues/detail?id=1038":http://code.google.com/p/sympy/issues/detail?id=1038

p. Original author: "https://code.google.com/u/104039945248245758823/":https://code.google.com/u/104039945248245758823/

