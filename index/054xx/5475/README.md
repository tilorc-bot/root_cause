# 5475: should subs use strict=True when sympifying?

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#5475](https://github.com/sympy/sympy/issues/5475) |
| **State** | open |
| **Labels** | `Bug`, `assumptions`, `imported` |
| **Opened** | 2011-05-15 |
| **Updated** | 2021-11-19 |

## Body

```
sympify can be used to change strings into expressions, but if a routine is just doing light-sympification so that integers become Integers, etc... _sympify or sympify(..., strict=True) should probably be used. Perhaps _sympify should be renamed and made un-private to encourage its use. Something like "touch" or some other name to indicate that only a light processing is being done.

The problem is that e.subs('y', 1) will convert 'y' to vanilla symbol y and that will replace any -- and only -- vanilla y symbols with 1. If there are y variables with any assumptions they (after Ronan's commit) won't be changed.

The other option is to make a string subs value target things by name regardless of assumptions...but I'm not sure that's a good idea. It would certainly make some issues easier to deal with but might lead to some hard to track bugs.
```

Original issue for #5475: http://code.google.com/p/sympy/issues/detail?id=2376
Original author: https://code.google.com/u/117933771799683895267/
Original owner: https://code.google.com/u/117933771799683895267/

