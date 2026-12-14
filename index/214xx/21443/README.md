# 21443: make `_diff_wrt` a public attribute

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#21443](https://github.com/sympy/sympy/issues/21443) |
| **State** | open |
| **Labels** | `core` |
| **Opened** | 2021-05-08 |
| **Updated** | 2021-05-19 |

## Body

from #21425 


What can be an integration/derivative variable? We hack for this by defining _diff_wrt:
```python
>>> from sympy.stats import *
>>> X = Normal('X', 2, 4)
>>> X._diff_wrt
True
```
Maybe we need to make that a public attribute and decide on a good name -- maybe `.is_symbol` in spirit of `is_number` or `is_integer` being different than `is_Number` and `is_Integer`.
