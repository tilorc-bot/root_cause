# 7092: Cannot solve x*y'' - xy' + y = 0

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#7092](https://github.com/sympy/sympy/issues/7092) |
| **State** | open |
| **Labels** | `solvers.dsolve` |
| **Opened** | 2013-08-28 |
| **Updated** | 2020-01-26 |

## Body

dsolve: Cannot solve `-x*Derivative(y(x), x) + x*Derivative(y(x), x, x) + y(x)`

On wolfram the solution exist:

www.wolframalpha.com/input/?i=x*y%27%27+-+xy%27+%2B+y+%3D+0

Original issue for #7092: http://code.google.com/p/sympy/issues/detail?id=3993
Original author: https://code.google.com/u/112786146078013975159/

