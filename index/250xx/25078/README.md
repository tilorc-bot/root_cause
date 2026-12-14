# 25078: expand doesn't work on symbolic sums

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#25078](https://github.com/sympy/sympy/issues/25078) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2023-04-22 |
| **Updated** | 2023-04-22 |

## Body

The following code:
```py
from sympy import symbols, Sum

a, b = symbols("a b")
(Sum(a, (a, 0, 3)) * Sum(b, (b, 0, 3))).expand()
```
does not change the input, whereas one would expect to obtain `Sum(a*b, (a, 0, 3), (b, 0, 3))`. 
