# 13080: Union could not hold wild symbols

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#13080](https://github.com/sympy/sympy/issues/13080) |
| **State** | open |
| **Labels** | `sets` |
| **Opened** | 2017-08-02 |
| **Updated** | 2019-03-05 |

## Body

# This is the code:
from sympy import *
from sympy.abc import *

a = Wild('a')
d = sin(x).match(sin(a))
print(d)
A = Wild('A')
B = Wild('B')
d = Union(Interval(1, 1.5), Interval(1, 3), evaluate=False).match(Union(A, B))
print(d)

# Here is the corresponding result:
{a_: x}
Traceback (most recent call last):
  File "F:/zsy-label-robot/tes.py", line 47, in <module>
    d = Union(Interval(1, 1.5), Interval(1, 3), evaluate=False).match(Union(A, B))
  File "F:\zsy-label-robot\sympy\sets\sets.py", line 1277, in __new__
    args = flatten(args)
  File "F:\zsy-label-robot\sympy\sets\sets.py", line 1275, in flatten
    return sum(map(flatten, arg), [])
  File "F:\zsy-label-robot\sympy\sets\sets.py", line 1276, in flatten
    raise TypeError("Input must be Sets or iterables of Sets")
TypeError: Input must be Sets or iterables of Sets

# But I expect this:
{a_: x}
{A_: Interval(1, 1.5), B_: Interval(1, 3)}

# Will you add support for that? Thank you.
