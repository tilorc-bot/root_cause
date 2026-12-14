# 21409: Printing of polynomial over FF

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#21409](https://github.com/sympy/sympy/issues/21409) |
| **State** | open |
| **Labels** | `polys` |
| **Opened** | 2021-05-01 |
| **Updated** | 2021-05-01 |

## Body

```python3
from sympy import *

R, x = ring('x', FF(7))
print(x**2 + 4*x + 3)
```
It prints out in unreadable form as
```
x**2 + 4 mod 7*x + 3 mod 7
```
