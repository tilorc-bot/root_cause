# 24185: nonlinsolve is incorrect

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#24185](https://github.com/sympy/sympy/issues/24185) |
| **State** | open |
| **Labels** | `solvers`, `solvers.nonlinsolve` |
| **Opened** | 2022-10-27 |
| **Updated** | 2022-10-28 |

## Body

The system `2x(w+1)=0, 2y(w-1)=0, 2z(w-1)=0, x^2+y^2+z^2-1=0` is incorrectly solved.
