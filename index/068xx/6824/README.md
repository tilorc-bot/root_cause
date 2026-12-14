# 6824: replace doesn't interact well with abs vs Abs

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#6824](https://github.com/sympy/sympy/issues/6824) |
| **State** | open |
| **Labels** | `Bug`, `Needs Decision`, `core`, `imported` |
| **Opened** | 2013-03-30 |
| **Updated** | 2021-11-19 |

## Body

```
>>> from sympy import *
>>> from sympy.abc import *

yes...
>>> abs(x+cos(y)).replace(Abs,lambda arg: sin(arg))
sin(x + cos(y))

hmm?
>>> abs(x+cos(y)).replace(abs,lambda arg: sin(arg))
Abs(sin(x) + cos(sin(y)))
```

Original issue for #6824: http://code.google.com/p/sympy/issues/detail?id=3725
Original author: https://code.google.com/u/117933771799683895267/

