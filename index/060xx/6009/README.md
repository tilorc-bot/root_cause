# 6009: Multiline execution in SymPy Live doesn't print correctly

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#6009](https://github.com/sympy/sympy/issues/6009) |
| **State** | open |
| **Labels** | `Bug`, `SymPy Live`, `imported` |
| **Opened** | 2011-12-09 |
| **Updated** | 2021-11-19 |

## Body

```
At live.sympy.org, if you enter multiple lines at once, and execute them all at once, it only prints the last line entered (though all lines are executed).  For example

>>> x
... y
... z
z

But you can see that all lines are executed:

>>> x = 2
... x = x + 2
... print x
4

So we just need to fix the printer.  This will be useful for if we fix issue 5679 .
```

Original issue for #6009: http://code.google.com/p/sympy/issues/detail?id=2910
Original author: https://code.google.com/u/asmeurer@gmail.com/
Referenced issues: #5679

