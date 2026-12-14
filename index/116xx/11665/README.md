# 11665: Solve: Normalize the output format for one or multiples solutions.

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#11665](https://github.com/sympy/sympy/issues/11665) |
| **State** | open |
| **Labels** | `solvers.solve` |
| **Opened** | 2016-09-26 |
| **Updated** | 2019-03-13 |

## Body

Hi, basically the title, examples:

```
>>> solve([Eq(y+x,1), Eq(x-y, 1)])
{x: 1, y: 0}
>>> solve(Eq(2*x,1))
[1/2]
```

ideal to:

```
>>> solve([Eq(y+x,1), Eq(x-y, 1)])
{x: 1, y: 0}
>>> solve(Eq(2*x,1))
{x: 1/2}
```

Thx. Cya.

