# 18499: The result of (1/oo)**(-oo) should be oo

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#18499](https://github.com/sympy/sympy/issues/18499) |
| **State** | open |
| **Labels** | `core` |
| **Opened** | 2020-01-28 |
| **Updated** | 2020-01-28 |

## Body

Now it is "0"

```python
# Python console for SymPy 1.5.1 (Python 2.7.12)

# These commands were executed:
>>> from __future__ import division
>>> from sympy import *

>>> (1/oo)**(-oo)
0
```
