# 7143: Avoid NotImplementedError: Cannot work with non-rational coefficients in this case. in risch_integrate()

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#7143](https://github.com/sympy/sympy/issues/7143) |
| **State** | open |
| **Labels** | `integrals`, `integrals.risch` |
| **Opened** | 2013-10-04 |
| **Updated** | 2019-04-16 |

## Body

Sometimes risch_integrate gives NotImplementedError: Cannot work with non-rational coefficients in this case. This is because internally, it can't determine if some symbolic value is rational or not. I think it should just assume that it isn't.   A simple example is `risch_integrate(exp(I*x)*exp(k*I*x), x)`.

