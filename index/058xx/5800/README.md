# 5800: Better ascii piecewise printing

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#5800](https://github.com/sympy/sympy/issues/5800) |
| **State** | open |
| **Labels** | `Bug`, `imported`, `printing` |
| **Opened** | 2011-09-26 |
| **Updated** | 2021-11-19 |

## Body

```
We currently have

In [31]: pprint(Piecewise((x, x > 1), (y, x < 1), (z, Eq(x, 1))), use_unicode=False)
/x  for 1 < x
|            
<y  for x < 1
|            
\z  for x = 1

But I just noticed in the docstring of factorial2:

The double facotrial is defined for integers >= -1 as
             ,
            |  n*(n - 2)*(n - 4)* ... * 1    for n odd
    n!! =  -|  n*(n - 2)*(n - 4)* ... * 2    for n even
            |  1                             for n = 0, -1
             '

I think this way looks better.  Perhaps there is a way to make it look even better.  For example, how about using { as the center bar?
```

Original issue for #5800: http://code.google.com/p/sympy/issues/detail?id=2701
Original author: https://code.google.com/u/asmeurer@gmail.com/
Original owner: https://code.google.com/u/asmeurer@gmail.com/

