# 16776: x*f(x).diff(x).diff(x).diff(x) AttributeError: 'Mul' object has no attribute 'p'

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#16776](https://github.com/sympy/sympy/issues/16776) |
| **State** | open |
| **Labels** | `calculus` |
| **Opened** | 2019-05-05 |
| **Updated** | 2023-08-30 |

## Body

```
Python console for SymPy 1.4 (Python 2.7.12)

These commands were executed:
>>> from __future__ import division
>>> from sympy import *
>>> x, y, z, t = symbols('x y z t')
>>> k, m, n = symbols('k m n', integer=True)
>>> f, g, h = symbols('f g h', cls=Function)
>>> with evaluate(False): x*f(x).diff(x).diff(x).diff(x)
Traceback (most recent call last):
  File "<string>", line 1, in <module>
  File "/base/data/home/apps/s~sympy-live-hrd/57.417397408462217066/sympy/sympy/core/expr.py", line 3095, in diff
    return Derivative(self, *symbols, **assumptions)
  File "/base/data/home/apps/s~sympy-live-hrd/57.417397408462217066/sympy/sympy/core/function.py", line 1392, in __new__
    obj = expr._eval_derivative_n_times(v, count)
  File "/base/data/home/apps/s~sympy-live-hrd/57.417397408462217066/sympy/sympy/core/basic.py", line 1682, in _eval_derivative_n_times
    obj2 = obj._accept_eval_derivative(s)
  File "/base/data/home/apps/s~sympy-live-hrd/57.417397408462217066/sympy/sympy/core/basic.py", line 1658, in _accept_eval_derivative
    return s._visit_eval_derivative_scalar(self)
  File "/base/data/home/apps/s~sympy-live-hrd/57.417397408462217066/sympy/sympy/core/basic.py", line 1663, in _visit_eval_derivative_scalar
    return base._eval_derivative(self)
  File "/base/data/home/apps/s~sympy-live-hrd/57.417397408462217066/sympy/sympy/core/cache.py", line 94, in wrapper
    retval = cfunc(*args, **kwargs)
  File "/base/data/home/apps/s~sympy-live-hrd/57.417397408462217066/sympy/sympy/core/compatibility.py", line 888, in wrapper
    result = user_function(*args, **kwds)
  File "/base/data/home/apps/s~sympy-live-hrd/57.417397408462217066/sympy/sympy/core/add.py", line 394, in _eval_derivative
    return self.func(*[a.diff(s) for a in self.args])
  File "/base/data/home/apps/s~sympy-live-hrd/57.417397408462217066/sympy/sympy/core/expr.py", line 3095, in diff
    return Derivative(self, *symbols, **assumptions)
  File "/base/data/home/apps/s~sympy-live-hrd/57.417397408462217066/sympy/sympy/core/function.py", line 1392, in __new__
    obj = expr._eval_derivative_n_times(v, count)
  File "/base/data/home/apps/s~sympy-live-hrd/57.417397408462217066/sympy/sympy/core/cache.py", line 94, in wrapper
    retval = cfunc(*args, **kwargs)
  File "/base/data/home/apps/s~sympy-live-hrd/57.417397408462217066/sympy/sympy/core/compatibility.py", line 888, in wrapper
    result = user_function(*args, **kwds)
  File "/base/data/home/apps/s~sympy-live-hrd/57.417397408462217066/sympy/sympy/core/mul.py", line 918, in _eval_derivative_n_times
    p = prod([arg.diff((s, k)) for k, arg in zip(kvals, args)])
  File "/base/data/home/apps/s~sympy-live-hrd/57.417397408462217066/sympy/sympy/core/expr.py", line 3095, in diff
    return Derivative(self, *symbols, **assumptions)
  File "/base/data/home/apps/s~sympy-live-hrd/57.417397408462217066/sympy/sympy/core/function.py", line 1345, in __new__
    return Derivative(expr, *variable_count, **kwargs)
  File "/base/data/home/apps/s~sympy-live-hrd/57.417397408462217066/sympy/sympy/core/function.py", line 1430, in __new__
    expr = factor_terms(signsimp(expr))
  File "/base/data/home/apps/s~sympy-live-hrd/57.417397408462217066/sympy/sympy/core/exprtools.py", line 1202, in factor_terms
    return do(expr)
  File "/base/data/home/apps/s~sympy-live-hrd/57.417397408462217066/sympy/sympy/core/exprtools.py", line 1198, in do
    *[do(a) for a in p.args])
  File "/base/data/home/apps/s~sympy-live-hrd/57.417397408462217066/sympy/sympy/core/exprtools.py", line 1167, in do
    newargs = tuple([do(i) for i in args])
  File "/base/data/home/apps/s~sympy-live-hrd/57.417397408462217066/sympy/sympy/core/exprtools.py", line 1177, in do
    list_args = [do(a) for a in Add.make_args(p)]
  File "/base/data/home/apps/s~sympy-live-hrd/57.417397408462217066/sympy/sympy/core/exprtools.py", line 1175, in do
    cont, p = expr.as_content_primitive(radical=radical, clear=clear)
  File "/base/data/home/apps/s~sympy-live-hrd/57.417397408462217066/sympy/sympy/core/mul.py", line 1678, in as_content_primitive
    c, p = a.as_content_primitive(radical=radical, clear=clear)
  File "/base/data/home/apps/s~sympy-live-hrd/57.417397408462217066/sympy/sympy/core/mul.py", line 1678, in as_content_primitive
    c, p = a.as_content_primitive(radical=radical, clear=clear)
  File "/base/data/home/apps/s~sympy-live-hrd/57.417397408462217066/sympy/sympy/core/mul.py", line 1678, in as_content_primitive
    c, p = a.as_content_primitive(radical=radical, clear=clear)
  File "/base/data/home/apps/s~sympy-live-hrd/57.417397408462217066/sympy/sympy/core/power.py", line 1625, in as_content_primitive
    iceh, r = divmod(ceh.p, ceh.q)
AttributeError: 'Mul' object has no attribute 'p'

```
