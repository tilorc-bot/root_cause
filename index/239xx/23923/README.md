# 23923: Overflow of simplified expression with exponential

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#23923](https://github.com/sympy/sympy/issues/23923) |
| **State** | open |
| **Labels** | `simplify` |
| **Opened** | 2022-08-13 |
| **Updated** | 2022-08-28 |

## Body

Consider this MWE:

    from sympy.abc import *
    a = ((1 - exp(-t*(a + 2)))*Heaviside(t))

If this expression is simplified the output is

    (exp(t*(a + 2)) - 1)*exp(-t*(a + 2))*Heaviside(t)

When evaluating this expression it is easy for the first exponential to overflow.

The problem seems to be to caused by `radsimp` calling `as_numer_denom` which produces

    ((exp(t*(a + 2)) - 1)*Heaviside(t), exp(t*(a + 2)))






