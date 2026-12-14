# 6765: sympy_time.py and sympy_time_cache.py do not work

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#6765](https://github.com/sympy/sympy/issues/6765) |
| **State** | open |
| **Labels** | `Bug`, `Uncategorised`, `imported` |
| **Opened** | 2013-02-25 |
| **Updated** | 2021-11-19 |

## Body

```
$python2.5 bin/sympy_time_cache.py
Traceback (most recent call last):
  File "bin/sympy_time_cache.py", line 121, in <module>
    from sympy import *
  File "bin/sympy_time_cache.py", line 107, in new_import
    module = old_import(name, globals, locals, fromlist)
  File "/Users/aaronmeurer/Documents/Python/sympy/sympy-scratch/sympy/__init__.py", line 30, in <module>
    from sympy.core import *
  File "bin/sympy_time_cache.py", line 107, in new_import
    module = old_import(name, globals, locals, fromlist)
  File "/Users/aaronmeurer/Documents/Python/sympy/sympy-scratch/sympy/core/__init__.py", line 8, in <module>
    from expr import Expr, AtomicExpr
  File "bin/sympy_time_cache.py", line 107, in new_import
    module = old_import(name, globals, locals, fromlist)
  File "/Users/aaronmeurer/Documents/Python/sympy/sympy-scratch/sympy/core/expr.py", line 4, in <module>
    from evalf import EvalfMixin
  File "bin/sympy_time_cache.py", line 107, in new_import
    module = old_import(name, globals, locals, fromlist)
  File "/Users/aaronmeurer/Documents/Python/sympy/sympy-scratch/sympy/core/evalf.py", line 6, in <module>
    import sympy.mpmath.libmp as libmp
  File "bin/sympy_time_cache.py", line 107, in new_import
    module = old_import(name, globals, locals, fromlist)
  File "/Users/aaronmeurer/Documents/Python/sympy/sympy-scratch/sympy/mpmath/__init__.py", line 3, in <module>
    from .usertools import monitor, timing
TypeError: new_import() takes at most 4 arguments (5 given)

I think they're using some kind of import hook that doesn't support relative imports.  You can try the scripts on the tag sympy-0.7.0 to see what they are supposed to do.

We should also figure out if the scripts are even useful, and if not, delete them. I suspect they may be, though.
```

Original issue for #6765: http://code.google.com/p/sympy/issues/detail?id=3666
Original author: https://code.google.com/u/asmeurer@gmail.com/

