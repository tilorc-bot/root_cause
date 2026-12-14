# 13954: fcode(contract=True) fails interpreting indexed with arithmetic for indexes

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#13954](https://github.com/sympy/sympy/issues/13954) |
| **State** | open |
| **Labels** | `printing` |
| **Opened** | 2018-01-18 |
| **Updated** | 2019-08-24 |

## Body

Taken from  http://docs.sympy.org/latest/_modules/sympy/printing/fcode.html
```
from sympy import Eq, IndexedBase, Idx, fcode
len_y = 5
y = IndexedBase('y', shape=(len_y,))
t = IndexedBase('t', shape=(len_y,))
Dy = IndexedBase('Dy', shape=(len_y-1,))
i = Idx('i', len_y-1)
e=Eq(Dy[i], (y[i+1]-y[i])/(t[i+1]-t[i]))
print fcode(e.rhs, assign_to=e.lhs, contract=False)
print fcode(e.rhs, assign_to=e.lhs, contract=True)

```
I added the last line to explicitely write the loop structure. Unfortunately this does not work.

Here a minimal example:
```
e=Eq(Dy[i], y[i])
print(fcode(e.rhs, assign_to=e.lhs, contract=True))
```
works as expected
```
e=Eq(Dy[i], y[i+1])
print(fcode(e.rhs, assign_to=e.lhs, contract=True))
```
However does not. The error message seems to suggest determining the loop bounds is unsuccesfull, supposedly because of the arithmetic performed on the index.

See also 
https://groups.google.com/forum/#!topic/sympy/sP6vhwtCELw

