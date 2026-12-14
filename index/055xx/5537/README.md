# 5537: repr() does not eval() to the same value

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#5537](https://github.com/sympy/sympy/issues/5537) |
| **State** | open |
| **Labels** | `Bug`, `core`, `imported` |
| **Opened** | 2011-05-28 |
| **Updated** | 2019-04-23 |

## Body

```
a = Symbol('a')
b = a/(2*a)
print (b, eval(repr(b))) # (1/2, 0)
from __future__ import division
print (b, eval(repr(b))) # (1/2, 0.5)
```
I guess there is no nice solution because the compact representation 1./2 implies a change from integer to floating point. However, it is still unexpected for repr() to produce something that is actually different. (I found this when extracting part of a printed expression in ipython.) From the docs for repr()

For many types, this function makes an attempt to return a string that would yield an object with the same value when passed to eval(), otherwise the representation is a string enclosed in angle brackets that contains the name of the type of the object together with additional information often including the name and address of the object.

Original issue for #5537: http://code.google.com/p/sympy/issues/detail?id=2438
Original author: https://code.google.com/u/107978208786843979508/

