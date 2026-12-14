# 10162: Why does indexing a MatrixExpr not give a MatrixElement object?

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#10162](https://github.com/sympy/sympy/issues/10162) |
| **State** | open |
| **Labels** | `matrices` |
| **Opened** | 2015-11-20 |
| **Updated** | 2015-12-15 |

## Body

There is a `MatrixElement` object for representing elements of matrix expressions unevaluated. If you slice a matrix expression, it generates the expression:

```
In [50]: A, B = MatrixSymbol('A', 1, k), MatrixSymbol("B", k, 1)

In [51]: (A*B)[0]
Out[51]:
k - 1
 ___
 ╲
  ╲   A[0, k]⋅B[k, 0]
  ╱
 ╱
 ‾‾‾
k = 0

```

But it can be represented unevaluated with

```
In [52]: from sympy.matrices.expressions.matexpr import MatrixElement

In [53]: MatrixElement(A*B, S(0), S(0))
Out[53]: A⋅B[0, 0]
```

and evaluated

```
In [54]: MatrixElement(A*B, S(0), S(0)).doit()
Out[54]:
k - 1
 ___
 ╲
  ╲   A[0, k]⋅B[k, 0]
  ╱
 ╱
 ‾‾‾
k = 0
```

(The `S(0)` is needed because MatrixElement doesn't sympify its args, which is a separate bug). It seems that slicing should return the unevaluated form, which would match the behavior of the rest of the matrix expressions module. But I am not a heavy user of the module, so I don't know if this is actually desirable or not. 

