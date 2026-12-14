# 18180: Number.copy() throws error

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#18180](https://github.com/sympy/sympy/issues/18180) |
| **State** | open |
| **Labels** | `core` |
| **Opened** | 2019-12-30 |
| **Updated** | 2020-01-17 |

## Body

Calling `copy` on any class that extends Number throws an error.
```python
Number(2).copy()
# sympy/core/basic.py in copy(self)
# sympy/core/cache.py in wrapper(*args, **kwargs)
# TypeError: __new__() missing 1 required positional argument: 'i'
```
