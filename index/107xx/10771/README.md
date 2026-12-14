# 10771: Rename TensorProduct to Kronecker product?

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#10771](https://github.com/sympy/sympy/issues/10771) |
| **State** | open |
| **Labels** | `tensor` |
| **Opened** | 2016-03-09 |
| **Updated** | 2019-03-19 |

## Body

A tensor product of two matrices is supposed to create a rank-4 tensor.

The operation that mixes two matrices to a matrix isomorphic to the rank-4 tensor is usually called a _Kronecker product_.

In Wolfram Mathematica:
- https://reference.wolfram.com/language/ref/KroneckerProduct.html
- https://reference.wolfram.com/language/ref/TensorProduct.html

In numpy:
- http://docs.scipy.org/doc/numpy-1.10.1/reference/generated/numpy.kron.html

There are various imprementations of _tensor product_ operations in SymPy:
- `sympy.diffgeom.TensorProduct`
- `sympy.tensor.array.tensorproduct`
- `sympy.physics.quantum.TensorProduct`

The last one has the same name as the module in _sympy.diffgeom_ (possible conflict). Furthermore, it is the operaion usually known as the Kronecker product in other libraries, not the tensor product.

Shall `sympy.physics.quantum.TensorProduct` be renamed _KroneckerProduct_ ?
Shall it be moved to the matrix module? Or to the tensor module?

