# 5338: Change ratint to give an answer as hyperbolic functions instead of logs.

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#5338](https://github.com/sympy/sympy/issues/5338) |
| **State** | open |
| **Labels** | `Bug`, `imported`, `integrals` |
| **Opened** | 2011-03-27 |
| **Updated** | 2021-11-19 |

## Body

```
It is worth to have

integrate(1/(x**2-1))
-arctanh(x)

integrate(1/(x**4-1))
-(1/2)*arctanh(x)-(1/2)*arctan(x)

The idea is to modify standard algorithm (elementary decomposition).

So 1/(x**2-a**2) - thought to be elementary and irreducible and it's integral is equal to -(1/a)arctanh(x/a)

May be the flag should be added to be able to switch between standard and modified algorithms.

The modified one will help to solve ODE like
diff(f(x),x)+f(x)**2-1
```

Original issue for #5338: http://code.google.com/p/sympy/issues/detail?id=2239
Original author: https://code.google.com/u/110328265044803872166/

