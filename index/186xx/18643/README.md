# 18643: simplify Min

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#18643](https://github.com/sympy/sympy/issues/18643) |
| **State** | open |
| **Labels** | `simplify` |
| **Opened** | 2020-02-12 |
| **Updated** | 2020-02-22 |

## Body

```
c = Symbol("c", integer=True)
n = Symbol("n", integer=True)
expr = Min(0, -c + n - 1) + Min(c, n - 1)
```
I expect that `expr.simplify()` yields `Min(c, n - 1) * 2 - c`.
