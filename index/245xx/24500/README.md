# 24500: how to solve this equations with sympy?

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#24500](https://github.com/sympy/sympy/issues/24500) |
| **State** | open |
| **Labels** | `Performance`, `polys`, `solvers`, `solvers.solve` |
| **Opened** | 2023-01-12 |
| **Updated** | 2023-01-13 |

## Body

```
import sympy

x, y, z, e1, e2, c1, c2, c3, c5, s1, s2, s3, g1, g2 = sympy.symbols("x y z e1 e2  c1 c2 c3  c5 s1 s2 s3 g1 g2")

fx = x*(x - 1)*(c1 + c2*y*z - c2*y - c2*z - e1 - e2*y*z + e2*y + 

e2*z - g1*y - g2*z - s1*y)

fy = y*(y - 1)*(c3 + g1*x - g1 + s1*x)

fz = -z*(z - 1)*(-c5 + s2 + s3)

sympy.solve([fx, fy, fz], [x, y, z])

```
Why can not the solve finish? I run for long long time, but it can not finish.
