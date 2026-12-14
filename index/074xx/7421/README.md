# 7421: MatrixElement should not have _diff_wrt

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#7421](https://github.com/sympy/sympy/issues/7421) |
| **State** | open |
| **Labels** | `matrices` |
| **Opened** | 2014-04-21 |
| **Updated** | 2019-11-04 |

## Body

The following code

```
from sympy import *
from sympy.abc import i, j, m, n
w = MatrixSymbol('w', n, 1)
X = MatrixSymbol('X', m, n)
print(diff((X*w)[i,0], w[j,0]))
```

prints `0` instead of `X[j,i]` or `Derivative(Sum(X[i, _k]*w[_k, 0], (_k, 0, n - 1)), w[j, 0])`.

This is because `w[j,0]` is a non-symbol with `_diff_wrt` set, so in `Derivative.__new__` in `sympy/core/function.py:1097` it is replaced with a dummy symbol. Then the `w[j,0]` is substituted by the dummy symbol in the expression. But there is none. There is only `w`, not `w[j,0]`, in the expression and `Expr.subs` does not know how `w[j,0]` is related to `w`. So we end up differentiating wrt something that does not appear in the expression, therefore `Sum._eval_derivative` returns Zero because it cant find the dummy symbol in the free variables of the expression in the sum.

I think `MatrixElement` should not have set `_diff_wrt` to True. But I'm new to sympy so I could be completely wrong and there are good reasons for having `MatrixElement._diff_wrt` set to `True`..

