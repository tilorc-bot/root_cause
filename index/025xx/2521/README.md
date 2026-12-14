# 2521: PurePoly error

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#2521](https://github.com/sympy/sympy/issues/2521) |
| **State** | open |
| **Labels** | `polys` |
| **Opened** | 2013-10-08 |
| **Updated** | 2026-09-22 |

## Body

Why is there a difference between these two cases?
The following code works

```
In [3]: a,x = symbols('a x')

In [4]: p = PurePoly(x ** 2 - 4 * a, x, domain='ZZ(a)')
```

but this does not:

```
In [2]: beta, x = symbols('beta x')

In [3]: p = PurePoly(x ** 2 - 4 * beta, x, domain='ZZ(beta)')
```

