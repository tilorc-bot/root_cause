# 5733: Refactor the IGNORE_EXCEPTION_DETAIL option in the doctest runner

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#5733](https://github.com/sympy/sympy/issues/5733) |
| **State** | open |
| **Labels** | `Bug`, `Python3`, `Testing`, `imported` |
| **Opened** | 2011-08-16 |
| **Updated** | 2021-11-19 |

## Body

```
The IGNORE_EXCEPTION_DETAIL option in the doctest runner is being used for Python 3 compatibility, as exceptions there now print a little differently.  However, this ignores way too much.  If you change the exception message, the doctests for it will not fail.

Vladimir, can you find the commit on GitHub where we had this discussion?  It is no longer at https://github.com/sympy/sympy/pull/495 due to rebasing.
```

Original issue for #5733: http://code.google.com/p/sympy/issues/detail?id=2634
Original author: https://code.google.com/u/asmeurer@gmail.com/
Original owner: https://code.google.com/u/asmeurer@gmail.com/

