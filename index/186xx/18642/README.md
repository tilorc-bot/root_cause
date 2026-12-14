# 18642: simplify And/Eq/Le

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#18642](https://github.com/sympy/sympy/issues/18642) |
| **State** | open |
| **Labels** | `logic`, `simplify` |
| **Opened** | 2020-02-12 |
| **Updated** | 2021-10-19 |

## Body

```
i = Symbol("i", integer=True)
n = Symbol("n", integer=True)
expr = And(Eq(i, 2 * n), Le(i, 2*n -1))
```
I would expect that `expr.simplify()` yields `False`, but it does not.
