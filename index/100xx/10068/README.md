# 10068: recursion error for solveset_real

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#10068](https://github.com/sympy/sympy/issues/10068) |
| **State** | open |
| **Labels** | `solvers.solveset` |
| **Opened** | 2015-10-29 |
| **Updated** | 2021-08-21 |

## Body

The following generates an infinite recursion error:

``` python
eq = x**3 - 17*x**2 + 81*x - 118
sympy.solvers.solveset.solveset_real(eq,  x)
```

