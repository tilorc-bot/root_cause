# 21956: NotImplementedError: Unable to find critical points for Abs(f(x))

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#21956](https://github.com/sympy/sympy/issues/21956) |
| **State** | open |
| **Labels** | `calculus` |
| **Opened** | 2021-08-26 |
| **Updated** | 2021-09-03 |

## Body

It would be particularly useful to some of my projects if it were possible for me to find the maximum of the absolute value of a single variable function. Here is a reproducible example:

```
from sympy import *
x = Symbol('x')
maximum(Abs(x**3), x, Interval(0,3))
```

I've noted that max(|f|) = max(|min(f)|, |max(f)|) is a useful simplification that can be implemented explicitly.

```
from sympy import *
x = Symbol('x')
Max(Abs(minimum(x**3, x, Interval(0,3))), Abs(maximum(x**3, x, Interval(0,3))))
```

As a feature request, it would be beneficial if SymPy did this (or something better) automatically.
