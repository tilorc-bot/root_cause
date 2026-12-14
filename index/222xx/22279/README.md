# 22279: Improve ArrayContraction printing to NumPy so that it can handle contractions of a single Array

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#22279](https://github.com/sympy/sympy/issues/22279) |
| **State** | open |
| **Labels** | `tensor` |
| **Opened** | 2021-10-14 |
| **Updated** | 2021-10-17 |

## Body

_Follow-up to https://github.com/sympy/sympy/discussions/22269#discussioncomment-1474878_

> https://github.com/sympy/sympy/discussions/22269#discussioncomment-1475546
> So let's say we have the following expression.
> ```python
> A = ArraySymbol("A")  # actually ArrayContraction requires a shape, is that really needed?
> expr = ArrayContraction(A, (1,))
> ```
> Should this lambdify to `np.einsum(A, [0, 1, ...], [0, ...])`? And would this be equivalent to `np.sum(A, axis=1)`?
> If so, this would still have to be implemented, because `NumPyPrinter._print_ArrayContraction` currently can't handle this case.

> https://github.com/sympy/sympy/discussions/22269#discussioncomment-1475987
> `_print_ArrayContraction` can be modified. Maybe we need to disable the automatic normalization of array expressions first (i.e. if you nest two `ArrayContraction` calls, only one `ArrayContraction` will appear, maybe this should not be the default behaviour).
