# 26146: Eq versus `==` behavior following Float "integer" is_integer changes

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#26146](https://github.com/sympy/sympy/issues/26146) |
| **State** | open |
| **Labels** | `Needs Decision`, `core`, `floats` |
| **Opened** | 2024-01-29 |
| **Updated** | 2026-11-06 |

## Body

`Float("2", 32) == Float("2", 64)` is now False after https://github.com/sympy/sympy/pull/25875. 

But `Eq(Float("2", 32), Float("2", 64))` is still True.  IIRC, we want structural equality to imply mathematical equality (in many perhaps most cases).  But of course not the other way around.

@smichr  do you think that `Eq(Float2,  32), Float(2, 64))` should also be non-truthy?

- - - -

In seems this would also be consistent with this behaviour:
```
>>> n = Symbol('n', integer=True)
>>> Eq(n, Float("3", 32))
False
```

