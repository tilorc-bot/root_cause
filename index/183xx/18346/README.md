# 18346: How to solve trig inequality in general?

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#18346](https://github.com/sympy/sympy/issues/18346) |
| **State** | open |
| **Labels** | `sets`, `solvers.solveset` |
| **Opened** | 2020-01-15 |
| **Updated** | 2020-01-15 |

## Body

`solveset(Gt(sin(x),0),x, S.Reals)` returns `(0, pi)`. Is there possibility to solve in general and get `2pin<x<pi+2pin`.
As far as I know there is no something like IntervalImageset.
