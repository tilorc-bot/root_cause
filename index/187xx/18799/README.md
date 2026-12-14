# 18799: Automatic simplification fails

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#18799](https://github.com/sympy/sympy/issues/18799) |
| **State** | open |
| **Labels** | `core` |
| **Opened** | 2020-03-08 |
| **Updated** | 2020-03-08 |

## Body

``` python
>>> from sympy import *
>>> a = 1 + sqrt(2)
>>> -a/a
(-sqrt(2) - 1)/(1 + sqrt(2))
>>> b = 2
>>> -b/b
-1.0
>>> c = sqrt(3)
>>> -c/c
-1

```
If the expression contains both numbers and radicals, it is not simplified automatically.
Is this normal, or should it be simplified? If it should, then how can I fix it?

