# 29560: Wrong result in Q(sqrt(3), sqrt(5))

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#29560](https://github.com/sympy/sympy/issues/29560) |
| **State** | open |
| **Labels** | `mpmath`, `simplify` |
| **Opened** | 2026-03-27 |
| **Updated** | 2026-06-19 |

## Body

Alas:
```python
from sympy import *
nsimplify(-sqrt(15)/4 + 7*sqrt(3)/8)
```
outputs `3*2**(124/245)*3**(29/245)*5**(86/147)*7**(163/735)/35`.
This is clearly not correct, even if the expressions match to 19 digits of precision.
