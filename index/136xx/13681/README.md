# 13681: integrate can return a meijerg object that evaluates to nan

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#13681](https://github.com/sympy/sympy/issues/13681) |
| **State** | open |
| **Labels** | `integrals`, `integrals.meijerg` |
| **Opened** | 2017-12-06 |
| **Updated** | 2026-09-05 |

## Body

    >>> from sympy import *
    >>> x =  Symbol('x')
    >>> r = integrate(log(1 + x**2) / (1 + x**2), [x, 0, oo])
    >>> r
    meijerg(((1/2, 1, 1), ()), ((1/2, 1), (0,)), 1)/2
    >>> N(r)
    nan

The meijerg result might be correct and just be evaluating incorrectly (I don't know), but the actual value of the integral is  `pi log(2)`.
