# 6177: allow solve to process new assumptions (was Adding a "real" keyword to solve())

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#6177](https://github.com/sympy/sympy/issues/6177) |
| **State** | open |
| **Labels** | `assumptions`, `solvers.solve`, `solvers.solveset` |
| **Opened** | 2012-02-16 |
| **Updated** | 2020-03-07 |

## Body

```
Operations like solve(Eq(x**3, 1), x) returns three solutions, including imaginary ones, unless x is declared as real initially. It would be nice to have a keyword 'real' so that only real solutions are returned, for example:

>>> solve(Eq(x**3, 1), x, real=True)
[1]

To implement could be as simple as running a filter on the list of solutions...
```

Original issue for #6177: http://code.google.com/p/sympy/issues/detail?id=3078
Original author: https://code.google.com/u/110232409930744022057/

