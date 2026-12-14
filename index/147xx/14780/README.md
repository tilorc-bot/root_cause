# 14780: Endless loop on 4x4 matrix when calculating eigenvectors

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#14780](https://github.com/sympy/sympy/issues/14780) |
| **State** | open |
| **Labels** | `Performance`, `matrices` |
| **Opened** | 2018-06-07 |
| **Updated** | 2019-02-09 |

## Body

When i tried to run the code below, it seemed to loop endlessly without a result even after 14 hours of computation. What I tried was to compute the eigenvectors of a 4x4 matrix. I have the same problem wether I run it on a jupyter notebook or in ipython.

I ran the 

```python
import numpy as np
import sympy as sp
a=np.array([11,12,21,22])
UA = np.array(sp.symbols('UA_{0} UA_{1} UA_{2} UA_{3}'.format(*a))).reshape(2,2)
UB = np.array(sp.symbols('UB_{0} UB_{1} UB_{2} UB_{3}'.format(*a))).reshape(2,2)
UAB = np.array(sp.symbols('UAB_{0} UAB_{1} UAB_{2} UAB_{3}'.format(*a))).reshape(2,2)
P = sp.Matrix(np.zeros([4,4]))
P[0:2,0:2] = UA
P[2:4,2:4] = UB
P[2:4,0:2] = UAB
P[0:2,2:4] = UAB.T
sp.Matrix(P).eigenvects()
#display(sp.Matrix(P).eigenvects()) # I ran it from within a jupyter notebook
´´´
