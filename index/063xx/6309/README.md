# 6309: Simplification of the radicals with complex.

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#6309](https://github.com/sympy/sympy/issues/6309) |
| **State** | open |
| **Labels** | `Bug`, `imported`, `simplify` |
| **Opened** | 2012-03-31 |
| **Updated** | 2021-11-19 |

## Body

```
>>> z = Symbol("z")  # complex
>>> roots(x**2 + (-z - 1)*x + z, x)
⎧       __________                __________       ⎫
⎪      ╱        2                ╱        2        ⎪
⎨z   ╲╱  (z - 1)     1     z   ╲╱  (z - 1)     1   ⎬
⎪─ - ───────────── + ─: 1, ─ + ───────────── + ─: 1⎪
⎩2         2         2     2         2         2   ⎭


complex simplification must know that the expression "sqrt((z - 1)**2)" is very
 simple indeed:

    sqrt((z - 1)**2) = {  (z - 1)   for -pi/2 < arg(-1+z) <= pi/2
                       { -(z - 1), otherwise.


If we substitute this piecewise to set of roots then we obtain very simple set:

   {1, z}


Related with issue 6294 (for reals and Abs)
```

Original issue for #6309: http://code.google.com/p/sympy/issues/detail?id=3210
Original author: https://code.google.com/u/109448925098397033296/
Referenced issues: #6294

