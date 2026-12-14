# 6545: interactions with Float(0.0)

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#6545](https://github.com/sympy/sympy/issues/6545) |
| **State** | open |
| **Labels** | `Bug`, `core`, `floats`, `imported` |
| **Opened** | 2012-10-21 |
| **Updated** | 2021-11-19 |

## Body

```
This should probably give 0.0

>>> Float('0.')*x
0


This should perhaps not simplify since if x were 1
we would want 1.0 to be returned

>>> Float('0.')+x
x
>>> Float('0.')+1
1.00000000000000
```

Original issue for #6545: http://code.google.com/p/sympy/issues/detail?id=3446
Original author: https://code.google.com/u/117933771799683895267/

