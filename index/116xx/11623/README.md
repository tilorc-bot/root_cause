# 11623: Wrong groebner basis

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#11623](https://github.com/sympy/sympy/issues/11623) |
| **State** | open |
| **Labels** | `floats`, `polys` |
| **Opened** | 2016-09-17 |
| **Updated** | 2019-03-13 |

## Body

```
In [17]: from sympy.polys.polytools import groebner

In [18]: groebner([0.144*x*y+0.018*x**2+0.05*x-1.577,0.072*y**2+0.036*x*y+0.05*y-1.423], [x, y])
Out[18]: GroebnerBasis([1.0], x, y, domain=ℝ, order=lex)

```

But ans is : 
`-130.204 - 5.71425 *y**2 + 0.925926 *y**3 + y**4, 1.38889 + x + 3.73475* y - 0.281096* y**2 - 0.303584*y**3`

