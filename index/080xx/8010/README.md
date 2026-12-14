# 8010: check assumptions carefully to see that return value is consistent with possible NaN

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#8010](https://github.com/sympy/sympy/issues/8010) |
| **State** | open |
| **Labels** | `assumptions` |
| **Opened** | 2014-09-10 |
| **Updated** | 2019-03-24 |

## Body

NaN is a real odd-ball and getting the assumptions to be consistent with a possible nan will take some careful analysis. For example,

```
>>> (Dummy(zero=True)*Dummy(positive=True)).is_positive
False <-- should be None since if positive == oo the answer would be None
>>> S.NaN.is_positive
>>>
```

OR

NaN's attributes like is_positive should be set to False instead of None

