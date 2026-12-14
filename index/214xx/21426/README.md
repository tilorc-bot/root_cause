# 21426: meijerint error: _CoeffExpValueError: expr not of form `a*x**b`

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#21426](https://github.com/sympy/sympy/issues/21426) |
| **State** | open |
| **Labels** | `integrals.meijerg` |
| **Opened** | 2021-05-03 |
| **Updated** | 2026-09-05 |

## Body

From SO:
https://stackoverflow.com/questions/67373196/weird-results-from-sympy-integrate-and-heaviside
```python
In [2]: expr = (x - 0.5)*Heaviside(x - 0.5)

In [3]: expr
Out[3]: (x - 0.5)⋅θ(x - 0.5)

In [4]: integrate(expr, (x, x))
---------------------------------------------------------------------------
_CoeffExpValueError                       Traceback (most recent call last)
<ipython-input-4-90dd0a8257c2> in <module>
----> 1 integrate(expr, (x, x))

~/current/sympy/sympy/sympy/integrals/integrals.py in integrate(meijerg, conds, risch, heurisch, manual, *args, **kwargs)
   1569 
   1570     if isinstance(integral, Integral):
-> 1571         return integral.doit(**doit_flags)
   1572     else:
   1573         new_args = [a.doit(**doit_flags) if isinstance(a, Integral) else a

~/current/sympy/sympy/sympy/integrals/integrals.py in doit(self, **hints)
    595                     antideriv = None
    596                 else:
--> 597                     antideriv = self._eval_integral(
    598                         function, xab[0], **eval_kwargs)
    599                     if antideriv is None and meijerg is True:

~/current/sympy/sympy/sympy/integrals/integrals.py in _eval_integral(self, f, x, meijerg, risch, manual, heurisch, conds)
   1079                 # rewrite using G functions
   1080                 try:
-> 1081                     h = meijerint_indefinite(g, x)
   1082                 except NotImplementedError:
   1083                     from sympy.integrals.meijerint import _debug

~/current/sympy/sympy/sympy/integrals/meijerint.py in meijerint_indefinite(f, x)
   1659     results = []
   1660     for a in sorted(_find_splitting_points(f, x) | {S.Zero}, key=default_sort_key):
-> 1661         res = _meijerint_indefinite_1(f.subs(x, x + a), x)
   1662         if not res:
   1663             continue

~/current/sympy/sympy/sympy/integrals/meijerint.py in _meijerint_indefinite_1(f, x)
   1684     _debug('Trying to compute the indefinite integral of', f, 'wrt', x)
   1685 
-> 1686     gs = _rewrite1(f, x)
   1687     if gs is None:
   1688         # Note: the code that calls us will do expand() and try again

~/current/sympy/sympy/sympy/integrals/meijerint.py in _rewrite1(f, x, recursive)
   1607     """
   1608     fac, po, g = _split_mul(f, x)
-> 1609     g = _rewrite_single(g, x, recursive)
   1610     if g:
   1611         return fac, po, g[0], g[1]

~/current/sympy/sympy/sympy/core/cache.py in wrapper(*args, **kwargs)
     70         def wrapper(*args, **kwargs):
     71             try:
---> 72                 retval = cfunc(*args, **kwargs)
     73             except TypeError:
     74                 retval = func(*args, **kwargs)

~/current/sympy/sympy/sympy/integrals/meijerint.py in _rewrite_single(f, x, recursive)
   1509                 res = []
   1510                 for fac, g in terms:
-> 1511                     r1 = _get_coeff_exp(unpolarify(fac.subs(subs).subs(z, x),
   1512                                                    exponents_only=True), x)
   1513                     try:

~/current/sympy/sympy/sympy/integrals/meijerint.py in _get_coeff_exp(expr, x)
    339         return c, S.One
    340     else:
--> 341         raise _CoeffExpValueError('expr not of form a*x**b: %s' % expr)
    342 
    343 

_CoeffExpValueError: expr not of form a*x**b: 0.500000000000000
```
If rationals are used then the result is:
```python
In [5]: expr = (x - S.Half)*Heaviside(x - S.Half)

In [6]: integrate(expr, (x, x))
Out[6]: 
⎧            0               for 2⋅│x│ < 1
⎪                                         
⎪╭─╮0, 2 ⎛3, 1       │    ⎞               
⎨│╶┐     ⎜           │ 2⋅x⎟               
⎪╰─╯2, 2 ⎝      1, 0 │    ⎠               
⎪──────────────────────────    otherwise  
⎩            4 
```
The first part of the Piecewise is correct although the condition should be `x < 1/2` so the result is incorrect for `x < -1/2`.

With float or rational a simpler correct result can be found using Piecewise:
```python
In [28]: expr = (x - 0.5)*Heaviside(x - 0.5)

In [29]: expr.rewrite(Piecewise).integrate(x)
Out[29]: 
⎧          0             for x < 0.5
⎪                                   
⎨     2                             
⎪0.5⋅x  - 0.5⋅x + 0.125   otherwise 
⎩     
```
Although the result comes out different if the limits are given as `(x, x)` which shouldn't really make a difference:
```python
In [36]: expr.rewrite(Piecewise).integrate((x, x))
Out[36]: 
⎧           0              for x - 0.5 < 0
⎪                                         
⎪     2                                   
⎨0.5⋅x ⋅θ(0) - 0.5⋅x⋅θ(0)  for x - 0.5 = 0
⎪                                         
⎪          2                              
⎩     0.5⋅x  - 0.5⋅x       for x - 0.5 > 0
```
