# 19952: Expectation of random variables inside matrices don't get evaluated

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#19952](https://github.com/sympy/sympy/issues/19952) |
| **State** | open |
| **Labels** | `stats` |
| **Opened** | 2020-08-11 |
| **Updated** | 2020-08-18 |

## Body

```python
In [1]: from sympy import *

In [2]: from sympy.stats import *

In [3]: mu, sigma = symbols("mu sigma")

In [4]: N = Normal("N", mu, sigma)

In [5]: E(N)
Out[5]: mu

In [6]: E(Matrix([[N]]))
Out[6]: Matrix([[Piecewise((-mu*(-2*sqrt(pi)*(2 - erfc(sqrt(2)*mu/(2*sigma))) - 2*sqrt(2)*sigma*exp(-mu**2/(2*sigma**2))/mu)/(4*sqrt(pi)) - mu*(-2*sqrt(pi)*erfc(sqrt(2)*mu/(2*sigma)) + 2*sqrt(2)*sigma*exp(-mu**2/(2*sigma**2))/mu)/(4*sqrt(pi)), ((2*Abs(arg(sigma)) < pi/2) | ((2*Abs(arg(sigma)) <= pi/2) & (Abs(2*arg(mu) - 4*arg(sigma)) < pi)) | ((2*Abs(arg(sigma)) < pi/2) & (Abs(2*arg(mu) - 4*arg(sigma)) <= pi)) | ((2*Abs(arg(sigma)) < pi/2) & (Abs(2*arg(mu) - 4*arg(sigma)) < pi))) & ((2*Abs(arg(sigma)) < pi/2) | ((2*Abs(arg(sigma)) <= pi/2) & (Abs(2*arg(mu) - 4*arg(sigma) + 2*pi) < pi)) | ((2*Abs(arg(sigma)) < pi/2) & (Abs(2*arg(mu) - 4*arg(sigma) + 2*pi) <= pi)) | ((2*Abs(arg(sigma)) < pi/2) & (Abs(2*arg(mu) - 4*arg(sigma) + 2*pi) < pi)))), (Integral(sqrt(2)*N*exp(-(N - mu)**2/(2*sigma**2))/(2*sqrt(pi)*sigma), (N, -oo, oo)), True))]])
```

Apparently putting the random variable `N` inside a matrix hinders the evaluation algorithm.
