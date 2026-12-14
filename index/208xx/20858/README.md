# 20858: Incorrect simplification of E ** (I * pi / 3)

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#20858](https://github.com/sympy/sympy/issues/20858) |
| **State** | open |
| **Labels** | `core.sympify` |
| **Opened** | 2021-01-25 |
| **Updated** | 2021-02-02 |

## Body

The expression  `simplify(E ** (I * pi / 3))` yields  `(-1) ** (1/3)`.    

This is incorrect: the function x --> E ** x  is single valued, while -1 has three cube roots.   The alternate expression `simplify(exp(I * pi / 3))` correctly yields `exp(I * pi / 3)`.

This is on simpy version 1.7.1, running on a M1 MacBook pro.
