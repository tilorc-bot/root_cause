# 14337: Poly constructor uses domain EX when it's not necessary

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#14337](https://github.com/sympy/sympy/issues/14337) |
| **State** | open |
| **Labels** | `polys` |
| **Opened** | 2018-02-25 |
| **Updated** | 2025-03-05 |

## Body

I understand that polynomial manipulations with domain EX are slow. So it came as a surprise that this domain is used by polynomial constructor when a simpler one could do. Consider this example:
```
>>> var('a x')
>>> poly(x**2 + sqrt(a), x)
Poly(x**2 + sqrt(a), x, domain='ZZ[sqrt(a)]')
>>> poly(x**2 + sqrt(2), x)
Poly(x**2 + sqrt(2), x, domain='EX')
```
If `ZZ[sqrt(a)]` is automatically used to handle sqrt(a), why isn't `ZZ[sqrt(2)]` used to handle sqrt(2)?

Similarly, 
```
>>> poly(x**2 + I, x)
Poly(x**2 + I, x, domain='EX')
```
This is a polynomial over Gaussian integers, the domain should be `ZZ[I]`.

