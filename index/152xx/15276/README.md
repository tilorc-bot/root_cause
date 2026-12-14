# 15276: Tensor: use .replace_with_arrays instead of .data

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#15276](https://github.com/sympy/sympy/issues/15276) |
| **State** | open |
| **Labels** | `tensor` |
| **Opened** | 2018-09-22 |
| **Updated** | 2020-05-21 |

## Body

https://github.com/sympy/sympy/pull/15271 has added support for `.replace_with_arrays`. This should be preferred to the `.data` property, as the `.data` property has several design flaws.

How to use:

```python
.replace_with_arrays(indices, replacement_dict)

Replace the tensorial expressions with arrays. The final array will
correspond to the N-dimensional array with indices arranged according
to ``indices``.

Parameters
==========

indices
    the index order with respect to which the array is read.
replacement_dict
    dictionary containing the replacement rules for tensors.

Examples
========

>>> from sympy.tensor.tensor import TensorIndexType, tensor_indices
>>> from sympy.tensor.tensor import tensorhead
>>> from sympy import symbols, diag

>>> L = TensorIndexType("L")
>>> i, j = tensor_indices("i j", L)
>>> A = tensorhead("A", [L], [[1]])

>>> A(i).replace_with_arrays([i], {A(i): [1, 2]})
[1, 2]
>>> expr = A(i)*A(j)
>>> expr.replace_with_arrays([i, j], {A(i): [1, 2]})
[[1, 2], [2, 4]]

For contractions, specify the metric of the ``TensorIndexType``,
    which in this case is ``L``, in its covariant form:

>>> expr = A(i)*A(-i)
>>> expr.replace_with_arrays([], {A(i): [1, 2], L: diag(1, -1)})
-3

Symmetrization of an array:

>>> H = tensorhead("H", [L, L], [[1], [1]])
>>> a, b, c, d = symbols("a b c d")
>>> expr = H(i, j)/2 + H(j, i)/2
>>> expr.replace_with_arrays([i, j], {H(i, j): [[a, b], [c, d]]})
[[a, b/2 + c/2], [b/2 + c/2, d]]

Anti-symmetrization of an array:

>>> expr = H(i, j)/2 - H(j, i)/2
>>> repl = {H(i, j): [[a, b], [c, d]]}
>>> expr.replace_with_arrays([i, j], repl)
[[0, b/2 - c/2], [-b/2 + c/2, 0]]

The same expression can be read as the transpose by inverting ``i`` and ``j``:

>>> expr.replace_with_arrays([j, i], repl)
[[0, -b/2 + c/2], [b/2 - c/2, 0]]
```
