# 17228: is_constant error for matrix elements.

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#17228](https://github.com/sympy/sympy/issues/17228) |
| **State** | open |
| **Labels** | `core`, `matrices.expressions` |
| **Opened** | 2019-07-19 |
| **Updated** | 2019-07-19 |

## Body

```python3
from sympy import *

m = MatrixSymbol('M', 2, 2)
expr = m[0, 0]

expr.is_constant()
```

There is a numeric testing for is_constant
https://github.com/sympy/sympy/blob/fa8328d1cd9e7af7c81fdef579e788038465b665/sympy/core/expr.py#L666-L696
And a possible reason I find is that it may be substituting matrix with scalars, so there can be an error for accessing matrix elements if it naively substitutes the symbols into scalars.

This is also causing some issues with rref computation
`m.as_explicit().rref()`
