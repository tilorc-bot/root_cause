# 16623: derivative of dot product with non integer powers

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#16623](https://github.com/sympy/sympy/issues/16623) |
| **State** | open |
| **Labels** | `calculus`, `matrices.expressions` |
| **Opened** | 2019-04-10 |
| **Updated** | 2019-04-16 |

## Body

When differentiating a exponentiated dot product of two vectors, only integer exponents are supported. This seems due to the call to matpow.


Here is the code reproducing the case:
```
x = MatrixSymbol('x',5,1)
y = MatrixSymbol('y',5,1)
diff(((x.T*y)**-2),x) # is good
diff(((x.T*y)**(1/2)),x) # type error by: 'float'
```

The problem is thrown in matpow, because as in 
```
if (exp > 0) == True:
    newexpr = MatMul.fromiter([self.base for i in range(exp)])
```
the exponent is implicitly assumed to be integer valued by range.
