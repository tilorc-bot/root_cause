# 10802: limit doesn't work with hyper

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#10802](https://github.com/sympy/sympy/issues/10802) |
| **State** | open |
| **Labels** | `functions`, `series` |
| **Opened** | 2016-03-11 |
| **Updated** | 2016-03-23 |

## Body

```
In [224]: limit(4*x*hyper([S(1)/2],[S(3)/2, S(3)/2],-x**2), x, oo)
---------------------------------------------------------------------------
AttributeError                            Traceback (most recent call last)
<ipython-input-224-327361e5a90e> in <module>()
----> 1 limit(4*x*hyper([S(1)/2],[S(3)/2, S(3)/2],-x**2), x, oo)

/Users/aaronmeurer/Documents/Python/sympy/sympy/sympy/series/limits.py in limit(e, z, z0, dir)
     43     """
     44
---> 45     return Limit(e, z, z0, dir).doit(deep=False)
     46
     47

/Users/aaronmeurer/Documents/Python/sympy/sympy/sympy/series/limits.py in doit(self, **hints)
    170
    171         try:
--> 172             r = gruntz(e, z, z0, dir)
    173             if r is S.NaN:
    174                 raise PoleError()

/Users/aaronmeurer/Documents/Python/sympy/sympy/sympy/series/gruntz.py in gruntz(e, z, z0, dir)
    639     r = None
    640     if z0 == oo:
--> 641         r = limitinf(e, z)
    642     elif z0 == -oo:
    643         r = limitinf(e.subs(z, -z), z)

/Users/aaronmeurer/Documents/Python/sympy/sympy/sympy/series/gruntz.py in limitinf(e, x)
    422         e = e.subs(x, p)
    423         x = p
--> 424     c0, e0 = mrv_leadterm(e, x)
    425     sig = sign(e0, x)
    426     if sig == 1:

/Users/aaronmeurer/Documents/Python/sympy/sympy/sympy/series/gruntz.py in mrv_leadterm(e, x)
    504     w = Dummy("w", real=True, positive=True, finite=True)
    505     f, logw = rewrite(exps, Omega, x, w)
--> 506     series = calculate_series(f, w, logx=logw)
    507     return series.leadterm(w)
    508

/Users/aaronmeurer/Documents/Python/sympy/sympy/sympy/series/gruntz.py in calculate_series(e, x, logx)
    460     from sympy.polys import cancel
    461
--> 462     for t in e.lseries(x, logx=logx):
    463         t = cancel(t)
    464

/Users/aaronmeurer/Documents/Python/sympy/sympy/sympy/core/expr.py in yield_lseries(s)
   2552             def yield_lseries(s):
   2553                 """Return terms of lseries one at a time."""
-> 2554                 for si in s:
   2555                     if not si.is_Add:
   2556                         yield si

/Users/aaronmeurer/Documents/Python/sympy/sympy/sympy/core/expr.py in _eval_lseries(self, x, logx)
   2617         # terms.
   2618         n = 0
-> 2619         series = self._eval_nseries(x, n=n, logx=logx)
   2620         if not series.is_Order:
   2621             if series.is_Add:

/Users/aaronmeurer/Documents/Python/sympy/sympy/sympy/core/mul.py in _eval_nseries(self, x, n, logx)
   1549     def _eval_nseries(self, x, n, logx):
   1550         from sympy import Order, powsimp
-> 1551         terms = [t.nseries(x, n=n, logx=logx) for t in self.args]
   1552         res = powsimp(self.func(*terms).expand(), combine='exp', deep=True)
   1553         if res.has(Order):

/Users/aaronmeurer/Documents/Python/sympy/sympy/sympy/core/mul.py in <listcomp>(.0)
   1549     def _eval_nseries(self, x, n, logx):
   1550         from sympy import Order, powsimp
-> 1551         terms = [t.nseries(x, n=n, logx=logx) for t in self.args]
   1552         res = powsimp(self.func(*terms).expand(), combine='exp', deep=True)
   1553         if res.has(Order):

/Users/aaronmeurer/Documents/Python/sympy/sympy/sympy/core/expr.py in nseries(self, x, x0, n, dir, logx)
   2704             return self.series(x, x0, n, dir)
   2705         else:
-> 2706             return self._eval_nseries(x, n=n, logx=logx)
   2707
   2708     def _eval_nseries(self, x, n, logx):

/Users/aaronmeurer/Documents/Python/sympy/sympy/sympy/core/function.py in _eval_nseries(self, x, n, logx)
    575             # XXX could use t.as_leading_term(x) here but it's a little
    576             # slower
--> 577             a = [t.compute_leading_term(x, logx=logx) for t in args]
    578             a0 = [t.limit(x, 0) for t in a]
    579             if any([t.has(oo, -oo, zoo, nan) for t in a0]):

/Users/aaronmeurer/Documents/Python/sympy/sympy/sympy/core/function.py in <listcomp>(.0)
    575             # XXX could use t.as_leading_term(x) here but it's a little
    576             # slower
--> 577             a = [t.compute_leading_term(x, logx=logx) for t in args]
    578             a0 = [t.limit(x, 0) for t in a]
    579             if any([t.has(oo, -oo, zoo, nan) for t in a0]):

AttributeError: 'TupleArg' object has no attribute 'compute_leading_term'

In [225]: limit(hyperexpand(4*x*hyper([S(1)/2],[S(3)/2, S(3)/2],-x**2)), x, oo)
Out[225]: π

In [223]: hyperexpand(hyper([S(1)/2],[S(3)/2, S(3)/2],-x**2))
Out[223]:
Si(2⋅x)
───────
  2⋅x
```

