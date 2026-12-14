# 7949: Tuples in inequalities should raise TypeError

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#7949](https://github.com/sympy/sympy/issues/7949) |
| **State** | open |
| **Labels** | `core` |
| **Opened** | 2014-09-01 |
| **Updated** | 2019-04-06 |

## Body

 `S((2,5)) < x` is False.  By "@Tempel's principal", this should raise an exception.

