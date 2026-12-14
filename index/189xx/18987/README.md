# 18987: Vector Expressions

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#18987](https://github.com/sympy/sympy/issues/18987) |
| **State** | open |
| **Labels** | `vector` |
| **Opened** | 2020-03-28 |
| **Updated** | 2021-08-07 |

## Body

This is non-issues, it is more a request for informations....

With Sympy we can write general symbolic expression by using symbols, functions, numbers,...., which are instances of the class Expr.

Similarly, we can write symbolic matrix expression using instances of the class MatrixExpr. We can also substitute dense or sparse matrices into those symbolic expressions.

Is there something similar to be used with vectors (from the module sympy.vector)? Looking at the source code I have seen the unevaluated classes Cross and Dot, thought nothing that can be used to build vector expressions. Is this feature planned?
