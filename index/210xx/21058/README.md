# 21058: Exploiting distributive property when simplifying matrix expressions.

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#21058](https://github.com/sympy/sympy/issues/21058) |
| **State** | open |
| **Labels** | `NonCommutative`, `matrices.expressions`, `simplify` |
| **Opened** | 2021-03-08 |
| **Updated** | 2021-03-11 |

## Body

When simplifying a scalar expression, SymPy smartly applies the distributive property:
```
>>> from sympy.abc import *
>>> simplify(a*b+a*c)
a*(b + c)
```

But it is not the case for matrix expressions:
```
>>> M=MatrixSymbol('M', n, n)
>>> N=MatrixSymbol('N', n, n)
>>> O=MatrixSymbol('O', n, n)
>>> simplify(M*N + M*O)
M*N + M*O
```

Although `factor()` function works:
```
>>> factor(M*N + M*O)
M*(N + O)
```

Reproduced with SymPy 1.7.1.
