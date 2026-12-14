# 6592: bad solution for system of linear equations

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#6592](https://github.com/sympy/sympy/issues/6592) |
| **State** | open |
| **Labels** | `matrices`, `solvers`, `solvers.solve` |
| **Opened** | 2012-11-05 |
| **Updated** | 2020-03-07 |

## Body

There is a list of linear equations. Sympy claims to solve it, giving a solution.
When I substitute the solution into the equations, I get a lot of non-zero results.
I regard this worse than having no solution at all.

See the attached screenlog for details.

SymPy 0.7.1.rc1 (Python 2.7.3-64-bit)
