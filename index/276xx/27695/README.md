# 27695: Add fraction free LU decomposition option for the linear solves in KanesMethod

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#27695](https://github.com/sympy/sympy/issues/27695) |
| **State** | open |
| **Labels** | `physics.mechanics` |
| **Opened** | 2025-03-05 |
| **Updated** | 2026-08-02 |

## Body

https://github.com/sympy/sympy/pull/27423 is merged, so it would be interesting to test this on the dependent speed linear solve in KanesMethod. This could avoid divide-by-zero issues we sometimes have, but I guess it may make the equations larger or slow down the equation formulation.
