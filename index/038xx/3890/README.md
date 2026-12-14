# 3890: trigintegrate: implement more heuristics

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#3890](https://github.com/sympy/sympy/issues/3890) |
| **State** | open |
| **Labels** | `integrals` |
| **Opened** | 2008-04-18 |
| **Updated** | 2021-04-23 |

## Body

bc.. Consider
```
In [1]: time integrate(cos(x)**2 * sin(2*x), x)
RISCH: cos(x)**2_sin(2_x) ... x
CPU times: user 24.05 s, sys: 0.02 s, total: 24.07 s
Wall time: 24.17 s

In [3]: time integrate(cos(x)*sin(x)*sin(2*x))
RISCH: cos(x)_sin(x)_sin(2_x) ... x
CPU times: user 14.80 s, sys: 0.01 s, total: 14.81 s
Wall time: 14.89 s
```
So those 24 and 14 seconds is way too much compared with pattern-matched
heuristics in trigintegrate:
```
In [7]: time integrate(cos(x)*sin(x)**2)
CPU times: user 0.02 s, sys: 0.00 s, total: 0.02 s
Wall time: 0.02 s
```
Let's improve trigintegrate to handle showed cases?

p. Original issue for "#3890":https://github.com/sympy/sympy/issues/3890: "http://code.google.com/p/sympy/issues/detail?id=791":http://code.google.com/p/sympy/issues/detail?id=791

p. Original author: "https://code.google.com/u/111152560333599832822/":https://code.google.com/u/111152560333599832822/

