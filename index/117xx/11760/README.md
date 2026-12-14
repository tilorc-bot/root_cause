# 11760: solve fails to find roots of polynomial, whereas solveset does

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#11760](https://github.com/sympy/sympy/issues/11760) |
| **State** | open |
| **Labels** | `solvers.solve`, `solvers.solveset` |
| **Opened** | 2016-10-23 |
| **Updated** | 2016-11-06 |

## Body

See this notebook near the end:

http://nbviewer.jupyter.org/github/moorepants/eme150a/blob/master/content/materials/notebooks/superposition_and_max_deflection.ipynb

`solve` will find the solution for `theta_AB` but not `theta_BC`.

