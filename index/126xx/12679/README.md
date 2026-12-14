# 12679: Can't solve integrate(diff(x/2-sin(2*x)/4+(-2/3)*cos(2*x)*sqrt(1+3*cos(x))+(8/27)*(1+3*cos(x))**(5/2)/(5/2)+(8/27)*(1+3*cos(x))**(3/2)/(3/2), x), (x, 0, pi/2))

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#12679](https://github.com/sympy/sympy/issues/12679) |
| **State** | open |
| **Labels** | `integrals` |
| **Opened** | 2017-05-26 |
| **Updated** | 2017-06-01 |

## Body

Although it's a long expression, it can be solved easily, because `Integral(diff(f(x),x), x)` is f(x); but it returns a very long result.
