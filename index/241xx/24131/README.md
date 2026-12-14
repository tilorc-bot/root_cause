# 24131: MatAdd should filter out S.Zero .

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#24131](https://github.com/sympy/sympy/issues/24131) |
| **State** | open |
| **Labels** | `core`, `matrices`, `matrices.expressions` |
| **Opened** | 2022-10-11 |
| **Updated** | 2023-01-19 |

## Body

The following code worked in 1.10.1 but not in 1.11.1.

```python
from sympy import *


m1 = MatrixSymbol("m1", 2, 2)
m2 = MatrixSymbol("m2", 2, 2)
m3 = MatrixSymbol("m3", 2, 2)
Add(0, m1) # no error
MatAdd(0, m1) # TypeError
(m1 + m2 + m3).subs(m1 + m2, m3) # TypeError

```

When calling ``sympy.matrices.expressions.matadd.MatAdd.__new__`` without
'check', MatAdd forcibly calls 'validate' from 1.11. If you do, I
think you should change MatAdd to filter out S.Zero from arguments.

