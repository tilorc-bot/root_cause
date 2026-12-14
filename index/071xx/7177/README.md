# 7177: laplace_transform(Sum((-1)**n*Heaviside(t - n*a), (n, 1, oo)), t, s) not calculated

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#7177](https://github.com/sympy/sympy/issues/7177) |
| **State** | open |
| **Labels** | `concrete`, `imported`, `integrals.transforms` |
| **Opened** | 2013-10-29 |
| **Updated** | 2019-04-15 |

## Body

```
t = symbols('t', real=True, positive=True)
a = symbols('a', real=True)
s = symbols('s')
laplace_transform(1 + 2*Sum((-1)**n*Heaviside(t - n*a), (n, 1, oo)), t, s)

returns:
(2*LaplaceTransform(Sum((-1)**n*Heaviside(-a*n + t), (n, 1, oo)), t, s) + 1/s,
 0,
 True)

Expected result should be:
1/s + 2*Sum( (-1)**n*exp(-s*n*a)/s, (n, 1, oo))
```

Original issue for #7177: http://code.google.com/p/sympy/issues/detail?id=4078
Original author: https://code.google.com/u/118279007905392951376/

