# 11179: solve_poly_system problem(?)

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#11179](https://github.com/sympy/sympy/issues/11179) |
| **State** | open |
| **Labels** | `polys` |
| **Opened** | 2016-05-31 |
| **Updated** | 2019-03-09 |

## Body

I have sympy 1.0 installed and

```
solve_poly_system([3 * x**3 * y + 5 * x * y**6 + 2, x**5 + y**5 - 1], x, y)
```
returns 

```
[ ]
```
I know it has a solution `[-0.367..., 1.001...]`

