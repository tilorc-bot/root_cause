# 25313: sympy integrate gives RecursionError: maximum recursion depth exceeded in V 1.12

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#25313](https://github.com/sympy/sympy/issues/25313) |
| **State** | open |
| **Labels** | `integrals`, `integrals.manualintegrate` |
| **Opened** | 2023-07-02 |
| **Updated** | 2023-07-02 |

## Body

This integral should give this result (from Maple)

```
int(x^2*arctan(x)/(x^2+1)^2,x)
-1/4/(x^2+1)-1/2*x*arctan(x)/(x^2+1)+1/4*arctan(x)^2
```

In sympy 1.12 it gives exception:

```
python
Python 3.10.9 (main, Dec 19 2022, 17:35:49) [GCC 12.2.0] on linux
Type "help", "copyright", "credits" or "license" for more information.
>>> from sympy import *
>>> x = symbols('x')
>>> integrate(x**2*atan(x)/(x**2+1)**2,x)

```

The output is too large to post but at the end it shows this

```
File "/home/me/.local/lib/python3.10/site-packages/sympy/core/cache.py", line 72, in wrapper
    retval = cfunc(*args, **kwargs)
RecursionError: maximum recursion depth exceeded

```

It went into a loop somewhere.


