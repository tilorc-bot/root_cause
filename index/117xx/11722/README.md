# 11722: series() calculation up to O(t**k) returns invalid coefficients for t**k * log(t)

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#11722](https://github.com/sympy/sympy/issues/11722) |
| **State** | open |
| **Labels** | `series` |
| **Opened** | 2016-10-14 |
| **Updated** | 2022-02-16 |

## Body

Version: Sympy 1.0
## Description

The univariate expression `bad` defined at the bottom of this post is `O(t**6 * log(t)**5)` around 0.

However, if we ask series() for an expansion up to order 5, spurious terms are returned instead of just `O(t**5)`:

``` py
>>> series(bad, t, x0=0, n=5)
t**5*(-3*log(t)**3 - 22*log(t)**2 - 81*log(t)/2) + O(t**5)
```

They disappear when computing an expansion up to order 6:

``` py
>>> series(bad, t, x0=0, n=6)
t**6*(-log(t)**5 - 215*log(t)**4/12 - 340*log(t)**3/3 - 1251*log(t)**2/4 - 13187*log(t)/36) + O(t**6)
```

Note that this time, all terms have the correct coefficients.
## Separating `t` and `log(t)` into a bivariate Taylor series

`bad` is constructed from the bivariate expression `good`, which has a Taylor series expansion in `g` and `t`, by replacing `g` with `log(1/t)`. All expansions of `good` with respect to `t` are correct:

``` py
>>> series(good, t, x0=0, n=5)
O(t**5)
>>> series(good, t, x0=0, n=6)
O(t**6)
>>> series(good, t, x0=0, n=7)
t**6*(g**5 - 215*g**4/12 + 340*g**3/3 - 1251*g**2/4 + 13187*g/36 - 104179/720) + O(t**7)
```
## Exact definition

Unfortunately the exact expression is very lengthy because the bug didn't occur for lower orders:

``` py
from sympy import *
t,g = var('t g')
good = sympify('-g**4*t**4/4 + 7*g**3*t**4/3 + g**3*t**3/3 - 27*g**2*t**4/4 - 2*g**2*t**3 - g**2*t**2/2 + 15*g*t**4/2 + 19*g*t**3/6 + 3*g*t**2/2 + g*t + g - 2009*t**4/720 - 13*t**3/9 - 5*t**2/6 - t/2 - (g + log(-t + 1) - 1 + (g + log(-t + 1))/(-1 + 1/t) - 1/(2*(-1 + 1/t)) - (g + log(-t + 1))**2/(2*(-1 + 1/t)**2) + 3*(g + log(-t + 1))/(2*(-1 + 1/t)**2) - 5/(6*(-1 + 1/t)**2) + (g + log(-t + 1))**3/(3*(-1 + 1/t)**3) - 2*(g + log(-t + 1))**2/(-1 + 1/t)**3 + 19*(g + log(-t + 1))/(6*(-1 + 1/t)**3) - 13/(9*(-1 + 1/t)**3) - (g + log(-t + 1))**4/(4*(-1 + 1/t)**4) + 7*(g + log(-t + 1))**3/(3*(-1 + 1/t)**4) - 27*(g + log(-t + 1))**2/(4*(-1 + 1/t)**4) + 15*(g + log(-t + 1))/(2*(-1 + 1/t)**4) - 2009/(720*(-1 + 1/t)**4) + 1/t)/(1 - 1/(g + log(-t + 1) - 1 + (g + log(-t + 1))/(-1 + 1/t) - 1/(2*(-1 + 1/t)) - (g + log(-t + 1))**2/(2*(-1 + 1/t)**2) + 3*(g + log(-t + 1))/(2*(-1 + 1/t)**2) - 5/(6*(-1 + 1/t)**2) + (g + log(-t + 1))**3/(3*(-1 + 1/t)**3) - 2*(g + log(-t + 1))**2/(-1 + 1/t)**3 + 19*(g + log(-t + 1))/(6*(-1 + 1/t)**3) - 13/(9*(-1 + 1/t)**3) - (g + log(-t + 1))**4/(4*(-1 + 1/t)**4) + 7*(g + log(-t + 1))**3/(3*(-1 + 1/t)**4) - 27*(g + log(-t + 1))**2/(4*(-1 + 1/t)**4) + 15*(g + log(-t + 1))/(2*(-1 + 1/t)**4) - 2009/(720*(-1 + 1/t)**4) + 1/t)) + 1/t')
bad = good.subs(g, log(1/t))
```

