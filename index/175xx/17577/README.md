# 17577: simplify flag linsolve

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#17577](https://github.com/sympy/sympy/issues/17577) |
| **State** | open |
| **Labels** | `solvers.solveset` |
| **Opened** | 2019-09-04 |
| **Updated** | 2021-02-14 |

## Body

Is there a reason why `linsolve` doesn't have a `simplify` flag as discussed under the link below? Monkey-patching this leads to massive speed improvements for my use case.
May I submit a PR?

https://stackoverflow.com/questions/37954278/poor-sympy-linsolve-solve-performance
