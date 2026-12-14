# 18511: Incredibly long processing

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#18511](https://github.com/sympy/sympy/issues/18511) |
| **State** | open |
| **Labels** | `Performance`, `integrals`, `series` |
| **Opened** | 2020-01-29 |
| **Updated** | 2022-03-20 |

## Body

Incredibly long processing of limits and integrals

For example:
`sympy.Limit(sympy.Abs(sympy.log(x))**x, x, 0).doit()`
`sympy.Integral(sympy.cos(x) / sympy.Pow(sympy.sin(x), sympy.Rational(7, 4)), x).doit()`

It takes more than 2 minutes for simple functions.
