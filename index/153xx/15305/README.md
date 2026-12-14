# 15305: Refine doesn't simplify square root with only real solutions [assumptions]

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#15305](https://github.com/sympy/sympy/issues/15305) |
| **State** | open |
| **Labels** | `assumptions` |
| **Opened** | 2018-09-28 |
| **Updated** | 2018-09-29 |

## Body

If I understand the purpose of the 'refine' function (a big assumption it has to be said), then the MWE
```python
from sympy import *
r,t,l, ref = symbols('r t l ref', real=True, positive=True)

refine(
    conjugate(
        sqrt(-l - t**2 + 1)
    ),
    Q.positive(1-(-l - t**2 + 1))
)
```
should lose the conjugate. This would be because if the given Q-assumption is true, then the square root must be real?

The actual result is 
```python
conjugate(sqrt(-l - t**2 + 1))
```
.

