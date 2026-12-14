# 7185: ode doctests are too slow

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#7185](https://github.com/sympy/sympy/issues/7185) |
| **State** | open |
| **Labels** | `Documentation`, `Performance`, `solvers.dsolve` |
| **Opened** | 2013-10-30 |
| **Updated** | 2026-12-06 |

## Body

There is a doctest or two in the ode module that is too slow. It's fine if the tests are a little slow, but the doctests shouldn't take forever to run.
