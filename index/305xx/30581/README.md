# 30581: limit(exp(LambertW(x)), x, oo) incorrectly gives 1, should clearly be +infinity

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#30581](https://github.com/sympy/sympy/issues/30581) |
| **State** | open |
| **Labels** | `series` |
| **Opened** | 2026-09-24 |
| **Updated** | 2026-10-11 |

## Body

This gives an incorrect result. Given that LambertW(x)->+infinity as x->+infinity, exp(LambertW(x)) should also go to +infinity.
```
Python 3.11.15 (main, Mar  3 2026, 00:52:57) [Clang 21.0.0 (clang-2100.0.123.102)] on darwin
Type "help", "copyright", "credits" or "license" for more information.
>>> from sympy import *
>>> x = symbols('x')
>>> limit(exp(LambertW(x)), x, oo)
1
>>> __version__
'1.14.0'
```
