# 19391: numpy array + sympy: ValueError: Dimension of index greater than rank of array

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#19391](https://github.com/sympy/sympy/issues/19391) |
| **State** | open |
| **Labels** | `tensor` |
| **Opened** | 2020-05-21 |
| **Updated** | 2020-05-23 |

## Body

NumPy arrays of shape `()` are scalars for all intents and purposes. There is at least one instance where this doesn't work well in sympy:
```python
import numpy
import sympy

x = sympy.Symbol("x")
print(x, type(x))
xc = sympy.conjugate(x)
print(xc, type(xc))
x * xc  # fine

x = numpy.array(sympy.Symbol("x"))
print(x, type(x))
xc = sympy.conjugate(x)
print(xc, type(xc))
x * xc  # error
```
```
x <class 'sympy.core.symbol.Symbol'>
conjugate(x) conjugate

x <class 'numpy.ndarray'>
conjugate(x) <class 'sympy.tensor.array.dense_ndim_array.ImmutableDenseNDimArray'>
```
```
    x * xc
  File "/path/to/sympy/tensor/array/dense_ndim_array.py", line 55, in __getitem__
    index = self._check_index_for_getitem(index)
  File "/path/to/sympy/tensor/array/ndim_array.py", line 561, in _check_index_for_getitem
    raise ValueError('Dimension of index greater than rank of array')
ValueError: Dimension of index greater than rank of array
```
