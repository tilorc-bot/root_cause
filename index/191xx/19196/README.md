# 19196: Slow `f.factor_list`

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#19196](https://github.com/sympy/sympy/issues/19196) |
| **State** | open |
| **Labels** | `Performance`, `polys` |
| **Opened** | 2020-04-26 |
| **Updated** | 2020-04-26 |

## Body

> In [18]: A = AlgebraicField(QQ, sqrt(2), 3**(S(1)/3))
> In [19]: R, x, y, z = ring('x, y, z', A)
> In [20]: f1, f2 = x**2 + 2*y + sqrt(2), 3**(S(1)/3)*x - z
> In [21]: f = f1*f2

This takes 1m6s to complete on `master`. May be this PR can be a good work to speed things up.

_Originally posted by @czgdp1807 in https://github.com/sympy/sympy/pull/2468#issuecomment-619506822_
