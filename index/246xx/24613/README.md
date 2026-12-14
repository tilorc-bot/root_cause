# 24613: Wrong rank of matrix with symbol

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#24613](https://github.com/sympy/sympy/issues/24613) |
| **State** | open |
| **Labels** | `matrices` |
| **Opened** | 2023-01-27 |
| **Updated** | 2023-01-27 |

## Body

In the following minimal example, when `k=11`, the rank of matrix A is obviously 2 which can be seen in the LU decomposition. Yet `A.rank()` confidently claims the rank of `A` to be equal to 3.

It might be better if the rank evaluation raised an exception or something similar when the rank depends on symbols.

```python
from sympy import *

k = symbols('k')

A = Matrix([
    [2,   -1,    7],
    [1,    2,    2],
    [0,    5,   -3],
    [5,    0,  5+k],
])
pprint(A.rank())
pprint(A.LUdecomposition())
```
Output:
```
3

⎛⎡ 1   0  0  0⎤  ⎡2  -1     7   ⎤          ⎞
⎜⎢            ⎥  ⎢              ⎥          ⎟
⎜⎢1/2  1  0  0⎥  ⎢0  5/2   -3/2 ⎥          ⎟
⎜⎢            ⎥, ⎢              ⎥, [[2, 3]]⎟
⎜⎢5/2  1  1  0⎥  ⎢0   0   k - 11⎥          ⎟
⎜⎢            ⎥  ⎢              ⎥          ⎟
⎝⎣ 0   2  0  1⎦  ⎣0   0     0   ⎦          ⎠
```
