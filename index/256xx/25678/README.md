# 25678: bessely: series expansion not implemented for non-integer orders

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#25678](https://github.com/sympy/sympy/issues/25678) |
| **State** | open |
| **Labels** | `series` |
| **Opened** | 2023-09-13 |
| **Updated** | 2023-09-13 |

## Body

In an isympy session (current master):
```
In [4]: bessely(S(5)/3,x).series(x,0)
---------------------------------------------------------------------------
PoleError                                 Traceback (most recent call last)
Cell In[4], line 1
----> 1 bessely(S(5)/3,x).series(x,0)

File /usr/lib/python3.11/site-packages/sympy/core/expr.py:3026, in Expr.series(self, x, x0, n, dir, logx, cdir)
   3023 if x.is_positive is x.is_negative is None or x.is_Symbol is not True:
   3024     # replace x with an x that has a positive assumption
   3025     xpos = Dummy('x', positive=True)
-> 3026     rv = self.subs(x, xpos).series(xpos, x0, n, dir, logx=logx, cdir=cdir)
   3027     if n is None:
   3028         return (s.subs(xpos, x) for s in rv)

File /usr/lib/python3.11/site-packages/sympy/core/expr.py:3034, in Expr.series(self, x, x0, n, dir, logx, cdir)
   3032 from sympy.series.order import Order
   3033 if n is not None:  # nseries handling
-> 3034     s1 = self._eval_nseries(x, n=n, logx=logx, cdir=cdir)
   3035     o = s1.getO() or S.Zero
   3036     if o:
   3037         # make sure the requested order is returned

File /usr/lib/python3.11/site-packages/sympy/functions/special/bessel.py:435, in bessely._eval_nseries(self, x, n, logx, cdir)
    432         c.append(term)
    433     return a - Add(*b) - Add(*c) # Order term comes from a
--> 435 return super(bessely, self)._eval_nseries(x, n, logx, cdir)

File /usr/lib/python3.11/site-packages/sympy/core/function.py:731, in Function._eval_nseries(self, x, n, logx, cdir)
    729 term = e.subs(x, S.Zero)
    730 if term.is_finite is False or term is S.NaN:
--> 731     raise PoleError("Cannot expand %s around 0" % (self))
    732 series = term
    733 fact = S.One

PoleError: Cannot expand bessely(5/3, _x) around 0
```
The required series expansion is available at https://functions.wolfram.com/Bessel-TypeFunctions/BesselY/06/01/04/01/01/0003/


Related issues:
#25664 : PR fixing a similar issue for besselk
