# 9017: Sympy throws valueerror on symbolic integration.

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#9017](https://github.com/sympy/sympy/issues/9017) |
| **State** | open |
| **Labels** | `integrals` |
| **Opened** | 2015-02-17 |
| **Updated** | 2015-02-17 |

## Body

Hello, I'm new in sympy and tried to integrate irrational function and got valueerror.

``` python
from __future__ import division 
from sympy import * 
x, y, z, t = symbols('x y z t') 
k, m, n = symbols('k m n', integer=True) 
f, g, h = symbols('f g h', cls=Function)
integrate((x**2 + 2)**(-2/3), x)
---------------------------------------------------------------------------
ValueError                                Traceback (most recent call last)
<ipython-input-1-4e4b1eca37aa> in <module>()
      4 k, m, n = symbols('k m n', integer=True)
      5 f, g, h = symbols('f g h', cls=Function)
----> 6 integrate((x**2 + 2)**(-2/3), x)

/usr/lib/python3.4/site-packages/sympy/utilities/decorator.py in threaded_func(expr, *args, **kwargs)
     33                                       func(expr.rhs, *args, **kwargs))
     34             else:
---> 35                 return func(expr, *args, **kwargs)
     36 
     37     return threaded_func

/usr/lib/python3.4/site-packages/sympy/integrals/integrals.py in integrate(*args, **kwargs)
   1230     if isinstance(integral, Integral):
   1231         return integral.doit(deep=False, meijerg=meijerg, conds=conds,
-> 1232                              risch=risch, manual=manual)
   1233     else:
   1234         return integral

/usr/lib/python3.4/site-packages/sympy/integrals/integrals.py in doit(self, **hints)
    485                     function, xab[0],
    486                     meijerg=meijerg1, risch=risch, manual=manual,
--> 487                     conds=conds)
    488                 if antideriv is None and meijerg1 is True:
    489                     ret = try_meijerg(function, xab)

/usr/lib/python3.4/site-packages/sympy/integrals/integrals.py in _eval_integral(self, f, x, meijerg, risch, manual, conds)
    860                 try:
    861                     if conds == 'piecewise':
--> 862                         h = heurisch_wrapper(g, x, hints=[])
    863                     else:
    864                         h = heurisch(g, x, hints=[])

/usr/lib/python3.4/site-packages/sympy/integrals/heurisch.py in heurisch_wrapper(f, x, rewrite, hints, mappings, retries, degree_offset, unnecessary_permutations)
    126 
    127     res = heurisch(f, x, rewrite, hints, mappings, retries, degree_offset,
--> 128                    unnecessary_permutations)
    129     if not isinstance(res, Basic):
    130         return res

/usr/lib/python3.4/site-packages/sympy/integrals/heurisch.py in heurisch(f, x, rewrite, hints, mappings, retries, degree_offset, unnecessary_permutations)
    564 
    565     if not (F.free_symbols - set(V)):
--> 566         solution = _integrate('Q')
    567 
    568         if solution is None:

/usr/lib/python3.4/site-packages/sympy/integrals/heurisch.py in _integrate(field)
    553         ring = PolyRing(V, coeff_ring)
    554 
--> 555         numer = ring.from_expr(raw_numer)
    556 
    557         solution = solve_lin_sys(numer.coeffs(), coeff_ring)

/usr/lib/python3.4/site-packages/sympy/polys/rings.py in from_expr(self, expr)
    365             poly = self._rebuild_expr(expr, mapping)
    366         except CoercionFailed:
--> 367             raise ValueError("expected an expression convertible to a polynomial in %s, got %s" % (self, expr))
    368         else:
    369             return self.ring_new(poly)

ValueError: expected an expression convertible to a polynomial in Polynomial ring in _x0, _x1, _x2 over RR[_A0,_A1,_A2,_A3,_A4,_A5,_A6,_A7,_A8,_A9] with lex order, got 1.33333333333333*_x1**2.5*_x2*(_A4*_x2 + 2*_A6*_x1 + _A8*_x0 + _A9) - _A2*_x0 - 2*_A3*_x2 - _A4*_x1 - _A5 + 3.33333333333333*_x1**4*_x2*(2*_A0*_x0 + _A2*_x2 + _A7 + _A8*_x1) + _x1
```

By the way this example works in Sympy Live Shell. On my machine tried python 2.7.9-1, 3.4.2-2. Any help appreciated.

