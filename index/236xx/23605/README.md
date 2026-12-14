# 23605: Inefficiency in the Integrator with a Rational Expression

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#23605](https://github.com/sympy/sympy/issues/23605) |
| **State** | open |
| **Labels** | `Performance`, `integrals`, `integrals.risch`, `polys` |
| **Opened** | 2022-06-09 |
| **Updated** | 2023-05-30 |

## Body

Hello everyone, I'm facing long run times when integrating a rational expression. The code to reproduce the issue is the following:

``` python
from sympy import symbols, Function, integrate, diff

p,T,nu = symbols("p T nu", positive=True)
R,b    = symbols("R b"   , positive=True)
a      = Function("a"    , positive=True)(T)

srk_p = R*T/(nu-b) - a/(nu**2 + b*nu)
integrand = p - T*diff(srk_p, T)

integrate(integrand, nu)
``` 

The traceback after 5min is the following:

> Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
  File "sympy\integrals\integrals.py", line 1566, in integrate
    return integral.doit(**doit_flags)
  File "sympy\integrals\integrals.py", line 613, in doit
    antideriv = self._eval_integral(
  File "sympy\integrals\integrals.py", line 956, in _eval_integral
    result, i = risch_integrate(f, x, separate_integral=True,
  File "sympy\integrals\risch.py", line 1835, in risch_integrate
    ans = integrate(fa.as_expr()/fd.as_expr(), DE.x, risch=False)
  File "sympy\integrals\integrals.py", line 1566, in integrate
    return integral.doit(**doit_flags)
  File "sympy\integrals\integrals.py", line 613, in doit
    antideriv = self._eval_integral(
  File "sympy\integrals\integrals.py", line 1041, in _eval_integral
    parts.append(coeff * ratint(g, x))
  File "sympy\integrals\rationaltools.py", line 112, in ratint
    R = log_to_real(h, q, x, t)
  File "sympy\integrals\rationaltools.py", line 375, in log_to_real
    if len(R_u) != R.count_roots():
  File "sympy\polys\polytools.py", line 3547, in count_roots
    count = f.rep.count_real_roots(inf=inf, sup=sup)
  File "sympy\polys\polyclasses.py", line 863, in count_real_roots
    return dup_count_real_roots(f.rep, f.dom, inf=inf, sup=sup)
  File "sympy\polys\rootisolation.py", line 788, in dup_count_real_roots
    sturm = dup_sturm(f, K)
  File "sympy\polys\rootisolation.py", line 65, in dup_sturm
    s = dup_rem(sturm[-2], sturm[-1], K)
  File "sympy\polys\densearith.py", line 1557, in dup_rem
    return dup_div(f, g, K)[1]
  File "sympy\polys\densearith.py", line 1534, in dup_div
    return dup_ff_div(f, g, K)
  File "sympy\polys\densearith.py", line 1444, in dup_ff_div
    r = dup_sub(r, h, K)
  File "sympy\polys\densearith.py", line 613, in dup_sub
    return dup_strip([ a - b for a, b in zip(f, g) ])
  File "sympy\polys\densearith.py", line 613, in <listcomp>
    return dup_strip([ a - b for a, b in zip(f, g) ])
  File "sympy\polys\domains\expressiondomain.py", line 89, in __sub__
    return f.simplify(f.ex - g.ex)
  File "sympy\polys\domains\expressiondomain.py", line 50, in simplify
    return f.__class__(ex.cancel().expand(**eflags))
  File "sympy\core\expr.py", line 3733, in cancel
    return cancel(self, *gens, **args)
  File "sympy\polys\polytools.py", line 6801, in cancel
    c, (P, Q) = 1, F.cancel(G)
  File "sympy\polys\rings.py", line 2223, in cancel
    _, p, q = f.cofactors(g)
  File "sympy\polys\rings.py", line 2139, in cofactors
    h, cff, cfg = f._gcd(g)
  File "sympy\polys\rings.py", line 2172, in _gcd
    return f._gcd_ZZ(g)
  File "sympy\polys\rings.py", line 2177, in _gcd_ZZ
    return heugcd(f, g)
  File "sympy\polys\heuristicgcd.py", line 80, in heugcd
    h, cff, cfg = heugcd(ff, gg)
  File "sympy\polys\heuristicgcd.py", line 80, in heugcd
    h, cff, cfg = heugcd(ff, gg)
  File "sympy\polys\heuristicgcd.py", line 80, in heugcd
    h, cff, cfg = heugcd(ff, gg)
  File "sympy\polys\heuristicgcd.py", line 61, in heugcd
    gcd, f, g = f.extract_ground(g)
  File "sympy\polys\rings.py", line 2040, in extract_ground
    gcd = f.ring.domain.gcd(fc, gc)
  File "sympy\polys\domains\integerring.py", line 212, in gcd
    return gcd(a, b)
KeyboardInterrupt

Thanks a lot!

This is posted here as suggested [in the Google Groups](https://groups.google.com/g/sympy/c/f0rvYZiRzMo).
