# 10265: No way to set assumptions on matrix symbols

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#10265](https://github.com/sympy/sympy/issues/10265) |
| **State** | open |
| **Labels** | `assumptions`, `matrices.expressions` |
| **Opened** | 2015-12-15 |
| **Updated** | 2026-01-26 |

## Body

Specifically, so that the MatrixElement objects have assumptions. Reported on the mailing list:

```
>>> M = MatrixSymbol('M', N, N)

>>> diff(Abs(M[0,0]), M[0,0])

(re(M[0, 0])*Subs(Derivative(re(_xi_2), _xi_2), (_xi_2,), (M[0, 0],)) + im(M[0, 0])*Subs(Derivative(im(_xi_2), _xi_2), (_xi_2,), (M[0, 0],)))/Abs(M[0, 0])

>>> X = Symbol('X', real=True)

>>> diff(Abs(X), X)

sign(X)
```

