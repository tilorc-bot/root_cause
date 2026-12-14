# 6310: integral involving hyper and exp_polar hangs

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#6310](https://github.com/sympy/sympy/issues/6310) |
| **State** | open |
| **Labels** | `Bug`, `imported`, `integrals` |
| **Opened** | 2012-03-31 |
| **Updated** | 2019-04-21 |

## Body

I have found the same issues but I still can't solve the problem, could anyone help me?
```
B = integrate( integrate(1/2*y**2/(y**2+(L-r+x)**2)^(2/3),(x,-0.05,0.05)) , (y, 1,2))
```
the above expression result in the error:
   AttributeError: 'tuple' object has no attribute 'has'

the code is in the file sympy/integrals/risch.py , line 35

I change the code "for f.has(x)" to  "for x in f", the error remains, why?

Could someone give me an answer about it?

Original issue for #6310: http://code.google.com/p/sympy/issues/detail?id=3211
Original author: https://code.google.com/u/117874446783020828559/

