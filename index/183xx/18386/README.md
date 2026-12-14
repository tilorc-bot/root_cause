# 18386: PolynomialDivisionFailed in integrate

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#18386](https://github.com/sympy/sympy/issues/18386) |
| **State** | open |
| **Labels** | `floats`, `integrals`, `integrals.risch` |
| **Opened** | 2020-01-19 |
| **Updated** | 2022-07-04 |

## Body

```python
x = sympy.Symbol("x")
a = sympy.Symbol("a")
f = x**2 + a/(x + 1.1)
g = abs(x)
sympy.integrate((g - f)**2, (x, -1, 0))
```

```
  File "/usr/lib/python3.8/site-packages/sympy/integrals/integrals.py", line 1522, in integrate
    return integral.doit(**doit_flags)
  File "/usr/lib/python3.8/site-packages/sympy/integrals/integrals.py", line 464, in doit
    did = self.xreplace(reps).doit(**hints)
  File "/usr/lib/python3.8/site-packages/sympy/integrals/integrals.py", line 575, in doit
    antideriv = self._eval_integral(
  File "/usr/lib/python3.8/site-packages/sympy/integrals/integrals.py", line 906, in _eval_integral
    result, i = risch_integrate(f, x, separate_integral=True,
  File "/usr/lib/python3.8/site-packages/sympy/integrals/risch.py", line 1752, in risch_integrate
    fa, fd = fa.cancel(fd, include=True)
  File "/usr/lib/python3.8/site-packages/sympy/polys/polytools.py", line 3689, in cancel
    result = F.cancel(G, include=include)
  File "/usr/lib/python3.8/site-packages/sympy/polys/polyclasses.py", line 695, in cancel
    F, G = dmp_cancel(F, G, lev, dom, include=True)
  File "/usr/lib/python3.8/site-packages/sympy/polys/euclidtools.py", line 1869, in dmp_cancel
    _, p, q = dmp_inner_gcd(f, g, u, K)
  File "/usr/lib/python3.8/site-packages/sympy/polys/euclidtools.py", line 1583, in dmp_inner_gcd
    return dup_inner_gcd(f, g, K)
  File "/usr/lib/python3.8/site-packages/sympy/polys/euclidtools.py", line 1523, in dup_inner_gcd
    return dup_rr_prs_gcd(f, g, K)
  File "/usr/lib/python3.8/site-packages/sympy/polys/euclidtools.py", line 994, in dup_rr_prs_gcd
    h = dup_subresultants(F, G, K)[-1]
  File "/usr/lib/python3.8/site-packages/sympy/polys/euclidtools.py", line 405, in dup_subresultants
    return dup_inner_subresultants(f, g, K)[0]
  File "/usr/lib/python3.8/site-packages/sympy/polys/euclidtools.py", line 375, in dup_inner_subresultants
    h = dup_prem(f, g, K)
  File "/usr/lib/python3.8/site-packages/sympy/polys/densearith.py", line 1095, in dup_prem
    raise PolynomialDivisionFailed(f, g, K)
sympy.polys.polyerrors.PolynomialDivisionFailed: couldn't reduce degree in a polynomial division algorithm when dividing [-0.22*a - 2.39364084109184e-15, -a**2 - 0.242*a - 2.20312657006616e-15] by [a**4 - 1.11022302462516e-16*a**3 - 8.67361737988404e-16*a**2 - 1.97215226305253e-31*a + 1.84795400213452e-31]. This can happen when it's not possible to detect zero in the coefficient domain. The domain of computation is RR[a]. Zero detection is guaranteed in this coefficient domain. This may indicate a bug in SymPy or the domain is user defined and doesn't implement zero detection properly.
```

Depends on the `1.1` constant. Some values error, some don't.

I am using `sympy 1.5.1` on arch linux.
