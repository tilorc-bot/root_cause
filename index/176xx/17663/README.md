# 17663: Tensor module produces srepr which cannot be instantiated

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#17663](https://github.com/sympy/sympy/issues/17663) |
| **State** | open |
| **Labels** | `printing`, `tensor` |
| **Opened** | 2019-09-27 |
| **Updated** | 2019-09-28 |

## Body

The following code

    from sympy import *
    from sympy.tensor.tensor import *
    Lorentz = TensorIndexType("Lorentz")
    a,b,c,d = tensor_indices("a,b,c,d", Lorentz)
    p, q = tensor_heads("p q", [Lorentz])
    t = p(a) * q(-a)
    srepr(t)

produces a (long) expressions. However, if we feed that back into a clean sympy session,

    from sympy import *
    from sympy.tensor.tensor import *

    t=TensMul(Tensor(TensorHead(Symbol('p'), Tuple(TensorIndexType(Symbol('Lorentz'), Integer(0))), TensorSymmetry(Tuple(), Tuple(Permutation()))), Tuple(TensorIndex(Symbol('Lorentz_0'), TensorIndexType(Symbol('Lorentz'), Integer(0)), true))), Tensor(TensorHead(Symbol('q'), Tuple(TensorIndexType(Symbol('Lorentz'), Integer(0))), TensorSymmetry(Tuple(), Tuple(Permutation()))), Tuple(TensorIndex(Symbol('Lorentz_0'), TensorIndexType(Symbol('Lorentz'), Integer(0)), false))))

we get 

    Traceback (most recent call last):
      File "<stdin>", line 1, in <module>
      File "sympy/sympy/tensor/tensor.py", line 1680, in __new__
        assert symmetry.rank == len(index_types)
    AssertionError

Has to do with the empty TensorSymmetry generated here, presumably.
