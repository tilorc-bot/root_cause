# 10534: solveset issue when solving Piecewise with conditions not involving the symbol of interest

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#10534](https://github.com/sympy/sympy/issues/10534) |
| **State** | open |
| **Labels** | `Easy to Revive`, `solvers.solveset` |
| **Opened** | 2016-02-05 |
| **Updated** | 2026-11-04 |

## Body

```
>>> solveset_real(Piecewise((x, y<0), (x + 1, True)), x)
EmptySet()
```

I think the solution should be `Piecewise((0, y < 0), (-1, True))`.

