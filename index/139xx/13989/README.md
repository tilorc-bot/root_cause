# 13989: Relational of complex numbers should not raise an exception

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#13989](https://github.com/sympy/sympy/issues/13989) |
| **State** | open |
| **Labels** | `core` |
| **Opened** | 2018-01-22 |
| **Updated** | 2020-09-11 |

## Body


```
In [1]: I > 0
---------------------------------------------------------------------------
TypeError: Invalid comparison of complex I
```

I believe that relational expressions of complex numbers should just remain unevaluated. Raising exceptions is a bad paradigm.
