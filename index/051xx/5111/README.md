# 5111: rewrite should also be a function

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#5111](https://github.com/sympy/sympy/issues/5111) |
| **State** | open |
| **Labels** | `Enhancement`, `core`, `imported` |
| **Opened** | 2010-08-08 |
| **Updated** | 2021-11-19 |

## Body

```
Basically, I think [2] should also work.

In [1]: sin(x).rewrite(tan)
       ⎛x⎞ 
  2⋅tan⎜─⎟ 
       ⎝2⎠ 
───────────
       2   
        ⎛x⎞
1 + tan ⎜─⎟
        ⎝2⎠

In [2]: rewrite(sin(x), tan)
---------------------------------------------------------------------------
TypeError                                 Traceback (most recent call last)

/Users/aaronmeurer/Documents/python/sympy/sympy/<ipython console> in <module>()

TypeError: 'module' object is not callable
```

Original issue for #5111: http://code.google.com/p/sympy/issues/detail?id=2012
Original author: https://code.google.com/u/asmeurer@gmail.com/
Referenced issues: #5232
Original owner: https://code.google.com/u/asmeurer@gmail.com/

