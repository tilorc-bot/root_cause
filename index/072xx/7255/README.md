# 7255: Can't integrate a complicated function with sqrt

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#7255](https://github.com/sympy/sympy/issues/7255) |
| **State** | open |
| **Labels** | `integrals` |
| **Opened** | 2014-03-10 |
| **Updated** | 2019-04-14 |

## Body

When attempting to run the following:

``` python
 integrate(sqrt(1+(x**2-1/(4*x**2))**2), x)
```

Sympy eats up an entire core of my core i7 for ~ 50 seconds

and then prints:

``` python
Integral(sqrt((x**2 - 1/(4*x**2))**2 + 1), x)
```

Wolfram seems to find the integral just fine.

Tested using 0.7.5

