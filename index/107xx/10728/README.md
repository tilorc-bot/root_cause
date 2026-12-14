# 10728: Dummy(commutative=False).is_zero -> False

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#10728](https://github.com/sympy/sympy/issues/10728) |
| **State** | open |
| **Labels** | `assumptions` |
| **Opened** | 2016-03-04 |
| **Updated** | 2025-05-12 |

## Body

``` python
>>> from sympy.matrices import MatrixSymbol
>>> MatrixSymbol('A', 5, 3).is_zero
False
```

Why does this think it is not zero? Wouldn't it be better to give None? I found the `is_ZeroMatrix` attribute, but changing it to None doesn't affect the above behavior.

