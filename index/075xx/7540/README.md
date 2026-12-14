# 7540: Infinite loop while simplifying an expression

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#7540](https://github.com/sympy/sympy/issues/7540) |
| **State** | open |
| **Labels** | `polys`, `simplify` |
| **Opened** | 2014-05-30 |
| **Updated** | 2021-11-18 |

## Body

While trying to simplify an expression SymPy seems to enter an infinite loop. The number of steps after it hangs vary from run to run but it rarely exceed 3000 mark. I'm running MacOS 10.9.2, Python 2.7.5 or PyPy 2.3, and SymPy 0.7.5 or the master. Please see the example:

```
from sympy import *
from itertools import combinations

a, b, c, d, e, f, g, h, i, j, k, l, m, n, o, p = \
    symbols('a, b, c, d, e, f, g, h, i, j, k, l, m, n, o, p')
z = 6*a**3*m*n*o + a**2*b*g*m**2 + 2*a**2*c*f*m**2 - 6*a**2*e*i*n*o - \
    6*a**2*e*j*m*o - 6*a**2*e*k*m*n - 3*a**2*f*g*i*m - a*b**2*f*m**2 - \
    3*a*b*c*e*m**2 + a*b*e*g*i*m + 2*a*b*f**2*i*m - a*c*e*f*i*m + \
    6*a*e**2*i*j*o + 6*a*e**2*i*k*n + 6*a*e**2*j*k*m + 3*a*e*f*g*i**2 - \
    a*f**3*i**2 + b**3*e*m**2 - 2*b**2*e*f*i*m + 3*b*c*e**2*i*m - \
    2*b*e**2*g*i**2 + b*e*f**2*i**2 - c*e**2*f*i**2 - 6*e**3*i*j*k

terms = [t[0] for t in z.as_terms()[0]]
it = combinations(terms, 6)

for i, s in enumerate(it):
    if i % 10 == 0:
        print ' ' * 20 + '%d' % i
    a = sum(s)
    b = factor(a)
    if b.count_ops() * 2 < a.count_ops():
        print b
```

and one of the tracebacks:

```
^CTraceback (most recent call last):
  File "app_main.py", line 75, in run_toplevel
  File "loop.py", line 21, in <module>
    b = factor(a)
  File "sympy/polys/polytools.py", line 5941, in factor
    return _generic_factor(f, gens, args, method='factor')
  File "sympy/polys/polytools.py", line 5636, in _generic_factor
    return _symbolic_factor(sympify(expr), opt, method)
  File "sympy/polys/polytools.py", line 5581, in _symbolic_factor
    coeff, factors = _symbolic_factor_list(together(expr), opt, method)
  File "sympy/polys/polytools.py", line 5545, in _symbolic_factor_list
    _coeff, _factors = func()
  File "sympy/polys/polytools.py", line 3059, in factor_list
    coeff, factors = f.rep.factor_list()
  File "sympy/polys/polyclasses.py", line 759, in factor_list
    coeff, factors = dmp_factor_list(f.rep, f.lev, f.dom)
  File "sympy/polys/factortools.py", line 1279, in dmp_factor_list
    coeff, factors = dmp_zz_factor(f, v, K)
  File "sympy/polys/factortools.py", line 1091, in dmp_zz_factor
    H = dmp_zz_wang(g, u, K)
  File "sympy/polys/factortools.py", line 1014, in dmp_zz_wang
    factors = dmp_zz_wang_hensel_lifting(f, H, LC, A, p, u, K)
  File "sympy/polys/factortools.py", line 884, in dmp_zz_wang_hensel_lifting
    h = dmp_sub(s, dmp_expand(H, w, K), w, K)
  File "sympy/polys/densearith.py", line 1832, in dmp_expand
    f = dmp_mul(f, g, u, K)
  File "sympy/polys/densearith.py", line 832, in dmp_mul
    coeff = dmp_add(coeff, dmp_mul(f[j], g[i - j], v, K), v, K)
  File "sympy/polys/densearith.py", line 832, in dmp_mul
    coeff = dmp_add(coeff, dmp_mul(f[j], g[i - j], v, K), v, K)
  File "sympy/polys/densearith.py", line 832, in dmp_mul
    coeff = dmp_add(coeff, dmp_mul(f[j], g[i - j], v, K), v, K)
  File "sympy/polys/densearith.py", line 832, in dmp_mul
    coeff = dmp_add(coeff, dmp_mul(f[j], g[i - j], v, K), v, K)
  File "sympy/polys/densearith.py", line 832, in dmp_mul
    coeff = dmp_add(coeff, dmp_mul(f[j], g[i - j], v, K), v, K)
  File "sympy/polys/densearith.py", line 832, in dmp_mul
    coeff = dmp_add(coeff, dmp_mul(f[j], g[i - j], v, K), v, K)
  File "sympy/polys/densearith.py", line 832, in dmp_mul
    coeff = dmp_add(coeff, dmp_mul(f[j], g[i - j], v, K), v, K)
  File "sympy/polys/densearith.py", line 831, in dmp_mul
    for j in xrange(max(0, i - dg), min(df, i) + 1):
KeyboardInterrupt
```

