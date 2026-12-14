# 14675: Performance regression in solve

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#14675](https://github.com/sympy/sympy/issues/14675) |
| **State** | open |
| **Labels** | `Performance`, `physics.units`, `simplify` |
| **Opened** | 2018-04-29 |
| **Updated** | 2019-11-19 |

## Body

Offending PR: https://github.com/sympy/sympy/pull/14286

Benchmark: http://www.moorepants.info/misc/sympy-asv/#solve.TimeMatrixSolve.time_solve
