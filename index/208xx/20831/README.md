# 20831: Sympy integrate returns an integral instead of result

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#20831](https://github.com/sympy/sympy/issues/20831) |
| **State** | open |
| **Labels** | `integrals` |
| **Opened** | 2021-01-20 |
| **Updated** | 2021-02-02 |

## Body

I'm trying to use `sympy` to calculate the following equations: Integral of `exp(x)*exp(log(x)^2)` between 1 and infinity, but I'm getting a result of an integral..

    x = symbols('x',positive=True)
    expr = exp(x)*exp(log(x)**2)
    y = integrate(expr,(x,1,oo) )
    print(y)

This is the result:(should be infinity)
    
    Integral(exp(x)*exp(log(x)**2), (x, 1, oo))

The thing is if I try `log(x)` instead of `log(x)**2` , it works and the result is oo(infinity) as expected. Why is this happening?
