# 16989: Summing matrix powers doesn't work

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#16989](https://github.com/sympy/sympy/issues/16989) |
| **State** | open |
| **Labels** | `matrices` |
| **Opened** | 2019-06-07 |
| **Updated** | 2019-07-22 |

## Body

This example raises an exception:

```
>>> A = Matrix([ [0,1,0], [-1,0,0], [0,0,0] ])
>>> n = symbols("n")
>>> summation(A**n, (n, 1, 1))
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
  File "/usr/lib/python3.7/site-packages/sympy/concrete/summations.py", line 847, in summation
    return Sum(f, *symbols, **kwargs).doit(deep=False)
  File "/usr/lib/python3.7/site-packages/sympy/concrete/summations.py", line 184, in doit
    return self.expand().doit()
  File "/usr/lib/python3.7/site-packages/sympy/core/cache.py", line 94, in wrapper
    retval = cfunc(*args, **kwargs)
  File "/usr/lib/python3.7/site-packages/sympy/core/expr.py", line 3191, in expand
    expr, hit = Expr._expand_hint(expr, hint, deep=deep, **hints)
  File "/usr/lib/python3.7/site-packages/sympy/core/expr.py", line 3132, in _expand_hint
    newexpr = getattr(expr, hint)(**hints)
  File "/usr/lib/python3.7/site-packages/sympy/concrete/expr_with_limits.py", line 407, in _eval_expand_basic
    [self.func(i, *self.limits) for i in summand._mat])
AttributeError: 'MatPow' object has no attribute '_mat'
```

This example just never returns:

```
>>> B = Matrix([ [1/2, 1/2, 0,0], [1/2, 0, 1/2, 0], [1/2, 0,0,1/2], [0,0,0,1] ])
>>> n = symbols("n")
>>> summation(B**n, (n, 1, 1))
```

I'm using Sympy 1.4 with Python 3.
