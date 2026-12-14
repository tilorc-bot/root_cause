# 11307: solveset can't solve 2**x-4

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#11307](https://github.com/sympy/sympy/issues/11307) |
| **State** | open |
| **Labels** | `solvers.solveset` |
| **Opened** | 2016-06-28 |
| **Updated** | 2019-03-15 |

## Body

Solveset is unable to solve 2**x-4

```
>>> solveset(2**x-4)
ConditionSet(x, Eq(2**x - 4, 0), Complexes((-oo, oo) x (-oo, oo), False))
```

