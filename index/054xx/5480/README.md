# 5480: Decorated functions do not include their original signature

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#5480](https://github.com/sympy/sympy/issues/5480) |
| **State** | open |
| **Labels** | `Bug`, `Uncategorised`, `imported` |
| **Opened** | 2011-05-17 |
| **Updated** | 2021-11-19 |

## Body

If you do help(function) on a decorated function, the signature shown is that of the decorator, not the original function.  This is usually just (*args, **kwargs), which isn't very helpful.  It would be nice to be able to see all the original argument names with the keyword arguments as defined in the function.  Otherwise, you are left to the docstring of the function, and if that isn't very good, the source.

The decorator module can do this.  So we should be able to backport something from there.


Original issue for #5480: http://code.google.com/p/sympy/issues/detail?id=2381
Original author: https://code.google.com/u/asmeurer@gmail.com/
Original owner: https://code.google.com/u/asmeurer@gmail.com/

