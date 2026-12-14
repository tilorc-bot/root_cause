# 15856: ZeroDivisionError during round of zero expression (cancel(0.e-9*I))

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#15856](https://github.com/sympy/sympy/issues/15856) |
| **State** | open |
| **Labels** | `floats`, `polys` |
| **Opened** | 2019-01-26 |
| **Updated** | 2020-02-15 |

## Body

The following expression leads to an exception when calling `.round()`:
```julia
In [10]: -1 + (-2*sqrt(2) + 1)*((-2*sqrt(2) + 1)**(-2*sqrt(2))*(-2*sqrt(2) + 1)**(2*sqrt(-2*sqrt(2) + 3)) - 2*sqrt(2)*(-2*sqrt(2) + 1)**(-2*sqr
    ...: t(2))*(-2*sqrt(2) + 1)**(2*sqrt(-2*sqrt(2) + 3)))                                                                                     
Out[10]: 
                 ⎛                                ___________                                        ___________⎞
                 ⎜           -2⋅√2            2⋅╲╱ -2⋅√2 + 3                    -2⋅√2            2⋅╲╱ -2⋅√2 + 3 ⎟
-1 + (-2⋅√2 + 1)⋅⎝(-2⋅√2 + 1)     ⋅(-2⋅√2 + 1)                - 2⋅√2⋅(-2⋅√2 + 1)     ⋅(-2⋅√2 + 1)               ⎠

In [11]: e = _                                                                                                                                 

In [12]: e.round(2)                                                                                                                            
---------------------------------------------------------------------------
ZeroDivisionError  
```

Tracing through the error comes from calling `cancel(expr)` where `expr` is `0.e-9*I`. I'm not sure how to directly create these subnormal floats to reproduce that way though.

Full traceback:
```julia
In [12]: e.round(2)                                                                                                                            
---------------------------------------------------------------------------
ZeroDivisionError                         Traceback (most recent call last)
<ipython-input-12-6b7a329d4689> in <module>
----> 1 e.round(2)

~/current/sympy/sympy/sympy/core/expr.py in round(self, p)
   3381             rv = -(Integer(-i10)//10)
   3382         else:
-> 3383             rv = Integer(i10)//10
   3384         q = 1
   3385         if p > 0:

~/current/sympy/sympy/sympy/core/numbers.py in __new__(cls, i)
   2009         # be made into an int or whether an error should be raised.
   2010         try:
-> 2011             ival = int(i)
   2012         except TypeError:
   2013             raise TypeError(

~/current/sympy/sympy/sympy/core/expr.py in __int__(self)
    256             return 0
    257         # off-by-one check
--> 258         if i == r and not (self - i).equals(0):
    259             isign = 1 if i > 0 else -1
    260             x = Dummy()

~/current/sympy/sympy/sympy/core/expr.py in equals(self, other, failing_expression)
    692         # because if the expression ever goes to 0 then the subsequent
    693         # simplification steps that are done will be very fast.
--> 694         diff = factor_terms(simplify(self - other), radical=True)
    695 
    696         if not diff:

~/current/sympy/sympy/sympy/simplify/simplify.py in simplify(expr, ratio, measure, rational, inverse)
    563     expr = bottom_up(expr, lambda w: w.normal())
    564     expr = Mul(*powsimp(expr).as_content_primitive())
--> 565     _e = cancel(expr)
    566     expr1 = shorter(_e, _mexpand(_e).cancel())  # issue 6829
    567     expr2 = shorter(together(expr, deep=True), together(expr1, deep=True))

~/current/sympy/sympy/sympy/polys/polytools.py in cancel(f, *gens, **args)
   6640             return f.xreplace(dict(reps))
   6641 
-> 6642     c, P, Q = F.cancel(G)
   6643 
   6644     if not isinstance(f, (tuple, Tuple)):

~/current/sympy/sympy/sympy/polys/polytools.py in cancel(f, g, include)
   3691 
   3692         if hasattr(F, 'cancel'):
-> 3693             result = F.cancel(G, include=include)
   3694         else:  # pragma: no cover
   3695             raise OperationNotSupported(f, 'cancel')

~/current/sympy/sympy/sympy/polys/polyclasses.py in cancel(f, g, include)
    696             F, G = dmp_cancel(F, G, lev, dom, include=True)
    697         else:
--> 698             cF, cG, F, G = dmp_cancel(F, G, lev, dom, include=False)
    699 
    700         F, G = per(F), per(G)

~/current/sympy/sympy/sympy/polys/euclidtools.py in dmp_cancel(f, g, u, K, include)
   1872         cp, cq = K.one, K.one
   1873 
-> 1874     _, p, q = dmp_inner_gcd(f, g, u, K)
   1875 
   1876     if K0 is not None:

~/current/sympy/sympy/sympy/polys/euclidtools.py in dmp_inner_gcd(f, g, u, K)
   1586     """
   1587     if not u:
-> 1588         return dup_inner_gcd(f, g, K)
   1589 
   1590     J, (f, g) = dmp_multi_deflate((f, g), u, K)

~/current/sympy/sympy/sympy/polys/euclidtools.py in dup_inner_gcd(f, g, K)
   1501             return [K.one], f, g
   1502 
-> 1503         f = dup_convert(f, K, exact)
   1504         g = dup_convert(g, K, exact)
   1505 

~/current/sympy/sympy/sympy/polys/densebasic.py in dup_convert(f, K0, K1)
    539         return f
    540     else:
--> 541         return dup_strip([ K1.convert(c, K0) for c in f ])
    542 
    543 

~/current/sympy/sympy/sympy/polys/densebasic.py in <listcomp>(.0)
    539         return f
    540     else:
--> 541         return dup_strip([ K1.convert(c, K0) for c in f ])
    542 
    543 

~/current/sympy/sympy/sympy/polys/domains/domain.py in convert(self, element, base)
    107         """Convert ``element`` to ``self.dtype``. """
    108         if base is not None:
--> 109             return self.convert_from(element, base)
    110 
    111         if self.of_type(element):

~/current/sympy/sympy/sympy/polys/domains/domain.py in convert_from(self, element, base)
     97 
     98         if _convert is not None:
---> 99             result = _convert(element, base)
    100 
    101             if result is not None:

~/current/sympy/sympy/sympy/polys/domains/gmpyrationalfield.py in from_RealField(K1, a, K0)
     63     def from_RealField(K1, a, K0):
     64         """Convert a mpmath `mpf` object to `dtype`. """
---> 65         return GMPYRational(*map(int, K0.to_rational(a)))
     66 
     67     def exquo(self, a, b):

~/current/sympy/sympy/sympy/polys/domains/realfield.py in to_rational(self, element, limit)
     99     def to_rational(self, element, limit=True):
    100         """Convert a real number to rational number. """
--> 101         return self._context.to_rational(element, limit)
    102 
    103     def get_ring(self):

~/current/sympy/sympy/sympy/polys/domains/mpelements.py in to_rational(ctx, s, limit)
    137             n, d = d, n - a*d
    138 
--> 139         k = (ctx.max_denom - q0)//q1
    140 
    141         number = mpq(p, q)

ZeroDivisionError: integer division or modulo by zero
```
