# 29342: Sympy unsure of sign of totally positive function

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#29342](https://github.com/sympy/sympy/issues/29342) |
| **State** | open |
| **Labels** | `limits` |
| **Opened** | 2026-03-06 |
| **Updated** | 2026-03-31 |

## Body

This is the following example:

```py
import sympy as sp

x, y = sp.symbols('x,y', positive=True)

f = x**y
g = x**(2**y)

limit = sp.limit(f/g, x, sp.oo)
```

Which responds with the following error:

```
Traceback (most recent call last):
  File "/tmp/symptest/test.py", line 8, in <module>
    limit = sp.limit(f/g, x, sp.oo)
  File "/home/srg/.local/lib/python3.14/site-packages/sympy/series/limits.py", line 66, in limit
    return Limit(e, z, z0, dir).doit(deep=False)
           ~~~~~~~~~~~~~~~~~~~~~~~~~^^^^^^^^^^^^
  File "/home/srg/.local/lib/python3.14/site-packages/sympy/series/limits.py", line 372, in doit
    raise NotImplementedError("Not sure of sign of %s" % ex)
NotImplementedError: Not sure of sign of 2**y - y
```

Graphing `2**x-x`, when x is only positive shows that it is never negative or 0. I'm not sure if there's something I'm missing here.

