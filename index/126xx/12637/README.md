# 12637: residual polar_lift when integrating exp(-x) from Min(1,y) to oo

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#12637](https://github.com/sympy/sympy/issues/12637) |
| **State** | open |
| **Labels** | `integrals`, `integrals.definite` |
| **Opened** | 2017-05-13 |
| **Updated** | 2019-11-19 |

## Body

When the sign of y is not known, a residual `polar_lift` remains in the result of this integration:

```
>>> var('x y',negative=True)
(x, y)
>>> integrate(exp(-x),(x,Max(1,y),oo))
exp(-1)
>>> var('x y',positive=True)
(x, y)
>>> integrate(exp(-x),(x,Max(1,y),oo))
exp(-Max(1, y))
>>> var('x y',real=True)
(x, y)
>>> integrate(exp(-x),(x,Max(1,y),oo))
exp(-Max(1, y))*Max(1, polar_lift(y))/Max(1, y)
```

Can this be cleaned up?
