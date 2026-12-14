# 16182: NotImplementedError for series expansion of ( Integral((a+x)**(-1), (x, 0, 1)) )**(-1)

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#16182](https://github.com/sympy/sympy/issues/16182) |
| **State** | open |
| **Labels** | `core`, `integrals`, `series` |
| **Opened** | 2019-03-06 |
| **Updated** | 2020-02-14 |

## Body

Before you yell at me, the expression below is not the actual expression I want to do a series expansion on (would be pointless since it can be trivially evaluated analytically), it's just what I boiled down as the minimal reproducible example from the actual (much larger, not trivially simplifiable) expression.

So here goes:

```python
from sympy import Integral, Symbol, series

a = Symbol("a")
x = Symbol("x")
expr = ( Integral((a+x)**(-1), (x, 0, 1)) )**(-1)

expr_expansion = series(expr, a, n=1)
```

raises

```
Traceback (most recent call last):
  File "sympy_bug.py", line 7, in <module>
    expr_expansion = series(expr, a, n=1)
  File "/home/smheidrich/.local/lib/python3.7/site-packages/sympy/series/series.py", line 12, in series
    return expr.series(x, x0, n, dir)
  File "/home/smheidrich/.local/lib/python3.7/site-packages/sympy/core/expr.py", line 2662, in series
    rv = self.subs(x, xpos).series(xpos, x0, n, dir, logx=logx)
  File "/home/smheidrich/.local/lib/python3.7/site-packages/sympy/core/expr.py", line 2669, in series
    s1 = self._eval_nseries(x, n=n, logx=logx)
  File "/home/smheidrich/.local/lib/python3.7/site-packages/sympy/core/power.py", line 1375, in _eval_nseries
    raise NotImplementedError()
NotImplementedError
```

So it seems like something just isn't implemented yet (in ``_eval_nseries``), and this constitues a feature request more than a bug report...

Replacing ``Integral`` by ``integrate`` makes it work fine, but that is not an option for the actual expression I want to do a series expansion on, as ``integrate`` gets stuck on it.
