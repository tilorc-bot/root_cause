# 25323: Radsimp with 5 terms fails with IndexError

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#25323](https://github.com/sympy/sympy/issues/25323) |
| **State** | open |
| **Labels** | `simplify` |
| **Opened** | 2023-07-04 |
| **Updated** | 2023-07-04 |

## Body

```python
In [20]: e = 1/(I+sqrt(2)+sqrt(6)+sqrt(10)+sqrt(7))

In [21]: e
Out[21]: 
          1           
──────────────────────
√2 + √6 + √7 + √10 + ⅈ

In [22]: radsimp(e, max_terms=5)
---------------------------------------------------------------------------
IndexError                                Traceback (most recent call last)
Cell In[22], line 1
----> 1 radsimp(e, max_terms=5)

File ~/current/active/sympy/sympy/simplify/radsimp.py:999, in radsimp(expr, symbolic, max_terms)
    997 expr = expr.normal()
    998 old = fraction(expr)
--> 999 n, d = fraction(handle(expr))
   1000 if old != (n, d):
   1001     if not d.is_Atom:

File ~/current/active/sympy/sympy/simplify/radsimp.py:974, in radsimp.<locals>.handle(expr)
    969 if len(rterms) > 4:
    970     # in general, only 4 terms can be removed with repeated squaring
    971     # but other considerations can guide selection of radical terms
    972     # so that radicals are removed
    973     if all(x.is_Integer and (y**2).is_Rational for x, y in rterms):
--> 974         nd, d = rad_rationalize(S.One, Add._from_args(
    975             [sqrt(x)*y for x, y in rterms]))
    976         n *= nd
    977     else:
    978         # is there anything else that might be attempted?

File ~/current/active/sympy/sympy/simplify/radsimp.py:1040, in rad_rationalize(num, den)
   1038 num = _mexpand((a - b)*num)
   1039 den = _mexpand(a**2 - b**2)
-> 1040 return rad_rationalize(num, den)

File ~/current/active/sympy/sympy/simplify/radsimp.py:1040, in rad_rationalize(num, den)
   1038 num = _mexpand((a - b)*num)
   1039 den = _mexpand(a**2 - b**2)
-> 1040 return rad_rationalize(num, den)

File ~/current/active/sympy/sympy/simplify/radsimp.py:1036, in rad_rationalize(num, den)
   1034 if not den.is_Add:
   1035     return num, den
-> 1036 g, a, b = split_surds(den)
   1037 a = a*sqrt(g)
   1038 num = _mexpand((a - b)*num)

File ~/current/active/sympy/sympy/simplify/radsimp.py:1179, in split_surds(expr)
   1177 surds = [x[1]**2 for x in coeff_muls if x[1].is_Pow]
   1178 surds.sort(key=default_sort_key)
-> 1179 g, b1, b2 = _split_gcd(*surds)
   1180 g2 = g
   1181 if not b2 and len(b1) >= 2:

File ~/current/active/sympy/sympy/simplify/radsimp.py:1215, in _split_gcd(*a)
   1202 def _split_gcd(*a):
   1203     """
   1204     Split the list of integers ``a`` into a list of integers, ``a1`` having
   1205     ``g = gcd(a1)``, and a list ``a2`` whose elements are not divisible by
   (...)
   1213     (5, [55, 35, 10], [22, 14, 77])
   1214     """
-> 1215     g = a[0]
   1216     b1 = [g]
   1217     b2 = []

IndexError: tuple index out of range
> /home/oscar/current/active/sympy/sympy/simplify/radsimp.py(1215)_split_gcd()
   1213     (5, [55, 35, 10], [22, 14, 77])
   1214     """
-> 1215     g = a[0]
   1216     b1 = [g]
   1217     b2 = []
```
