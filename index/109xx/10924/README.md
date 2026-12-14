# 10924: Trying to solve initial value problem for dsolve gives maximum recursion depth exceeded

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#10924](https://github.com/sympy/sympy/issues/10924) |
| **State** | open |
| **Labels** | `solvers.dsolve` |
| **Opened** | 2016-03-29 |
| **Updated** | 2020-03-05 |

## Body

OK.
So, I have this commands, last of which is given RuntimeError:
`from sympy.abc import x`
`from sympy import *`
`y=Function('y')(x)`
`eq = -2*x*y + (3*x**2 - 2*y**2)*Derivative(y, x)`
`solution=dsolve(eq)[0]`
`solve(solution.subs({x: 0, y:1}), [Symbol('C1')],dict=True)`

Odd enough, because if I debugged this and saw expression for solution.subs({x: 0, y:1}).
If I enter it in Sympy directly, it works.

Any ideas?

