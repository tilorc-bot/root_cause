# 23884: Replace MatrixSymbol with numerical values

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#23884](https://github.com/sympy/sympy/issues/23884) |
| **State** | open |
| **Labels** | `matrices`, `matrices.expressions`, `tensor` |
| **Opened** | 2022-08-07 |
| **Updated** | 2022-08-09 |

## Body

Hello,

I would like to know if it is possible to replace a `MatrixSymbol` of some shape with numeric values.

I have the following test code: 

```
import sympy as sp
import numpy as np

def foo():
    e = sp.MatrixSymbol('e',3,3)
    E = sp.Matrix(e)
    
    T = sp.tensorproduct(E, E)
    
    return T

res1 = foo()

E_num = np.array([[1,2,3],
                 [4,5,6],
                 [7,8,12]])

symbols = list(res1.free_symbols)

```

Is it possible to replace the symbolic variables in variable `res1` with `E_num` while the symbolic Matrix `E` is defined inside the function?

I can do something like: 

```
A = sp.Matrix(symbols[0])

subsdict = {A[0,0]:E_num[0,0], A[0,1]:E_num[0,1], A[0,2]:E_num[0,2],
            A[1,0]:E_num[1,0], A[1,1]:E_num[1,1], A[1,2]:E_num[1,2],
            A[2,0]:E_num[2,0], A[2,1]:E_num[2,1], A[2,2]:E_num[2,2]}

res1.subs(subsdict)
```

But this doesn't seem to be good practice. It would be far better to do: `res1.subs( {e: E_num} )`, where `e` is the MatrixSymbol with shape (3,3) and E_num is an array of shape (3,3)
