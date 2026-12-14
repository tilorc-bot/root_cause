# 12626: sympy.integrate doesn't return piecewise result when it should (or makes undesired assumption)

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#12626](https://github.com/sympy/sympy/issues/12626) |
| **State** | open |
| **Labels** | `Wrong Result`, `integrals` |
| **Opened** | 2017-05-09 |
| **Updated** | 2017-05-26 |

## Body

By comparing the outputs of 

`x,x0 = var('x,x0')`
`integrate(exp(-(x-x0)**2)/sqrt(x), (x,0,oo))`

`(sqrt(2)*sqrt(pi)*sqrt(x_0)*exp(x_0**2/2)*besseli(-1/4, x_0**2/2)*gamma(1/4)*gamma(3/4)/2 + 2*sqrt(2)*sqrt(pi)*sqrt(x_0)*exp(x_0**2/2)*besseli(1/4, x_0**2/2)*gamma(3/4)*gamma(5/4))*exp(-x_0**2)/(2*sqrt(pi))`

and (note the change of sign before x0 in the integrand and the sign of the coefficient of the besseli function of positive order)

`x,x0 = var('x,x0')`
`integrate(exp(-(x+x0)**2)/sqrt(x), (x,0,oo))`

`(sqrt(2)*sqrt(pi)*sqrt(x_0)*exp(x_0**2/2)*besseli(-1/4, x_0**2/2)*gamma(1/4)*gamma(3/4)/2 - 2*sqrt(2)*sqrt(pi)*sqrt(x_0)*exp(x_0**2/2)*besseli(1/4, x_0**2/2)*gamma(3/4)*gamma(5/4))*exp(-x_0**2)/(2*sqrt(pi))`

I realized that sympy must be assuming that x0 is positive in both cases without telling me about it even though I did not implemented this assumption in its definition. Shouldn't it return a piecewise function along with an absolute value in the square root of x0 instead ?

