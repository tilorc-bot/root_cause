# 15777: Integrals involving Heaviside in the exponential

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#15777](https://github.com/sympy/sympy/issues/15777) |
| **State** | open |
| **Labels** | `functions.elementary.piecewise`, `integrals` |
| **Opened** | 2019-01-13 |
| **Updated** | 2019-04-03 |

## Body

I am having hard times in evaluating simple integrals of this kind:

    import sympy as sp
    from sympy.abc import a,b,w,t
    H = a*sp.Heaviside(w-t) + b*w*sp.Heaviside(w-t)
    sp.integrate(sp.exp(-H),(w,0,sp.oo))

Apparently the integral is very simple, and could be done dividing the integration interval in two parts, from 0 to t and from t to infinity, replacing Heaviside with 0 and 1 respectively. However Sympy cannot evaluate the expression smartly enough to understand.
So I decided to go for numeric integration, by replacing the constants `a,b,t` with real positive numbers:

    a,b,t = 0.1,0.2,0.3

and tried integration. Again sympy cannot evaluate the integral, leaving it unevaluated. Only casting to `float` evaluates the expression. Unfortunately the result is very slow and not very precise.
In this case scipy returns:
    
    float(sp.integrate(sp.exp(-H),(w,0,sp.oo))) = 4.560546875

while by making the integral by hand (and also with Mathematica) the result is a bit different:

    t + exp(-a-b*t)/b = 4.56071894483106

Any idea how to make Sympy converge faster and more precisely in the numeric case?
Any idea how to make Sympy handle Heaviside in exponentials more smartly?

I'm using Sympy 1.3 on Python 3.5 on Ubuntu 16.04.
