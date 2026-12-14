# 7008: Replace Mul with mul, Add with add, etc....

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#7008](https://github.com/sympy/sympy/issues/7008) |
| **State** | open |
| **Labels** | `Bug`, `Needs Decision`, `core`, `imported` |
| **Opened** | 2013-06-29 |
| **Updated** | 2019-04-18 |

## Body


We often use the classes Add, Mul, etc... within code to serve as the summation or product of expressions.  I suggest that we change these occurrences to new functions, add, mul, etc...

To begin with add will just call Add and mul will just call Mul

This localizes object creation decisions to a single location.  We as a community can then decide what add and mul do and experiment far more easily.

Before:
```
from sympy.core import Mul

expr = Mul(*[fn(arg) for arg in expr.args])
```
After
```
from sympy.core.operators import mul

expr = mul(*[fn(arg) for arg in expr.args])
```

Within sympy/core/operators.py
```
from sympy.core import Mul
def mul(*args, **kwargs):
    return Mul(*args, **kwargs)
```
I've marked this EasyToFix because I think that it does not require in depth understanding of SymPy.  I think it could probably be accomplished with a moderate use of grep.


Original issue for #7008: http://code.google.com/p/sympy/issues/detail?id=3909
Original author: https://code.google.com/u/109882876523836932473/

