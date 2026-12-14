# 7744: Integration (complicated expression with square roots) that runs out of memory

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#7744](https://github.com/sympy/sympy/issues/7744) |
| **State** | open |
| **Labels** | `integrals` |
| **Opened** | 2014-07-16 |
| **Updated** | 2019-04-07 |

## Body

Here is a (I suspect fairly difficult) integral that Sympy had trouble with (note:expression edited per certik's comment below):

```
fullexp = t*(1 + 1/sqrt(-8*t**2 + 81))*(1 + 9/sqrt(-8*t**2 + 81))*sqrt(-t**2/9 + 1)*(8*t**2/(-8*t**2 + 81)**(S(3)/2) + 1 + 1/sqrt(-8*t**2 + 81))
result = integrate(fullexp, (t, 0, 3))
```

I don't know for certain that Sympy can't do this integral; after 12 minutes and using 7+ gigabytess of memory, my PC started swapping, and I gave up.  (using pypy under Linux, recently pulled Sympy from master)

Mathematica gave the (correct) result of:

```
(200 + 27*sqrt(2)*asin(2*sqrt(2)/3) +  9*sqrt(2)*atanh(2*sqrt(2)/3)) / 24
```

but it had to work to do it (200 seconds on a Raspberry PI, so I would imagine 20 seconds on a more reasonable computer).  I haven't tried on Maxima.  Sympy **was** able to get a numeric approximation with Integral and .evalf().

