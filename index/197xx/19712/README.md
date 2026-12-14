# 19712: Polynomial ring and old polynomial ring should parse DMP and Poly.

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#19712](https://github.com/sympy/sympy/issues/19712) |
| **State** | open |
| **Labels** | `polys` |
| **Opened** | 2020-07-05 |
| **Updated** | 2020-07-05 |

## Body

They all give CoercionFailed error even if they should be parsable in more straightforward way.
```
ZZ.poly_ring(x)(Poly([1, 2, 3], x))
ZZ.poly_ring(x)(Poly([1, 2, 3], x).rep)
ZZ.old_poly_ring(x)(Poly([1, 2, 3], x))
ZZ.old_poly_ring(x)(Poly([1, 2, 3], x).rep)
```
