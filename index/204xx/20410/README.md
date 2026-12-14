# 20410: slicing ndarrays

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#20410](https://github.com/sympy/sympy/issues/20410) |
| **State** | open |
| **Labels** | `tensor` |
| **Opened** | 2020-11-11 |
| **Updated** | 2020-11-15 |

## Body

Hello,
I am confused by the behavior of ndArrays:
```python
a = sympy.Array([1,2])
b = sympy.MutableDenseNDimArray.zeros(4)
b[0::2] # returns [0 0], OK
b[0::2] = a # fails with "object of type 'slice' has no len()"
b[0::2,0] = a # fails with "Index [2] out of border"
```
What would be the proper way to do that? In `numpy` this works
```python
a = numpy.array([1,2])
b = numpy.zeros(4)
b[0::2] = a
```
Thanks a lot!
Martin
