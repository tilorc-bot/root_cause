# 13303: Using evaluate context manager inside try clause messes things up

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#13303](https://github.com/sympy/sympy/issues/13303) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2017-09-12 |
| **Updated** | 2017-09-25 |

## Body

I proceed straight to the minimal example:

``` Python

from sympy import sympify, evaluate
from sympy.abc import x,y

try:
    with evaluate(False):
        sympify(")")
except:
    pass

(x+y).simplify()
```

This causes some obscure error in the last line that is gone when the try–except statement is removed. The error is also gone if `evaluate` is moved out of the try clause. While this should arguably done anyway in most cases, the error indicates that something more is going wrong.
