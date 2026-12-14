# 5855: Implement MatrixFunction

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#5855](https://github.com/sympy/sympy/issues/5855) |
| **State** | open |
| **Labels** | `Enhancement`, `imported`, `matrices` |
| **Opened** | 2011-10-23 |
| **Updated** | 2021-12-28 |

## Body

```
We need a class MatrixFunction, like MatrixSymbol that contains arguments, so, e.g., we can differentiate with respect to them.

Also, when you do MatrixSymbol()(t), it creates a commutative Function (see issue 3539 ).  

In [54]: A = MatrixSymbol('A', n, n)(t)

In [55]: x = MatrixSymbol('x', m, n)

In [56]: x*A
Out[56]: A(t)⋅x

In [57]: A*x
Out[57]: A(t)⋅x

In [58]: type(A)
Out[58]: sympy.core.function.A

This should either raise TypeError or create a MatrixFunction.
```

Original issue for #5855: http://code.google.com/p/sympy/issues/detail?id=2756
Original author: https://code.google.com/u/asmeurer@gmail.com/
Referenced issues: #3539
Original owner: https://code.google.com/u/asmeurer@gmail.com/

