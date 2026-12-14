# 18711: Bug in QQ

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#18711](https://github.com/sympy/sympy/issues/18711) |
| **State** | open |
| **Labels** | `core` |
| **Opened** | 2020-02-22 |
| **Updated** | 2020-02-23 |

## Body

This works fine `QQ(QQ(2)/QQ(3))`, `QQ(QQ(2),QQ(1))`

But this raises `QQ(QQ(2),QQ(3))`.

`a=QQ(QQ(12,19 ))` `b = QQ(QQ(13,7))` works fine but `a/b` raises.  
Moreover a.numerator returns `12/19`.
I think if the depth is increased then there will be more problem. 
