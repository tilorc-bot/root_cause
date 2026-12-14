# 11660: Solve: If we request a non symbol and some symbol don't have numerical value in the expression, don't is solved

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#11660](https://github.com/sympy/sympy/issues/11660) |
| **State** | open |
| **Labels** | `solvers.solve` |
| **Opened** | 2016-09-26 |
| **Updated** | 2019-03-13 |

## Body

Hi, well, one feature of Sympy its can request not only symbols, expressions too, like `2*x`, but when some symbol in f don't have a numerical value we get an empty list:

```
>>> solve([Eq(x, y*2)], x*2)
[]
This works.
>>> solve([Eq(x*2, y*2)], x*2)
{2*x: 2*y}
```

Thx. Cya.

