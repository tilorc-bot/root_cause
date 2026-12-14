# 18323: Incorrect Output while Comparing symbolic expressions

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#18323](https://github.com/sympy/sympy/issues/18323) |
| **State** | open |
| **Labels** | `floats` |
| **Opened** | 2020-01-13 |
| **Updated** | 2020-01-17 |

## Body

```
>>> from sympy.abc import a
>>> 1.0*a == a
False
```

Expected Output : True
