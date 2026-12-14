# 17768: Equality with powers can give incorrect results

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#17768](https://github.com/sympy/sympy/issues/17768) |
| **State** | open |
| **Labels** | `core` |
| **Opened** | 2019-10-21 |
| **Updated** | 2019-10-22 |

## Body

```
>>> from sympy import *
>>> var('x y')
(x, y)
>>> (x+y)**2==(-x-y)**2
False
```

Also related:

```
>>> (x+y)**2-(-x-y)**2
-(-x - y)**2 + (x + y)**2
>>> _.is_zero==None
True
```

But this does work:

```
>>> x**2==(-x)**2
True
```
