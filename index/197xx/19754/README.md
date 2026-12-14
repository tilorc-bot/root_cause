# 19754: Can arbitrary n-number container be introduced?

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#19754](https://github.com/sympy/sympy/issues/19754) |
| **State** | open |
| **Labels** | `sets` |
| **Opened** | 2020-07-12 |
| **Updated** | 2020-07-13 |

## Body

I reckon that this may be helpful for introducing function with arbitrary number of arguments. Maybe what we need is SymPy-version generator.  
Perhaps we can allow n-numbered Cartesian product of set as well? `S.Reals**Symbol('n', integer=True, positive=True)` currently raises error.
