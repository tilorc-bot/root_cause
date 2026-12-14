# 6659: solve() is a giant mess

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#6659](https://github.com/sympy/sympy/issues/6659) |
| **State** | open |
| **Labels** | `sets`, `solvers`, `solvers.solve`, `solvers.solveset` |
| **Opened** | 2012-12-15 |
| **Updated** | 2022-02-18 |

## Body

Let's just kill it and start over!

The replacement needs to have a simple interface (no complicated transformations of the input, no flags whatsoever) and a consistent return type.

Original issue for #6659: http://code.google.com/p/sympy/issues/detail?id=3560
Original author: https://code.google.com/u/101272611947379421629/

