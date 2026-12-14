# 25522: Strange `refine` behaviour when apply to Piecewise

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#25522](https://github.com/sympy/sympy/issues/25522) |
| **State** | open |
| **Labels** | `assumptions`, `functions.elementary.piecewise` |
| **Opened** | 2023-08-15 |
| **Updated** | 2023-10-18 |

## Body

```
>> from sympy import Piecewise, Q, Ne, true
>> expr = Piecewise((x - 1, Ne(x, 1)), (1, true))
>> expr.refine(Q.ne(x, 1)) 
x - 1  # ok
>> expr.refine(Q.lt(x, 0))  
Piecewise((x - 1, Ne(x, 1)), (1, True))   # no ok

```
