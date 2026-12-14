# 22987: Incorrect behavior of quaternionic matrices

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#22987](https://github.com/sympy/sympy/issues/22987) |
| **State** | open |
| **Labels** | `algebras`, `matrices`, `printing`, `printing.latex`, `printing.pretty` |
| **Opened** | 2022-02-01 |
| **Updated** | 2025-01-02 |

## Body

The code
```
from sympy import *
init_printing(use_unicode=True)
q0, q1, q2, q3 = symbols('q0 q1 q2 q3')
q = Quaternion(q0, q1, q2, q3)
M = Matrix([[ 1, q], [0, 1]])
N = M*M
N
```
should create a Matrix([[ 1, 2q], [0, 1]]), but the result is a Matrix([[ 1, 2q0 + q1*i + q2*j + q3*k], [0, 1]]), which is wrong. What's the matter?
