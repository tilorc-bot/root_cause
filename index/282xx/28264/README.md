# 28264: Mix of Matrix and Scalar symbols when using subs for sympy.Add

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#28264](https://github.com/sympy/sympy/issues/28264) |
| **State** | open |
| **Labels** | `matrices.expressions` |
| **Opened** | 2025-07-25 |
| **Updated** | 2025-10-29 |

## Body

I am trying to manipulate an expression build from MatrixSymbols but I get a `TypeError: Mix of Matrix and Scalar symbols`.
Is this a bug or am I using sympy wrong?

```
import sympy as sp
n, m = sp.symbols('n m', integer=True, positive=True)
x = sp.MatrixSymbol('x', n, 1)
y = sp.MatrixSymbol('y', m, 1)
z = sp.MatrixSymbol('z', m, 1)
A = sp.MatrixSymbol('A', n, m)

try:
    (x + A@y + A@z).subs(A@y + A@z, x)
except:
    print("Why does this not work?")
(x + A@y + A@z).subs(x + A@y + A@z, x + x)
```

Cheers,
Franz
