# 6046: Allow to change globals in sympify()

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#6046](https://github.com/sympy/sympy/issues/6046) |
| **State** | open |
| **Labels** | `Enhancement`, `imported`, `parsing` |
| **Opened** | 2011-12-29 |
| **Updated** | 2021-11-19 |

## Body

```
sympify() has "exec 'from sympy import *' in globals' hard coded into the parser.  You can set the locals, but not the globals.
```

Original issue for #6046: http://code.google.com/p/sympy/issues/detail?id=2947
Original author: https://code.google.com/u/asmeurer@gmail.com/

