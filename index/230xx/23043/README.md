# 23043: nonlinsolve loses solutions

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#23043](https://github.com/sympy/sympy/issues/23043) |
| **State** | open |
| **Labels** | `solvers.nonlinsolve` |
| **Opened** | 2022-02-08 |
| **Updated** | 2022-02-08 |

## Body

`nonlinsolve([lamda*y**2 + 16*mu*x + 16*x, 2*y*(lamda*x + mu + 1), x*y**2, 8*x**2 + y**2 - 24], x,y,lamda,mu)` gives `FiniteSet((-sqrt(3), 0, lamda, -1), (sqrt(3), 0, lamda, -1))`.

But `(0, -2*sqrt(6), 0, -1)` and `(0, 2*sqrt(6), 0, -1)` are also solutions.
