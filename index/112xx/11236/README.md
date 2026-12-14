# 11236: diophantine when symbol is not present in the equation

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#11236](https://github.com/sympy/sympy/issues/11236) |
| **State** | open |
| **Labels** | `solvers.diophantine` |
| **Opened** | 2016-06-14 |
| **Updated** | 2019-03-16 |

## Body

```
In [ ]: diophantine(x**2 + 3*x*y + 4*x, syms= [y, x, z])
Out[ ]: set([(n₁, 0), (-t₀, 3⋅t₀ - 4)])

```

Expected :  `set([(n₁, 0, n2), (-t₀, 3⋅t₀ - 4, n2)])`

