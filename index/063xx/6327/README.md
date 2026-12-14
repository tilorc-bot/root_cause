# 6327: powsimp(deep=True) should not use expand

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#6327](https://github.com/sympy/sympy/issues/6327) |
| **State** | open |
| **Labels** | `Bug`, `imported`, `simplify` |
| **Opened** | 2012-04-15 |
| **Updated** | 2021-11-19 |

## Body

```
In [583]: print e
sinh(mu*(-a + x))*sinh(mu*(b - y))/sinh(mu*(-a + b))

In [584]: (e - sinh(mu*(x - y))).rewrite(exp).cancel()
Out[584]: 
   2⋅b⋅μ  -2⋅μ⋅y    2⋅μ⋅x  -2⋅μ⋅y    -2⋅a⋅μ  2⋅b⋅μ    -2⋅a⋅μ  2⋅μ⋅x
- ℯ     ⋅ℯ       + ℯ     ⋅ℯ       + ℯ      ⋅ℯ      - ℯ      ⋅ℯ     
───────────────────────────────────────────────────────────────────
                 μ⋅x  -μ⋅y      -2⋅a⋅μ  2⋅b⋅μ  μ⋅x  -μ⋅y           
            - 2⋅ℯ   ⋅ℯ     + 2⋅ℯ      ⋅ℯ     ⋅ℯ   ⋅ℯ               

In [585]: (e - sinh(mu*(x - y))).rewrite(exp).cancel().powsimp()
Out[585]: 
   2⋅b⋅μ  -2⋅μ⋅y    2⋅μ⋅x  -2⋅μ⋅y    -2⋅a⋅μ  2⋅b⋅μ    -2⋅a⋅μ  2⋅μ⋅x
- ℯ     ⋅ℯ       + ℯ     ⋅ℯ       + ℯ      ⋅ℯ      - ℯ      ⋅ℯ     
───────────────────────────────────────────────────────────────────
                 μ⋅x  -μ⋅y      -2⋅a⋅μ  2⋅b⋅μ  μ⋅x  -μ⋅y           
            - 2⋅ℯ   ⋅ℯ     + 2⋅ℯ      ⋅ℯ     ⋅ℯ   ⋅ℯ               

In [586]: (e - sinh(mu*(x - y))).rewrite(exp).cancel().powsimp(deep=True)
Out[586]: 
                -2⋅a⋅μ + 2⋅b⋅μ                                   -2⋅a⋅μ + 2⋅μ⋅x                                    2⋅b⋅μ - 2⋅μ⋅y             
               ℯ                                                ℯ                                                 ℯ                          
────────────────────────────────────────────── - ────────────────────────────────────────────── - ───────────────────────────────────────────
     μ⋅x - μ⋅y      -2⋅a⋅μ + 2⋅b⋅μ + μ⋅x - μ⋅y        μ⋅x - μ⋅y      -2⋅a⋅μ + 2⋅b⋅μ + μ⋅x - μ⋅y        μ⋅x - μ⋅y      -2⋅a⋅μ + 2⋅b⋅μ + μ⋅x - 
- 2⋅ℯ          + 2⋅ℯ                             - 2⋅ℯ          + 2⋅ℯ                             - 2⋅ℯ          + 2⋅ℯ                       

                       2⋅μ⋅x - 2⋅μ⋅y                
                      ℯ                             
─── + ──────────────────────────────────────────────
μ⋅y        μ⋅x - μ⋅y      -2⋅a⋅μ + 2⋅b⋅μ + μ⋅x - μ⋅y
      - 2⋅ℯ          + 2⋅ℯ                          

But I just wanted the result from [585] with the exponents combined.  And if I try to put them back together using cancel, it expands the exponents again! together() does the trick, but it shouldn't be that hard.
```

Original issue for #6327: http://code.google.com/p/sympy/issues/detail?id=3228
Original author: https://code.google.com/u/asmeurer@gmail.com/

