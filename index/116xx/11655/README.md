# 11655: Solve: The system don't is solved when we request one symbol with one depend of eq in a related system

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#11655](https://github.com/sympy/sympy/issues/11655) |
| **State** | open |
| **Labels** | `solvers.solve` |
| **Opened** | 2016-09-26 |
| **Updated** | 2019-03-13 |

## Body

Hi, this time its the system don't is simplified when we request one symbol, and it depends only of one eq:

```
>>> solve([Eq(y,1), Eq(x+y,1)], x)
{x: -y + 1}
```

Thx. Cya.

