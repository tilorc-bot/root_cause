# 6235: Series of ((N - 1)**D + 1)/(N**D - 1) fails

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#6235](https://github.com/sympy/sympy/issues/6235) |
| **State** | open |
| **Labels** | `Bug`, `imported`, `series` |
| **Opened** | 2012-03-11 |
| **Updated** | 2021-11-19 |

## Body

```
Simple issue:

In [32]: D = Symbol("D")

In [33]: N = Symbol("N")

In [34]: series(((N - 1)**D + 1)/(N**D - 1), x=N)
---------------------------------------------------------------------------
NotImplementedError                       Traceback (most recent call last)
/home/raoul/<ipython-input-34-422bace3104b> in <module>()
----> 1 series(((N - 1)**D + 1)/(N**D - 1), x=N)

/home/raoul/python/sympy/series/series.pyc in series(expr, x, x0, n, dir)
      6     """
      7     expr = sympify(expr)
----> 8     return expr.series(x, x0, n, dir)

/home/raoul/python/sympy/core/expr.pyc in series(self, x, x0, n, dir)
   2201             if o:
   2202                 # make sure the requested order is returned

-> 2203                 ngot = o.getn()
   2204                 if ngot > n:
   2205                     # leave o in its current form (e.g. with x*log(x)) so


/home/raoul/python/sympy/core/expr.pyc in getn(self)
    771                                 return abs(oi.exp)
    772 
--> 773         raise NotImplementedError('not sure of order of %s' % o)
    774 
    775     def count_ops(self, visual=None):

NotImplementedError: not sure of order of 2/log(N)**6
```

Original issue for #6235: http://code.google.com/p/sympy/issues/detail?id=3136
Original author: https://code.google.com/u/107490137238222069432/

