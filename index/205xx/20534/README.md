# 20534: Distribution specific optimisations for sampling

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#20534](https://github.com/sympy/sympy/issues/20534) |
| **State** | open |
| **Labels** | `GSoC`, `stats` |
| **Opened** | 2020-12-03 |
| **Updated** | 2020-12-04 |

## Body

As highlighted by the following, from https://github.com/sympy/sympy/issues/20521#issuecomment-736770206 by providing inverse CDF to scipy, the speed up obtained for sampling normal distribution is significant. Therefore, this opens up the possibility of improving `sympy.stats.sample` for various distributions. At least the following show be done to resolve this issue,

1. Finding distributions where directly providing inverse CDF results in correct results in less time. This should involve extensive profiling by running the code for comparing multiple times and taking the average of the results for final decision.
2. Finding ways to modify the current sampling code to incorporate the optimizations.

The above shouldn't be limited to `scipy` but should also be tried out with other currently supported libraries.

> how `scipy` samples isn't `sympy`'s concern

It's worth considering whether it would be better to compute the inverse-CDF symbolically in sympy rather than letting scipy do it numerically. Looking in the docs for `rv_continuous` I see:
```
Correct, but potentially slow defaults exist for the remaining methods but for speed
and/or accuracy you can over-ride:

_logpdf, _cdf, _logcdf, _ppf, _rvs, _isf, _sf, _logsf

The default method _rvs relies on the inverse of the cdf, _ppf, applied to a uniform
random variate. In order to generate random variates efficiently, either the default
_ppf needs to be overwritten (e.g. if the inverse cdf can expressed in an explicit
form) or a sampling method needs to be implemented in a custom _rvs method.
```
https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.rv_continuous.html

Of course there is a better approach in the case of the normal distribution but seeing how scipy apparently struggles with sampling that from a pdf similar considerations might apply to any other hand made distribution.

You can see that sympy can easily calculate the inverse CDF in this case:
```
In [16]: pdf = exp(-x**2)/sqrt(pi)

In [17]: cdf = integrate(exp(-x**2)/sqrt(pi), (x, -oo, x))

In [18]: cdf
Out[18]: 
erf(x)   1
────── + ─
  2      2

In [19]: (ppf,) = solveset(cdf - y, x)

In [20]: ppf
Out[20]: erfinv(2⋅y - 1)
```
Then we can make a much more efficient custom sampler with scipy:
```
In [21]: lambdify(y, ppf)
Out[21]: <function _lambdifygenerated(y)>

In [22]: f_ppf = lambdify(y, ppf)

In [23]: from scipy.stats import rv_continuous

In [24]: class gaussian_gen(rv_continuous):
    ...:     def _ppf(self, y):
    ...:         return f_ppf(y)

In [25]: gaussian = gaussian_gen(name='gaussian')

In [26]: %time _ = gaussian().rvs(1000000)
CPU times: user 53.6 ms, sys: 12 ms, total: 65.6 ms
Wall time: 64.7 ms
```
That's more than 100000x faster than defining the pdf instead:
```
In [81]: f_pdf = lambdify(x, pdf)

In [82]: class gaussian_gen(rv_continuous):
    ...:     def _pdf(self, x):
    ...:         return f_pdf(x)
    ...: 

In [83]: gaussian = gaussian_gen(name='gaussian')

In [84]: %time _ = gaussian().rvs(10)
CPU times: user 106 ms, sys: 3.92 ms, total: 110 ms
Wall time: 107 ms
```
Providing the CDF alone is about 4x faster than providing only the pdf:
```
In [96]: %time _ = gaussian().rvs(100)
CPU times: user 269 ms, sys: 31.1 ms, total: 300 ms
Wall time: 275 ms
```
