# 8367: sympy.tensor.tensor does not respect index order when adding tensors

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#8367](https://github.com/sympy/sympy/issues/8367) |
| **State** | open |
| **Labels** | `tensor` |
| **Opened** | 2014-11-02 |
| **Updated** | 2016-04-07 |

## Body

Currently, sympy.tensor.tensor has pseudo-support for einstein index notation with data components. One major place where this fails is when adding two tensors. `A(i0, i1)` and `A(i1, i0)` should be transposes of each other, and `A_symm = A(i0, i1) + A(i1, i0)` should be a symmetric matrix. The minimal example below demonstrates that even when the tensor `A` is properly defined to be asymmetric, and even though the symbolic representation of `A(i0, i1) + A(i1, i0)` is correct, the data are still added incorrectly.

``` python
In [1]: from sympy import *

In [2]: from sympy.tensor.tensor import TensorIndexType, tensorsymmetry, TensorType

In [3]: from sympy.tensor.tensor import tensor_indices

In [4]: Lorentz = TensorIndexType('Lorentz', dummy_fmt='L')

In [5]: sym2 = tensorsymmetry([1],[1])

In [6]: S2 = TensorType([Lorentz]*2, sym2)

In [7]: A = S2('A')

In [8]: A
Out[8]: A(Lorentz,Lorentz)

In [9]: Lorentz.data = [1, -1, -1, -1]

In [10]: i0, i1 = tensor_indices('i0:2', Lorentz)

In [11]: A.data = [[j+2*i for j in range(2)] for i in range(2)]

In [12]: A.data
Out[12]: 
array([[0, 1],
       [2, 3]], dtype=object)

In [13]: A_symm = A(i0, i1) + A(i1, i0)

In [14]: A_symm
Out[14]: A(i0, i1) + A(i1, i0)

In [15]: A_symm.data
Out[15]: 
array([[0, 2],
       [4, 6]], dtype=object)
```

Note that `A_symm.data` is just `2*A.data`

I belive that since the TensAdd class stores its base TensMul components without modifying them (thus precluding doing the re-ordering when you create the TensAdd) there is only one place to fix this bug: the data getter function _get in the _TensorDataLazyEvaluator class. When `A_symm.data` is called, the `_get` function needs to correctly determine the intended index order, and then re-order data from the components before summing them. 

