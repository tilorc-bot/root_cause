# 6801: Elemwise Matrix Operation

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#6801](https://github.com/sympy/sympy/issues/6801) |
| **State** | open |
| **Labels** | `Enhancement`, `imported`, `matrices` |
| **Opened** | 2013-03-18 |
| **Updated** | 2021-11-19 |

## Body

```
We should have a way to broadcast any scalar operation to a matrix operation by applying it element-wise.

It could look like this:

class Elemwise(MatrixExpr):
   def __new__(cls, fn, X):
       ...

And be used like this

X = MatrixSymbol('X', 3, 4)
Y = Elemwise(sin, X)

or

x = Symbol('x')
Y = Elemwise(Lambda(x, cos(x)**2), X)

HadamardProduct would be a good model for this work.  It is a special case.
```

Original issue for #6801: http://code.google.com/p/sympy/issues/detail?id=3702
Original author: https://code.google.com/u/109882876523836932473/

