# 9305: MatrixSymbol of real-valued variables

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#9305](https://github.com/sympy/sympy/issues/9305) |
| **State** | open |
| **Labels** | `matrices`, `matrices.expressions` |
| **Opened** | 2015-04-15 |
| **Updated** | 2019-03-22 |

## Body

Question: For Symbol, we can declare it as a real-valued variable: x = Symbol('x', real=True). Is there a way in sympy that we can declare a MatrixSymbol of dimension M \* N whose elements are real-valued variables ?

Why: In the problem I am working on, I need to compute the differentiation of Abs of a matrix element (which is real-valued for my problem). However, the sympy output for matrix element is not as nice as the output of the differentiation of Abs of a real-value symbol. See the sample program:

In: from sympy import *
In: N = Symbol('N', integer=True)
In: M = MatrixSymbol('M', N, N)
In: diff(Abs(M[0,0]), M[0,0])
Out: (re(M[0, 0])_Subs(Derivative(re(_xi_2), _xi_2), (_xi_2,), (M[0, 0],)) + im(M[0, 0])_Subs(Derivative(im(_xi_2), _xi_2), (_xi_2,), (M[0, 0],)))/Abs(M[0, 0])

In: X = Symbol('X', real=True)
In: diff(Abs(X), X)
Out: sign(X)

