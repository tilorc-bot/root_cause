# 21957: Incorrect result of nonlinsolve

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#21957](https://github.com/sympy/sympy/issues/21957) |
| **State** | open |
| **Labels** | `solvers`, `solvers.nonlinsolve` |
| **Opened** | 2021-08-26 |
| **Updated** | 2021-09-02 |

## Body

`nonlinsolve([-y+4*log(x),-4+4*log(y)/x], x,y)` returns `FiniteSet((log(y), y))`, but this is incorrect.
