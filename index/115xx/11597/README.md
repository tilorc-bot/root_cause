# 11597: rref() should return a Matrix

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#11597](https://github.com/sympy/sympy/issues/11597) |
| **State** | open |
| **Labels** | `Needs Decision`, `matrices` |
| **Opened** | 2016-09-11 |
| **Updated** | 2019-03-13 |

## Body

Currently calling `.rref()` on a matrix produces a tuple with a matrix and a list of pivots.  I think this is unexpected for new users and the default should be that `rref()` returns the row-reduced matrix only.  An `include_pivots` flag could be added to get the current behavior where a tuple is returned.

