# 16511: conjugate of sqrt of CRootOf raises PolynomialError

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#16511](https://github.com/sympy/sympy/issues/16511) |
| **State** | open |
| **Labels** | `functions`, `polys` |
| **Opened** | 2019-03-31 |
| **Updated** | 2025-03-03 |

## Body

This example
```python
from sympy import *
x = Symbol('x')
sroot = sqrt(CRootOf(x**4 + x - 1, 2))
pprint(sroot.conjugate())
```
gives this
```
Traceback (most recent call last):
  File "croot_conjugate.py", line 4, in <module>
    pprint(sroot.conjugate())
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
  File "/Users/enojb/current/sympy/sympy/sympy/core/power.py", line 813, in _eval_conjugate
    expanded = expand_complex(self)
  File "/Users/enojb/current/sympy/sympy/sympy/core/function.py", line 2776, in expand_complex
    log=False, mul=False, power_exp=False, power_base=False, multinomial=False)
  File "/Users/enojb/current/sympy/sympy/sympy/core/cache.py", line 94, in wrapper
    retval = cfunc(*args, **kwargs)
  File "/Users/enojb/current/sympy/sympy/sympy/core/expr.py", line 3191, in expand
    expr, hit = Expr._expand_hint(expr, hint, deep=deep, **hints)
  File "/Users/enojb/current/sympy/sympy/sympy/core/expr.py", line 3124, in _expand_hint
    arg, arghit = Expr._expand_hint(arg, hint, **hints)
  File "/Users/enojb/current/sympy/sympy/sympy/core/expr.py", line 3129, in _expand_hint
    expr = expr.func(*sargs)
  File "/Users/enojb/current/sympy/sympy/sympy/polys/rootoftools.py", line 316, in __new__
    raise PolynomialError("only univariate polynomials are allowed")
sympy.polys.polyerrors.PolynomialError: only univariate polynomials are allowed
```

The error is raised from `ComplexRootOf.__new__(f, x)` with `f` as:
```python
I*(4*re(x)**3*im(x) - 4*re(x)*im(x)**3 + im(x)) + re(x)**4 - 6*re(x)**2*im(x)**2 + re(x) + im(x)**4 - 1
```

That expression comes from
```
Expr._expand_hint(CRootOf(x**4 + x - 1, 2), '_eval_expand_complex')
```
