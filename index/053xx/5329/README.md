# 5329: {sin(1), sin}.{is_Function, nargs} problems

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#5329](https://github.com/sympy/sympy/issues/5329) |
| **State** | open |
| **Labels** | `Bug`, `core`, `functions`, `imported` |
| **Opened** | 2011-03-25 |
| **Updated** | 2021-11-19 |

## Body

I was trying to modify code and I found following strange behavior.
```
    In [10]: sin(1).is_Number
    Out[10]: False

    In [11]: sin(1).is_Function
    Out[11]: True
```
This is so much annoying. Is it not bug?

Original issue for #5329: http://code.google.com/p/sympy/issues/detail?id=2230
Original author: https://code.google.com/u/113469880675233906987/
Original owner: https://code.google.com/u/113469880675233906987/

