# 21451: Quotient ring with old_poly_ring behaves incorrectly

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#21451](https://github.com/sympy/sympy/issues/21451) |
| **State** | open |
| **Labels** | `polys` |
| **Opened** | 2021-05-10 |
| **Updated** | 2021-05-19 |

## Body

When constructing a quotient ring, sometimes terms that should be dropped by the quotient are left in e.g.:
```
>>> from sympy import *
>>> d1, d2, d3 = symbols('d_1 d_2 d_3')
>>> InfRing = RR.old_poly_ring(d1,d2) / [d1**2, d2**2]
>>> d_1 = InfRing.convert(d1); d_2 = InfRing.convert(d2)
>>> print((d_2+d_1)**2)
2.0*d_1*d_2 + 1.0*d_2**2 + <1.0*d_1**2,1.0*d_2**2>
```
The output of this should be:
```
2.0*d_1*d_2 + <1.0*d_1**2,1.0*d_2**2>
```
This is not always the case as the following statements are correct:
```
>>> print(d_1**2)
0 + <1.0*d_1**2,1.0*d_2**2>
>>> print(d_2**2)
0 + <1.0*d_1**2,1.0*d_2**2>
>>> print((d_1 + 1) **2)
2.0*d_1 + 1.0 + <1.0*d_1**2,1.0*d_2**2>
```

