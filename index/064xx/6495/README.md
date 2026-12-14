# 6495: atan2 does not simplify

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#6495](https://github.com/sympy/sympy/issues/6495) |
| **State** | open |
| **Labels** | `imported`, `simplify` |
| **Opened** | 2012-09-12 |
| **Updated** | 2022-09-21 |

## Body

```
In [1]: import sympy as sp

In [2]: from sympy.abc import x, y, z

In [3]: sp.atan2(sp.sin(x), sp.cos(x))
atan2(sin(x), cos(x))

In [4]: sp.trigsimp(sp.atan2(sp.sin(x), sp.cos(x)))
atan2(sin(x), cos(x))

In [5]: sp.trigsimp(sp.atan2(sp.sin(x), sp.cos(x)), deep = True)
---------------------------------------------------------------------------
ValueError                                Traceback (most recent call last)

<<< SNIP >>>

C:\Python27\lib\site-packages\sympy\core\function.py in __new__(cls, *args, **options)
    167                or (not isinstance(cls.nargs, tuple) and cls.nargs != len(args)):
    168                raise ValueError('Function %s expects %s argument(s), got %s.' % (
--> 169                                  cls, cls.nargs, len(args)))
    170
    171         args = map(sympify, args)

ValueError: Function atan2 expects 2 argument(s), got 1.

In [6]: sp.trigsimp(sp.atan2(sp.sin(x), sp.cos(x)), recursive = True)
atan2(sin(x), cos(x))
```

Original issue for #6495: http://code.google.com/p/sympy/issues/detail?id=3396
Original author: https://code.google.com/u/102670457013326287824/

