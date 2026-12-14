# 21907: nonlinsolve in real domain

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#21907](https://github.com/sympy/sympy/issues/21907) |
| **State** | open |
| **Labels** | `Performance`, `solvers`, `solvers.solveset` |
| **Opened** | 2021-08-20 |
| **Updated** | 2021-08-22 |

## Body

I want to solve this system in real domain: `6*x*(4*x**2 + y**6)=0,18*y**2*(x**2*y**3 - 1)=0`

`nonlinsolve([6*x*(4*x**2 + y**6),18*y**2*(x**2*y**3 - 1)], x, y)` just hangs.
