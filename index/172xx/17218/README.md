# 17218: Incorrect rref if decimal digits in the matrix

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#17218](https://github.com/sympy/sympy/issues/17218) |
| **State** | open |
| **Labels** | `floats`, `matrices` |
| **Opened** | 2019-07-18 |
| **Updated** | 2019-07-18 |

## Body

**Folowing code** 
from sympy.matrices import Matrix
A = Matrix( [[ 0.8,-0.8,-0.4 ,0],
             [-0.3, 0.9,-0.4, 0],
             [-0.5,-0.1, 0.8, 0]])
A.rref()

**returns following result:**
(Matrix([
 [1, 0, 0, 0],
 [0, 1, 0, 0],
 [0, 0, 1, 0]]), (0, 1, 2))

**obviously, the row 3 of matrix shall be zeroed if row 1 and row 2 is added to it. 
There has to be one free variable in the solution.
However if matrix is scaled by 10 it gives correct result.** 

from sympy.matrices import Matrix
A = Matrix( [[ 8,-8,-4 ,0],
             [-3, 9,-4, 0],
             [-5,-1, 8, 0]])
A.rref()

**resutl is:**
(Matrix([
 [1, 0, -17/12, 0],
 [0, 1, -11/12, 0],
 [0, 0,      0, 0]]), (0, 1))

**I have an Anacoda environment:**
Name                    Version                   Build  Channel
anaconda                  2019.03                  py37_0
sympy.__version__
'1.3'


