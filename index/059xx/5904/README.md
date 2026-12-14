# 5904: Should unevaluated objects still sort their args?

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#5904](https://github.com/sympy/sympy/issues/5904) |
| **State** | open |
| **Labels** | `Bug`, `Needs Decision`, `core`, `imported` |
| **Opened** | 2011-10-29 |
| **Updated** | 2019-04-22 |

## Body

We currently have
```
In [13]: a = Add(x, y, evaluate=False)

In [14]: b = Add(y, x, evaluate=False)

In [18]: a.args
Out[18]: (x, y)

In [19]: b.args
Out[19]: (y, x)
```
which results in
```
In [15]: a == b
Out[15]: False

In [16]: a == x + y
Out[16]: False

In [17]: b == x + y
Out[17]: True
```
Should we always sort args, even when the expression is unevaluated?  Note that this doesn't affect the printer, which does its own sorting:
```
In [20]: a
Out[20]: x + y

In [21]: b
Out[21]: x + y

In [22]: print a
x + y

In [23]: print b
x + y
```
Related is issue 5837 .

Original issue for #5904: http://code.google.com/p/sympy/issues/detail?id=2805
Original author: https://code.google.com/u/asmeurer@gmail.com/

