# 6713: Named arguments

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#6713](https://github.com/sympy/sympy/issues/6713) |
| **State** | open |
| **Labels** | `Enhancement`, `core`, `imported` |
| **Opened** | 2013-02-04 |
| **Updated** | 2021-11-19 |

## Body

We should have a way to name arguments of a class that inherits from Basic.  Our current solution looks something like the following
```
class PointXY(Basic):

    def __new__(cls, x, y):
        return Basic.__new__(cls, x, y)

    @property
    def x(self):
        return self.args[0]

    @property
    def y(self):
        return self.args[1]
```
This pattern is common enough and verbose enough to merit attention

Original issue for #6713: http://code.google.com/p/sympy/issues/detail?id=3614
Original author: https://code.google.com/u/109882876523836932473/

