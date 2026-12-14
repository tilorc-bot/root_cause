# 29252: Small Wigner d matrix

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#29252](https://github.com/sympy/sympy/issues/29252) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2026-02-25 |
| **Updated** | 2026-02-26 |

## Body

It seems that the Small Wigner d matrix returned by sympy.physics.wigner.wigner_d_small is not consistent with such matrix in other literature. The matrix returned by sympy is the transpose of the matrix in literature. 
Some references:

1. _Computer simulations in solid-state NMR. I. Spin dynamics theory_ [https://doi.org/10.1002/cmr.a.10061Digital Object Identifier   ##(DOI)](https://doi.org/10.1002/cmr.a.10061)
2. _Spin Dynamics, Module II, Lecture 03_ – Dr Ilya Kuprov, University of Southampton, 2013 [spindynamics.org/documents/sd_m2_lecture_03.pdf](https://spindynamics.org/documents/sd_m2_lecture_03.pdf)
3. Wikipedia https://en.wikipedia.org/wiki/Wigner_D-matrix

The code of sympy follows _Angular momentum in quantum mechanics_, A. R. Edmonds (1957) and the output of sympy agrees with the matrix in this book. But the small Wigner d-matrix in this book is the transpose of the matrix in the above references. Maybe worth mentioning this in the documentation. 
