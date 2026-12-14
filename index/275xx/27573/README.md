# 27573: `solveset(sin(x) > 0, x)` doesn't return all possible results

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#27573](https://github.com/sympy/sympy/issues/27573) |
| **State** | open |
| **Labels** | `solvers.solveset` |
| **Opened** | 2025-02-09 |
| **Updated** | 2025-03-15 |

## Body

`solveset(sin(x) > 0, x, domain=S.Reals)` yields `Interval.open(0, pi)` when it should return something like `ImageSet(Lambda(x, Interval.open(x*pi*2, x*pi*2 + pi)), Integers)`.
