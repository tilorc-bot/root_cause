# 7200: long time on calculate eigenvects

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#7200](https://github.com/sympy/sympy/issues/7200) |
| **State** | open |
| **Labels** | `SymPy Live`, `imported`, `matrices` |
| **Opened** | 2013-11-10 |
| **Updated** | 2019-04-15 |

## Body

```
On local server - long time
on live.sympy.org - timeout:

>>> m = Matrix([[1, 7, 9], [5, 4, 3], [19, 17, 11]])
>>> str(m.eigenvects())
Error: Operation timed out.
```

Original issue for #7200: http://code.google.com/p/sympy/issues/detail?id=4101
Original author: https://code.google.com/u/112786146078013975159/

