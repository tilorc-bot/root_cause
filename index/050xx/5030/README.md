# 5030: diff(Eq(a, b), x) doesn't work right

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#5030](https://github.com/sympy/sympy/issues/5030) |
| **State** | open |
| **Labels** | `Bug`, `Needs Decision`, `core`, `imported` |
| **Opened** | 2010-05-10 |
| **Updated** | 2019-04-24 |

## Body

```
In [22]: diff(Eq(f(x), g(x)), x)
Out[22]: 
d              
──(f(x) = g(x))
dx             

This should be:

In [23]: Eq(diff(f(x), x), f(x).diff(x))
Out[23]: 
d          d       
──(f(x)) = ──(f(x))
dx         dx      

Unless I am mistaken, this should be trivial to fix, so I might send in a patch soon.
```

Original issue for #5030: http://code.google.com/p/sympy/issues/detail?id=1931
Original author: https://code.google.com/u/asmeurer@gmail.com/
Original owner: https://code.google.com/u/asmeurer@gmail.com/

