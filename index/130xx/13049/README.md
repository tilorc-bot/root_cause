# 13049: sqrt(f) or f**S(2) TypeError where f is a function

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#13049](https://github.com/sympy/sympy/issues/13049) |
| **State** | open |
| **Labels** | `core`, `functions` |
| **Opened** | 2017-07-27 |
| **Updated** | 2021-10-30 |

## Body

With sympy version 1.1:
```
from sympy import *
f = symbols('f', cls=Function)
sqrt(f)
```
Crashes with `TypeError:  _eval_power() missing 1 required positional argument: 'other'`
Rather than the expected display of sqrt(f). 
This only seems to happen if `cls=Function` is set.
`f**S(2)` Crashes with the same message.

`f**2` also crashes, with `TypeError: unsupported operand type(s) for ** or pow(): 'UndefinedFunction' and 'int'`.


