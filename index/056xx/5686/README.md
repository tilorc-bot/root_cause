# 5686: Remove custom pickler from SymPy Live

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#5686](https://github.com/sympy/sympy/issues/5686) |
| **State** | open |
| **Labels** | `Bug`, `SymPy Live`, `assumptions`, `imported`, `printing` |
| **Opened** | 2011-07-22 |
| **Updated** | 2021-11-19 |

## Body

```
So, it turns out that this is a problem at live.sympy.org, not just locally on my machine:

>>> f = 1/(x**2*(x**2 + 1))
>>> f
      1      
-------------
 2 / 1      \
x *|---- + 1|
   |/1 \    |
   ||--|    |
   || 2|    |
   \\x /    /

And similar for unicode.  It prints right with LaTeX.  And it works correctly in normal SymPy 0.7.0.
```

Original issue for #5686: http://code.google.com/p/sympy/issues/detail?id=2587
Original author: https://code.google.com/u/asmeurer@gmail.com/
Original owner: https://code.google.com/u/asmeurer@gmail.com/

