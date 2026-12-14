# 9564: MatrixSymbol can not be simplified

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#9564](https://github.com/sympy/sympy/issues/9564) |
| **State** | open |
| **Labels** | `matrices`, `matrices.expressions`, `simplify` |
| **Opened** | 2015-06-23 |
| **Updated** | 2019-03-21 |

## Body

```
from sympy import MatrixSymbol, simplify

n = 4
x = MatrixSymbol('x', n, 1)
xs = MatrixSymbol('x_s', n, 1)
A = MatrixSymbol('A', n, n)
simplify(A*(x+xs)-A*xs)
```

The last result is A_(x + x_s) + (-1)_A*x_s
How can I get A \* x?

