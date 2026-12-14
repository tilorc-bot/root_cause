# 29835: Incorrect limit from the right for an unbounded piecewise function

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#29835](https://github.com/sympy/sympy/issues/29835) |
| **State** | open |
| **Labels** | `functions.elementary.piecewise`, `limits` |
| **Opened** | 2026-06-05 |
| **Updated** | 2026-06-09 |

## Body

Take the following function: `Piecewise((0, LessThan(y,0)), (-6/y**2, True))`.  It is a discontinuous function, and its limit from the right at 0 is negative infinity.  Nonetheless, SymPy evaluates this limit at 0, yet it evaluates the same limit for `-6/y**2` correctly.

```
In [124]: cc2=Piecewise((0, LessThan(y,0)), (-6/y**2, True))
     ...: 

In [125]: limit(cc2,y,0) # default dir is "+"
Out[125]: 0

In [126]: limit(cc2,y,0,dir="+")
Out[126]: 0

In [127]: cc2=-6/y**2

In [128]: limit(cc2,y,0) # default dir is "+"
Out[128]: -∞

In [129]: limit(cc2,y,0,dir="+")
Out[129]: -∞
```

