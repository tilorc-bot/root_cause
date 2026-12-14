# 17025: Integer assumptions don't work correctly

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#17025](https://github.com/sympy/sympy/issues/17025) |
| **State** | open |
| **Labels** | `assumptions` |
| **Opened** | 2019-06-13 |
| **Updated** | 2019-06-14 |

## Body

I have to write a test for the following line:
```python
y = 2*x
if (y <= (p - 1)) is True and y.is_integer:
    return False
```
For this, I thought of using a negative integer and a positive integer. But I don't get the desired result.
```python
>>> from sympy import *
>>> y = Symbol('y', positive=True, integer=True)
>>> x = Symbol('x', negative=True, integer=True)
>>> x < y
True
>>> 2*x < y
True
>>> 2*x < y - 1
2*x < y - 1
```
Am I going wrong somewhere? If not then the above result does not obey integer assumption.
Also is there another way to write the same test.
