# 18435: [wishlist] Tensor: Scalar "head" to encapsulate scalar expression such that they can be used within arbitrary functions

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#18435](https://github.com/sympy/sympy/issues/18435) |
| **State** | open |
| **Labels** | `tensor` |
| **Opened** | 2020-01-22 |
| **Updated** | 2020-02-18 |

## Body

Find a possibility to define a `scalar` head, which could be used to encapsulate some complicated scalar expressions within arbitrary functions, and which commutes with `PartialDerivative`. Define a function `putscalar()` which adds this encapsulation head to scalars within expression, such that every of them could be canonicalized for itself.
```Python
>>> (a(i)*b(-i)*a(j)*b(-j)).put_scalar().canon_bp()
scalar(a(i)*b(-i))**2
>>> PartialDerivative((x(i)/scalar(x(j)*x(-j))), x(k))._perform_derivative()
KD(i, -k)/scalar(x(j)*x(-j)) - x(i)*x(k)/scalar(x(j)*x(-j))**3
>>> PartialDerivative(sqrt(scalar(x(i)*x(-i))), x(k))._perform_derivative()
1/(2*sqrt(scalar(x(i)*x(-i))))*(KD(i, -k)*x(-i) + x(i)*g(-i, j)*KD(j, -k))
```
This would make the tensor package useful for evaluating intermediate expressions, where component representation of are of no use, since they would more or less complicate those expressions (compare: `scalar(x(i)*x(-i)) vs. x**2 + y**2 + z**2`).

The scalar head idea comes from `xTensor` for Mathematica http://xact.es/

Any ideas for implementation are appretiated, if it is appropriate for the sympy tensor package.


What do you think @Upabjojr 
