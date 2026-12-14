# 5916: Make sure all the built-in __methods__ are defined

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#5916](https://github.com/sympy/sympy/issues/5916) |
| **State** | open |
| **Labels** | `Bug`, `Easy to Fix`, `core`, `imported` |
| **Opened** | 2011-11-02 |
| **Updated** | 2021-11-19 |

## Body

At http://docs.python.org/reference/datamodel.html , it lists all the __methods__ that Python works with (like __int__, __contains__, etc.).  We should go through all of these and make sure they are all defined on Basic, Expr, or whatever relevant subclass, so that we don't have simple bugs like
```
In [72]: long(Integer(3))
---------------------------------------------------------------------------
TypeError                                 Traceback (most recent call last)
/Users/aaronmeurer/Documents/python/sympy/sympy/<ipython-input-72-5fff10d216fd> in <module>()
----> 1 long(Integer(3))

TypeError: long() argument must be a string or a number, not 'Integer'
```
Regarding where they should be defined, stuff that makes sense for any object should go on Basic, stuff that makes sense only on mathematical objects (like `__add__` for example) should go on Expr, and stuff that makes sense only for numbers (like `__int__`) should go in Number.

Original issue for #5916: http://code.google.com/p/sympy/issues/detail?id=2817
Original author: https://code.google.com/u/asmeurer@gmail.com/

