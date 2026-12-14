# 22574: Inner/dot product of N-dim array

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#22574](https://github.com/sympy/sympy/issues/22574) |
| **State** | open |
| **Labels** | `tensor` |
| **Opened** | 2021-11-30 |
| **Updated** | 2022-02-18 |

## Body

I searched and I found no equivalent for ```numpy.dot``` using ```sp.tensor.ImmutableDenseNDimArray```, and I think it could be useful. 

There's already a ```dot``` for ```sympy.matrices.dense.MutableDenseMatrix```, but everything is a matrix (```rank = 2```): vectors are treated as ```(n, 1)``` matrix.

``` python
import sympy
from sympy.abc import x, y, z

def dot(A, B):
    A = sympy.sympify(A)
    B = sympy.sympify(B)
    rankA = A.rank()
    C = sympy.tensorproduct(A, B)
    return sympy.tensorcontraction(C, (rankA-1, rankA))
  
A = sympy.Array([[1, 2, 3],
                 [4, 5, 6],
                 [7, 8, 9]])
B = sympy.Array([x, y, z])
C = dot(A, B)

print(f"type = {type(C)}")
print(f"rank = {C.rank()}")
print(C)
```

gives the output

```
type = <class 'sympy.tensor.array.dense_ndim_array.ImmutableDenseNDimArray'>
rank = 1
[x + 2*y + 3*z, 4*x + 5*y + 6*z, 7*x + 8*y + 9*z]
```
