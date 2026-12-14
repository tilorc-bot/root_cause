# 23481: Unevaluated matrix multiplication

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#23481](https://github.com/sympy/sympy/issues/23481) |
| **State** | open |
| **Labels** | `evaluate`, `matrices.expressions` |
| **Opened** | 2022-05-10 |
| **Updated** | 2022-06-18 |

## Body

I wanted to print an expression unsimplified and simplified, Left hand side = Right hand side, so I thought I would use this:
```py
from sympy import *
import IPython.display as disp

A = Matrix([[1,2],[3,4]])
B = Matrix([[5,6],[7,8]])
with evaluate(False):
    disp.display(A*B)#prints the simplified expression which is not good
```
I can of course convert each matrix to latex and stitch them together to form the left hand side but I wanted to see if there's a way to do it in a much more automated way.
Also it would completely break if you use complex numbers in the matrix elements, using the latest version (1.10.1)
