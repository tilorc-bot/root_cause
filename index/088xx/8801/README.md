# 8801: Solving bell(x).diff(x)>0 leads to maximum recursion error

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#8801](https://github.com/sympy/sympy/issues/8801) |
| **State** | open |
| **Labels** | `solvers.solve` |
| **Opened** | 2015-01-10 |
| **Updated** | 2019-11-04 |

## Body

The following:

``` python
>>> x = Symbol('x', real=True)
>>> solve(bell(x).diff(x)>0)
```

leads to

``` pytb
...
  File "sympy/core/function.py", line 1519, in evalf
    return self.doit().evalf(prec, **options)
  File "sympy/core/function.py", line 1519, in evalf
    return self.doit().evalf(prec, **options)
  File "sympy/core/function.py", line 1519, in evalf
    return self.doit().evalf(prec, **options)
  File "sympy/core/function.py", line 1519, in evalf
    return self.doit().evalf(prec, **options)
  File "sympy/core/function.py", line 1519, in evalf
    return self.doit().evalf(prec, **options)
  File "sympy/core/function.py", line 1516, in doit
    return self.expr.doit().subs(list(zip(self.variables, self.point)))
  File "sympy/core/function.py", line 1216, in doit
    return self.func(expr, *self.variables, **hints)
  File "sympy/core/function.py", line 1091, in __new__
    obj = expr._eval_derivative(v)
  File "sympy/core/function.py", line 503, in _eval_derivative
    l.append(df * da)
  File "sympy/core/decorators.py", line 77, in __sympifyit_wrapper
    return func(a, b)
  File "sympy/core/decorators.py", line 118, in binary_op_wrapper
    return func(self, other)
  File "sympy/core/expr.py", line 141, in __mul__
    return Mul(self, other)
  File "sympy/core/cache.py", line 91, in wrapper
    retval = cfunc(*args, **kwargs)
  File "sympy/core/compatibility.py", line 854, in wrapper
    key = make_key(args, kwds, typed) if kwds or typed else args
  File "sympy/core/compatibility.py", line 786, in _make_key
    return _HashedSeq(key)
  File "sympy/core/compatibility.py", line 764, in __init__
    self.hashvalue = hash(tup)
  File "sympy/core/basic.py", line 107, in __hash__
    h = hash((type(self).__name__,) + self._hashable_content())
RuntimeError: maximum recursion depth exceeded
```

