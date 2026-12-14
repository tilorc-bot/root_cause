# 23408: Eigenvalue calculation of 4x4 matrix very slow for specific cases

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#23408](https://github.com/sympy/sympy/issues/23408) |
| **State** | open |
| **Labels** | `Performance`, `matrices` |
| **Opened** | 2022-04-22 |
| **Updated** | 2025-09-26 |

## Body

Calculating the eigenvalues (or determinant with the default method) of more complex symbolic 4x4 can take a very long time. [Here are some examples](https://gist.github.com/SolidTux/404d2bd008307fad603e0ecab69cac68) (Mathematica calculates the eigenvalues in all cases in <1s with the same assumptions). The last one doesn't terminate in a reasonable amount of time (I waited for about 10min), neither for the det nor for the eigenvalues.

It looks like the `1/(2m)` poses problems. But strangely adding `zero=False` to the declarations causes the calculations to take even longer (which would be no problem as all quantities are non zero by definition anyways, especially `m`). Removing `real=True` results in no significant change.

Versions:

Python: 3.9.6
sympy: 1.10.1
