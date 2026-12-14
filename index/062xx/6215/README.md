# 6215: init_printing() should recalculate terminal width

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#6215](https://github.com/sympy/sympy/issues/6215) |
| **State** | open |
| **Labels** | `Bug`, `imported`, `printing` |
| **Opened** | 2012-02-29 |
| **Updated** | 2021-11-19 |

## Body

```
If I make my terminal wider (i.e., change the number of columns) and re-call init_printing, it still uses the old width to pretty print long expressions
```

Original issue for #6215: http://code.google.com/p/sympy/issues/detail?id=3116
Original author: https://code.google.com/u/asmeurer@gmail.com/

