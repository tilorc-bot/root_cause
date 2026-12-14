# 12305: integrate(1/(x**5 + x + 1)) fails randomly

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#12305](https://github.com/sympy/sympy/issues/12305) |
| **State** | open |
| **Labels** | `integrals` |
| **Opened** | 2017-03-13 |
| **Updated** | 2018-04-06 |

## Body

This only happens half the time. Sometimes it works, and sometimes it gives this error:

```
In [1]: integrate(1/(x**5 + x + 1))
---------------------------------------------------------------------------
PolynomialDivisionFailed                  Traceback (most recent call last)
<ipython-input-1-08e39c69c141> in <module>()
----> 1 integrate(1/(x**5 + x + 1))

/Users/aaronmeurer/Documents/Python/sympy/sympy/sympy/integrals/integrals.py in integrate(*args, **kwargs)
   1293     if isinstance(integral, Integral):
   1294         return integral.doit(deep=False, meijerg=meijerg, conds=conds,
-> 1295                              risch=risch, manual=manual)
   1296     else:
   1297         return integral

/Users/aaronmeurer/Documents/Python/sympy/sympy/sympy/integrals/integrals.py in doit(self, **hints)
    484                     function, xab[0],
    485                     meijerg=meijerg1, risch=risch, manual=manual,
--> 486                     conds=conds)
    487                 if antideriv is None and meijerg1 is True:
    488                     ret = try_meijerg(function, xab)

/Users/aaronmeurer/Documents/Python/sympy/sympy/sympy/integrals/integrals.py in _eval_integral(self, f, x, meijerg, risch, manual, conds)
    778         if risch is not False:
    779             try:
--> 780                 result, i = risch_integrate(f, x, separate_integral=True, conds=conds)
    781             except NotImplementedError:
    782                 pass

/Users/aaronmeurer/Documents/Python/sympy/sympy/sympy/integrals/risch.py in risch_integrate(f, x, extension, handle_first, separate_integral, rewrite_complex, conds)
   1687             # XXX: We can't call ratint() directly here because it doesn't
   1688             # handle polynomials correctly.
-> 1689             ans = integrate(fa.as_expr()/fd.as_expr(), DE.x, risch=False)
   1690             b = False
   1691             i = S(0)

/Users/aaronmeurer/Documents/Python/sympy/sympy/sympy/integrals/integrals.py in integrate(*args, **kwargs)
   1293     if isinstance(integral, Integral):
   1294         return integral.doit(deep=False, meijerg=meijerg, conds=conds,
-> 1295                              risch=risch, manual=manual)
   1296     else:
   1297         return integral

/Users/aaronmeurer/Documents/Python/sympy/sympy/sympy/integrals/integrals.py in doit(self, **hints)
    484                     function, xab[0],
    485                     meijerg=meijerg1, risch=risch, manual=manual,
--> 486                     conds=conds)
    487                 if antideriv is None and meijerg1 is True:
    488                     ret = try_meijerg(function, xab)

/Users/aaronmeurer/Documents/Python/sympy/sympy/sympy/integrals/integrals.py in _eval_integral(self, f, x, meijerg, risch, manual, conds)
    854             #        poly(x)
    855             if g.is_rational_function(x) and not meijerg:
--> 856                 parts.append(coeff * ratint(g, x))
    857                 continue
    858

/Users/aaronmeurer/Documents/Python/sympy/sympy/sympy/integrals/rationaltools.py in ratint(f, x, **flags)
     97             for h, q in L:
     98                 _, h = h.primitive()
---> 99                 R = log_to_real(h, q, x, t)
    100
    101                 if R is not None:

/Users/aaronmeurer/Documents/Python/sympy/sympy/sympy/integrals/rationaltools.py in log_to_real(h, q, x, t)
    356         R_v = roots(C, filter='R')
    357
--> 358         if len(R_v) != C.count_roots():
    359             return None
    360

/Users/aaronmeurer/Documents/Python/sympy/sympy/sympy/polys/polytools.py in count_roots(f, inf, sup)
   3350         if inf_real and sup_real:
   3351             if hasattr(f.rep, 'count_real_roots'):
-> 3352                 count = f.rep.count_real_roots(inf=inf, sup=sup)
   3353             else:  # pragma: no cover
   3354                 raise OperationNotSupported(f, 'count_real_roots')

/Users/aaronmeurer/Documents/Python/sympy/sympy/sympy/polys/polyclasses.py in count_real_roots(f, inf, sup)
    812     def count_real_roots(f, inf=None, sup=None):
    813         """Return the number of real roots of ``f`` in ``[inf, sup]``. """
--> 814         return dup_count_real_roots(f.rep, f.dom, inf=inf, sup=sup)
    815
    816     def count_complex_roots(f, inf=None, sup=None):

/Users/aaronmeurer/Documents/Python/sympy/sympy/sympy/polys/rootisolation.py in dup_count_real_roots(f, K, inf, sup)
    707         f = dup_convert(f, R, K)
    708
--> 709     sturm = dup_sturm(f, K)
    710
    711     if inf is None:

/Users/aaronmeurer/Documents/Python/sympy/sympy/sympy/polys/rootisolation.py in dup_sturm(f, K)
     67
     68     while sturm[-1]:
---> 69         s = dup_rem(sturm[-2], sturm[-1], K)
     70         sturm.append(dup_neg(s, K))
     71

/Users/aaronmeurer/Documents/Python/sympy/sympy/sympy/polys/densearith.py in dup_rem(f, g, K)
   1552
   1553     """
-> 1554     return dup_div(f, g, K)[1]
   1555
   1556

/Users/aaronmeurer/Documents/Python/sympy/sympy/sympy/polys/densearith.py in dup_div(f, g, K)
   1529     """
   1530     if K.has_Field:
-> 1531         return dup_ff_div(f, g, K)
   1532     else:
   1533         return dup_rr_div(f, g, K)

/Users/aaronmeurer/Documents/Python/sympy/sympy/sympy/polys/densearith.py in dup_ff_div(f, g, K)
   1452             break
   1453         elif not (dr < _dr):
-> 1454             raise PolynomialDivisionFailed(f, g, K)
   1455
   1456     return q, r

PolynomialDivisionFailed: couldn't reduce degree in a polynomial division algorithm when dividing [EX((-32900350*2**(1/3)*23**(1/6)*sqrt(3) - 4643125*1058**(1/3) - 4376925*2**(1/3)*23**(2/3) + 373775*92**(1/3)*(21*sqrt(69) + 391)**(2/3) + 61775*2**(2/3)*23**(5/6)*sqrt(3)*(21*sqrt(69) + 391)**(2/3) + 6979350*sqrt(69)*(21*sqrt(69) + 391)**(1/3) + 77906750*(21*sqrt(69) + 391)**(1/3))/(-1652722960*(21*sqrt(69) + 391)**(1/3) - 148060752*sqrt(69)*(21*sqrt(69) + 391)**(1/3) + 4071670680*2**(1/3)*23**(1/6)*sqrt(3) + 1976081800*1058**(1/3) + 8046780*2**(2/3)*23**(5/6)*sqrt(3)*(21*sqrt(69) + 391)**(2/3) + 89821900*92**(1/3)*(21*sqrt(69) + 391)**(2/3))), EX(0), EX((-3981765688071637500*(21*sqrt(69) + 391)**(1/3) - 471512376764887500*sqrt(69)*(21*sqrt(69) + 391)**(1/3) + 21402576497980000*2**(1/3)*23**(2/3) + 18574052199375625*2**(2/3)*23**(1/3)*(21*sqrt(69) + 391)**(2/3) + 2667559283038597500*2**(1/3)*23**(1/6)*sqrt(3) + 966702939122937500*1058**(1/3) + 49901069564384375*92**(1/3)*(21*sqrt(69) + 391)**(2/3) + 8155433320177500*2**(2/3)*23**(5/6)*sqrt(3)*(21*sqrt(69) + 391)**(2/3))/(-1042697842418201606784*(21*sqrt(69) + 391)**(1/3) - 123474100798816516224*sqrt(69)*(21*sqrt(69) + 391)**(1/3) + 3395537771967454196160*2**(1/3)*23**(1/6)*sqrt(3) + 1246703942021762790720*1058**(1/3) + 6710548956457419360*2**(2/3)*23**(5/6)*sqrt(3)*(21*sqrt(69) + 391)**(2/3) + 56668361000989217760*92**(1/3)*(21*sqrt(69) + 391)**(2/3)))] by [EX((-125263811012079906290585520000 - 15077942684831371050398044800*sqrt(69) + 8273893790139472998040850*1058**(1/3)*(21*sqrt(69) + 391)**(2/3) + 24506198610680596568359150*2**(1/3)*23**(2/3)*(21*sqrt(69) + 391)**(2/3) + 90636278489461406136960000*2**(1/3)*23**(1/6)*sqrt(3)*(21*sqrt(69) + 391)**(2/3) + 1006233977892268515518756225*92**(1/3)*(21*sqrt(69) + 391)**(1/3) + 2336005632246100449934203775*2**(2/3)*23**(1/3)*(21*sqrt(69) + 391)**(1/3) + 402344600445732915905760000*2**(2/3)*23**(5/6)*sqrt(3)*(21*sqrt(69) + 391)**(1/3))/(-1500344668358627876462848716*2**(2/3)*23**(1/3)*(21*sqrt(69) + 391)**(1/3) - 69039974309458866424138260*2**(1/3)*23**(2/3)*(21*sqrt(69) + 391)**(2/3) - 129774822398578771637042736*2**(1/3)*23**(1/6)*sqrt(3)*(21*sqrt(69) + 391)**(2/3) - 70110001185686246022988176*2**(2/3)*23**(5/6)*sqrt(3)*(21*sqrt(69) + 391)**(1/3) + 22162779453035808886162500*1058**(1/3)*(21*sqrt(69) + 391)**(2/3) + 917803630728586442687450940*92**(1/3)*(21*sqrt(69) + 391)**(1/3) + 48864309564956756668799119776*sqrt(69) + 405952573671622696390342322400)), EX(0)]. This can happen when it's not possible to detect zero in the coefficient domain. The domain of computation is EX. You may want to use a different simplification algorithm. Note that in general it's not possible to guarantee to detect zero in this domain.
```
