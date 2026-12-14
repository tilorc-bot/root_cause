# 5775: Derivatives should print in decreasing lexicographic order

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#5775](https://github.com/sympy/sympy/issues/5775) |
| **State** | open |
| **Labels** | `Bug`, `imported`, `polys`, `printing` |
| **Opened** | 2011-09-05 |
| **Updated** | 2021-11-19 |

## Body

```
In [62]: f(x).diff(x, x) + f(x).diff(x) + f(x)
Out[62]: 
                    2      
       d           d       
f(x) + ──(f(x)) + ───(f(x))
       dx           2      
                  dx       

In [63]: print f(x).diff(x, x) + f(x).diff(x) + f(x)
f(x) + Derivative(f(x), x) + Derivative(f(x), x, x)

But I think it should print in the reverse order, like I entered it.  Probably this should be somehow matched up with the polynomial orders.
```

Original issue for #5775: http://code.google.com/p/sympy/issues/detail?id=2676
Original author: https://code.google.com/u/asmeurer@gmail.com/
Original owner: https://code.google.com/u/asmeurer@gmail.com/

