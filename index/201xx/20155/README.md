# 20155: SympifyError from risch integrate

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#20155](https://github.com/sympy/sympy/issues/20155) |
| **State** | open |
| **Labels** | `integrals`, `integrals.risch` |
| **Opened** | 2020-09-27 |
| **Updated** | 2026-12-08 |

## Body

This integral leads to an exception:
```python
>>> from sympy import *
>>> x = Symbol('x')
>>> I = Integral(x**2*exp(x*(-x/2 + I)) + x**2*exp(-x*(x/2 + I)) - I*exp(x*(-x/2 + I))*sin(x) + I*exp(-x*(x/2 + I))*sin(x), x)/2
>>> I.doit()
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
  File "/Users/enojb/current/sympy/sympy/sympy/core/operations.py", line 408, in doit
    terms = [term.doit(**hints) for term in self.args]
  File "/Users/enojb/current/sympy/sympy/sympy/core/operations.py", line 408, in <listcomp>
    terms = [term.doit(**hints) for term in self.args]
  File "/Users/enojb/current/sympy/sympy/sympy/integrals/integrals.py", line 593, in doit
    antideriv = self._eval_integral(
  File "/Users/enojb/current/sympy/sympy/sympy/integrals/integrals.py", line 929, in _eval_integral
    result, i = risch_integrate(f, x, separate_integral=True,
  File "/Users/enojb/current/sympy/sympy/sympy/integrals/risch.py", line 1751, in risch_integrate
    ans, i, b = integrate_hyperexponential(fa, fd, DE, conds=conds)
  File "/Users/enojb/current/sympy/sympy/sympy/integrals/risch.py", line 1518, in integrate_hyperexponential
    i = p - (qd*derivation(qa, DE) - qa*derivation(qd, DE)).as_expr()/\
  File "/Users/enojb/current/sympy/sympy/sympy/integrals/risch.py", line 893, in derivation
    r += (d.as_expr()*pv.diff(v).as_expr()).as_poly(t)
  File "/Users/enojb/current/sympy/sympy/sympy/polys/polytools.py", line 64, in wrapper
    g = _sympify(g)
  File "/Users/enojb/current/sympy/sympy/sympy/core/sympify.py", line 498, in _sympify
    return sympify(a, strict=True)
  File "/Users/enojb/current/sympy/sympy/sympy/core/sympify.py", line 357, in sympify
    raise SympifyError(a)
sympy.core.sympify.SympifyError: SympifyError: None
```
The `None` comes from `as_poly` because the expression in question is not a valid polynomial:
```
> /Users/enojb/current/sympy/sympy/sympy/integrals/risch.py(893)derivation()
    891             r += d.as_expr()*pv.diff(v)
    892         else:
--> 893             r += (d.as_expr()*pv.diff(v).as_expr()).as_poly(t)
    894 
    895     if basic:

ipdb> p (d.as_expr()*pv.diff(v).as_expr())                                                                                                     
(-_t1**2*_t0 - _t0)/_t1
ipdb> p t                                                                                                                                      
_t1
ipdb> p (d.as_expr()*pv.diff(v).as_expr()).as_poly(t)                                                                                          
None
```
I guess there is a bug leading up to this that results in a non-polynomial expression at this point.
