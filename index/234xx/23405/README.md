# 23405: Jack polynomials (including zonal polynomials and Schur polynomials)

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#23405](https://github.com/sympy/sympy/issues/23405) |
| **State** | open |
| **Labels** | `combinatorics`, `polys` |
| **Opened** | 2022-04-21 |
| **Updated** | 2022-04-21 |

## Body

Hello,

 I have implemented the (multivariate) Jack polynomials in Python: <https://github.com/stla/jackpy/blob/main/jackpy/jack.py>. In case you're interested in including them in Sympy.

```
>>> from gmpy2 import mpq
>>> from sympy.combinatorics.partitions import IntegerPartition
>>> from jackpy.jack import JackPol
>>>
>>> poly = JackPol(3, IntegerPartition([2, 1]), alpha = mpq(3, 2))
>>> print(poly)
Poly(7/2*x_0**2*x_1 + 7/2*x_0**2*x_2 + 7/2*x_0*x_1**2 + 6*x_0*x_1*x_2
 + 7/2*x_0*x_2**2 + 7/2*x_1**2*x_2 + 7/2*x_1*x_2**2, x_0, x_1, x_2, domain='QQ')
```
