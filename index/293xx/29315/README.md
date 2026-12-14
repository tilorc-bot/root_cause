# 29315: Incorrect result of nonlinsolve

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#29315](https://github.com/sympy/sympy/issues/29315) |
| **State** | open |
| **Labels** | `solvers.nonlinsolve` |
| **Opened** | 2026-03-03 |
| **Updated** | 2026-03-08 |

## Body

`nonlinsolve([x+y-4, 2**x+2**y-10], x, y)` returns `{(4 - y, Complexes)}`
