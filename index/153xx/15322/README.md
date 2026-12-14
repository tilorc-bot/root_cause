# 15322: Matrix.rref normalizes even if dividing by a possibly zero expression

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#15322](https://github.com/sympy/sympy/issues/15322) |
| **State** | open |
| **Labels** | `matrices` |
| **Opened** | 2018-10-02 |
| **Updated** | 2019-01-31 |

## Body

The current version of `Matrix.rref` has no option not to normalize (and this is perhaps fine, since `_row_reduce` may be alternatively used). One problem that arises from this is that expressions which could sometimes be zero are divided by without checking during normalization. If an expression is not known to be nonzero, then either it should be skipped during normalization or a conditional expression should be created which covers the zero and nonzero cases respectively. The particular example I was working with is the following matrix (assume appropriate imports):

`b1, b2, b3 = symbols('b1:4'); Matrix([[0,2,-4,b1],[2,0,4,b2],[2,2,0,b3]])`

The rref of this matrix contains a zero row, and so the algorithm uses the fourth column as a pivot. This is not an issue until it tries to normalize the fourth column, dividing by `-4*b1 - 4*b2 + 4*b3`, which is not known to be nonzero (and in fact, in the context of the original problem, the point was to show that this must be zero for a matrix equation to have a solution). The workaround was to skip normalization using `_row_reduce` with `normalize=False`. In any case, unchecked division by arbitrary expressions should not occur. Here, the only check that is done is if the entry is a valid pivot. While the entry could act as a pivot in some cases (and in this case), it still may be zero.
