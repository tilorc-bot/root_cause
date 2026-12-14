# 10877: sympy will evaluate planck integral

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#10877](https://github.com/sympy/sympy/issues/10877) |
| **State** | open |
| **Labels** | `integrals` |
| **Opened** | 2016-03-21 |
| **Updated** | 2016-03-26 |

## Body

When I try to calculate
`sympy.integrate(x**3/(sympy.exp(x)-1),(x,0,sympy.oo))`
the integral remains unevaluated.
Mathematica knows how to evaluate both the definite and indefinite integrals

