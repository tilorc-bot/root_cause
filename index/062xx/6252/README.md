# 6252: Expansion of 2F1 hyper((1/3, 1/3), (4/3,), a*exp_polar(I*pi)/(b*x)) fails

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#6252](https://github.com/sympy/sympy/issues/6252) |
| **State** | open |
| **Labels** | `Bug`, `imported`, `integrals`, `simplify` |
| **Opened** | 2012-03-16 |
| **Updated** | 2015-04-17 |

## Body

```
Integration of 1/(x*(a+b*x)**Rational(1,3)) gives an unexpanded hypergeometric function:

In [8]: x = Symbol("x")
In [9]: a = Symbol("a")
In [10]: b = Symbol("b")

In [11]: integrate(1/(x*(a+b*x)**Rational(1,3)), x)
Out[11]: -gamma(1/3)*hyper((1/3, 1/3), (4/3,), a*exp_polar(I*pi)/(b*x))/(b**(1/3)*x**
(1/3)*gamma(4/3))

We are not able to expand the 2F1 term
hyper((1/3, 1/3), (4/3,), a*exp_polar(I*pi)/(b*x))
properly.

The result is expressible in arctans and logs. but still fills a line.
```

Original issue for #6252: http://code.google.com/p/sympy/issues/detail?id=3153
Original author: https://code.google.com/u/107490137238222069432/

