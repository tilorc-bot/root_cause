# 9102: x-x=0 solved incorrectly

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#9102](https://github.com/sympy/sympy/issues/9102) |
| **State** | open |
| **Labels** | `solvers.solve` |
| **Opened** | 2015-03-06 |
| **Updated** | 2015-06-22 |

## Body

x = Symbol('x', real=True)
solve(x-x,x)
[]
expected result: And(-oo < x, x < oo)

similar result for solve(0,x) and various expressions that are reducible to 0

