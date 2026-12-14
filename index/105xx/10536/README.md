# 10536: N-dim array and __mul__: matrix product or not?

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#10536](https://github.com/sympy/sympy/issues/10536) |
| **State** | open |
| **Labels** | `tensor` |
| **Opened** | 2016-02-05 |
| **Updated** | 2022-08-01 |

## Body

Currently arrays in _sympy.tensor.array_ use `__mul__` only for array-scalar multiplication, raising an exception on array-array products.

Should the asterisk `*` handle array-array products as a generalization of matrix multiplications? That is, _A*B_ would perform a tensor product followed by a contraction of the last index in _A_ with the first one in _B_?

This way, if _A_ and _B_ are rank-2 arrays, their product _A*B_ will be the same as the matrix multiplication.

Mathematica defines _Dot_ for such an operation:
https://reference.wolfram.com/language/ref/Dot.html
Ordinary multiplication is bitwise in Mathematica.

Other possible behavior to define:
- _1/A_
- _A/B_

In Mathematica these are all bitwise operation. Can they be defined as straightforward generalizations of matrix multiplication?

