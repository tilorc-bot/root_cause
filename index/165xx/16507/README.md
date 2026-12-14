# 16507: abs(O(x**2)): conjugate has no _eval_as_leading_term routine

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#16507](https://github.com/sympy/sympy/issues/16507) |
| **State** | open |
| **Labels** | `functions`, `series` |
| **Opened** | 2019-03-31 |
| **Updated** | 2021-11-07 |

## Body

I get an error from `abs(O(x**2))`:
```python
from sympy import *
x = Symbol('x')
print(abs(O(x**2)))
```
Leads to:
```
Traceback (most recent call last):
  File "g.py", line 3, in <module>
    print(abs(O(x**2)))
  File "/Users/enojb/current/sympy/sympy/sympy/core/expr.py", line 126, in __abs__
    return Abs(self)
  File "/Users/enojb/current/sympy/sympy/sympy/core/cache.py", line 94, in wrapper
    retval = cfunc(*args, **kwargs)
  File "/Users/enojb/current/sympy/sympy/sympy/core/function.py", line 458, in __new__
    result = super(Function, cls).__new__(cls, *args, **options)
  File "/Users/enojb/current/sympy/sympy/sympy/core/cache.py", line 94, in wrapper
    retval = cfunc(*args, **kwargs)
  File "/Users/enojb/current/sympy/sympy/sympy/core/function.py", line 277, in __new__
    evaluated = cls.eval(*args)
  File "/Users/enojb/current/sympy/sympy/sympy/functions/elementary/complexes.py", line 514, in eval
    conj = signsimp(arg.conjugate(), evaluate=False)
  File "/Users/enojb/current/sympy/sympy/sympy/core/expr.py", line 943, in conjugate
    return c(self)
  File "/Users/enojb/current/sympy/sympy/sympy/core/cache.py", line 94, in wrapper
    retval = cfunc(*args, **kwargs)
  File "/Users/enojb/current/sympy/sympy/sympy/core/function.py", line 458, in __new__
    result = super(Function, cls).__new__(cls, *args, **options)
  File "/Users/enojb/current/sympy/sympy/sympy/core/cache.py", line 94, in wrapper
    retval = cfunc(*args, **kwargs)
  File "/Users/enojb/current/sympy/sympy/sympy/core/function.py", line 277, in __new__
    evaluated = cls.eval(*args)
  File "/Users/enojb/current/sympy/sympy/sympy/functions/elementary/complexes.py", line 684, in eval
    obj = arg._eval_conjugate()
  File "/Users/enojb/current/sympy/sympy/sympy/series/order.py", line 459, in _eval_conjugate
    return self.func(expr, *self.args[1:])
  File "/Users/enojb/current/sympy/sympy/sympy/core/cache.py", line 94, in wrapper
    retval = cfunc(*args, **kwargs)
  File "/Users/enojb/current/sympy/sympy/sympy/series/order.py", line 221, in __new__
    expr = expr.as_leading_term(*args)
  File "/Users/enojb/current/sympy/sympy/sympy/core/cache.py", line 94, in wrapper
    retval = cfunc(*args, **kwargs)
  File "/Users/enojb/current/sympy/sympy/sympy/core/expr.py", line 3011, in as_leading_term
    obj = self._eval_as_leading_term(x)
  File "/Users/enojb/current/sympy/sympy/sympy/core/power.py", line 1551, in _eval_as_leading_term
    return self.func(self.base.as_leading_term(x), self.exp)
  File "/Users/enojb/current/sympy/sympy/sympy/core/cache.py", line 94, in wrapper
    retval = cfunc(*args, **kwargs)
  File "/Users/enojb/current/sympy/sympy/sympy/core/expr.py", line 3011, in as_leading_term
    obj = self._eval_as_leading_term(x)
  File "/Users/enojb/current/sympy/sympy/sympy/core/function.py", line 792, in _eval_as_leading_term
    '%s has no _eval_as_leading_term routine' % self.func)
NotImplementedError: conjugate has no _eval_as_leading_term routine
```

I would have though that `abs(O(x**2))` should give `O(x**2)`.
