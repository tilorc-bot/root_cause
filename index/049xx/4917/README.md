# 4917: coeff and collect failures on x**(1+x)

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#4917](https://github.com/sympy/sympy/issues/4917) |
| **State** | open |
| **Labels** | `Bug`, `core`, `imported` |
| **Opened** | 2010-02-05 |
| **Updated** | 2021-11-19 |

## Body

```
From commit 1818 in branch 1766:

    1818: coeff, collect handle x**(1+y)

    When asking for the coeff of something like x**(1+x) there
    were two problems:

    1) expand was used on self but no 'x' so x**(1+x) became
    x*x**x in self but not in `x` so the match failed.

    2) when the powers were being re-assembled in collect, the
    rebuilding of x*x**x became (x**2)**x

    Those have been fixed and tests added.
```

Original issue for #4917: http://code.google.com/p/sympy/issues/detail?id=1818
Original author: https://code.google.com/u/117933771799683895267/
Referenced issues: #5213, #5079
Original owner: https://code.google.com/u/117933771799683895267/

