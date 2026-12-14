# 15745: New API proposal: square brackets for elementwise function applied to matrix

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#15745](https://github.com/sympy/sympy/issues/15745) |
| **State** | open |
| **Labels** | `matrices` |
| **Opened** | 2019-01-07 |
| **Updated** | 2019-01-23 |

## Body

SymPy currently handles functions of matrices in the mathematical way, for example `exp(M)` is the exponential map of matrix `M`. It would be nice to have support for elementwise application of functions ot matrices.

Recently, `sympy.matrices.expressions.applyfunc.ElementwiseApplyFunction` has been added to SymPy.
https://github.com/sympy/sympy/blob/53b5006a1a56c71fadc954e3ca530879b31db415/sympy/matrices/expressions/applyfunc.py#L5

What about creating a shortcut for this element?

I suggest using `exp[M]` as a shortcut for the elementwise application of `exp` to `M`.

This idea can be easily implemented by adding `__getitem__` to `Function` class.

