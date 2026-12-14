# 5828: Minus sign in pretty printed -exp(-3*t)*sin(2*t) + exp(-3*t)*cos(2*t)

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#5828](https://github.com/sympy/sympy/issues/5828) |
| **State** | open |
| **Labels** | `Bug`, `imported`, `printing` |
| **Opened** | 2011-10-12 |
| **Updated** | 2021-11-19 |

## Body

```
In [64]: -exp(-3*t)*sin(2*t) + exp(-3*t)*cos(2*t)
Out[64]: 
   -3⋅t             -3⋅t         
- ℯ    ⋅sin(2⋅t) + ℯ    ⋅cos(2⋅t)

In [65]: -exp(-3*t)*sin(2*t)
Out[65]: 
  -3⋅t         
-ℯ    ⋅sin(2⋅t)
```
I thought I reported something similar to this already, bit I didn't find it.  The minus sign in the first one should be like the second one.

Original issue for #5828: http://code.google.com/p/sympy/issues/detail?id=2729
Original author: https://code.google.com/u/asmeurer@gmail.com/
Original owner: https://code.google.com/u/asmeurer@gmail.com/

