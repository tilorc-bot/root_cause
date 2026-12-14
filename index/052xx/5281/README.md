# 5281: Remove the @vectorize decorator

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#5281](https://github.com/sympy/sympy/issues/5281) |
| **State** | open |
| **Labels** | `Bug`, `Uncategorised`, `imported` |
| **Opened** | 2011-02-11 |
| **Updated** | 2021-11-19 |

## Body

Currently, sin([x, y]), sin(Tuple(x, y)) and similar expressions return [sin(x), sin(y)]. I suggest that we get rid of this behaviour which is inconsistent because the return value doesn't look at all like an instance of sin, and because in the Tuple case you'd expect the return value to be an instance of Basic.

I've already sent a [ https://github.com/sympy/sympy/pull/102 pull request]

Original issue for #5281: http://code.google.com/p/sympy/issues/detail?id=2182
Original author: https://code.google.com/u/101272611947379421629/
Original owner: https://code.google.com/u/101272611947379421629/

