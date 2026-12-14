# 8639: Matrix.nullspace does not work for numerically singular matrices

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#8639](https://github.com/sympy/sympy/issues/8639) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2014-12-18 |
| **Updated** | 2014-12-18 |

## Body

I have a Matrix

A = [27.854955892332 + 40.3965817807574*I                    0                                      0                  ]
[                 0                    73.054955892332 + 40.3965817807574_I   47.3888640946928 + 68.7255844632458_I]
[                 0                    47.3888640946928 + 68.7255844632458_I  11.7860064784821 + 82.6438167759039_I]

A.det() = -1.45519152283669e-11*I #which is essentially zero.

A.nullspace() is empty.

Anyway to fix this?

