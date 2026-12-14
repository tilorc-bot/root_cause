# 5557: Rewrite the printers to be non-recursive

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#5557](https://github.com/sympy/sympy/issues/5557) |
| **State** | open |
| **Labels** | `Bug`, `imported`, `printing` |
| **Opened** | 2011-06-08 |
| **Updated** | 2021-11-19 |

## Body

```
In [47]: a = x

In [48]: f = Function('f')

In [49]: for i in range(1000):
    a = f(a)
   ....:     
   ....:     

In [51]: str(a)
RuntimeError: maximum recursion depth exceeded

I have included the entire traceback as an attachment if anyone is interested.  The pretty printer also has the same problem.
```

Original issue for #5557: http://code.google.com/p/sympy/issues/detail?id=2458
Original author: https://code.google.com/u/asmeurer@gmail.com/
Original owner: https://code.google.com/u/asmeurer@gmail.com/

