# 16724: Declaring a matrix-valued `Function`

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#16724](https://github.com/sympy/sympy/issues/16724) |
| **State** | open |
| **Labels** | `functions`, `matrices.expressions` |
| **Opened** | 2019-04-24 |
| **Updated** | 2019-04-27 |

## Body

I am trying to use the new `RecursiveSeq` to create the sequence of states in discrete-time linear dynamical system. This requires naming an undefined `Function` and using it in the recurrence. However, the value of the `Function` seems to be assumed as a scalar, causing the recurrence to be automatically rearranged using commutativity of multiplication. Code to reproduce:

    from sympy import *
    from sympy.series.sequences import RecursiveSeq
    init_printing()

    n = Symbol("n", integer=True)
    A = MatrixSymbol("A", n, n)
    x0 = MatrixSymbol("x0", n, 1)

    x = Function("x")
    t = Symbol("t", integer=True)

    recurrence_op = A*x(t - 1)
    seq2 = RecursiveSeq(recurrence_op, x, t, [x0])
    print(seq2[:3])

    >>> sympy.matrices.common.ShapeError: Matrices x0 and A are not aligned

I can fix it by explicitly using the `MatMul' function, but this becomes cumbersome for more complicated recurrence expressions:

    recurrence_mat = MatMul(A, x(t - 1))
    seq1 = RecursiveSeq(recurrence_mat, x, t, [x0])
    print(seq1[:3])

    >>> [x0, A*x0, A*(A*x0)]

Is there a way to declare a `Function` as matrix-valued to ensure that such invalid rearrangement does not happen?
