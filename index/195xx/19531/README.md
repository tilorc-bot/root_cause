# 19531: conjugate() for poly

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#19531](https://github.com/sympy/sympy/issues/19531) |
| **State** | open |
| **Labels** | `polys` |
| **Opened** | 2020-06-11 |
| **Updated** | 2020-06-17 |

## Body

sympy.poly has [`.abs()`](https://docs.sympy.org/latest/modules/polys/reference.html#sympy.polys.polytools.Poly.abs) which takes the absolute value of all coefficients. In the same vein, I'd like to see `.conjugate()`, taking the complex conjugate of all coefficients. (Useful for spherical harmonics).
