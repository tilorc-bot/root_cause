# 20937: Unexpected behavior of evalf on Sum

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#20937](https://github.com/sympy/sympy/issues/20937) |
| **State** | open |
| **Labels** | `concrete`, `core.evalf` |
| **Opened** | 2021-02-11 |
| **Updated** | 2021-02-13 |

## Body

```
>> from sympy.abc import  x, k
>> from sympy import Sum

>>print(Sum(1/2**x, (x, 0, k)).evalf())
2.00000000000000
```
