# 29137: Generalized eigenvector error vs numpy

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#29137](https://github.com/sympy/sympy/issues/29137) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2026-02-10 |
| **Updated** | 2026-02-22 |

## Body

Hello,

I'm following a book example (Kane, sect 9.9) and it appears that sympy is not calculating generalized eigenvectors correctly. When I use Numpy, the result appears correct. 

In the attached Jupyter notebook, I develop the mass and stiffness matrices, the go on to normalize with respect to the mass matrix. Using numpy eigenvectors, the normalization factors Ni are all 1.0, but with Sympy all factors are 1.0 except ones where the multiplicity is greater than 1. 

Trying to debug it is beyond my abilities.

Thank you

[eigvect_error.ipynb](https://github.com/user-attachments/files/25219286/eigvect_error.ipynb)
[eigvect_error.py](https://github.com/user-attachments/files/25219285/eigvect_error.py)
