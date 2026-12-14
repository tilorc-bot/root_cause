# 19829: Multiple issues with zero-dimensional arrays

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#19829](https://github.com/sympy/sympy/issues/19829) |
| **State** | open |
| **Labels** | `tensor` |
| **Opened** | 2020-07-23 |
| **Updated** | 2020-07-24 |

## Body

I noticed that zero-dimensional arrays are not very well supported by `sympy`. Such arrays originate in my code, which uses sympy to treat arrays for arbitrary dimension. Such an array can be created by `arr = sympy.Array(0)`, but I don't understand the following output
```python
import sympy
arr = sympy.Array(0)
print(arr.shape)
# >>> ()
print(arr.rank())
# >>> 0
print(len(arr))
# >>> 1
```
The shape and rank are clearly that of a 0d-array, but it still has length 1?

We get the same result when using a numpy scalar, e.g. `numpy.double(0)`, to initialize the sympy Array.
However, using a 0-dimensional numpy array does not work:
```python
import sympy
import numpy as np
arr = sympy.Array(np.array(0))
# >>> [...]
# >>> TypeError: iteration over a 0-d array
```

This can be mitigated by given an explicit shape for the sympy array:
```python
arr = sympy.Array(np.zeros(0), shape=(0,))
print(arr.shape)
# >>> (0,)
print(arr.rank())
# >>> 0
print(len(arr))
# >>> 1
print(arr)
# >>> []
arr
# >>> [...]
# >>> IndexError: list index out of range
```
Note that the last exception is thrown when the code is run in a Jupyter notebook.

It seems to me as if 0-dimensional arrays are not very well supported or that I might be using the interface wrongly.
