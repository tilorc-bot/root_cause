# 23825: Matrix should not flatten (big, especially sparse) Matrix at instantiation from Matrix

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#23825](https://github.com/sympy/sympy/issues/23825) |
| **State** | open |
| **Labels** | `matrices` |
| **Opened** | 2022-07-24 |
| **Updated** | 2022-07-25 |

## Body

Instantiation of Matrix tries to create a flat list of elements of the input matrix -- it can run into memory problems for large, sparse matrices:
```python
>>> M = zeros(10**120, 10**120)
>>> M[10**100, 10**50] = 1
>>> s=SparseMatrix(M)
>>> d=Matrix(M)
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
  File "sympy\sympy\matrices\repmatrix.py", line 329, in __new__

    return cls._new(*args, **kwargs)
  File "sympy\sympy\matrices\repmatrix.py", line 340, in _new
    rows, cols, flat_list = cls._handle_creation_inputs(*args, **kwargs)
  File "sympy\sympy\matrices\matrices.py", line 982, in _handle_
creation_inputs
    return args[0].rows, args[0].cols, args[0].flat()
  File "sympy\sympy\matrices\repmatrix.py", line 155, in flat
    return self._rep.to_sympy().to_list_flat()
  File "sympy\sympy\polys\matrices\domainmatrix.py", line 669, i
n to_list_flat
    return self.rep.to_list_flat()
  File "sympy\sympy\polys\matrices\sdm.py", line 310, in to_list
_flat
    flat = [zero] * (m * n)
OverflowError: cannot fit 'int' into an index-sized integer
```
