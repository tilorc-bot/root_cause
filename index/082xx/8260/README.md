# 8260: solve(x - oo, x) should not return [oo]

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#8260](https://github.com/sympy/sympy/issues/8260) |
| **State** | open |
| **Labels** | `solvers.solve` |
| **Opened** | 2014-10-15 |
| **Updated** | 2020-03-08 |

## Body

```
solve(x - oo, x)
Out[11]: [oo]
```

We don't work with extended real number system in `solve`. It should either return an empty list `[]` or should raise an error.

