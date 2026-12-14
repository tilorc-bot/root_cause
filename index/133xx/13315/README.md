# 13315: Improve rank calculation of numerical matrices

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#13315](https://github.com/sympy/sympy/issues/13315) |
| **State** | open |
| **Labels** | `floats`, `matrices` |
| **Opened** | 2017-09-14 |
| **Updated** | 2017-09-15 |

## Body

1.  Define "numerical matrix" as one with only Float and Integer entries.
2.  If we have a numerical matrix, we should compute rank using the SVD (which should be computed using mpmath).
3.  We then decide the numerical rank by thresholding the SVs using a tolerance.
4.  That tolerance should be based on the minimum precision in the numerical matrix. [1]
5.  The tolerance should also be a optional kwarg.

cc @siefkenj 

I can probably find a student to implement this sometime this term.

[1] reference: "help rank" in GNU Octave.
