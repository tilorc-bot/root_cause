# 10140: solveset gives only a single interval for periodic trig function

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#10140](https://github.com/sympy/sympy/issues/10140) |
| **State** | open |
| **Labels** | `solvers.solveset` |
| **Opened** | 2015-11-14 |
| **Updated** | 2016-03-24 |

## Body

solveset should give more than a single interval for periodic functions

``` python
>>> solveset(cos(x)<0,domain=S.Reals)
(pi/2, 3*pi/2)
```

If this is addressed by #10022 a test should be added there.

