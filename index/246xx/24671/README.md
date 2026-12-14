# 24671: Producing wrong result of a Matrix with quantum operators on applying transpose 

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#24671](https://github.com/sympy/sympy/issues/24671) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2023-02-06 |
| **Updated** | 2023-02-08 |

## Body

When we transpose a matrix with quantum operators we get 
``` python 
>>> from sympy import *
>>> from sympy.physics.quantum import Operator
>>> U = Operator('U')
>>> A = Matrix([[0, U], [0, 0]])
>>> A.transpose()
```
Current behavior: `Matrix([[0, 0],[U, 0]])`
Expected behaviour: `Matrix([[0, 0],[U.T, 0]])` where U.T is transpose of `U`





