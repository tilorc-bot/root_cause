# 2754: Disallow Add generators in Poly

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#2754](https://github.com/sympy/sympy/issues/2754) |
| **State** | open |
| **Labels** | `polys` |
| **Opened** | 2014-01-11 |
| **Updated** | 2025-03-07 |

## Body

Thing like `Poly(x + y, x + y)` work, but since Poly isn't smart enough to recognize algebraic relationships between generators, it tends to produce very wrong results because of this. Until this is implemented, we should disallow Add generators in Poly.

