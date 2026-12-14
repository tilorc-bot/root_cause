# 16358: NotImplemented Error in solve

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#16358](https://github.com/sympy/sympy/issues/16358) |
| **State** | open |
| **Labels** | `solvers.solve` |
| **Opened** | 2019-03-20 |
| **Updated** | 2019-03-22 |

## Body

When I try to solve `(-x + 1)/Abs(x - 1)`, where `x` is finite, I got the following `Exception`: `NotImplementedError: solving Abs(x - 1) when the argument is not real or imaginary.`

What assumptions should be made in order to solve it? 
