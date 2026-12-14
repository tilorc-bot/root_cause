# 23254: solveset mishandles simple rational equation that simplifies to zero

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#23254](https://github.com/sympy/sympy/issues/23254) |
| **State** | open |
| **Labels** | `Wrong Result`, `solvers.solveset` |
| **Opened** | 2022-03-17 |
| **Updated** | 2026-12-07 |

## Body

With current master (and also previous versions):
```
In [1]: eq = x/(x-1) - 1/(x-1) - 1; eq
Out[1]:
  x           1
───── - 1 - ─────
x - 1       x - 1

In [2]: solveset(eq, x)
Out[2]: ∅

In [3]: simplify(eq)
Out[3]: 0
```
Expected solution set:  ℂ \ {1}
