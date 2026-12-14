# 6462: Integration of cos(x^n)/x^n and cosh(x^n)/x^n

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#6462](https://github.com/sympy/sympy/issues/6462) |
| **State** | open |
| **Labels** | `Bug`, `imported`, `integrals`, `integrals.meijerg` |
| **Opened** | 2012-08-17 |
| **Updated** | 2026-09-05 |

## Body

Integration of cos(x^n)/x^n and cosh(x^n)/x^n gives invalid results

```
In [23]: integrate(cos(x**n)/x**n, x, meijerg=True)
Out[23]: x*x**(-n)*gamma(-1/2 + 1/(2*n))*hyper((-1/2 + 1/(2*n),), (1/2, 1/2 + 1/(2*n)), -x**(2*n)/4)/(2*n*gamma(1/2 + 1/(2*n)))

In [24]: combsimp(_)
Out[24]: x*x**(-n)*gamma(-1/2 + 1/(2*n))*hyper((-1/2 + 1/(2*n),), (1/2, 1/2 + 1/(2*n)), -x**(2*n)/4)/(2*n*gamma(1/2 + 1/(2*n)))

In [25]: _.subs(n,1)
Out[25]: zoo*hyper((0,), (1/2, 1), -x**2/4)

In [26]: hyperexpand(_)
Out[26]: zoo
```
and
```
In [32]: integrate(cosh(x**n)/x**n, x, meijerg=True)
Out[32]: x*x**(-n)*gamma(-1/2 + 1/(2*n))*hyper((-1/2 + 1/(2*n),), (1/2, 1/2 + 1/(2*n)), x**(2*n)/4)/(2*n*gamma(1/2 + 1/(2*n)))

In [33]: combsimp(_)
Out[33]: x*x**(-n)*gamma(-1/2 + 1/(2*n))*hyper((-1/2 + 1/(2*n),), (1/2, 1/2 + 1/(2*n)), x**(2*n)/4)/(2*n*gamma(1/2 + 1/(2*n)))

In [34]: hyperexpand(_)
Out[34]: x*x**(-n)*gamma(-1/2 + 1/(2*n))*hyper((-1/2 + 1/(2*n),), (1/2, 1/2 + 1/(2*n)), x**(2*n)/4)/(2*n*gamma(1/2 + 1/(2*n)))

In [35]: _.subs(n,1)
Out[35]: zoo*hyper((0,), (1/2, 1), x**2/4)

In [36]: hyperexpand(_)
Out[36]: zoo
```
The complex infinity comes probably from wrongly simplified gamma prefactors.


Original issue for #6462: http://code.google.com/p/sympy/issues/detail?id=3363
Original author: https://code.google.com/u/107490137238222069432/

