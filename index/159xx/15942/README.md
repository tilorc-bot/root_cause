# 15942: infinite sum evaluation

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#15942](https://github.com/sympy/sympy/issues/15942) |
| **State** | open |
| **Labels** | `concrete`, `series` |
| **Opened** | 2019-02-07 |
| **Updated** | 2019-02-12 |

## Body

Hello,

it would be lovely if

k = sym.symbols('k', integer=True)
sym.Sum(1 / (1 - 4 * k ** 2) ** 2, (k, -sym.oo, sym.oo)).doit()

evaluated to pi^2/8 instead of nan - thank you for creating such an excellent open-source library!
