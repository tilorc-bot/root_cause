# 15395: Triangular symbolic matrix eigenvectors not solving, or not simplifying.

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#15395](https://github.com/sympy/sympy/issues/15395) |
| **State** | open |
| **Labels** | `matrices` |
| **Opened** | 2018-10-15 |
| **Updated** | 2019-01-30 |

## Body

The eigenvectors of the following matrix are not determined by .eigenvects() even after more than a week (>168 hours!) of computation. 

 ⎡-(A+B+C)     0          0         0                  0                        0                    0                0        0  0⎤
  ⎢      A     -(D+E)        0         0                  0                        0                    0                0        0  0⎥
  ⎢      0           D       -b⋅A       0                  0                        0                    0                0        0  0⎥
  ⎢      B          E         b⋅A    -(F+G)             0                        0                    0                0        0  0⎥
  ⎢      0          0          0          F        -(H+I+J+K)                 0                    0                0        0  0⎥
  ⎢      0          0           0         0                H            -(L+M+N)                    0                0        0  0⎥
  ⎢      0          0           0         0                I                          0               -(P+Q+R)        0        0  0⎥
  ⎢      0          0           0         0                0                          L                    P           -(S+T)     0  0⎥
  ⎢     C          0           0         G                J                         M                   Q               S        0  0⎥
  ⎣      0          0           0         0                K                         N                    R              T         0  0⎦

* 'O' is omitted to avoid confusion with 0.
** Sorry it is hard to see the elements in each columns, the text does not render well.
Essentially remember that the elements in each set of parentheses (the eigenvalues since this is a triangular matrix) are all distributed into a single column.
*** There are 19 elements and 100 spaces in the matrix.

Only when the diagonal elements are bracketed with UnevaluatedExpr() can eigenvectors be produced. However the vectors are thousands of elements long, and "simplify"ing returns "nan".

Is there an upper-bound on the number elements simplify() can feasibly solve?
