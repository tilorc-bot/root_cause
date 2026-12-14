# 21460: Polynomial GCD result is different for dense trivial polynomial

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#21460](https://github.com/sympy/sympy/issues/21460) |
| **State** | open |
| **Labels** | `polys` |
| **Opened** | 2021-05-11 |
| **Updated** | 2021-05-11 |

## Body

```
from sympy import *

x = Symbol('x')

R = ZZ.poly_ring(x)
print(R.gcd(R(4), R(6)))
R = QQ.poly_ring(x)
print(R.gcd(R(4), R(6)))
R = ZZ.old_poly_ring(x)
print(R.gcd(R(4), R(6)))
R = QQ.old_poly_ring(x)
print(R.gcd(R(4), R(6)))
```
Gives a different result for the dense polynomial over field
```
2
2
DMP([2], ZZ, ZZ[x])
DMP([MPQ(1,1)], QQ, QQ[x])
```
