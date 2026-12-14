# 22413: UnboundLocalError in nonlinsolve

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#22413](https://github.com/sympy/sympy/issues/22413) |
| **State** | open |
| **Labels** | `Wrong Result`, `solvers.solveset` |
| **Opened** | 2021-11-03 |
| **Updated** | 2021-11-04 |

## Body

```
nonlinsolve((4*y*(2*x + 2*exp(y) + 1)*exp(2*x), 4*x*exp(2*x) + 4*y*exp(2*x + y) + 4*exp(2*x + y) + 1), x,y)
```
raises `UnboundLocalError: local variable 'exp_invs' referenced before assignment`.
