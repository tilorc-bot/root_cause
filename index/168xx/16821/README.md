# 16821: Raise errors for scalars in matrix conjugate, transpose, adjoint

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#16821](https://github.com/sympy/sympy/issues/16821) |
| **State** | open |
| **Labels** | `matrices.expressions` |
| **Opened** | 2019-05-13 |
| **Updated** | 2019-12-17 |

## Body

Reminder for comments in #16812

I wonder if `is_scalar` can work here
but at least the one in the matrix expressions module should not work with things other than matrix.

For the `transpose` in `functions.elementary.complexes`, should it be restricted to linear functions, or should it be made something universal, so that it can automatically switching to the `Transpose` in `matrices.expressions.transpose` depending on its arguments?

There are numerous definitions for the transpositions used in different domains like

https://en.wikipedia.org/wiki/Transpose_of_a_linear_map
https://en.wikipedia.org/wiki/Transpose
https://en.wikipedia.org/wiki/Transposition_(logic)
https://en.wikipedia.org/wiki/Cyclic_permutation#Transpositions

I'm also afraid that things are confusing, as names conflict like this.
