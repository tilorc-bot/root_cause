# 17880: PurePoly is not recognized as something that can be solved

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#17880](https://github.com/sympy/sympy/issues/17880) |
| **State** | open |
| **Labels** | `polys`, `solvers.solveset` |
| **Opened** | 2019-11-12 |
| **Updated** | 2025-03-03 |

## Body

```python
>>> PurePoly(x**2-1)
PurePoly(x**2 - 1, x, domain='ZZ')
>>> solve(PurePoly(x**2-1))
[]
>>> solveset(PurePoly(x**2-1))
EmptySet

>>> solve(PurePoly(x**2-1).as_expr())
[-1, 1]
```

