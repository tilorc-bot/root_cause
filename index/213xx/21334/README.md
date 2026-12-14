# 21334: RecursionError while calculating leading term

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#21334](https://github.com/sympy/sympy/issues/21334) |
| **State** | open |
| **Labels** | `series` |
| **Opened** | 2021-04-16 |
| **Updated** | 2021-07-02 |

## Body

The expression `b` below is actually just `O(w)` if you simplify it, and SymPy returns `O(w)` as the leading term for `O(w)`. It again seems like there is an insufficient simplification, perhaps at a higher level like `Expr.as_leading_term`.

```py
IPython console for SymPy 1.9.dev (Python 3.8.5-64-bit) (ground types: gmpy)

These commands were executed:
>>> from __future__ import division
>>> from sympy import *
>>> x, y, z, t = symbols('x y z t')
>>> k, m, n = symbols('k m n', integer=True)
>>> f, g, h = symbols('f g h', cls=Function)
>>> init_printing()

Documentation can be found at https://docs.sympy.org/dev


In [1]: w, p = symbols('w p', positive=True)

In [2]: b = exp(-p**2/(p + 1) + p) - exp(p/(p + 1)) + O(w)

In [3]: b.as_leading_term(w)
---------------------------------------------------------------------------
RecursionError                            Traceback (most recent call last)
<ipython-input-3-00299414caa0> in <module>
----> 1 b.as_leading_term(w)

~/sympy/sympy/core/cache.py in wrapper(*args, **kwargs)
     70         def wrapper(*args, **kwargs):
     71             try:
---> 72                 retval = cfunc(*args, **kwargs)
     73             except TypeError:
     74                 retval = func(*args, **kwargs)

~/sympy/sympy/core/expr.py in as_leading_term(self, cdir, *symbols)
   3416         if x not in self.free_symbols:
   3417             return self
-> 3418         obj = self._eval_as_leading_term(x, cdir=cdir)
   3419         if obj is not None:
   3420             return powsimp(obj, deep=True, combine='exp')

~/sympy/sympy/core/add.py in _eval_as_leading_term(self, x, cdir)
   1018                 res = old._eval_nseries(x, n=n0+incr, logx=None, cdir=cdir).cancel().powsimp().trigsimp()
   1019                 incr *= 2
-> 1020             return res.as_leading_term(x, cdir=cdir)
   1021 
   1022         elif new_expr is S.NaN:

~/sympy/sympy/core/cache.py in wrapper(*args, **kwargs)
     70         def wrapper(*args, **kwargs):
     71             try:
---> 72                 retval = cfunc(*args, **kwargs)
     73             except TypeError:
     74                 retval = func(*args, **kwargs)

~/sympy/sympy/core/expr.py in as_leading_term(self, cdir, *symbols)
   3416         if x not in self.free_symbols:
   3417             return self
-> 3418         obj = self._eval_as_leading_term(x, cdir=cdir)
   3419         if obj is not None:
   3420             return powsimp(obj, deep=True, combine='exp')

(Truncated this part, but the last 3 frames keep repeating)

... last 30 frames repeated, from the frame below ...

~/sympy/sympy/core/cache.py in wrapper(*args, **kwargs)
     70         def wrapper(*args, **kwargs):
     71             try:
---> 72                 retval = cfunc(*args, **kwargs)
     73             except TypeError:
     74                 retval = func(*args, **kwargs)

RecursionError: maximum recursion depth exceeded
```
