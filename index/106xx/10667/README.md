# 10667: No algorithms are implemented to solve equation

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#10667](https://github.com/sympy/sympy/issues/10667) |
| **State** | open |
| **Labels** | `Wontfix`, `solvers.solve` |
| **Opened** | 2016-02-23 |
| **Updated** | 2019-03-20 |

## Body

`In [29]: solve(x**3-(132/32)*(x**2)+(28/32)*(x)+(147/32)-(5*sin(x)),x)`

When executing the above line "No algorithms are implemented to solve equation" shows up . Though in solvers.py  transcendental module is already there. Shouldn't this give a solution ? 

