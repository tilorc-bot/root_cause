# 25344: ~(x >= y) should not automatically simplify to x < y

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#25344](https://github.com/sympy/sympy/issues/25344) |
| **State** | open |
| **Labels** | `core` |
| **Opened** | 2023-07-08 |
| **Updated** | 2025-04-03 |

## Body

While this simplification makes sense if x and y are real numbers, if they're complex it doesn't. 

One unfortunate consequence of this: 
```
from sympy.abc import x, y
from sympy import ask, Q
ask(x > y, ~(x <= y)) # returns True instead of None
```
To avoid auto simplification in this case you have to do this:
```
from sympy.abc import x, y
from sympy import ask, Q
ask(Q.gt(x, y), ~Q.le(x, y)) # returns None as it should
```
